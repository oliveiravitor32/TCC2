"""Ensaio de estabilizacao na caixa atual (PROTOCOLO_AQUECIMENTO_CAIXA_ATUAL.md, item 19.8).

Fase A: fita apagada por 20 min (resfriamento e residual). Fase B: ciclo pleno por 15 min.
Uma unica conexao serial (abrir a porta reinicia o ESP32). Uso, a partir da pasta Codigo:
    .venv\\Scripts\\python -m bancada.ensaio_aquecimento [--porta COM3]
"""
from __future__ import annotations

import argparse

from bancada.calibrar import DUTY_MAX, Bancada, cmd_monitor


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--porta", default="COM3")
    p.add_argument("--min-a", type=float, default=20.0)
    p.add_argument("--min-b", type=float, default=15.0)
    a = p.parse_args()
    b = Bancada(a.porta)
    try:
        print("== fase A: fita apagada")
        cmd_monitor(b, 0, a.min_a * 60)
        print("== fase B: ciclo pleno")
        cmd_monitor(b, DUTY_MAX, a.min_b * 60)
    finally:
        b.sair()


if __name__ == "__main__":
    main()
