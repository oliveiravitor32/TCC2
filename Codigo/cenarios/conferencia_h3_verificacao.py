"""Conferencia posterior aos resultados (item 25 da banca, D-64): H3 e atuacao da verificacao.

    python -m cenarios.conferencia_h3_verificacao

Analise feita DEPOIS dos resultados, sem criterio previo e sem nova execucao:
so le os relatorios gravados (--serie) em cenarios/resultados.

1. H3. Na base v6-zurique a previsao so aparece em R3 (prevista alta -> classe
   da via), R5 (observada baixa E prevista baixa -> classe minima) e R6
   (observada baixa e prevista media -> uma abaixo): nenhuma regra desce a
   partir da previsao. Confere-se, passo a passo, com as mesmas entradas
   (volume observado e ocorrencia iguais nos dois modos), se o nivel emitido
   do modo antecipado alguma vez ficou ABAIXO do modo reativo.
2. Verificacao (D-19). Soma, nos 17 arquivos que compoem os 667.200 passos do
   texto (5.4), as restricoes aplicadas: piso e taxa (rampa).

Grava resultados/conferencia_h3_verificacao.json.
"""

from __future__ import annotations

import json
from pathlib import Path

RES = Path(__file__).resolve().parent / "resultados"
TOL = 1e-9

PARES_H3 = {
    "noites_zurique": ("avaliacao_ia_zurique_antecipado.json", "avaliacao_ia_zurique_reativo.json"),
    "suite": ("suite_antecipado.json", "suite_reativo.json"),
    "noites_zurique_tabela": ("avaliacao_ia_zurique_antecipado_degraus.json",
                              "avaliacao_ia_zurique_reativo_degraus.json"),
    "suite_tabela": ("suite_antecipado_degraus.json", "suite_reativo_degraus.json"),
}

# os 17 arquivos dos 667.200 passos (DECISOES, conferencia de 05/12/2026)
ARQUIVOS_TOTAL = [
    "suite_antecipado", "suite_reativo", "suite_antecipado_degraus", "suite_reativo_degraus",
    "avaliacao_ia_zurique_antecipado", "avaliacao_ia_zurique_reativo", "avaliacao_ia_zurique_antecipado_degraus",
    "avaliacao_ia_zurique_reativo_degraus", "avaliacao_ia_zurique_antecipado_media_sazonal",
    "avaliacao_ia_suavidade_antecipado", "avaliacao_ia_suavidade_antecipado_degraus",
    "avaliacao_ia_suavidade_antecipado_degraus_histerese",
    "avaliacao_ia_camera_antecipado", "avaliacao_ia_camera_reativo", "avaliacao_ia_camera_antecipado_media_sazonal",
    "avaliacao_ia_ruido_antecipado", "avaliacao_ia_ruido_antecipado_degraus",
]


def ler(nome: str) -> dict:
    return json.loads((RES / nome).read_text(encoding="utf-8"))


def conferir_h3(antecipado: str, reativo: str) -> dict:
    a, r = ler(antecipado), ler(reativo)
    ra = {x["cenario"]: x for x in a["relatorios"]}
    rr = {x["cenario"]: x for x in r["relatorios"]}
    assert ra.keys() == rr.keys()
    passos = abaixo = entradas_diferentes = 0
    maior_diferenca_negativa = 0.0
    janela = trans_a = trans_r = 0
    for c in ra:
        sa, sr = ra[c]["serie"], rr[c]["serie"]
        assert len(sa) == len(sr), c
        for x, y in zip(sa, sr):
            passos += 1
            if x["observada"] != y["observada"] or x["ocorrencia"] != y["ocorrencia"]:
                entradas_diferentes += 1
            d = x["emitido"] - y["emitido"]
            if d < -TOL:
                abaixo += 1
                maior_diferenca_negativa = min(maior_diferenca_negativa, d)
        janela += ra[c]["h3"]["ciclos_em_janela_baixa"]
        trans_a += ra[c]["h3"]["ciclos_em_transicao"]
        trans_r += rr[c]["h3"]["ciclos_em_transicao"]
        assert ra[c]["h3"]["ciclos_em_janela_baixa"] == rr[c]["h3"]["ciclos_em_janela_baixa"], c
    return {
        "antecipado": antecipado, "reativo": reativo, "base_regras": a["base_regras"],
        "passos": passos, "entradas_diferentes": entradas_diferentes,
        "passos_antecipado_abaixo_do_reativo": abaixo,
        "maior_diferenca_negativa": round(maior_diferenca_negativa, 6),
        "ciclos_em_janela_baixa": janela,
        "fracao_em_transicao_antecipado": round(trans_a / janela, 4) if janela else None,
        "fracao_em_transicao_reativo": round(trans_r / janela, 4) if janela else None,
    }


def somar_restricoes() -> dict:
    tot = {"decisoes": 0, "nenhuma": 0, "piso": 0, "taxa": 0, "violacoes_piso": 0, "violacoes_taxa": 0}
    por_arquivo = {}
    for nome in ARQUIVOS_TOTAL:
        d = ler(nome + ".json")
        s = {"decisoes": d["decisoes"], "nenhuma": 0, "piso": 0, "taxa": 0}
        for rel in d["relatorios"]:
            for k, v in rel["restricoes_aplicadas"].items():
                s[k] += v
        por_arquivo[nome] = s
        for k in ("decisoes", "nenhuma", "piso", "taxa"):
            tot[k] += s[k]
        tot["violacoes_piso"] += d["violacoes_totais"]["piso"]
        tot["violacoes_taxa"] += d["violacoes_totais"]["taxa"]
    assert tot["decisoes"] == 667_200, tot["decisoes"]
    assert tot["nenhuma"] + tot["piso"] + tot["taxa"] == tot["decisoes"]
    tot["fracao_taxa"] = round(tot["taxa"] / tot["decisoes"], 4)
    return {"total": tot, "por_arquivo": por_arquivo}


def main() -> None:
    h3 = {k: conferir_h3(*v) for k, v in PARES_H3.items()}
    ver = somar_restricoes()
    saida = {
        "descricao": "Conferencia posterior aos resultados, sem criterio previo e sem nova execucao (item 25, D-64)",
        "h3": h3,
        "verificacao": ver,
    }
    (RES / "conferencia_h3_verificacao.json").write_text(
        json.dumps(saida, ensure_ascii=False, indent=2), encoding="utf-8")
    for k, v in h3.items():
        print(f"{k}: {v['passos']} passos, antecipado abaixo do reativo em {v['passos_antecipado_abaixo_do_reativo']}, "
              f"entradas diferentes {v['entradas_diferentes']}, transicao {v['fracao_em_transicao_antecipado']} x "
              f"{v['fracao_em_transicao_reativo']}")
    print("verificacao:", ver["total"])


if __name__ == "__main__":
    main()
