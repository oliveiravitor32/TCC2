"""Testes do mecanismo de inferencia por condicao (item 17 da devolutiva da banca, D-46).

A banca pede testes do comportamento da inferencia "diante de diferentes condicoes de movimentacao urbana,
horarios, niveis de demanda e situacoes de indisponibilidade de dados". Cada caso abaixo fixa as entradas e o
nivel ESPERADO, derivado da base de regras vigente pela composicao das regras ativas (uma regra sozinha leva
exatamente ao degrau dela; duas regras plenamente ativas, ao degrau medio entre elas, pelo centroide).

Os casos foram escritos em 05/12/2026, depois de uma grade exploratoria de condicoes que mostrou a nao
monotonia dos casos C10 e C15 (com previsao alta, observada media, ou observada baixa no inicio da noite, ficam
abaixo da observada baixa de madrugada); os dois casos entram para documentar esse comportamento, declarado no
texto (D-46). A varredura de monotonia (passo 0,005) fica gravada junto.

Nivel = fracao do fluxo pleno para a classe P3 (degraus 1,0 / 0,75 / 0,5, isto e, P3 / P4 / P5), antes da
camada de verificacao. Uso:
    python -m cenarios.testes_inferencia_condicao        (grava cenarios/resultados/inferencia_por_condicao.json)
"""
from __future__ import annotations

import json
from datetime import datetime
from decimal import Decimal
from pathlib import Path

from decisao import inferencia as inf

SAIDA = Path(__file__).parent / "resultados" / "inferencia_por_condicao.json"
NIVEIS_P3 = (Decimal("1.0"), Decimal("0.75"), Decimal("0.5"))

# valores representativos, no nivel normalizado (tercis da v6-zurique: 0,0693 e 0,2946)
BAIXA, MEDIA, ALTA, FRONTEIRA = 0.03, 0.18, 0.50, 0.0693
H19, H22, H01, H05 = (datetime(2026, 12, 1, 19), datetime(2026, 12, 1, 22), datetime(2026, 12, 2, 1),
                      datetime(2026, 12, 2, 5))

# (id, grupo, condicao, observada, prevista, ocorrencia, momento, esperado (min, max))
CASOS = [
    ("C01", "Movimentação", "Observada e prevista altas, madrugada", ALTA, ALTA, False, H01, (1.0, 1.0)),
    ("C02", "Movimentação", "Observada e prevista médias, madrugada", MEDIA, MEDIA, False, H01, (0.75, 0.75)),
    ("C03", "Movimentação", "Observada e prevista baixas, madrugada", BAIXA, BAIXA, False, H01, (0.5, 0.5)),
    ("C04", "Movimentação", "Observada no tercil inferior, prevista baixa, madrugada", FRONTEIRA, BAIXA, False, H01,
     (0.625, 0.625)),
    ("C05", "Horário", "Observada e prevista baixas, início da noite", BAIXA, BAIXA, False, H19, (0.625, 0.625)),
    ("C06", "Horário", "Observada e prevista baixas, transição para a madrugada", BAIXA, BAIXA, False, H22,
     (0.5, 0.625)),
    ("C07", "Horário", "Observada e prevista baixas, pré-amanhecer", BAIXA, BAIXA, False, H05, (0.5, 0.5)),
    ("C08", "Demanda prevista", "Observada baixa, prevista média, madrugada", BAIXA, MEDIA, False, H01, (0.75, 0.75)),
    ("C09", "Demanda prevista", "Observada baixa, prevista alta, madrugada", BAIXA, ALTA, False, H01, (1.0, 1.0)),
    ("C10", "Demanda prevista", "Observada média, prevista alta, madrugada", MEDIA, ALTA, False, H01, (0.875, 0.875)),
    ("C15", "Demanda prevista", "Observada baixa, prevista alta, início da noite", BAIXA, ALTA, False, H19,
     (0.875, 0.875)),
    ("C11", "Ocorrência", "Ocorrência reportada com observada e prevista baixas, madrugada", BAIXA, BAIXA, True, H01,
     (1.0, 1.0)),
    ("C12", "Indisponibilidade de dados", "Sem volume observado, prevista baixa, madrugada", None, BAIXA, False, H01,
     (1.0, 1.0)),
    ("C13", "Indisponibilidade de dados", "Sem previsão (modo reativo), observada baixa, madrugada", BAIXA, None, False,
     H01, (0.5, 0.5)),
    ("C14", "Indisponibilidade de dados", "Sem volume observado e sem previsão, madrugada", None, None, False, H01,
     (1.0, 1.0)),
]


def rodar() -> dict:
    base = inf.carregar()
    linhas = []
    for cid, grupo, cond, obs, prev, oc, mom, (lo, hi) in CASOS:
        r = inf.inferir(base, inf.Entrada(obs, prev, oc, mom), NIVEIS_P3)
        nivel = float(r.nivel_pretendido)
        ativas = [k for k, v in r.ativacoes.items() if v > 0]
        linhas.append({"id": cid, "grupo": grupo, "condicao": cond, "observada": obs, "prevista": prev,
                       "ocorrencia": oc, "momento": mom.isoformat(), "esperado": [lo, hi], "obtido": nivel,
                       "degrau": r.degrau, "regras_ativas": ativas,
                       "ativacoes": {k: round(v, 3) for k, v in r.ativacoes.items() if v > 0},
                       "sem_regra_ativa": r.sem_regra_ativa,
                       "passou": lo - 0.001 <= nivel <= hi + 0.001})
    # varredura de monotonia: maior queda do nivel quando uma das entradas sobe e a outra fica fixa
    import numpy as np
    xs = [round(float(x), 3) for x in np.arange(0, 1.0001, 0.005)]

    def nv(o, p, h):
        return float(inf.inferir(base, inf.Entrada(o, p, False, h), NIVEIS_P3).nivel_pretendido)

    varredura = {}
    for hn, h in (("19h", H19), ("01h", H01)):
        for fixa, valores in (("prevista", (BAIXA, MEDIA, ALTA)), ("observada", (BAIXA, MEDIA, ALTA))):
            for v in valores:
                ys = [nv(x, v, h) if fixa == "prevista" else nv(v, x, h) for x in xs]
                queda = max(max(ys[:i + 1]) - ys[i] for i in range(len(ys)))
                varredura[f"{hn}_{fixa}={v}"] = round(queda, 3)
    return {"varredura_monotonia_queda_maxima": varredura, "base_regras": base.rotulo, "hash_regras": base.hash_regras, "classe": "P3 (degraus 1,0/0,75/0,5)",
            "casos": linhas, "aprovados": sum(x["passou"] for x in linhas), "total": len(linhas)}


if __name__ == "__main__":
    res = rodar()
    SAIDA.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    for x in res["casos"]:
        print(f'{x["id"]} {x["grupo"]:<27} {x["obtido"]:.3f} esperado {x["esperado"]} {"ok" if x["passou"] else "FALHOU"} '
              f'{",".join(x["regras_ativas"]) or "nenhuma"}')
    print(f'{res["aprovados"]}/{res["total"]} | base {res["base_regras"]} | {SAIDA}')
