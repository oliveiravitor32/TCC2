"""CT33, segunda execucao (adendo do protocolo): reexecucao estrita, depois da correcao da gravacao da entrada.

Cada populacao e um par (decisoes CSV gz, classes CSV) extraido do mesmo banco. Criterio sem tolerancia: nivel
pretendido, nivel emitido e restricao iguais em todas as decisoes, e ativacoes iguais com as 4 casas gravadas.

    python -m auditoria.reexecutar_b --pop VM D1.csv.gz C1.csv --pop CT34 D2.csv.gz C2.csv --nota "..."
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import time
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from auditoria.reexecutar import N_EXEMPLOS, RAIZ, REGRAS, criterios, momento
from decisao.inferencia import Entrada, carregar, inferir
from decisao.verificacao import PLENO, verificar

ARQUIVOS = {
    "v6-zurique": REGRAS / "v6-zurique.toml",
    "v6-zurique-ct34": RAIZ / "auditoria" / "regras_ct34" / "v6-zurique-ct34.toml",
}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--pop", nargs=3, action="append", metavar=("NOME", "DECISOES", "CLASSES"), required=True)
    p.add_argument("--nota", default="")
    a = p.parse_args()
    t0 = time.time()
    bases = {r: carregar(f) for r, f in ARQUIVOS.items()}
    res, aprovado = {}, True
    for nome, dec, cls in a.pop:
        crit = criterios(Path(cls))
        c = Counter()
        exemplos = defaultdict(list)
        periodo = [None, None]
        with gzip.open(dec, "rt", encoding="utf-8", newline="") as f:
            for l in csv.DictReader(f):
                c["decisoes"] += 1
                c[f"base={l['rotulo']}"] += 1
                periodo[0] = periodo[0] or l["criado_em"]
                periodo[1] = l["criado_em"]
                base = bases[l["rotulo"]]
                if l["hash_regras"] != base.hash_regras:
                    c["nao_reconstituivel_hash"] += 1
                    continue
                e = json.loads(l["entrada"])
                niveis = tuple(Decimal(str(x)) for x in e["niveis_classe"])
                if e.get("sem_dado"):
                    c["sem_dado"] += 1
                    pret, ativ = PLENO, None
                else:
                    r = inferir(base, Entrada(observada=e["observada"], prevista=e["prevista"],
                                              ocorrencia=bool(e["ocorrencia"]),
                                              momento=momento(e["horas_desde_18h"])), niveis)
                    pret, ativ = r.nivel_pretendido, {k: round(v, 4) for k, v in r.ativacoes.items()}
                v = verificar(pret, crit[l["classe_codigo"]])
                g_at = json.loads(l["ativacoes"]) if l["ativacoes"] else None
                campos = {
                    "pretendido": (Decimal(pret).quantize(Decimal("0.001")), Decimal(l["nivel_pretendido"])),
                    "emitido": (v.nivel_emitido, Decimal(l["nivel_emitido"])),
                    "restricao": (v.restricao_aplicada, l["restricao_aplicada"]),
                    "ativacoes": (ativ, g_at),
                }
                for campo, (re_, gr) in campos.items():
                    if re_ == gr:
                        c[f"{campo}_igual"] += 1
                    else:
                        c[f"{campo}_divergente"] += 1
                        if len(exemplos[campo]) < N_EXEMPLOS:
                            exemplos[campo].append({"id": l["id"], "gravado": str(gr), "reexecutado": str(re_)})
        ok = c["decisoes"] > 0 and not any(k.endswith("_divergente") or k == "nao_reconstituivel_hash" for k in c)
        aprovado &= ok
        res[nome] = {"periodo": periodo, **dict(c), "aprovada": ok, "exemplos": dict(exemplos)}
    saida = {"caso": "CT33", "execucao": "segunda (adendo do protocolo)", "requisito": "RNF04",
             "protocolo": "auditoria/PROTOCOLO_CT33_CT34.md", "nota": a.nota,
             "executado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
             "tempo_s": round(time.time() - t0, 1), "resultado": res,
             "criterio_ct33b": {"situacao": "aprovado" if aprovado else "reprovado",
                                "regra": "sem tolerancia: pretendido, emitido, restricao e ativacoes (4 casas) "
                                         "iguais em todas as decisoes das duas populacoes"}}
    destino = RAIZ / "auditoria" / "resultados" / f"ct33b_{datetime.now():%Y%m%d_%H%M%S}.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(json.dumps({k: {x: y for x, y in v.items() if x != "exemplos"} for k, v in res.items()},
                     ensure_ascii=False, indent=1, default=str))
    print("CT33 (segunda):", saida["criterio_ct33b"]["situacao"], "->", destino)


if __name__ == "__main__":
    main()
