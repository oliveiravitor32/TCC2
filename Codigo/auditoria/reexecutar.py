"""CT33 (RNF04): reexecucao de decisoes registradas e comparacao com o valor gravado.

Protocolo: auditoria/PROTOCOLO_CT33_CT34.md (fixado antes da execucao).

Le as decisoes extraidas do banco (CSV com cabecalho, gz) e a tabela classe_iluminacao do MESMO banco, refaz a
inferencia e a verificacao do piso a partir da entrada gravada e compara com o gravado.

    python -m auditoria.reexecutar --decisoes D.csv.gz --classes C.csv --extraido-em 2026-12-05T20:02:59Z
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

from decisao.inferencia import Entrada, carregar, inferir
from decisao.verificacao import PLENO, Criterio, verificar

RAIZ = Path(__file__).resolve().parent.parent
REGRAS = RAIZ / "decisao" / "regras"
PRINCIPAL, SECUNDARIA = "v6-zurique", "v4-volume"
TOL_PRETENDIDO = Decimal("0.001")
N_EXEMPLOS = 20
csv.field_size_limit(sys.maxsize if sys.maxsize < 2**31 else 2**31 - 1)


def criterios(caminho: Path) -> dict[str, Criterio]:
    """Como ciclo.criterio, a partir da tabela exportada."""
    linhas = {l["codigo"]: l for l in csv.DictReader(open(caminho, encoding="utf-8"))}
    out = {}
    for cod, l in linhas.items():
        lux = Decimal(l["iluminancia_media_min_lux"])
        mn = l["classe_min_dimerizacao"]
        piso = PLENO if not mn else Decimal(linhas[mn]["iluminancia_media_min_lux"]) / lux
        out[cod] = Criterio(piso=piso, taxa_max_decrescimo_min=Decimal(l["taxa_max_decrescimo_min"]))
    return out


def momento(h: float) -> datetime:
    """Instante local cujo horas_desde_18h e o gravado (so a faixa horaria entra na inferencia)."""
    return datetime(2026, 1, 1, 18, 0) + timedelta(minutes=round(h * 60))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--decisoes", required=True)
    p.add_argument("--classes", required=True)
    p.add_argument("--extraido-em", required=True)
    p.add_argument("--saida", default=None)
    a = p.parse_args()
    t0 = time.time()

    crit = criterios(Path(a.classes))
    bases, hash_ok = {}, {}
    for rot in (PRINCIPAL, SECUNDARIA):
        b = carregar(REGRAS / f"{rot}.toml")
        assert b.rotulo == rot
        bases[rot] = b
    cache: dict[tuple, tuple] = {}

    pop = defaultdict(Counter)          # rotulo -> contagens
    exemplos = defaultdict(lambda: defaultdict(list))  # rotulo -> campo -> exemplos
    inicio, fim = {}, {}

    def ex(rot, campo, item):
        if len(exemplos[rot][campo]) < N_EXEMPLOS:
            exemplos[rot][campo].append(item)

    with gzip.open(a.decisoes, "rt", encoding="utf-8", newline="") as f:
        for l in csv.DictReader(f):
            rot = l["rotulo"]
            c = pop[rot]
            c["decisoes"] += 1
            inicio.setdefault(rot, l["criado_em"])
            fim[rot] = l["criado_em"]
            if l["execucao_id"]:
                c["com_execucao_cenario"] += 1
            base = bases[rot]
            if rot not in hash_ok:
                hash_ok[rot] = (l["hash_regras"] == base.hash_regras)
            if not hash_ok[rot] or l["hash_regras"] != base.hash_regras:
                c["nao_reconstituivel_hash"] += 1
                continue
            e = json.loads(l["entrada"])
            niveis = tuple(Decimal(str(x)) for x in e["niveis_classe"])
            if e.get("sem_dado"):
                c["sem_dado"] += 1
                pret, degrau, ativ = PLENO, None, None
            else:
                chave = (rot, e["observada"], e["prevista"], bool(e["ocorrencia"]), e["horas_desde_18h"], niveis)
                if chave not in cache:
                    r = inferir(base, Entrada(observada=e["observada"], prevista=e["prevista"],
                                              ocorrencia=bool(e["ocorrencia"]),
                                              momento=momento(e["horas_desde_18h"])), niveis)
                    cache[chave] = (r.nivel_pretendido, r.degrau,
                                    {k: round(v, 4) for k, v in r.ativacoes.items()})
                pret, degrau, ativ = cache[chave]
            v = verificar(pret, crit[l["classe_codigo"]])
            g_pret, g_emit = Decimal(l["nivel_pretendido"]), Decimal(l["nivel_emitido"])
            ident = {"id": l["id"], "criado_em": l["criado_em"]}

            dp = abs(Decimal(pret).quantize(Decimal("0.001")) - g_pret)
            if dp == 0:
                c["pretendido_igual"] += 1
            elif dp <= TOL_PRETENDIDO:
                c["pretendido_dif_ate_0001"] += 1
                ex(rot, "pretendido_dif_ate_0001", {**ident, "gravado": str(g_pret), "reexecutado": str(pret)})
            else:
                c["pretendido_divergente"] += 1
                ex(rot, "pretendido_divergente", {**ident, "gravado": str(g_pret), "reexecutado": str(pret),
                                                  "entrada": e})
            if v.nivel_emitido == g_emit:
                c["emitido_igual"] += 1
            else:
                c["emitido_divergente"] += 1
                ex(rot, "emitido_divergente", {**ident, "gravado": str(g_emit), "reexecutado": str(v.nivel_emitido)})
            if v.restricao_aplicada == l["restricao_aplicada"]:
                c["restricao_igual"] += 1
            else:
                c["restricao_divergente"] += 1
                ex(rot, "restricao_divergente", {**ident, "gravado": l["restricao_aplicada"],
                                                 "reexecutado": v.restricao_aplicada})
            # Informativos (gravados com 4 casas).
            if degrau is not None:
                if e.get("degrau") is not None and round(degrau, 4) == round(float(e["degrau"]), 4):
                    c["degrau_igual"] += 1
                else:
                    c["degrau_divergente"] += 1
                    ex(rot, "degrau_divergente", {**ident, "gravado": e.get("degrau"), "reexecutado": degrau})
                g_at = json.loads(l["ativacoes"]) if l["ativacoes"] else {}
                if g_at == ativ:
                    c["ativacoes_iguais"] += 1
                else:
                    c["ativacoes_divergentes"] += 1
                    ex(rot, "ativacoes_divergentes", {**ident, "gravado": g_at, "reexecutado": ativ})

    res = {}
    for rot, c in pop.items():
        reconst = c["decisoes"] - c["nao_reconstituivel_hash"]
        res[rot] = {"periodo": [inicio[rot], fim[rot]], "hash_do_arquivo_confere": hash_ok[rot], **dict(c),
                    "exemplos": {k: v for k, v in exemplos[rot].items()}}
        res[rot]["reexecutadas"] = reconst
    p6 = res.get(PRINCIPAL, {})
    aprovado = (p6.get("decisoes", 0) > 0 and p6.get("nao_reconstituivel_hash", 0) == 0
                and p6.get("emitido_divergente", 0) == 0 and p6.get("restricao_divergente", 0) == 0
                and p6.get("pretendido_divergente", 0) == 0)
    saida = {
        "caso": "CT33", "requisito": "RNF04", "protocolo": "auditoria/PROTOCOLO_CT33_CT34.md",
        "banco": "ambiente implantado (VM), extracao so leitura", "extraido_em": a.extraido_em,
        "executado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
        "entradas_distintas_inferidas": len(cache), "tempo_s": round(time.time() - t0, 1),
        "populacao_principal": PRINCIPAL, "populacao_secundaria_descritiva": SECUNDARIA,
        "resultado": res,
        "criterio_ct33": {"situacao": "aprovado" if aprovado else "reprovado",
                          "regra": "na populacao principal: emitido e restricao iguais em todas; pretendido igual, "
                                   "admitida diferenca de ate 0,001 (contada a parte)"},
    }
    destino = Path(a.saida) if a.saida else RAIZ / "auditoria" / "resultados" / (
        f"ct33_{datetime.now():%Y%m%d_%H%M%S}.json")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    resumo = {k: {x: y for x, y in v.items() if x != "exemplos"} for k, v in res.items()}
    print(json.dumps(resumo, ensure_ascii=False, indent=1, default=str))
    print("CT33:", saida["criterio_ct33"]["situacao"], "| entradas distintas:", len(cache),
          "| tempo:", saida["tempo_s"], "s ->", destino)


if __name__ == "__main__":
    main()
