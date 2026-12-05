"""Executor do teste de carga (CT31), segundo carga/PROTOCOLO_CARGA.md (fixado antes da execucao).

Passos:
  1. recria o banco iluminacao_carga como copia do banco local (TEMPLATE), aplica db/seed_mapa.sql e calcula os
     grupos (python -m decisao.grupos): 35 pontos de luz nos 16 trechos;
  2. sobe a interface (uvicorn, um processo), a frota simulada e o servico de decisao, todos nesse banco;
  3. aplica os estagios (10, 50, 170 e 500 itens/s; 120 s cada; 60 s de pausa), um POST por segundo em pacote;
  4. espera o servico esgotar a fila (limite de 20 min) e calcula as metricas do protocolo;
  5. grava carga/resultados/carga_<data>.json e os logs dos tres processos.

Precisa de: docker compose up -d db broker (Mosquitto local anonimo na 1883). A VM nao e usada.
Uso, a partir da pasta Codigo:
    .venv\\Scripts\\python -m carga.executar            (execucao do protocolo)
    .venv\\Scripts\\python -m carga.executar --piloto   (so confere o programa: 20 s a 10/s; saida no --saida)
"""
from __future__ import annotations

import argparse
import bisect
import json
import math
import os
import platform
import random
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import httpx
import psycopg

RAIZ = Path(__file__).resolve().parent.parent
RESULTADOS = Path(__file__).resolve().parent / "resultados"
BANCO = "iluminacao_carga"
URL_BANCO = f"postgresql://iluminacao:iluminacao@localhost:5432/{BANCO}"
CONTEINER = "tcc_postgres"
PORTA_API = 8765
API = f"http://127.0.0.1:{PORTA_API}"

# Protocolo (nao mudar depois de ver os numeros).
ESTAGIOS = [10, 50, 170, 500]
DURACAO_S = 120
PAUSA_S = 60
ESPERA_MAX_S = 20 * 60
SEMENTE = 24
CRITERIO_TAXA = 170
CRITERIO_ATRASO_S = 180.0
# Operacionalizacao da metrica 4 (nao muda criterio): a fila esta esgotada quando as decisoes param por mais de
# INTERVALO_FILA_S; as rajadas isoladas da varredura (a cada 60 s) nao contam como fila.
INTERVALO_FILA_S = 5.0
SILENCIO_FINAL_S = 15.0

DEMO_ALERTAS = {"JH-IP0410150", "JH-IP0412429", "JH-IP0410156", "JH-IP0412425", "JH-IP0412414",
                "JH-IP0412420", "JH-IP0550388"}


def agora() -> datetime:
    return datetime.now(timezone.utc)


def psql(banco: str, sql: str) -> str:
    r = subprocess.run(["docker", "exec", CONTEINER, "psql", "-U", "iluminacao", "-d", banco, "-v",
                        "ON_ERROR_STOP=1", "-Atc", sql], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"psql falhou: {r.stderr.strip()}")
    return r.stdout.strip()


def preparar_banco() -> dict:
    print("preparando o banco", BANCO)
    psql("postgres", f"DROP DATABASE IF EXISTS {BANCO} WITH (FORCE)")
    psql("postgres", f"CREATE DATABASE {BANCO} TEMPLATE iluminacao")
    seed = (RAIZ / "db" / "seed_mapa.sql").read_bytes()
    r = subprocess.run(["docker", "exec", "-i", CONTEINER, "psql", "-U", "iluminacao", "-d", BANCO, "-v",
                        "ON_ERROR_STOP=1", "-q"], input=seed, capture_output=True)
    if r.returncode:
        raise SystemExit(f"seed_mapa falhou: {r.stderr.decode(errors='replace')}")
    r = subprocess.run([sys.executable, "-m", "decisao.grupos"], cwd=RAIZ, env=_env(), capture_output=True,
                       text=True)
    if r.returncode:
        raise SystemExit(f"decisao.grupos falhou: {r.stderr}")
    cad = {
        "pontos": int(psql(BANCO, "SELECT count(*) FROM ponto_de_luz")),
        "trechos_com_ponto": int(psql(BANCO, "SELECT count(DISTINCT trecho_id) FROM trecho_ponto")),
        "grupos": int(psql(BANCO, "SELECT count(*) FROM grupo_controle")),
        "eventos_antes": int(psql(BANCO, "SELECT count(*) FROM evento_urbano")),
    }
    print("cadastro:", cad)
    return cad


def _env(**extra) -> dict:
    env = {k: v for k, v in os.environ.items() if k not in ("CHAVE_API", "CHAVE_DEMO", "MODO_TESTE",
                                                             "MQTT_USUARIO", "MQTT_SENHA")}
    env.update(DATABASE_URL=URL_BANCO, PYTHONUNBUFFERED="1", PYTHONIOENCODING="utf-8", **extra)
    return env


class Processos:
    def __init__(self, pasta: Path, data: str) -> None:
        self.pasta, self.data, self.lista = pasta, data, []

    def subir(self, nome: str, args: list[str]) -> Path:
        log = self.pasta / f"carga_{self.data}_{nome}.log"
        f = open(log, "w", encoding="utf-8")
        p = subprocess.Popen([sys.executable, *args], cwd=RAIZ, env=_env(), stdout=f, stderr=subprocess.STDOUT)
        self.lista.append((nome, p, f))
        return log

    def vivos(self) -> dict:
        return {n: p.poll() is None for n, p, _ in self.lista}

    def parar(self) -> None:
        for _, p, f in reversed(self.lista):
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(10)
                except subprocess.TimeoutExpired:
                    p.kill()
            f.close()


def esperar_api() -> None:
    for _ in range(60):
        try:
            if httpx.get(f"{API}/trechos", timeout=2).status_code == 200:
                return
        except httpx.HTTPError:
            pass
        time.sleep(1)
    raise SystemExit("a interface nao respondeu em 60 s")


def esperar_partida(conn, inicio: datetime, pontos: int) -> float:
    """O servico decide todos os pontos na partida; espera isso (e mais 10 s) antes da carga."""
    t0 = time.monotonic()
    while time.monotonic() - t0 < 300:
        n = conn.execute("SELECT count(DISTINCT ponto_de_luz_id) FROM decisao WHERE criado_em >= %s",
                         (inicio,)).fetchone()[0]
        if n >= pontos:
            time.sleep(10)
            return time.monotonic() - t0
        time.sleep(1)
    raise SystemExit("o servico nao decidiu todos os pontos em 300 s")


# ------------------------------------------------------------------------------------------------- carga
def aplicar_estagio(cli: httpx.Client, taxa: int, duracao: int, trechos: list[int], rng: random.Random,
                    contador: list[int]) -> dict:
    respostas: list[dict] = []
    trava = threading.Lock()

    def enviar(k: int, itens: list[dict], quando: float) -> None:
        atraso = quando - time.monotonic()
        if atraso > 0:
            time.sleep(atraso)
        envio = agora()
        for it in itens:
            it["ocorrido_em"] = (envio - timedelta(seconds=1)).isoformat()
        t = time.perf_counter()
        try:
            r = cli.post(f"{API}/eventos", json=itens)
            dur = time.perf_counter() - t
            corpo = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
            res = {"k": k, "envio": envio.isoformat(), "duracao_s": dur, "status": r.status_code,
                   "aceitos": len(corpo.get("aceitos", [])), "recusados": len(corpo.get("recusados", []))}
        except httpx.HTTPError as erro:
            res = {"k": k, "envio": envio.isoformat(), "duracao_s": time.perf_counter() - t, "status": None,
                   "aceitos": 0, "recusados": 0, "erro": repr(erro)}
        with trava:
            respostas.append(res)

    inicio = agora()
    base = time.monotonic() + 0.5
    with ThreadPoolExecutor(max_workers=64) as pool:
        for k in range(duracao):
            itens = []
            for _ in range(taxa):
                itens.append({"tipo": "volume", "pessoas_media": round(rng.uniform(0, 10), 2), "periodo_s": 300,
                              "trecho": trechos[contador[0] % len(trechos)], "origem": f"carga-{taxa}"})
                contador[0] += 1
            pool.submit(enviar, k, itens, base + k)
    fim = agora()
    respostas.sort(key=lambda r: r["k"])
    return {"inicio": inicio, "fim": fim, "respostas": respostas}


# ------------------------------------------------------------------------------------------------- metricas
def pct(valores: list[float], p: float) -> float | None:
    """Percentil pelo posto mais proximo (nearest rank)."""
    if not valores:
        return None
    v = sorted(valores)
    return v[max(0, math.ceil(p / 100 * len(v)) - 1)]


def resumo(valores: list[float]) -> dict:
    return {"n": len(valores), "mediana": pct(valores, 50), "p95": pct(valores, 95),
            "maximo": max(valores) if valores else None}


def atrasos_reflexo(conn, origem: str) -> tuple[list[float], int]:
    """Metrica 3: para cada evento e da origem, o tempo ate a primeira decisao que se apoiou num volume do mesmo
    trecho com id >= e. Devolve (atrasos dos refletidos, quantos nao foram refletidos)."""
    eventos = conn.execute("SELECT id, trecho_id, recebido_em FROM evento_urbano WHERE origem = %s ORDER BY id",
                           (origem,)).fetchall()
    apoio = conn.execute(
        """SELECT v.id, v.trecho_id, min(d.criado_em)
             FROM decisao_evento de JOIN evento_urbano v ON v.id = de.evento_id
             JOIN decisao d ON d.id = de.decisao_id
            WHERE v.tipo = 'volume' AND v.origem LIKE 'carga-%%'
            GROUP BY v.id, v.trecho_id""").fetchall()
    por_trecho: dict[int, list[tuple[int, datetime]]] = {}
    for vid, tid, quando in apoio:
        por_trecho.setdefault(tid, []).append((vid, quando))
    sufixo: dict[int, tuple[list[int], list[datetime]]] = {}
    for tid, lst in por_trecho.items():
        lst.sort()
        ids = [x[0] for x in lst]
        mins, m = [None] * len(lst), None
        for i in range(len(lst) - 1, -1, -1):
            m = lst[i][1] if m is None or lst[i][1] < m else m
            mins[i] = m
        sufixo[tid] = (ids, mins)
    atrasos, sem = [], 0
    for eid, tid, recebido in eventos:
        ids, mins = sufixo.get(tid, ([], []))
        i = bisect.bisect_left(ids, eid)
        if i == len(ids):
            sem += 1
        else:
            atrasos.append((mins[i] - recebido).total_seconds())
    return atrasos, sem


def esgotamento(tempos: list[datetime], fim: datetime, limite: datetime) -> dict:
    """Metrica 4: segundos, apos o fim do estagio, ate a ultima decisao da sequencia continua (intervalos de ate
    INTERVALO_FILA_S) que vem logo depois dele."""
    ultimo = fim
    for t in tempos:
        if t <= fim:
            continue
        if t >= limite:
            return {"esgotou": False, "segundos": None, "obs": "decisoes continuas ate o fim da espera"}
        if (t - ultimo).total_seconds() > INTERVALO_FILA_S:
            return {"esgotou": True, "segundos": round((ultimo - fim).total_seconds(), 3)}
        ultimo = t
    # Sem intervalo ate a ultima decisao observada: so e esgotamento se ela ficou longe do fim da observacao.
    if (limite - ultimo).total_seconds() <= INTERVALO_FILA_S:
        return {"esgotou": False, "segundos": None, "obs": "decisoes continuas ate o fim da espera"}
    return {"esgotou": True, "segundos": round((ultimo - fim).total_seconds(), 3)}


def metricas(conn, estagios: list[dict], fim_espera: datetime) -> list[dict]:
    tempos = [r[0] for r in conn.execute("SELECT criado_em FROM decisao WHERE criado_em >= %s ORDER BY 1",
                                         (estagios[0]["inicio"],)).fetchall()]
    saida = []
    for i, e in enumerate(estagios):
        prox = estagios[i + 1]["inicio"] if i + 1 < len(estagios) else fim_espera
        resp = e["respostas"]
        enviados = e["taxa"] * len(resp)
        aceitos = sum(r["aceitos"] for r in resp)
        nao200 = [r for r in resp if r["status"] != 200]
        atrasos, sem = atrasos_reflexo(conn, f"carga-{e['taxa']}")
        n_dec = sum(e["inicio"] <= t < e["fim"] for t in tempos)
        frota = conn.execute(
            """SELECT p.codigo, extract(epoch FROM t.recebido_em - d.publicado_em)
                 FROM decisao d JOIN ponto_de_luz p ON p.id = d.ponto_de_luz_id
                 LEFT JOIN telemetria t ON t.decisao_id = d.id
                WHERE d.publicado_em >= %s AND d.publicado_em < %s AND p.codigo LIKE 'JH-%%'""",
            (e["inicio"], prox)).fetchall()
        frota = [(c, float(x) if x is not None else None) for c, x in frota if c not in DEMO_ALERTAS]
        tel = [x for _, x in frota if x is not None]
        r3 = resumo(atrasos)
        if sem and sem > 0.05 * (len(atrasos) + sem):
            r3["p95"] = None
            r3["p95_obs"] = "mais de 5 % dos eventos sem decisao que os refletisse ate o fim da espera"
        saida.append({
            "taxa_itens_por_s": e["taxa"],
            "inicio": e["inicio"].isoformat(), "fim": e["fim"].isoformat(),
            "m1_aceitacao": {"enviados": enviados, "aceitos": aceitos, "recusados": sum(r["recusados"] for r in resp),
                             "requisicoes": len(resp), "respostas_diferentes_de_200": len(nao200),
                             "status": sorted({str(r["status"]) for r in nao200})},
            "m2_resposta_post_s": resumo([r["duracao_s"] for r in resp]),
            "m3_atraso_reflexo_s": {**r3, "nao_refletidos": sem},
            "m4_decisoes": {"durante_o_estagio": n_dec, "por_segundo": round(n_dec / DURACAO_S, 2),
                            "fila": esgotamento(tempos, e["fim"], prox)},
            "m5_comando_telemetria_frota_s": {**resumo(tel), "comandos": len(frota),
                                              "sem_telemetria": sum(x is None for _, x in frota)},
        })
    return saida


# ------------------------------------------------------------------------------------------------- principal
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--piloto", action="store_true", help="so confere o programa (20 s a 10/s)")
    ap.add_argument("--saida", type=Path, default=RESULTADOS)
    a = ap.parse_args()
    estagios_taxa, duracao, pausa = ([10], 20, 10) if a.piloto else (ESTAGIOS, DURACAO_S, PAUSA_S)
    a.saida.mkdir(parents=True, exist_ok=True)
    data = datetime.now().strftime("%Y%m%d_%H%M%S")
    versao = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=RAIZ, capture_output=True,
                            text=True).stdout.strip()
    sujo = subprocess.run(["git", "status", "--porcelain", "--", "."], cwd=RAIZ, capture_output=True,
                          text=True).stdout.strip()

    cadastro = preparar_banco()
    proc = Processos(a.saida, data)
    conn = psycopg.connect(URL_BANCO, autocommit=True)
    try:
        trechos = [r[0] for r in conn.execute("SELECT DISTINCT trecho_id FROM trecho_ponto ORDER BY 1")]
        proc.subir("api", ["-m", "uvicorn", "api_eventos.app:app", "--host", "127.0.0.1", "--port", str(PORTA_API)])
        esperar_api()
        proc.subir("frota", ["-m", "simulador.frota"])
        time.sleep(3)
        partida = agora()
        proc.subir("servico", ["-m", "decisao.servico"])
        aquecimento = esperar_partida(conn, partida, cadastro["pontos"])
        print(f"servico pronto em {aquecimento:.1f} s; trechos na carga: {len(trechos)}")

        rng, contador, estagios = random.Random(SEMENTE), [0], []
        with httpx.Client(timeout=120, limits=httpx.Limits(max_connections=64)) as cli:
            for i, taxa in enumerate(estagios_taxa):
                print(f"{agora():%H:%M:%S} estagio {taxa} itens/s por {duracao} s")
                e = aplicar_estagio(cli, taxa, duracao, trechos, rng, contador)
                e["taxa"] = taxa
                estagios.append(e)
                ok = sum(r["aceitos"] for r in e["respostas"])
                print(f"  aceitos {ok}/{taxa * duracao}; processos vivos: {proc.vivos()}")
                if i + 1 < len(estagios_taxa):
                    time.sleep(pausa)

        print(f"{agora():%H:%M:%S} esperando o servico esgotar a fila (limite {ESPERA_MAX_S // 60} min)")
        t0 = time.monotonic()
        while time.monotonic() - t0 < ESPERA_MAX_S:
            ult = conn.execute("SELECT max(criado_em) FROM decisao").fetchone()[0]
            if (agora() - ult).total_seconds() > SILENCIO_FINAL_S:
                break
            time.sleep(2)
        fim_espera = agora()
        espera = time.monotonic() - t0
        vivos = proc.vivos()
        print(f"espera de {espera:.0f} s; processos vivos: {vivos}")
        resultado = metricas(conn, estagios, fim_espera)
    finally:
        proc.parar()

    alvo = next((m for m in resultado if m["taxa_itens_por_s"] == CRITERIO_TAXA), None)
    criterio = None
    if alvo:
        m1, m3 = alvo["m1_aceitacao"], alvo["m3_atraso_reflexo_s"]
        a_ok = m1["aceitos"] == m1["enviados"] and m1["respostas_diferentes_de_200"] == 0
        b_ok = m3["p95"] is not None and m3["p95"] <= CRITERIO_ATRASO_S
        criterio = {"estagio": CRITERIO_TAXA, "a_todos_aceitos_sem_erro": a_ok,
                    "b_p95_atraso_ate_180_s": b_ok, "situacao": "aprovado" if a_ok and b_ok else "reprovado"}
    try:
        import psutil  # opcional
        memoria = round(psutil.virtual_memory().total / 2**30, 1)
    except ImportError:
        memoria = None
    relatorio = {
        "caso": "CT31", "protocolo": "carga/PROTOCOLO_CARGA.md (commit b5f212c)", "piloto": a.piloto,
        "versao_codigo": versao + (" (com alteracoes locais)" if sujo else ""),
        "ambiente": {"processadores_logicos": os.cpu_count(), "memoria_gb": memoria,
                     "sistema": platform.platform(), "python": platform.python_version(),
                     "postgres": psql(BANCO, "SHOW server_version"), "banco": BANCO, "cadastro": cadastro,
                     "aquecimento_servico_s": round(aquecimento, 1)},
        "parametros": {"estagios": estagios_taxa, "duracao_s": duracao, "pausa_s": pausa, "semente": SEMENTE,
                       "trechos": trechos, "espera_max_s": ESPERA_MAX_S,
                       "intervalo_fila_s": INTERVALO_FILA_S, "silencio_final_s": SILENCIO_FINAL_S,
                       "percentil": "posto mais proximo (nearest rank)",
                       "postes_excluidos_m5": sorted(DEMO_ALERTAS)},
        "espera_final_s": round(espera, 1), "processos_vivos_ao_fim": vivos,
        "estagios": resultado, "criterio_ct31": criterio,
        "requisicoes": [{"taxa": e["taxa"], "respostas": e["respostas"]} for e in estagios],
    }
    nome = f"{'piloto' if a.piloto else 'carga'}_{data}.json"
    (a.saida / nome).write_text(json.dumps(relatorio, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for m in resultado:
        print(json.dumps({k: v for k, v in m.items() if k not in ("inicio", "fim")}, ensure_ascii=False))
    print("criterio:", criterio, "|", a.saida / nome)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
