"""CT34 (RNF05): alteracao de uma regra sem treinamento do modelo.

Protocolo: auditoria/PROTOCOLO_CT33_CT34.md (fixado antes da execucao).

Banco separado (iluminacao_ct34, copia do banco local); a VM nao e usada.

    python -m auditoria.regra_alterada
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import psycopg

from decisao import ciclo, config
from decisao.inferencia import carregar

RAIZ = Path(__file__).resolve().parent.parent
ORIGINAL = RAIZ / "decisao" / "regras" / "v6-zurique.toml"
PASTA = RAIZ / "auditoria" / "regras_ct34"
ALTERADA = PASTA / "v6-zurique-ct34.toml"
MESMO_ROTULO = PASTA / "v6-zurique-alterada-sem-versao.toml"
MODELOS = [RAIZ / "modelo" / "modelo_previsao_zurique.json", RAIZ / "modelo" / "modelo_previsao.json"]
BANCO = "iluminacao_ct34"
RESULTADOS = RAIZ / "auditoria" / "resultados"

R7_ANTES = 'se = { ocorrencia = "nao", observada = "baixa", faixa_horaria = "inicio_noite" }\nentao = "uma_classe_abaixo"'
R7_DEPOIS = 'se = { ocorrencia = "nao", observada = "baixa", faixa_horaria = "inicio_noite" }\nentao = "classe_da_via"'


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def url(banco: str) -> str:
    return config.DATABASE_URL.rsplit("/", 1)[0] + "/" + banco


def preparar_arquivos() -> None:
    txt = ORIGINAL.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert txt.count(R7_ANTES) == 1, "R7 da v6 nao encontrada como esperado"
    alterado = txt.replace(R7_ANTES, R7_DEPOIS)
    PASTA.mkdir(parents=True, exist_ok=True)
    MESMO_ROTULO.write_text(alterado, encoding="utf-8")  # rotulo continua v6-zurique
    assert alterado.count('rotulo = "v6-zurique"') == 1
    ALTERADA.write_text(alterado.replace('rotulo = "v6-zurique"', 'rotulo = "v6-zurique-ct34"'), encoding="utf-8")


def suite(nome: str, regras_env: str | None) -> dict:
    env = {**os.environ, "DATABASE_URL": url(BANCO), "PYTHONIOENCODING": "utf-8"}
    if regras_env:
        env["REGRAS"] = regras_env
    else:
        env.pop("REGRAS", None)
    saida = RESULTADOS / f"ct34_suite_{nome}.json"
    t = time.time()
    p = subprocess.run([sys.executable, "-m", "cenarios.executar", "--saida", str(saida)], cwd=RAIZ, env=env,
                       capture_output=True, text=True, encoding="utf-8")
    ok = p.returncode == 0 and saida.exists()
    rel = json.loads(saida.read_text(encoding="utf-8")) if ok else {}
    return {"ok": ok, "codigo_saida": p.returncode, "tempo_s": round(time.time() - t, 1), "relatorio": str(saida),
            "base_regras": rel.get("base_regras"), "passos": rel.get("decisoes"),
            "violacoes_totais": rel.get("violacoes_totais"), "stderr_final": p.stderr[-1500:] if not ok else ""}


def main() -> None:
    t0 = time.time()
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    with psycopg.connect(config.DATABASE_URL, autocommit=True) as c:
        existe = c.execute("SELECT 1 FROM pg_database WHERE datname = %s", (BANCO,)).fetchone()
        assert not existe, f"{BANCO} ja existe: apague-o antes (DROP DATABASE {BANCO})"
        c.execute(f"CREATE DATABASE {BANCO} TEMPLATE iluminacao")
    preparar_arquivos()
    res: dict = {"caso": "CT34", "requisito": "RNF05", "protocolo": "auditoria/PROTOCOLO_CT33_CT34.md",
                 "banco": BANCO, "executado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
                 "alteracao": {"regra": "R7", "antes": "uma_classe_abaixo", "depois": "classe_da_via",
                               "arquivo": str(ALTERADA.relative_to(RAIZ)), "sha256": sha(ALTERADA),
                               "sha256_original": sha(ORIGINAL)}}

    # (a) arquivo alterado sem nova versao -> recusa
    with psycopg.connect(url(BANCO)) as c:
        try:
            ciclo.registrar_versao_regras(c, carregar(MESMO_ROTULO))
            recusa = {"recusado": False}
        except ciclo.BaseRegrasAlterada as e:
            recusa = {"recusado": True, "mensagem": str(e)}
        c.rollback()
    res["a_recusa_sem_nova_versao"] = recusa

    antes = {p.name: sha(p) for p in MODELOS}
    base_nova = carregar(ALTERADA)
    with psycopg.connect(url(BANCO), autocommit=True) as c:
        c.execute("INSERT INTO versao_base_regras (rotulo, qtd_regras, resumo) VALUES (%s, %s, %s)",
                  (base_nova.rotulo, len(base_nova.regras),
                   "CT34 (RNF05): v6-zurique com o consequente da R7 trocado para classe_da_via; so ensaio."))
        ultimo_antes = c.execute("SELECT coalesce(max(id), 0) FROM execucao_cenario").fetchone()[0]

    res["suite_base_vigente"] = suite("v6", None)
    with psycopg.connect(url(BANCO)) as c:
        meio = c.execute("SELECT coalesce(max(id), 0) FROM execucao_cenario").fetchone()[0]
    res["suite_base_alterada"] = suite("v6_ct34", f"../../auditoria/regras_ct34/{ALTERADA.name}")
    depois = {p.name: sha(p) for p in MODELOS}

    with psycopg.connect(url(BANCO)) as c:
        def versoes(lo, hi):
            return [dict(zip(("base", "modelo", "decisoes", "r7_ativa"), r)) for r in c.execute(
                "SELECT v.rotulo, m.rotulo, count(*), count(*) FILTER (WHERE (d.ativacoes->>'R7')::float > 0)"
                "  FROM decisao d JOIN versao_base_regras v ON v.id = d.versao_base_regras_id"
                "  JOIN versao_modelo_previsao m ON m.id = d.versao_modelo_id"
                " WHERE d.execucao_id > %s AND d.execucao_id <= %s GROUP BY 1, 2", (lo, hi)).fetchall()]
        fim = c.execute("SELECT coalesce(max(id), 0) FROM execucao_cenario").fetchone()[0]
        res["decisoes_base_vigente"] = versoes(ultimo_antes, meio)
        res["decisoes_base_alterada"] = versoes(meio, fim)
        res["execucoes"] = {"base_vigente": [ultimo_antes + 1, meio], "base_alterada": [meio + 1, fim]}
    res["modelo_sha256_antes"], res["modelo_sha256_depois"] = antes, depois

    va, vb = res["decisoes_base_vigente"], res["decisoes_base_alterada"]
    sa, sb = res["suite_base_vigente"], res["suite_base_alterada"]
    crit = {
        "a_recusa": recusa["recusado"],
        "b_suite_alterada_ate_o_fim": sb["ok"],
        "c_todas_com_a_versao_nova": len(vb) == 1 and vb[0]["base"] == "v6-zurique-ct34",
        "d_mesmo_modelo_e_sem_treino": (len(va) == 1 and len(vb) == 1 and va[0]["modelo"] == vb[0]["modelo"]
                                        and antes == depois),
        "e_zero_violacoes": sb["ok"] and sum(sb["violacoes_totais"].values()) == 0,  # dict {piso, taxa}
    }
    res["criterio_ct34"] = {**crit, "situacao": "aprovado" if all(crit.values()) else "reprovado"}
    res["tempo_s"] = round(time.time() - t0, 1)
    destino = RESULTADOS / f"ct34_{datetime.now():%Y%m%d_%H%M%S}.json"
    destino.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print("CT34:", res["criterio_ct34"]["situacao"], "->", destino)


if __name__ == "__main__":
    main()
