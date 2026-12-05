"""Conferencia do teto de arvores do modelo de previsao (item 16 da devolutiva da banca, D-47).

No modelo vigente (treinar_zurique.py), a melhor iteracao foi 1.999 de 2.000: a parada antecipada nao chegou a
atuar. Este programa repete o treino com os mesmos dados, atributos, particao e hiperparametros, mudando so o teto
para 5.000 arvores, e mede o erro no ano de teste com o modelo cortado em 2.000 arvores (deve reproduzir o vigente)
e na melhor iteracao do teto maior. Conferencia feita depois dos resultados (05/12/2026), sem criterio de
aprovacao: descritiva. O modelo em operacao NAO e trocado.

    python -m modelo.conferencia_teto_arvores     (grava modelo/resultados/conferencia_teto_arvores.json)
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import xgboost as xgb

from modelo import treinar_zurique as tz

SAIDA = Path(__file__).resolve().parent / "resultados" / "conferencia_teto_arvores.json"
TETO = 5000


def main() -> dict:
    d = tz.atributos(tz.preparar()[0])
    treino, teste = d[d.ts < tz.CORTE], d[d.ts >= tz.CORTE].reset_index(drop=True)
    tercis = [round(float(treino.nivel.quantile(q)), 4) for q in (1 / 3, 2 / 3)]
    corte_val = treino.ts.quantile(0.9)
    tr, val = treino[treino.ts < corte_val], treino[treino.ts >= corte_val]
    m = xgb.XGBRegressor(n_estimators=TETO, learning_rate=0.05, max_depth=8, subsample=0.8,
                         colsample_bytree=0.8, min_child_weight=5, objective="reg:squarederror",
                         tree_method="hist", early_stopping_rounds=50, eval_metric="mae",
                         n_jobs=0, random_state=37)
    t0 = time.perf_counter()
    m.fit(tr[tz.COLUNAS], tr.alvo, eval_set=[(val[tz.COLUNAS], val.alvo)], verbose=False)
    dur = round(time.perf_counter() - t0, 1)
    curva = m.evals_result()["validation_0"]["mae"]

    y = teste.alvo.to_numpy()
    h = teste.ts.dt.hour.to_numpy()
    n = (h >= 18) | (h < 6)
    baixo = teste.nivel.to_numpy() < tercis[0]

    def aval(fim):
        p = m.predict(teste[tz.COLUNAS], iteration_range=(0, fim)).clip(0, 1)
        return tz.metricas(y, p, n, baixo, tercis)

    vig = json.loads((Path(__file__).resolve().parent / "resultados" / "metricas_zurique.json")
                     .read_text(encoding="utf-8"))["metricas"]["xgboost"]
    corte2000 = aval(2000)
    melhor = int(m.best_iteration)
    res = {
        "teto": TETO, "tercis": tercis, "treino_s": dur,
        "melhor_iteracao": melhor, "parada_antecipada_atuou": melhor + 1 < TETO,
        "mae_validacao": {"arvore_2000": round(curva[1999], 6), "melhor": round(curva[melhor], 6)},
        "teste_vigente_registrado": vig,
        "teste_cortado_em_2000": corte2000,
        "reproduz_vigente": abs(corte2000["mae"] - vig["mae"]) < 1e-6,
        "teste_melhor_iteracao": aval(melhor + 1),
    }
    a, b = res["teste_cortado_em_2000"], res["teste_melhor_iteracao"]
    res["variacao"] = {k: round(b[k] - a[k], 6) for k in a}
    res["variacao_mae_relativa"] = round((b["mae"] - a["mae"]) / a["mae"], 4)
    return res


if __name__ == "__main__":
    r = main()
    SAIDA.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False, indent=2))
