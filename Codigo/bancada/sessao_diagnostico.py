"""Ensaio do diagnostico na bancada (item 26 da devolutiva, objetivo i); D-66).

Falha total repetida e perda de controle provocada, com o no real (BANCADA-01)
ligado a VM, no mesmo arranjo de bancada/sessao_falhas.py. O roteiro esta em
bancada/ROTEIRO_DIAGNOSTICO.md. Os criterios (CRITERIOS, abaixo) foram fixados
ANTES da execucao: nao mude o criterio depois de ver o numero.

    python -m bancada.sessao_diagnostico falha   # 5 repeticoes de falha total (~6 min)
    python -m bancada.sessao_diagnostico perda   # 3 repeticoes de perda de controle (~10 min)
    python -m bancada.sessao_diagnostico todas   # as duas, nesta ordem

Como o no so mede quando recebe comando, o script provoca um comando a cada
10 s (alternando ocorrencia e encerramento com volume zero, como no CT16 de
10/10/2026) enquanto espera o alerta abrir ou fechar. Enquanto espera voce
teclar Enter, NAO provoca comando: nao ha pressa nas linhas '>>>'.

A serial do no e gravada em bancada/resultados/diagnostico_serial_<data>.log
(Monitor Serial da Arduino IDE FECHADO). Cada teste grava
bancada/resultados/diagnostico_<teste>_<data>.json.
"""

from __future__ import annotations

import argparse
import sys
import time
from datetime import datetime, timedelta

from bancada.destino import DestinoApi
from bancada.sessao_ct import PASTA, _gravar, _iso
from bancada.sessao_falhas import Bancada, SerialDoNo, _aguardar_enter, _agora, _confirma

# Parametros do servico de decisao (decisao/config.py e decisao/diagnostico.py),
# os mesmos da VM; nao sao escolhidos para este ensaio.
CICLOS_FALHA_TOTAL = 3
CICLOS_PERDA_CONTROLE = 12
FRACAO_APAGADA = 0.1
INTERVALO_S = 10.0     # um comando a cada 10 s, como no CT16 (5.5)
REPETICOES = {"falha": 5, "perda": 3}
MAX_CICLOS = {"falha": 12, "perda": 30}  # desiste se o alerta nao vier (reprovado)
# Encerramento: o servico fecha o alerta ao processar a primeira leitura normal.
# Margem para a consulta a API depois da telemetria: 15 s.
MARGEM_ENCERRAMENTO_S = 15.0

# Fixados antes da execucao (06/12/2026). Proposta da IA (REVISAR C98); os
# numeros sao os parametros do servico, nao do resultado.
CRITERIOS = {
    "falha": "Em cada uma das 5 repeticoes, com a fonte de 12 V da fita retirada e o no energizado: "
             "(a) as leituras ficam em ate 10 % da iluminancia esperada (falha total); (b) o alerta "
             "'falha_total' abre na 3a leitura consecutiva de falha (ciclos = 3), e nao antes; "
             "(c) religada a fonte, a primeira leitura volta a tolerancia do diagnostico e o alerta e "
             "encerrado ao processa-la (ate 15 s depois da chegada da telemetria). O ensaio e aprovado "
             "se as 5 repeticoes forem aprovadas.",
    "perda": "Em cada uma das 3 repeticoes, com parte da luz da fita bloqueada por papel e a fita acesa: "
             "(a) as leituras ficam fora da tolerancia do diagnostico, mas acima de 10 % da esperada "
             "(divergencia, e nao falha total); (b) o alerta 'perda_controle' abre na 12a leitura "
             "divergente consecutiva (ciclos = 12), e nao antes, sem alerta 'falha_total' no periodo; "
             "(c) retirado o papel, a primeira leitura volta a tolerancia e o alerta e encerrado ao "
             "processa-la (ate 15 s depois da chegada da telemetria). O ensaio e aprovado se as 3 "
             "repeticoes forem aprovadas.",
}


def _classe(b: Bancada, razao: float | None) -> str:
    if razao is None:
        return "sem_leitura"
    if razao <= FRACAO_APAGADA:
        return "falha_total"
    if abs(razao - 1) > b.tol:
        return "divergente"
    return "normal"


def _alerta(b: Bancada, tipo: str, depois: datetime) -> dict | None:
    return next((a for a in b.alertas() if a["tipo"] == tipo and _iso(a["aberto_em"]) >= depois), None)


def _ciclo(b: Bancada, origem: str, n: int) -> dict | None:
    """Provoca um comando e devolve a leitura da telemetria da decisao."""
    t0 = time.monotonic()
    pub = b.forcar_comando(origem)
    if not pub:
        print(f"    ciclo {n}: nenhum comando publicado (alvo nao mudou); tentando de novo")
        time.sleep(INTERVALO_S / 2)
        return None
    d, _t = pub
    tel = _confirma(b, d["id"], 20)
    razao = b.razao(tel) if tel else None
    c = {"ciclo": n, "decisao": d["id"], "nivel_emitido": d["nivel_emitido"],
         "telemetria": tel, "razao": razao, "classe": _classe(b, razao),
         "recebido_em": tel and tel["recebido_em"]}
    lux = tel["lux_medido"] if tel else None
    print(f"    ciclo {n:2d}: nivel aplicado {tel and tel.get('nivel_aplicado')}, "
          f"{lux} lux, razao {razao} -> {c['classe']}")
    time.sleep(3)  # o servico processa a telemetria e abre/fecha o alerta
    resto = INTERVALO_S - (time.monotonic() - t0)
    c["_resto"] = resto
    return c


def _esperar_intervalo(c: dict | None) -> None:
    if c and c.get("_resto", 0) > 0:
        time.sleep(c["_resto"])
    c and c.pop("_resto", None)


def _leitura_normal(b: Bancada, origem: str, rotulo: str) -> dict | None:
    """Uma leitura dentro da tolerancia, para zerar os contadores do servico."""
    for n in range(1, 6):
        c = _ciclo(b, origem, n)
        _esperar_intervalo(c)
        if c and c["classe"] == "normal":
            return c
    print(f"  ATENCAO: {rotulo}: nenhuma leitura normal em 5 ciclos")
    return None


def _ate_abrir(b: Bancada, origem: str, tipo: str, desde: datetime, limite: int,
               classe_esperada: str) -> tuple[list[dict], dict | None, str | None]:
    """Provoca comandos ate o alerta abrir. Na perda de controle, uma leitura
    fora da classe esperada interrompe a tentativa (o papel precisa de ajuste)."""
    ciclos: list[dict] = []
    n = 0
    while n < limite:
        n += 1
        c = _ciclo(b, origem, n)
        if c is None:
            continue
        ciclos.append(c)
        if tipo == "perda_controle" and c["classe"] != classe_esperada:
            if c["classe"] == "falha_total":
                return ciclos, None, "o papel bloqueou DEMAIS (leitura abaixo de 10 % do esperado)"
            return ciclos, None, f"o papel bloqueou POUCO (leitura {c['classe']})"
        a = _alerta(b, tipo, desde)
        if a:
            print(f"    alerta {tipo} ABERTO (ciclos = {a.get('ciclos')}, razao = {a.get('razao')})")
            return ciclos, a, None
        _esperar_intervalo(c)
    return ciclos, None, None


def _ate_fechar(b: Bancada, origem: str, alerta: dict) -> tuple[list[dict], dict | None]:
    ciclos: list[dict] = []
    for n in range(1, 6):
        c = _ciclo(b, origem, n)
        if c is None:
            continue
        ciclos.append(c)
        fechado = next((a for a in b.alertas() if a["id"] == alerta["id"] and a["encerrado_em"]), None)
        if fechado:
            print(f"    alerta {alerta['tipo']} ENCERRADO")
            return ciclos, fechado
        _esperar_intervalo(c)
    return ciclos, None


def _seguidas(ciclos: list[dict], classes: tuple[str, ...]) -> int:
    """Leituras consecutivas, no fim da lista, da(s) classe(s) dada(s)."""
    k = 0
    for c in reversed([c for c in ciclos if "classe" in c]):
        if c["classe"] in classes:
            k += 1
        else:
            break
    return k


def _repeticao(b: Bancada, teste: str, i: int) -> dict:
    origem = f"bancada-diag-{teste}"
    tipo = "falha_total" if teste == "falha" else "perda_controle"
    print(f"\n  --- repeticao {i} de {REPETICOES[teste]} ---")
    descartadas: list[dict] = []
    while True:
        base = _leitura_normal(b, origem, "referencia")
        if teste == "falha":
            _aguardar_enter("TIRE da tomada a fonte de 12 V da fita (o ESP32 continua no USB)")
            classe, limite = "falha_total", CICLOS_FALHA_TOTAL
        else:
            _aguardar_enter("COLOQUE o papel bloqueando parte da luz da fita (a fita continua acesa)")
            classe, limite = "divergente", CICLOS_PERDA_CONTROLE
        desde = b.relogio.vm() - timedelta(seconds=2)
        ciclos, alerta, ajuste = _ate_abrir(b, origem, tipo, desde, MAX_CICLOS[teste], classe)
        if not ajuste:
            break
        print(f"    tentativa descartada: {ajuste}. Ela nao conta; a repeticao recomeca.")
        _aguardar_enter("TIRE o papel (depois voce o recoloca ajustado)")
        descartadas.append({"motivo": ajuste, "ciclos": [{k: v for k, v in c.items() if k != "_resto"}
                                                          for c in ciclos]})
    seguidas = _seguidas(ciclos, (classe,))
    falha_no_periodo = _alerta(b, "falha_total", desde) if teste == "perda" else None
    if teste == "falha":
        _aguardar_enter("RECOLOQUE a fonte de 12 V na tomada")
    else:
        _aguardar_enter("TIRE o papel")
    volta, fechado = _ate_fechar(b, origem, alerta) if alerta else ([], None)
    primeira = volta[0] if volta else None
    enc_s = None
    if fechado and primeira and primeira.get("recebido_em"):
        enc_s = round((_iso(fechado["encerrado_em"]) - _iso(primeira["recebido_em"])).total_seconds(), 1)
    crit = {
        "a_leituras_da_classe": bool(ciclos) and seguidas >= limite,
        "b_alerta_no_ciclo_previsto": bool(alerta) and alerta.get("ciclos") == limite
                                      and seguidas == limite,
        "c_primeira_leitura_normal_e_encerrado": bool(primeira) and primeira["classe"] == "normal"
                                                 and enc_s is not None and enc_s <= MARGEM_ENCERRAMENTO_S,
    }
    if teste == "perda":
        crit["b2_sem_falha_total_no_periodo"] = falha_no_periodo is None
    if teste == "perda" and alerta:
        obs = input(">>> Como o papel foi colocado (sobre a fita ou sobre o sensor; uma ou mais folhas)? ")
    else:
        obs = None
    ok = all(crit.values())
    print("    " + " | ".join(f"{k}: {'ok' if v else 'NAO'}" for k, v in crit.items())
          + f"  => repeticao {'APROVADA' if ok else 'REPROVADA'}")
    limpa = lambda cs: [{k: v for k, v in c.items() if k != "_resto"} for c in cs]  # noqa: E731
    return {"repeticao": i, "referencia": base and limpa([base])[0], "ciclos_ate_alerta": limpa(ciclos),
            "leituras_consecutivas_da_classe": seguidas, "alerta": alerta,
            "ciclos_apos_restabelecer": limpa(volta), "alerta_encerrado": fechado,
            "encerramento_apos_telemetria_s": enc_s, "falha_total_no_periodo": falha_no_periodo,
            "como_o_papel_foi_colocado": obs, "tentativas_descartadas": descartadas,
            "criterios": crit, "aprovada": ok}


def cmd(b: Bancada, teste: str) -> int:
    reps = [_repeticao(b, teste, i) for i in range(1, REPETICOES[teste] + 1)]
    b.encerrar_ocorrencias(f"bancada-diag-{teste}")
    aprovado = all(r["aprovada"] for r in reps)
    dados = {"teste": teste, "criterio": CRITERIOS[teste], "aprovado": aprovado, "ponto": b.codigo,
             "tolerancia": b.tol, "ciclos_falha_total": CICLOS_FALHA_TOTAL,
             "ciclos_perda_controle": CICLOS_PERDA_CONTROLE, "intervalo_s": INTERVALO_S,
             "desvio_relogio_vm_s": round(b.relogio.desvio.total_seconds(), 3),
             "serial": str(b.serial.arquivo) if b.serial.porta else None, "repeticoes": reps}
    arq = _gravar(f"diagnostico_{teste}", dados)
    print(f"\n{teste.upper()}: {sum(r['aprovada'] for r in reps)} de {len(reps)} repeticoes aprovadas"
          f" => {'APROVADO' if aprovado else 'REPROVADO'}\nregistro: {arq}")
    return 0 if aprovado else 1


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("teste", choices=["falha", "perda", "todas"])
    p.add_argument("--ponto", default="BANCADA-01")
    p.add_argument("--porta", default="COM3", help="serial do no; 'nenhuma' para nao gravar")
    args = p.parse_args(argv)
    PASTA.mkdir(parents=True, exist_ok=True)
    porta = None if args.porta.lower() == "nenhuma" else args.porta
    serial = SerialDoNo(porta, PASTA / f"diagnostico_serial_{datetime.now():%Y%m%d_%H%M%S}.log")
    time.sleep(1.5)
    b = Bancada(DestinoApi(), args.ponto, serial)
    print(f"ponto {b.codigo}, trechos {b.trechos}, tolerancia {b.tol:.1%},"
          f" relogio VM - notebook {b.relogio.desvio.total_seconds():+.1f} s")
    if b.ponto()["estado_operacional"] != "operante":
        raise SystemExit("o ponto nao esta 'operante': confira o no (e a conferencia) antes")
    nomes = ["falha", "perda"] if args.teste == "todas" else [args.teste]
    falhas = 0
    try:
        for n in nomes:
            print(f"\n===== {n.upper()} =====\ncriterio: {CRITERIOS[n]}")
            falhas += cmd(b, n)
    finally:
        b.encerrar_ocorrencias("bancada-diag")
        serial.parar()
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
