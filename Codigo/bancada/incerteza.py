"""Incerteza das medicoes de bancada e historico das calibracoes e conferencias (item 19 da banca, D-60).

Estimativa proposta pela IA (REVISAR, C92), no formato do guia de expressao de incerteza (JCGM 100:2008):
componentes do tipo A (repetibilidade medida) e do tipo B (resolucao do sensor, residual lida como zero e
exatidao declarada pelo fabricante), combinadas em quadratura, com fator de abrangencia k = 2.

Ficha tecnica do sensor (ROHM, BH1750FVI, Technical Note 2011.11 - Rev.D, n. 11046EDT01):
  - modo de alta resolucao 2: lx por contagem = 1/1,2 x (69/MTreg) / 2  (p. 11); com MTreg = 254, 0,113 lx;
  - Measurement Accuracy S/A (sensor/lux real) de 0,96 a 1,44, tipico 1,2, com LED branco a 1000 lx (p. 2),
    isto e, +/-20 % em torno do tipico usado na conversao ("Small measurement variation (+/- 20%)", p. 1).

Uso, a partir da pasta Codigo:  .venv\\Scripts\\python -m bancada.incerteza
Grava bancada/resultados/incerteza_<data>.json.
"""
from __future__ import annotations

import glob
import json
import math
import statistics as st
from datetime import datetime
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "resultados"
MTREG = 254
Q = 1 / 1.2 * (69 / MTREG) / 2          # lx por contagem, modo de alta resolucao 2
EXATIDAO = 0.20                         # +/-20 % (ficha tecnica), distribuicao retangular
K = 2


def orcamento(sessao: dict, nivel: str) -> dict:
    """Incerteza de uma leitura liquida no nivel ('pleno' = 10 lx, 'piso' = 5 lx) da sessao."""
    reps = sessao[f"repeticoes_{nivel}_lux"]
    e = st.fmean(reps)
    u_rep = st.stdev(reps)                  # tipo A: repeticoes com apagamento entre elas
    u_q = Q / math.sqrt(12)                 # tipo B: quantizacao da leitura
    u_resid = Q / math.sqrt(12)             # tipo B: residual lida 0, verdadeira entre 0 e uma contagem
    u_rel = math.sqrt(u_rep ** 2 + u_q ** 2 + u_resid ** 2)
    u_esc = EXATIDAO / math.sqrt(3) * e     # tipo B: exatidao do fabricante, so na medida absoluta
    u_abs = math.sqrt(u_rel ** 2 + u_esc ** 2)
    return {
        "lux": round(e, 3), "repeticoes": reps,
        "u_repetibilidade_lx": round(u_rep, 4), "u_resolucao_lx": round(u_q, 4),
        "u_residual_lx": round(u_resid, 4), "u_exatidao_fabricante_lx": round(u_esc, 4),
        "relativa": {"u_c_lx": round(u_rel, 4), "u_c_pct": round(100 * u_rel / e, 2),
                     "U_k2_pct": round(100 * K * u_rel / e, 2)},
        "absoluta": {"u_c_lx": round(u_abs, 4), "u_c_pct": round(100 * u_abs / e, 2),
                     "U_k2_pct": round(100 * K * u_abs / e, 2)},
    }


def dispersao_series(sessao: dict) -> tuple[float, float]:
    """Maior dispersao relativa entre series nos degraus da faixa de operacao (media no piso ou acima, com folga de
    meio degrau, como em decisao/diagnostico.py): (amplitude max-min sobre a media, como em 5.1; desvio-padrao sobre
    a media, a base da tolerancia do diagnostico)."""
    series = list(sessao["series"].values())
    amp = dp = 0.0
    for i in range(len(series[0])):
        v = [s[i][1] for s in series]
        m = st.fmean(v)
        if m >= sessao["lux_piso"] * 0.98:
            amp = max(amp, (max(v) - min(v)) / m)
            dp = max(dp, st.stdev(v) / m)
    return round(amp, 4), round(dp, 4)


def main() -> None:
    sessoes = {}
    for f in sorted(PASTA.glob("sessao_*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        if s.get("simulada"):
            continue
        sessoes[s["sessao_id"]] = {
            "gerado_em": s["gerado_em"], "residual_lux": s["residual_lux"],
            "teto_sobre_classe": s["teto_sobre_classe"],
            "duty_pleno_pct": round(100 * s["duty_pleno"] / 4095, 1),
            "duty_piso_pct": round(100 * s["duty_piso"] / 4095, 1),
            "dispersao_series_faixa": dispersao_series(s)[0],
            "desvio_padrao_series_faixa": dispersao_series(s)[1],
            "monotona": s["monotona"],
            "pleno": orcamento(s, "pleno"), "piso": orcamento(s, "piso"),
        }
    conferencias = []
    for f in sorted(glob.glob(str(PASTA / "conferencia_*.json"))):
        c = json.loads(Path(f).read_text(encoding="utf-8"))
        if c.get("simulada"):
            continue
        conferencias.append({"arquivo": Path(f).name, "gerado_em": c["gerado_em"],
                             "tabela_sessao": c["sessao_tabela_no"], "residual": c["residual"],
                             "tolerancia": c["tolerancia"], "aprovada": c["aprovada"],
                             "razoes": [n["razao"] for n in c["niveis"]]})
    aprov = [r for c in conferencias if c["aprovada"] for r in c["razoes"]]
    saida = {
        "gerado_em": datetime.now().astimezone().isoformat(),
        "lx_por_contagem": round(Q, 4), "exatidao_fabricante": EXATIDAO, "k": K,
        "sessoes": sessoes,
        "conferencias": conferencias,
        "resumo_conferencias": {
            "total": len(conferencias), "aprovadas": sum(c["aprovada"] for c in conferencias),
            "razao_min_aprovadas": min(aprov), "razao_max_aprovadas": max(aprov),
            "residual_max": max(c["residual"] for c in conferencias),
        },
    }
    arq = PASTA / f"incerteza_{datetime.now():%Y%m%d_%H%M%S}.json"
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=2), encoding="utf-8")
    for sid, s in sessoes.items():
        print(sid, "pleno U(k=2) rel/abs:", s["pleno"]["relativa"]["U_k2_pct"], s["pleno"]["absoluta"]["U_k2_pct"],
              "| piso:", s["piso"]["relativa"]["U_k2_pct"], s["piso"]["absoluta"]["U_k2_pct"],
              "| disp. series", s["dispersao_series_faixa"], "| teto", s["teto_sobre_classe"])
    print(saida["resumo_conferencias"])
    print("gravado:", arq.name)


if __name__ == "__main__":
    main()
