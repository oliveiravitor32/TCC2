"""Impacto da localidade de origem dos dados nas faixas de movimentacao (item 16 da devolutiva da banca, D-47).

As fronteiras das faixas baixa/media/alta lidas pela inferencia (4.7) sao os tercis do nivel normalizado da serie de
treino. Trocar a cidade da serie muda os tercis: Melbourne (serie horaria, versoes anteriores) 0,1038 e 0,4053;
Zurique (15 min, vigente) 0,0693 e 0,2946. Este programa mede, nos blocos noturnos (18h-6h) do ano de teste de
Zurique (2019), em quantos a faixa do nivel observado muda quando se aplicam os tercis da outra cidade, e quanto
de cada faixa ha em cada caso. Analise feita depois dos resultados (05/12/2026), sem protocolo previo: descritiva,
sem criterio de aprovacao.

    python -m modelo.impacto_localidade       (grava modelo/resultados/impacto_localidade.json)
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from modelo import treinar_zurique as tz

SAIDA = Path(__file__).resolve().parent / "resultados" / "impacto_localidade.json"
TERCIS = {"zurique": (0.0693, 0.2946), "melbourne": (0.1038, 0.4053)}


def main() -> dict:
    d = tz.atributos(tz.preparar()[0])  # mesmas linhas do treino e do teste do modelo (5.3)
    tercis_treino = [round(float(d[d.ts < tz.CORTE].nivel.quantile(q)), 4) for q in (1 / 3, 2 / 3)]
    assert tuple(tercis_treino) == TERCIS["zurique"], tercis_treino
    t = d[d.ts >= tz.CORTE]
    assert len(t) == 404211, len(t)
    h = t.ts.dt.hour
    nivel = t.nivel[(h >= 18) | (h < 6)].to_numpy()
    fz, fm = (tz.faixa(nivel, TERCIS[k]) for k in ("zurique", "melbourne"))
    nomes = ("baixa", "media", "alta")
    res = {
        "tercis": TERCIS,
        "blocos_noturnos_2019": int(len(nivel)),
        "fracao_faixa_muda": round(float((fz != fm).mean()), 4),
        "distribuicao_tercis_zurique": {n: round(float((fz == i).mean()), 4) for i, n in enumerate(nomes)},
        "distribuicao_tercis_melbourne": {n: round(float((fm == i).mean()), 4) for i, n in enumerate(nomes)},
        "mudancas": {f"{nomes[a]}->{nomes[b]}": round(float(((fz == a) & (fm == b)).mean()), 4)
                     for a in range(3) for b in range(3) if a != b and ((fz == a) & (fm == b)).any()},
        "leitura": "faixa pelos tercis de Zurique (vigentes) -> faixa pelos tercis de Melbourne; blocos de 15 min, "
                   "18h-6h, nivel observado normalizado pelo p99 do treino de cada ponto",
    }
    return res


if __name__ == "__main__":
    r = main()
    SAIDA.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=2))
