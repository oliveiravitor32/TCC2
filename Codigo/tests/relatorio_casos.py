"""Relatorio dos casos de teste automatizados (item 24, D-53): evidencia por caso.

Roda a suite inteira do pytest com relatorio JUnit e agrupa os resultados pelos casos do Quadro 11, segundo o mapa
tests/casos_de_teste.toml. Grava, em tests/resultados/:
  - junit_<data>.xml: o relatorio bruto do pytest (um <testcase> por teste);
  - casos_de_teste_<data>.json: por caso, os testes, quantos passaram, e a situacao (aprovado se todos passaram).

Precisa do banco local (docker compose up -d db broker). Uso, a partir da pasta Codigo:
    .venv\\Scripts\\python tests/relatorio_casos.py
"""
from __future__ import annotations

import fnmatch
import json
import platform
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

PASTA = Path(__file__).resolve().parent
RAIZ = PASTA.parent
SAIDA = PASTA / "resultados"


def _versao() -> str:
    r = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ, capture_output=True, text=True)
    # Os arquivos que este programa grava em tests/resultados nao contam como alteracao do codigo.
    sujo = subprocess.run(["git", "status", "--porcelain", "--", ".", ":!tests/resultados"], cwd=RAIZ,
                          capture_output=True, text=True)
    return r.stdout.strip() + (" (com alteracoes locais)" if sujo.stdout.strip() else "")


def _testes(junit: Path) -> list[dict]:
    """Um item por <testcase>: arquivo, funcao (sem os parametros), situacao e tempo."""
    out = []
    for tc in ET.parse(junit).getroot().iter("testcase"):
        arquivo = tc.get("classname", "").split(".")[-1] + ".py"
        nome = tc.get("name", "")
        falhou = tc.find("failure") is not None or tc.find("error") is not None
        pulou = tc.find("skipped") is not None
        out.append({"arquivo": arquivo, "funcao": nome.split("[")[0], "teste": f"{arquivo}::{nome}",
                    "situacao": "falhou" if falhou else ("pulado" if pulou else "passou"),
                    "tempo_s": float(tc.get("time", 0))})
    return out


def _casa(padrao: str, t: dict) -> bool:
    arq, _, fun = padrao.partition("::")
    return t["arquivo"] == arq and (not fun or fnmatch.fnmatchcase(t["funcao"], fun))


def main() -> int:
    SAIDA.mkdir(exist_ok=True)
    data = datetime.now().strftime("%Y%m%d_%H%M%S")
    junit = SAIDA / f"junit_{data}.xml"
    inicio = datetime.now(timezone.utc)
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--junitxml={junit}",
                        "tests"], cwd=RAIZ)
    fim = datetime.now(timezone.utc)
    testes = _testes(junit)
    mapa = tomllib.loads((PASTA / "casos_de_teste.toml").read_text(encoding="utf-8"))

    casos, usados = {}, set()
    for ct, item in mapa.items():
        lista = []
        for padrao in item["testes"]:
            achados = [t for t in testes if _casa(padrao, t)]
            if not achados:
                raise SystemExit(f"{ct}: o padrao {padrao!r} nao casa com nenhum teste")
            lista += [t for t in achados if t not in lista]
        usados |= {t["teste"] for t in lista}
        passou = sum(t["situacao"] == "passou" for t in lista)
        casos[ct] = {"descricao": item["descricao"], "testes": len(lista), "passaram": passou,
                     "situacao": "aprovado" if passou == len(lista) else "reprovado",
                     "lista": [t["teste"] for t in lista]}
    apoio = [t["teste"] for t in testes if t["teste"] not in usados]
    relatorio = {
        "inicio": inicio.isoformat(), "fim": fim.isoformat(), "versao_codigo": _versao(),
        "ambiente": {"python": platform.python_version(), "sistema": platform.platform(),
                     "pytest_saida": r.returncode},
        "total": len(testes), "passaram": sum(t["situacao"] == "passou" for t in testes),
        "falharam": [t["teste"] for t in testes if t["situacao"] == "falhou"],
        "junit": junit.name, "casos": casos,
        "apoio": {"descricao": "testes da demonstracao (frota, modo de teste), fora dos casos", "testes": apoio},
    }
    destino = SAIDA / f"casos_de_teste_{data}.json"
    destino.write_text(json.dumps(relatorio, ensure_ascii=False, indent=1), encoding="utf-8")
    for ct, c in casos.items():
        print(f"{ct}: {c['passaram']}/{c['testes']} {c['situacao']} - {c['descricao']}")
    print(f"apoio: {len(apoio)} | total {relatorio['total']}, passaram {relatorio['passaram']} | {destino.name}")
    return 0 if not relatorio["falharam"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
