"""Campanha de falhas e rastreio do fluxo completo (item 6 da devolutiva; D-50).

Tudo pela API e pelo broker da VM, com o no real (BANCADA-01) ligado a ela,
como em bancada/sessao_ct.py. O roteiro passo a passo esta em
bancada/ROTEIRO_FALHAS.md. Os criterios (CRITERIOS, abaixo) foram fixados
ANTES da execucao: nao mude o criterio depois de ver o numero.

    python -m bancada.sessao_falhas fluxo   # 6.1-6.10: uma decisao rastreada
    python -m bancada.sessao_falhas f5      # 6.15 dados inconsistentes (~2 min)
    python -m bancada.sessao_falhas f4      # 6.14 sem confirmacao, sensor solto (~6 min)
    python -m bancada.sessao_falhas f3      # 6.13 no sem energia (~5 min)
    python -m bancada.sessao_falhas f1      # 6.11 dados indisponiveis (~22 min)
    python -m bancada.sessao_falhas f2      # 6.12 perda de comunicacao (~20 min)
    python -m bancada.sessao_falhas todas   # tudo, nesta ordem

A 6.16 (mecanismo de decisao indisponivel) ja foi ensaiada no CT18 de
10/10/2026 (bancada/resultados/ct18_vencimento_20261010.json).

Durante a execucao, a saida serial do no e gravada com carimbo de tempo em
bancada/resultados/falhas_serial_<data>.log (a porta e aberta sem mexer em
DTR/RTS, para nao reiniciar o ESP32; NAO digite nada no Monitor Serial, que
alias deve ficar FECHADO). Cada teste grava bancada/resultados/falhas_<teste>_<data>.json.
"""

from __future__ import annotations

import argparse
import email.utils
import json
import ssl
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone

from bancada.destino import DestinoApi, tolerancia_do_relatorio, ultimo_relatorio
from bancada.sessao_ct import PASTA, _gravar, _iso, _ponto, _segredos

PRAZO_CONFIRMACAO_S = 180.0  # RNF03 / Caderno de Encargos 7.2.1 (D-50)
VARREDURA_S = 60.0           # decisao.config.VARREDURA_S na VM
VALIDADE_VOLUME_S = 900.0    # 15 min (4.5)
KEEPALIVE_S = 30.0           # firmware/no/no.ino: cfg.session.keepalive
# Failsafe: latencia ate o recebimento (max. medido 1,47 s) + incerteza do
# relogio VM x notebook (cabecalho Date, 1 s) + folga = 5 s (autores, 05/12/2026).
FOLGA_FAILSAFE_S = 5.0

# Fixados antes da execucao (05/12/2026). Proposta da IA, aprovada no pacote
# da D-50; os numeros derivam de parametros do sistema, nao do resultado.
CRITERIOS = {
    "fluxo": "Um evento publicado na interface gera decisao com previsao, regras ativadas, "
             "nivel pretendido e emitido; o comando chega ao no, que aplica o nivel; a "
             "telemetria da MESMA decisao volta com iluminancia dentro da tolerancia do "
             "diagnostico e com o estado anterior; a explicacao do evento fica disponivel na API "
             "que o painel consome.",
    "f1": "Sem nova publicacao, ao vencer o ultimo volume (15 min) o ponto recebe comando de "
          "nivel 1,0 com 'observada' nula (sem volume vigente), em ate 15 min + 1 varredura "
          "(16 min) apos o ultimo volume, e a telemetria confirma o pleno dentro da tolerancia.",
    "f2": "Com o Wi-Fi do no desligado: (a) o ponto passa a 'sem_comunicacao' em ate 60 s "
          "(1,5 x keepalive de 30 s, mais a varredura do teste); (b) um comando publicado no "
          "periodo nao e confirmado e abre o alerta 'sem_confirmacao' em ate 180 s + 60 s + 30 s "
          "(prazo, varredura, margem de consulta); (c) o no assume o nivel 1,0 em ate 5 s apos "
          "o fim da validade do ultimo comando recebido (ate ~1,5 s de latencia ate o recebimento, "
          "mais ~1 s de incerteza entre os relogios, mais folga), registrado pela serial com a "
          "leitura do sensor. Religado o Wi-Fi: (d) 'operante' em ate 120 s; (e) o comando seguinte e "
          "confirmado e o alerta 'sem_confirmacao' e encerrado em ate 90 s.",
    "f3": "Com o no sem energia: (a) 'sem_comunicacao' em ate 60 s; (b) o que a fita faz e "
          "REGISTRADO (caracterizacao, sem criterio: o failsafe nao age sem o controlador). "
          "Religado: (c) o no parte no nivel 1,0 e fica 'operante' em ate 120 s; (d) o comando "
          "seguinte e confirmado, com nivel_antes = 1,0.",
    "f4": "Com o sensor desligado do barramento (SDA solto): (a) o comando publicado e recebido "
          "pelo no (serial), mas nao ha telemetria; (b) o alerta 'sem_confirmacao' abre em ate "
          "180 s + 60 s + 30 s da publicacao. Religado o sensor: (c) o comando seguinte e "
          "confirmado e o alerta e encerrado em ate 90 s.",
    "f5": "Toda entrada inconsistente e recusada sem efeito no banco: na API, 422 para campo fora "
          "do contrato, media negativa, volume com ocorrencia, ocorrencia fora do vocabulario, "
          "trecho fora do cadastro e corpo que nao e JSON, 401 sem chave e, no pacote, so o item "
          "errado recusado; no broker, telemetria que nao e JSON, de decisao inexistente, "
          "duplicada, fora do dominio ou de decisao de outro ponto e descartada (nenhuma linha "
          "nova ou alterada), e o comando forjado com a credencial do no nao chega ao no.",
}


# ---------------------------------------------------------------------------
# Relogio da VM e serial do no
# ---------------------------------------------------------------------------
def _agora() -> datetime:
    return datetime.now(timezone.utc)


class Relogio:
    """Diferenca VM - notebook pelo cabecalho Date (resolucao de 1 s). O
    servico ignora evento com instante no futuro do relogio dele (5.5)."""

    def __init__(self, api: DestinoApi) -> None:
        t0 = _agora()
        with urllib.request.urlopen(api.url + "/trechos", timeout=20) as r:
            data = email.utils.parsedate_to_datetime(r.headers["Date"])
        t1 = _agora()
        self.desvio = data + timedelta(seconds=0.5) - (t0 + (t1 - t0) / 2)

    def vm(self) -> datetime:
        return _agora() + self.desvio

    def instante(self) -> str:
        """Para ocorrido_em: 2 s no passado do relogio da VM."""
        return (self.vm() - timedelta(seconds=2)).isoformat()


class SerialDoNo:
    """Grava a serial do no com carimbo (UTC do notebook) sem reiniciar o ESP32."""

    def __init__(self, porta: str | None, arquivo) -> None:
        self.linhas: list[tuple[datetime, str]] = []
        self.porta, self.arquivo = porta, arquivo
        self._parar = False
        self._fio = None
        if porta:
            self._fio = threading.Thread(target=self._rodar, daemon=True)
            self._fio.start()

    def _marcar(self, texto: str) -> None:
        ts = _agora()
        self.linhas.append((ts, texto))
        with open(self.arquivo, "a", encoding="utf-8") as f:
            f.write(f"{ts.isoformat()} {texto}\n")

    def _rodar(self) -> None:
        import serial

        aberta = None
        while not self._parar:
            try:
                s = serial.Serial()
                s.port, s.baudrate, s.timeout = self.porta, 115200, 1
                s.dtr = False  # sem pulso de reinicio ao abrir
                s.rts = False
                s.open()
                if aberta is not True:
                    self._marcar(f"# porta {self.porta} aberta")
                aberta = True
                while not self._parar:
                    linha = s.readline()
                    if linha:
                        self._marcar(linha.decode(errors="replace").rstrip())
                s.close()
            except (serial.SerialException, OSError) as erro:
                if aberta is not False:
                    self._marcar(f"# porta {self.porta} indisponivel: {erro}")
                aberta = False
                time.sleep(2)

    def desde(self, t: datetime, trecho: str) -> list[tuple[datetime, str]]:
        return [(ts, l) for ts, l in self.linhas if ts >= t and trecho in l]

    def parar(self) -> None:
        self._parar = True


# ---------------------------------------------------------------------------
# Consultas e publicacoes
# ---------------------------------------------------------------------------
class Bancada:
    def __init__(self, api: DestinoApi, ponto: str, serial: SerialDoNo) -> None:
        self.api, self.codigo, self.serial = api, ponto, serial
        self.p = _ponto(api, ponto)
        self.trechos = self.p["trechos"]
        rel = ultimo_relatorio(ponto)
        self.tol = tolerancia_do_relatorio(rel) if rel else 0.15
        self.lux_classe = float(self.p["lux_pleno"])
        self.relogio = Relogio(api)

    # -- leitura --
    def ponto(self) -> dict:
        return _ponto(self.api, self.codigo)

    def decisoes(self, n: int = 40, ponto: str | None = None) -> list[dict]:
        return self.api._pedir("GET", f"/decisoes?ponto={ponto or self.codigo}&limite={n}")

    def telemetrias(self, n: int = 50, ponto: str | None = None) -> list[dict]:
        return self.api._pedir("GET", f"/telemetria?ponto={ponto or self.codigo}&limite={n}")

    def telemetria_de(self, decisao_id: str, ponto: str | None = None) -> dict | None:
        return next((t for t in self.telemetrias(ponto=ponto) if t["decisao_id"] == decisao_id), None)

    def alertas(self) -> list[dict]:
        return [a for a in self.api._pedir("GET", "/alertas?abertos=false&limite=100")
                if a["ponto"] == self.codigo]

    def alerta_sem_confirmacao(self, depois: datetime) -> dict | None:
        return next((a for a in self.alertas() if a["tipo"] == "sem_confirmacao"
                     and _iso(a["aberto_em"]) >= depois), None)

    def razao(self, tel: dict) -> float | None:
        nivel = tel.get("nivel_aplicado")
        esperado = (nivel if nivel is not None else 1.0) * self.lux_classe
        return round(tel["lux_medido"] / esperado, 4) if esperado else None

    # -- escrita --
    def publicar(self, corpo) -> dict | list:
        return self.api._pedir("POST", "/eventos", corpo)

    def volume_zero(self, origem: str) -> dict:
        r = self.publicar([{"ocorrido_em": self.relogio.instante(), "tipo": "volume",
                            "pessoas_media": 0, "periodo_s": 300, "origem": origem, "trecho": t}
                           for t in self.trechos])
        return r

    def encerrar_ocorrencias(self, origem: str) -> None:
        self.publicar([{"ocorrido_em": self.relogio.instante(), "tipo": "ocorrencia",
                        "ocorrencia": "encerrada", "origem": origem, "trecho": t}
                       for t in self.trechos])

    def ocorrencia(self, origem: str, minutos: float = 10) -> dict:
        vm = self.relogio.vm() - timedelta(seconds=2)
        return self.publicar({"ocorrido_em": vm.isoformat(), "tipo": "ocorrencia",
                              "ocorrencia": "seguranca", "origem": origem, "trecho": self.trechos[0],
                              "vigente_ate": (vm + timedelta(minutes=minutos)).isoformat()})

    # -- espera --
    @staticmethod
    def esperar(cond, segundos: float, passo: float = 2.0):
        fim = time.monotonic() + segundos
        while time.monotonic() < fim:
            v = cond()
            if v:
                return v
            time.sleep(passo)
        return None

    def decisao_publicada(self, depois: datetime, filtro=lambda d: True) -> dict | None:
        return next((d for d in sorted(self.decisoes(), key=lambda d: d["criado_em"])
                     if d.get("publicado_em") and _iso(d["criado_em"]) >= depois and filtro(d)), None)

    def ultima_publicada(self) -> dict | None:
        return next((d for d in self.decisoes() if d.get("publicado_em")), None)

    def esperar_estado(self, estado: str, segundos: float) -> datetime | None:
        ok = self.esperar(lambda: self.ponto()["estado_operacional"] == estado, segundos, 1.0)
        return self.relogio.vm() if ok else None

    def abaixo_do_pleno(self, origem: str) -> dict:
        """Leva o alvo abaixo do pleno com volume zero e espera a rampa do no."""
        t = self.relogio.vm()
        self.encerrar_ocorrencias(origem)
        time.sleep(3)
        r = self.volume_zero(origem)
        d = self.esperar(lambda: self.decisao_publicada(t, lambda d: d["nivel_emitido"] < 1), 120)
        if not d:
            # Ja estava abaixo do pleno com o mesmo alvo: nada foi publicado.
            atual = self.ponto()["nivel_emitido"]
            if atual is None or atual >= 1:
                raise SystemExit("o alvo nao desceu com volume zero (veja R6/R7 e a hora)")
            print(f"  alvo ja estava em {atual}; volume renovado")
            return {"volume": r, "alvo": atual, "decisao": None, "volume_em": t}
        espera = (float(d.get("nivel_anterior") or 1.0) - d["nivel_emitido"]) / 0.1 * 60 + 20
        print(f"  alvo {d['nivel_emitido']} (decisao {d['id'][:8]}); rampa do no: {espera:.0f} s")
        time.sleep(max(0.0, espera))
        return {"volume": r, "alvo": d["nivel_emitido"], "decisao": d, "volume_em": t}

    def forcar_comando(self, origem: str) -> tuple[dict, datetime] | None:
        """Publica o que muda o alvo agora: ocorrencia (sobe) se esta abaixo do
        pleno; senao, encerramento + volume zero (desce)."""
        t = self.relogio.vm()
        atual = self.ponto()["nivel_emitido"]
        if atual is not None and atual < 1:
            self.ocorrencia(origem)
        else:
            self.encerrar_ocorrencias(origem)
            time.sleep(2)
            self.volume_zero(origem)
        d = self.esperar(lambda: self.decisao_publicada(t), 30, 1.0)
        return (d, t) if d else None


def _confirma(b: Bancada, did: str, segundos: float = 30) -> dict | None:
    return b.esperar(lambda: b.telemetria_de(did), segundos, 1.0)


def _aguardar_enter(texto: str) -> datetime:
    input(f"\n>>> {texto} e tecle Enter... ")
    return _agora()


def _fechar(nome: str, b: Bancada, dados: dict, aprovado: bool) -> int:
    dados |= {"teste": nome, "criterio": CRITERIOS[nome], "aprovado": aprovado,
              "ponto": b.codigo, "tolerancia": b.tol,
              "desvio_relogio_vm_s": round(b.relogio.desvio.total_seconds(), 3),
              "serial": str(b.serial.arquivo) if b.serial.porta else None}
    arq = _gravar(f"falhas_{nome}", dados)
    print(f"\n{nome.upper()}: {'APROVADO' if aprovado else 'REPROVADO'}\nregistro: {arq}")
    return 0 if aprovado else 1


# ---------------------------------------------------------------------------
# Fluxo completo (6.1-6.10)
# ---------------------------------------------------------------------------
def _rastrear(b: Bancada, eventos: list[dict], t: datetime) -> dict:
    ids = {e["id"] for e in eventos}
    d = b.esperar(lambda: b.decisao_publicada(t, lambda d: ids & set(d["evento_ids"])), 30, 0.5)
    if not d:
        return {"eventos": eventos, "decisao": None}
    tel = _confirma(b, d["id"])
    usados = [e for e in eventos if e["id"] in d["evento_ids"]]
    ev = next((e for e in usados if e["tipo"] == "volume"), usados[0])
    expl = b.api._pedir("GET", f"/eventos/{ev['id']}/explicacao")
    serial = [(ts.isoformat(), l) for ts, l in b.serial.desde(t - timedelta(seconds=5), d["id"][:8])]
    return {"eventos": eventos, "evento_rastreado": ev, "decisao": d, "telemetria": tel,
            "razao": b.razao(tel) if tel else None, "explicacao": expl,
            "ponto_depois": b.ponto(), "serial_do_no": serial,
            "latencia_evento_telemetria_s": round((_iso(tel["recebido_em"]) - _iso(ev["recebido_em"]))
                                                  .total_seconds(), 3) if tel else None}


def _volume(b: Bancada, pessoas: float, origem: str) -> dict:
    return b.publicar([{"ocorrido_em": b.relogio.instante(), "tipo": "volume",
                        "pessoas_media": pessoas, "periodo_s": 300, "origem": origem, "trecho": tr}
                       for tr in b.trechos])


def cmd_fluxo(b: Bancada) -> int:
    print("Rastreio de duas decisoes: descida por volume e subida por ocorrencia.")
    # Preparo (fora do rastreio): alvo no pleno SEM ocorrencia aberta, para que
    # a descida seja causada so pelos volumes publicados agora. Um volume alto
    # (2 x a regua inicial de 5 pessoas) ativa R2 e leva a classe da via.
    t = b.relogio.vm()
    b.encerrar_ocorrencias("bancada-fluxo-preparo")
    time.sleep(3)
    _volume(b, 10, "bancada-fluxo-preparo")
    b.esperar(lambda: (b.ponto()["nivel_emitido"] or 0) >= 1, 30, 1.0)
    print(f"  preparo: alvo {b.ponto()['nivel_emitido']}")
    time.sleep(10)
    # Descida: volume zero nos trechos; a decisao que muda o alvo e a que ja
    # ve os tres volumes novos (maior volume entre os trechos).
    t = b.relogio.vm()
    desc = _rastrear(b, _volume(b, 0, "bancada-fluxo")["aceitos"], t)
    print(f"  descida: decisao {desc['decisao'] and desc['decisao']['id'][:8]}, razao {desc.get('razao')}")
    time.sleep(15)
    t = b.relogio.vm()
    sub = _rastrear(b, [b.ocorrencia("bancada-fluxo", minutos=5)], t)
    print(f"  subida: decisao {sub['decisao'] and sub['decisao']['id'][:8]}, razao {sub.get('razao')}")
    b.encerrar_ocorrencias("bancada-fluxo")

    def ok(r):
        d, tel = r.get("decisao"), r.get("telemetria")
        return bool(d and tel and r["razao"] is not None and abs(r["razao"] - 1) <= b.tol
                    and d.get("entrada") and d.get("ativacoes") is not None
                    and r["explicacao"]["decisoes"])
    print("\nAbra agora o painel (aba 'decisoes explicadas') e capture a tela da descida:"
          f" evento {desc.get('evento_rastreado', {}).get('id')}.")
    return _fechar("fluxo", b, {"descida": desc, "subida": sub}, ok(desc) and ok(sub))


# ---------------------------------------------------------------------------
# F1 - dados urbanos indisponiveis (6.11)
# ---------------------------------------------------------------------------
def cmd_f1(b: Bancada) -> int:
    print("F1: leva o no abaixo do pleno e PARA de publicar.")
    pre = b.abaixo_do_pleno("bancada-f1")
    tv = pre["volume_em"]
    print(f"  ultimo volume em {tv:%H:%M:%S} (VM, UTC); esperando o vencimento (15 min)...")
    d = b.esperar(lambda: b.decisao_publicada(
        tv + timedelta(seconds=5),
        lambda d: d["nivel_emitido"] >= 1 and (d.get("entrada") or {}).get("observada") is None),
        VALIDADE_VOLUME_S + 300, 10)
    tel = _confirma(b, d["id"], 60) if d else None
    atraso = (_iso(d["publicado_em"]) - tv).total_seconds() if d else None
    razao = b.razao(tel) if tel else None
    serial = [(ts.isoformat(), l) for ts, l in b.serial.desde(tv, "FAILSAFE")
              + b.serial.desde(tv, "failsafe:")]
    aprovado = bool(d and tel and atraso <= VALIDADE_VOLUME_S + VARREDURA_S
                    and razao is not None and abs(razao - 1) <= b.tol)
    print(f"  pleno publicado {atraso} s apos o ultimo volume; razao {razao}")
    return _fechar("f1", b, {"preparo": pre, "decisao_pleno": d, "telemetria": tel,
                             "atraso_s": atraso, "razao": razao, "serial_failsafe": serial[:10]},
                   aprovado)


# ---------------------------------------------------------------------------
# F2 - perda de comunicacao (6.12)
# ---------------------------------------------------------------------------
def cmd_f2(b: Bancada) -> int:
    print("F2: leva o no abaixo do pleno; depois voce desliga o Wi-Fi do no.")
    pre = b.abaixo_do_pleno("bancada-f2")
    ultimo = b.ultima_publicada()
    fim_validade = (_iso(ultimo["publicado_em"]) + timedelta(seconds=ultimo["validade_s"])) if ultimo else None
    corte = _aguardar_enter("DESLIGUE o Wi-Fi (roteador ou hotspot) que o no usa")
    corte_vm = corte + b.relogio.desvio
    t_sem = b.esperar_estado("sem_comunicacao", 180)
    det_s = (t_sem - corte_vm).total_seconds() if t_sem else None
    print(f"  sem_comunicacao apos {det_s} s")

    t_pub = b.relogio.vm()
    b.ocorrencia("bancada-f2", minutos=30)
    d_perdida = b.esperar(lambda: b.decisao_publicada(t_pub), 30, 1.0)
    print("  comando publicado com o no fora do ar; esperando o alerta sem_confirmacao...")
    al = b.esperar(lambda: b.alerta_sem_confirmacao(t_pub),
                   PRAZO_CONFIRMACAO_S + VARREDURA_S + 60, 5)
    al_s = (_iso(al["aberto_em"]) - _iso(d_perdida["publicado_em"])).total_seconds() if al and d_perdida else None
    print(f"  alerta aberto {al_s} s apos a publicacao")

    fs = None
    if fim_validade:
        restante = (fim_validade - b.relogio.vm()).total_seconds()
        print(f"  esperando o failsafe do no (~{max(restante, 0):.0f} s)...")
        fs = b.esperar(lambda: b.serial.desde(corte, "FAILSAFE"), max(restante, 0) + 60, 2)
    fs_s = None
    if fs:
        fs_s = (fs[0][0] + b.relogio.desvio - fim_validade).total_seconds()
    time.sleep(8)  # deixa a serial registrar as leituras do pleno
    leituras = [(ts.isoformat(), l) for ts, l in b.serial.desde(corte, "failsafe:")][:5]

    volta = _aguardar_enter("RELIGUE o Wi-Fi")
    t_op = b.esperar_estado("operante", 180)
    volta_s = (t_op - (volta + b.relogio.desvio)).total_seconds() if t_op else None
    print(f"  operante apos {volta_s} s; publicando o comando seguinte...")
    seguinte = b.forcar_comando("bancada-f2")
    tel = _confirma(b, seguinte[0]["id"]) if seguinte else None
    fechou = b.esperar(lambda: next((a for a in b.alertas() if al and a["id"] == al["id"]
                                     and a["encerrado_em"]), None), VARREDURA_S + 30, 5)
    fechou_s = ((_iso(fechou["encerrado_em"]) - _iso(tel["recebido_em"])).total_seconds()
                if fechou and tel else None)
    b.encerrar_ocorrencias("bancada-f2")
    crit = {"a_sem_comunicacao_ate_60s": det_s is not None and det_s <= 60,
            "b_alerta_ate_270s": al_s is not None and al_s <= PRAZO_CONFIRMACAO_S + VARREDURA_S + 30,
            "c_failsafe_ate_5s": fs_s is not None and fs_s <= FOLGA_FAILSAFE_S,
            "d_operante_ate_120s": volta_s is not None and volta_s <= 120,
            "e_confirmado_e_alerta_encerrado_ate_90s": bool(tel) and fechou_s is not None and fechou_s <= 90}
    print("  " + " | ".join(f"{k}: {'ok' if v else 'NAO'}" for k, v in crit.items()))
    return _fechar("f2", b, {
        "preparo": pre, "ultimo_comando_antes_do_corte": ultimo,
        "fim_validade_vm": fim_validade, "corte_notebook": corte, "sem_comunicacao_s": det_s,
        "decisao_nao_entregue": d_perdida, "alerta": al, "alerta_apos_publicacao_s": al_s,
        "failsafe_serial": [(ts.isoformat(), l) for ts, l in (fs or [])],
        "failsafe_apos_validade_s": fs_s, "leituras_no_pleno": leituras,
        "operante_apos_religar_s": volta_s, "decisao_seguinte": seguinte and seguinte[0],
        "telemetria_seguinte": tel, "alerta_encerrado": fechou,
        "encerramento_apos_telemetria_s": fechou_s, "criterios": crit}, all(crit.values()))


# ---------------------------------------------------------------------------
# F3 - falha do dispositivo: no sem energia (6.13)
# ---------------------------------------------------------------------------
def cmd_f3(b: Bancada) -> int:
    print("F3: o no esta ligado; voce vai tirar o USB do ESP32.")
    if b.ponto()["estado_operacional"] != "operante":
        raise SystemExit("o ponto nao esta 'operante': confira o no antes do F3")
    antes = b.ponto()
    corte = _aguardar_enter("TIRE o cabo USB do ESP32 (a fonte de 12 V continua ligada)")
    t_sem = b.esperar_estado("sem_comunicacao", 180)
    det_s = (t_sem - (corte + b.relogio.desvio)).total_seconds() if t_sem else None
    print(f"  sem_comunicacao apos {det_s} s")
    obs = input(">>> Olhe a fita pela abertura: ficou APAGADA, ACESA ou mudou de brilho? Descreva: ")
    volta = _aguardar_enter("RECOLOQUE o cabo USB")
    t_op = b.esperar_estado("operante", 180)
    volta_s = (t_op - (volta + b.relogio.desvio)).total_seconds() if t_op else None
    boot = [(ts.isoformat(), l) for ts, l in b.serial.desde(volta, "")][:40]
    print(f"  operante apos {volta_s} s; publicando o comando seguinte...")
    seguinte = b.forcar_comando("bancada-f3")
    tel = _confirma(b, seguinte[0]["id"]) if seguinte else None
    nivel_antes = tel.get("nivel_antes") if tel else None
    b.encerrar_ocorrencias("bancada-f3")
    crit = {"a_sem_comunicacao_ate_60s": det_s is not None and det_s <= 60,
            "c_operante_ate_120s": volta_s is not None and volta_s <= 120,
            "d_confirmado_com_nivel_antes_1": bool(tel) and nivel_antes is not None
                                               and abs(nivel_antes - 1) < 1e-3}
    print("  " + " | ".join(f"{k}: {'ok' if v else 'NAO'}" for k, v in crit.items()))
    return _fechar("f3", b, {"ponto_antes": antes, "sem_comunicacao_s": det_s,
                             "observacao_da_fita_sem_controlador": obs,
                             "operante_apos_religar_s": volta_s, "serial_partida": boot,
                             "decisao_seguinte": seguinte and seguinte[0], "telemetria_seguinte": tel,
                             "criterios": crit}, all(crit.values()))


# ---------------------------------------------------------------------------
# F4 - ausencia de confirmacao de atuacao: sensor solto (6.14)
# ---------------------------------------------------------------------------
def cmd_f4(b: Bancada) -> int:
    print("F4: o no esta ligado; voce vai soltar o fio SDA do sensor.")
    _aguardar_enter("SOLTE o fio do SDA (GPIO21) do BH1750 na protoboard")
    pub = b.forcar_comando("bancada-f4")
    if not pub:
        raise SystemExit("nenhum comando foi publicado (o alvo nao mudou)")
    d, t = pub
    recebido = b.esperar(lambda: b.serial.desde(t - b.relogio.desvio, d["id"]), 15, 1.0)
    print(f"  comando {d['id'][:8]} publicado; recebido pelo no: {bool(recebido)}."
          " Esperando o alerta sem_confirmacao (ate ~4 min)...")
    al = b.esperar(lambda: b.alerta_sem_confirmacao(t), PRAZO_CONFIRMACAO_S + VARREDURA_S + 60, 5)
    sem_tel = b.telemetria_de(d["id"]) is None
    al_s = (_iso(al["aberto_em"]) - _iso(d["publicado_em"])).total_seconds() if al else None
    print(f"  alerta aberto {al_s} s apos a publicacao; telemetria ausente: {sem_tel}")
    _aguardar_enter("RECOLOQUE o fio do SDA")
    time.sleep(3)
    seguinte = b.forcar_comando("bancada-f4")
    tel = _confirma(b, seguinte[0]["id"]) if seguinte else None
    if not tel:
        print("  sem telemetria: o barramento pode ter travado. Aperte o botao EN do ESP32 e rode o F4 de novo.")
    fechou = b.esperar(lambda: next((a for a in b.alertas() if al and a["id"] == al["id"]
                                     and a["encerrado_em"]), None), VARREDURA_S + 30, 5)
    fechou_s = ((_iso(fechou["encerrado_em"]) - _iso(tel["recebido_em"])).total_seconds()
                if fechou and tel else None)
    substituida = [(ts.isoformat(), l) for ts, l in b.serial.desde(t - b.relogio.desvio, "sem telemetria")]
    b.encerrar_ocorrencias("bancada-f4")
    crit = {"a_recebido_sem_telemetria": bool(recebido) and sem_tel,
            "b_alerta_ate_270s": al_s is not None and al_s <= PRAZO_CONFIRMACAO_S + VARREDURA_S + 30,
            "c_confirmado_e_encerrado_ate_90s": bool(tel) and fechou_s is not None and fechou_s <= 90}
    print("  " + " | ".join(f"{k}: {'ok' if v else 'NAO'}" for k, v in crit.items()))
    return _fechar("f4", b, {"decisao_sem_confirmacao": d,
                             "serial_recebimento": [(ts.isoformat(), l) for ts, l in (recebido or [])],
                             "alerta": al, "alerta_apos_publicacao_s": al_s,
                             "decisao_seguinte": seguinte and seguinte[0], "telemetria_seguinte": tel,
                             "alerta_encerrado": fechou, "encerramento_apos_telemetria_s": fechou_s,
                             "serial_substituida": substituida, "criterios": crit}, all(crit.values()))


# ---------------------------------------------------------------------------
# F5 - dados inconsistentes (6.15)
# ---------------------------------------------------------------------------
def _post_cru(url: str, corpo: bytes, chave: str | None) -> tuple[int, str]:
    cab = {"Content-Type": "application/json"}
    if chave:
        cab["X-Chave-Api"] = chave
    req = urllib.request.Request(url + "/eventos", data=corpo, method="POST", headers=cab)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as erro:
        return erro.code, erro.read().decode(errors="replace")


def _mqtt_no(seg: dict):
    import paho.mqtt.client as mqtt

    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"f5-{uuid.uuid4().hex[:8]}",
                    protocol=mqtt.MQTTv5)
    c.tls_set_context(ssl.create_default_context(cadata=seg["ca"]))
    c.username_pw_set(seg["usuario"], seg["senha"])
    respostas: dict[int, str] = {}
    c.on_publish = lambda _c, _u, mid, rc, _p: respostas.__setitem__(mid, str(rc))
    c.connect(seg["host"], seg["porta"], keepalive=10)
    c.loop_start()
    return c, respostas


def cmd_f5(b: Bancada) -> int:
    casos: list[dict] = []
    t0 = b.relogio.vm()
    # --- broker: telemetria e comando com a credencial do no -------------------
    seg = _segredos()
    if seg["usuario"] != b.codigo:
        raise SystemExit(f"segredos.h e do ponto {seg['usuario']}, nao de {b.codigo}")
    tels_antes = {t["decisao_id"]: t for t in b.telemetrias(200)}
    confirmada = next(iter(tels_antes.values()), None)
    sem_tel = next((d for d in b.decisoes(200) if d["id"] not in tels_antes and not d["publicado_em"]), None)
    outro_ponto = next((p["codigo"] for p in b.api._pedir("GET", "/pontos")
                        if p["codigo"] != b.codigo and p.get("simulado")), None)
    outra = None
    if outro_ponto:
        tels_outro = {t["decisao_id"] for t in b.telemetrias(200, outro_ponto)}
        outra = next((d for d in b.decisoes(200, outro_ponto) if d["id"] not in tels_outro), None)
    topico = f"iluminacao/{b.codigo}/telemetria"
    valida = lambda did, lux=5.0: json.dumps({"decisao_id": did, "duty": 0.3, "lux": lux,  # noqa: E731
                                              "nivel": 0.5})
    envios = [
        ("telemetria que nao e JSON", topico, "isto nao e json", None),
        ("telemetria de decisao inexistente", topico, valida(str(uuid.uuid4())), None),
        ("telemetria duplicada (decisao ja confirmada)", topico,
         valida(confirmada["decisao_id"], 1.23) if confirmada else None, confirmada),
        ("telemetria fora do dominio (lux negativo)", topico,
         valida(sem_tel["id"], -1.0) if sem_tel else None, sem_tel),
        ("telemetria de decisao de outro ponto", topico,
         valida(outra["id"]) if outra else None, outra),
        ("comando forjado com a credencial do no", f"iluminacao/{b.codigo}/comando",
         '{"forjado": true}', None),
    ]
    cli, respostas = _mqtt_no(seg)
    time.sleep(2)
    t_mqtt = _agora()
    mids = []
    for nome, top, carga, ref in envios:
        if carga is None:
            casos.append({"caso": nome, "executado": False, "motivo": "sem decisao de referencia"})
            mids.append(None)
            continue
        info = cli.publish(top, carga, qos=1)
        mids.append(info.mid)
        time.sleep(0.5)
    time.sleep(5)
    cli.loop_stop()
    cli.disconnect()
    tels_depois = {t["decisao_id"]: t for t in b.telemetrias(200)}
    novas = [d for d in tels_depois if d not in tels_antes]
    for (nome, top, carga, ref), mid in zip(envios, mids):
        if mid is None:
            continue
        caso = {"caso": nome, "topico": top, "carga": carga, "resposta_broker": respostas.get(mid)}
        if "comando" in top:
            chegou = b.serial.desde(t_mqtt, "comando malformado ignorado")
            caso |= {"chegou_ao_no": bool(chegou), "ok": not chegou and bool(b.serial.porta)}
        elif "duplicada" in nome:
            caso |= {"ok": tels_depois.get(ref["decisao_id"]) == ref and not novas}
        elif "outro ponto" in nome:
            caso |= {"ok": b.telemetria_de(ref["id"], outro_ponto) is None and not novas,
                     "outro_ponto": outro_ponto}
        else:
            caso |= {"ok": not novas}
        casos.append(caso)
    # --- API: POST /eventos ------------------------------------------------------
    tr, inst = b.trechos[0], b.relogio.instante()
    vol = {"ocorrido_em": inst, "tipo": "volume", "pessoas_media": 0, "periodo_s": 300,
           "origem": "bancada-f5", "trecho": tr}
    api_casos = [
        ("campo fora do contrato", vol | {"extra": 1}, b.api.chave, 422),
        ("media de pessoas negativa", vol | {"pessoas_media": -1}, b.api.chave, 422),
        ("volume com ocorrencia", vol | {"ocorrencia": "seguranca"}, b.api.chave, 422),
        ("ocorrencia fora do vocabulario", {"ocorrido_em": inst, "tipo": "ocorrencia",
                                            "ocorrencia": "incendio", "origem": "bancada-f5",
                                            "trecho": tr}, b.api.chave, 422),
        ("trecho fora do cadastro", vol | {"trecho": 999999999}, b.api.chave, 422),
        ("corpo que nao e JSON", b"{isto nao e json", b.api.chave, 422),
        ("sem chave de acesso", vol, None, 401),
        ("pacote com um item errado", [vol, vol | {"pessoas_media": -1}], b.api.chave, 200),
    ]
    for nome, corpo, chave, esperado in api_casos:
        dados = corpo if isinstance(corpo, bytes) else json.dumps(corpo).encode()
        st, txt = _post_cru(b.api.url, dados, chave)
        caso = {"caso": nome, "esperado": esperado, "status": st, "resposta": txt[:400]}
        ok = st == esperado
        if nome.startswith("pacote") and ok:
            r = json.loads(txt)
            ok = len(r["aceitos"]) == 1 and [x["indice"] for x in r["recusados"]] == [1]
        caso["ok"] = ok
        casos.append(caso)
    for c in casos:
        print(f"  {'ok ' if c.get('ok') else 'NAO'} {c['caso']}"
              + (f" -> {c.get('status')}" if "status" in c else ""))
    aprovado = all(c.get("ok") for c in casos if c.get("executado", True))
    return _fechar("f5", b, {"inicio_vm": t0, "telemetrias_novas_do_ponto": novas, "casos": casos},
                   aprovado)


ACOES = {"fluxo": cmd_fluxo, "f5": cmd_f5, "f4": cmd_f4, "f3": cmd_f3, "f1": cmd_f1, "f2": cmd_f2}


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("teste", choices=[*ACOES, "todas"])
    p.add_argument("--ponto", default="BANCADA-01")
    p.add_argument("--porta", default="COM3", help="serial do no; 'nenhuma' para nao gravar")
    args = p.parse_args(argv)
    PASTA.mkdir(parents=True, exist_ok=True)
    porta = None if args.porta.lower() == "nenhuma" else args.porta
    serial = SerialDoNo(porta, PASTA / f"falhas_serial_{datetime.now():%Y%m%d_%H%M%S}.log")
    time.sleep(1.5)
    b = Bancada(DestinoApi(), args.ponto, serial)
    print(f"ponto {b.codigo}, trechos {b.trechos}, tolerancia {b.tol:.1%},"
          f" relogio VM - notebook {b.relogio.desvio.total_seconds():+.1f} s")
    nomes = list(ACOES) if args.teste == "todas" else [args.teste]
    falhas = 0
    try:
        for n in nomes:
            print(f"\n===== {n.upper()} =====\ncriterio: {CRITERIOS[n]}\n")
            falhas += ACOES[n](b)
    finally:
        serial.parar()
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
