"""Diagnostico das divergencias do CT33 (depois da execucao; nao altera o resultado nem o criterio).

1. v6-zurique: para cada decisao com nivel reexecutado diferente do gravado, procura se algum valor da observada e
   da prevista dentro do intervalo de arredondamento da entrada gravada (+-0,00005, 4 casas) reproduz o nivel
   gravado. Se sim, a divergencia e explicada pelo arredondamento da entrada gravada.
2. v4-volume: conta a restricao gravada nas decisoes com nivel emitido divergente.

    python -m auditoria.diagnostico_ct33 --decisoes D.csv.gz --classes C.csv --ct33 auditoria/resultados/ct33_X.json
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

import numpy as np

from auditoria.reexecutar import REGRAS, criterios, momento
from decisao.inferencia import Entrada, carregar, inferir
from decisao.verificacao import PLENO, verificar

MEIA = 0.00005
GRADE = np.linspace(-MEIA, MEIA, 11)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--decisoes", required=True)
    p.add_argument("--classes", required=True)
    p.add_argument("--ct33", required=True)
    a = p.parse_args()
    crit = criterios(Path(a.classes))
    b6 = carregar(REGRAS / "v6-zurique.toml")
    b4 = carregar(REGRAS / "v4-volume.toml")
    cache6, explicado = {}, {}
    v6 = Counter()
    v4 = Counter()
    with gzip.open(a.decisoes, "rt", encoding="utf-8", newline="") as f:
        for l in csv.DictReader(f):
            e = json.loads(l["entrada"])
            if e.get("sem_dado"):
                continue
            niveis = tuple(Decimal(str(x)) for x in e["niveis_classe"])
            ent = lambda o, pv: Entrada(observada=o, prevista=pv, ocorrencia=bool(e["ocorrencia"]),
                                        momento=momento(e["horas_desde_18h"]))
            g_emit = Decimal(l["nivel_emitido"])
            if l["rotulo"] == "v4-volume":
                r = inferir(b4, ent(e["observada"], e["prevista"]), niveis)
                if verificar(r.nivel_pretendido, crit[l["classe_codigo"]]).nivel_emitido != g_emit:
                    v4["divergentes"] += 1
                    v4[f"restricao_gravada={l['restricao_aplicada']}"] += 1
                continue
            chave = (e["observada"], e["prevista"], bool(e["ocorrencia"]), e["horas_desde_18h"], niveis)
            if chave not in cache6:
                cache6[chave] = inferir(b6, ent(e["observada"], e["prevista"]), niveis).nivel_pretendido
            pret = cache6[chave]
            if Decimal(pret).quantize(Decimal("0.001")) == Decimal(l["nivel_pretendido"]):
                continue
            v6["divergentes"] += 1
            k2 = (chave, l["nivel_pretendido"])
            if k2 not in explicado:
                ok = False
                obs_g = [e["observada"]] if e["observada"] is None else [min(1.0, max(0.0, e["observada"] + d)) for d in GRADE]
                prv_g = [e["prevista"]] if e["prevista"] is None else [min(1.0, max(0.0, e["prevista"] + d)) for d in GRADE]
                for o in obs_g:
                    for pv in prv_g:
                        r = inferir(b6, ent(o, pv), niveis)
                        if Decimal(r.nivel_pretendido).quantize(Decimal("0.001")) == Decimal(l["nivel_pretendido"]):
                            ok = True
                            break
                    if ok:
                        break
                explicado[k2] = ok
            v6["explicadas_pelo_arredondamento" if explicado[k2] else "nao_explicadas"] += 1
            v6[f"restricao_gravada={l['restricao_aplicada']}"] += 1
    out = {"v6-zurique": dict(v6), "v4-volume": dict(v4), "entradas_distintas_divergentes_v6": len(explicado),
           "grade": "observada e prevista gravadas +- 0,00005, 11 x 11 pontos"}
    destino = Path(a.ct33).with_name(Path(a.ct33).stem + "_diagnostico.json")
    destino.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
