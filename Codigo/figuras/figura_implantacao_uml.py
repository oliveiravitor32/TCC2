"""Diagramas de implantação UML (item 14 da devolutiva, D-26).

    python figura_implantacao_uml.py poc  saida.png   # arquitetura implementada na prova de conceito (Figura 3)
    python figura_implantacao_uml.py ref  saida.png   # arquitetura de referência para escala (4.10)

Notação: nó UML = caixa tridimensional com «dispositivo» ou «ambiente de execução»; componente = retângulo
com o ícone de componente; estereótipo de situação entre « » na primeira linha. Contorno contínuo =
implementado; tracejado longo = emulado ou simulado; pontilhado cinza = externo, não integrado, ou proposto.
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

F = "Arial"
NL = chr(10)
EST = {  # situação -> (estilo da linha, cor da borda, preenchimento)
    "implementado": ("-", "black", "white"),
    "emulado": ((0, (6, 3)), "black", "white"),
    "simulado": ((0, (6, 3)), "black", "#f2f2f2"),
    "externo": ((0, (1.5, 2)), "#555", "#ececec"),
    "proposto": ((0, (1.5, 2)), "black", "white"),
}
PONT = (0, (1.5, 2))


def L(*linhas):
    return NL.join(linhas)


def no_uml(ax, x, y, w, h, est, nome, d=0.28):
    """Nó UML (caixa 3D)."""
    ax.add_patch(Polygon([(x, y + h), (x + d, y + h + d), (x + w + d, y + h + d), (x + w, y + h)],
                         closed=True, fc="#e6e6e6", ec="black", lw=1.0))
    ax.add_patch(Polygon([(x + w, y), (x + w + d, y + d), (x + w + d, y + h + d), (x + w, y + h)],
                         closed=True, fc="#d0d0d0", ec="black", lw=1.0))
    ax.add_patch(Rectangle((x, y), w, h, fc="#fafafa", ec="black", lw=1.2))
    ax.text(x + 0.12, y + h - 0.2, est, fontsize=6.4, fontname=F, va="top", style="italic")
    ax.text(x + 0.12, y + h - 0.48, nome, fontsize=7.4, fontname=F, va="top", fontweight="bold")


def comp(ax, x, y, w, h, sit, nome, sub=""):
    ls, ec, fc = EST[sit]
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=1.2, ls=ls))
    # ícone de componente
    ix, iy = x + w - 0.42, y + h - 0.36
    ax.add_patch(Rectangle((ix, iy), 0.3, 0.24, fc="white", ec=ec, lw=0.8))
    for k in (0.04, 0.13):
        ax.add_patch(Rectangle((ix - 0.06, iy + k), 0.12, 0.06, fc="white", ec=ec, lw=0.7))
    ax.text(x + 0.1, y + h - 0.13, f"«{sit}»", fontsize=5.9, fontname=F, va="top", style="italic", color=ec)
    ax.text(x + 0.1, y + h - 0.4, nome, fontsize=6.9, fontname=F, va="top", fontweight="bold", color="black")
    if sub:
        ax.text(x + 0.1, y + h - 0.68, sub, fontsize=5.9, fontname=F, va="top", color="#222", linespacing=1.15)


def seta(ax, pts, ls="-", cor="black"):
    """Linha poligonal com ponta de seta no último ponto."""
    xs, ys = zip(*pts)
    if len(pts) > 2:
        ax.plot(xs[:-1], ys[:-1], color=cor, lw=1.0, ls=ls)
    ax.annotate("", xy=pts[-1], xytext=pts[-2],
                arrowprops=dict(arrowstyle="-|>", color=cor, lw=1.0, ls=ls, shrinkA=0, shrinkB=0))


def rot(ax, x, y, txt, ha="left", cor="black"):
    ax.text(x, y, txt, fontsize=5.9, fontname=F, ha=ha, va="center", color=cor, linespacing=1.1,
            bbox=dict(fc="white", ec="none", pad=0.4))


def liga(ax, x1, y1, x2, y2, txt="", ls="-", cor="black", pos=0.5, dx=0.08, dy=0.0, ha="left"):
    seta(ax, [(x1, y1), (x2, y2)], ls, cor)
    if txt:
        rot(ax, x1 + (x2 - x1) * pos + dx, y1 + (y2 - y1) * pos + dy, txt, ha, cor)


def legenda(ax, x, y, itens):
    for i, (sit, txt) in enumerate(itens):
        ls, ec, fc = EST[sit]
        yy = y - i * 0.42
        ax.add_patch(Rectangle((x, yy), 0.5, 0.22, fc=fc, ec=ec, lw=1.1, ls=ls))
        ax.text(x + 0.62, yy + 0.11, txt, fontsize=6.0, fontname=F, va="center")


def poc(saida):
    fig, ax = plt.subplots(figsize=(7.4, 9.4), dpi=300)
    ax.set_xlim(0, 14.0); ax.set_ylim(0, 17.6); ax.axis("off")

    # sistemas e dados externos (topo)
    comp(ax, 0.2, 16.1, 4.3, 1.3, "externo", "GeoSampa (WFS público)", L("trechos e postes reais;", "carga única no banco"))
    comp(ax, 4.9, 16.1, 4.2, 1.3, "externo", "Smart Sampa", L("plataforma de monitoramento;", "sem acesso, não integrada"))
    comp(ax, 9.5, 16.1, 4.3, 1.3, "externo", "Série de pedestres (Zurique)",
         L("dado real de outra cidade; modelo", "treinado antes, à parte do serviço"))

    # máquina virtual
    no_uml(ax, 0.2, 5.0, 9.4, 9.4, "«dispositivo»", "Máquina virtual em nuvem")
    no_uml(ax, 0.45, 5.2, 8.85, 8.1, "«ambiente de execução»", "Contêineres (Docker Compose)")
    comp(ax, 0.7, 10.9, 3.9, 1.3, "emulado", "Interface de dados urbanos",
         L("FastAPI; emula a plataforma;", "POST exige X-Chave-Api"))
    comp(ax, 5.0, 10.9, 3.9, 1.3, "implementado", "Proxy HTTPS (Caddy)", L("TLS; publica a", "interface REST"))
    comp(ax, 0.7, 7.4, 4.9, 3.0, "implementado", "Serviço de decisão",
         L("previsão (XGBoost)", "inferência nebulosa (Mamdani)", "verificação normativa (piso; taxa no nó)",
           "diagnóstico do ponto de luz", "registro da decisão (auditoria)"))
    comp(ax, 6.2, 8.6, 2.7, 1.8, "implementado", "PostgreSQL", L("eventos, decisões,", "telemetria, cadastro"))
    comp(ax, 0.7, 5.45, 4.7, 1.45, "implementado", "Intermediário MQTT (Mosquitto)",
         L("TLS na porta 8883; CA própria;", "credencial e ACL por nó"))
    comp(ax, 6.2, 5.45, 2.7, 1.45, "simulado", "Frota e gerador", L("nós e volumes", "da demonstração"))

    # coluna da direita
    no_uml(ax, 10.1, 10.45, 3.6, 3.15, "«dispositivo»", "Hospedagem estática")
    comp(ax, 10.3, 10.65, 3.2, 1.9, "implementado", "Painel web (React)",
         L("consulta a REST;", "formulário emula", "a plataforma"))
    comp(ax, 10.1, 7.6, 3.6, 1.5, "proposto", "Adaptador de telegestão", L("descrito em 4.10;", "não implementado"))
    comp(ax, 10.1, 5.45, 3.6, 1.45, "externo", "Telegestão", L("da concessionária;", "sem acesso, não integrada"))

    # nó de bancada
    no_uml(ax, 0.2, 0.3, 9.4, 3.5, "«dispositivo»", "Nó de bancada (ESP32)")
    comp(ax, 0.45, 0.5, 2.85, 2.3, "implementado", "Sensor", L("BH1750 (I²C):", "iluminância medida"))
    comp(ax, 3.55, 0.5, 2.8, 2.3, "implementado", "Firmware (C++)",
         L("rampa, piso, validade;", "sem comando, nível", "pleno; calibração"))
    comp(ax, 6.6, 0.5, 2.75, 2.3, "implementado", "Atuador", L("PWM 5 kHz → MOSFET", "→ fita de LED 12 V"))
    liga(ax, 3.3, 1.0, 3.55, 1.0)      # sensor -> firmware (lux)
    liga(ax, 6.35, 1.0, 6.6, 1.0)      # firmware -> atuador (duty)

    # Smart Sampa -> Caddy (interface especificada, não publicada)
    liga(ax, 6.0, 16.1, 6.0, 12.2, L("HTTPS/REST: interface", "especificada, não", "publicada pela plataforma"),
         ls=PONT, cor="#555", pos=0.22, dx=0.12)
    # GeoSampa: carga única no banco
    liga(ax, 2.4, 16.1, 2.4, 14.68, "carga única no banco", ls=PONT, cor="#555", pos=0.45, dx=0.12)
    # Zurique: modelo treinado fora de linha, entra como arquivo
    liga(ax, 9.7, 16.1, 9.7, 14.68, L("modelo salvo", "(arquivo)"), ls=PONT, cor="#555", pos=0.5, dx=0.12)
    # painel -> Caddy
    liga(ax, 10.3, 11.3, 8.9, 11.3, "HTTPS", pos=0.5, dy=0.2, dx=0.0, ha="center")
    # Caddy -> API
    liga(ax, 5.0, 11.55, 4.6, 11.55)
    # API -> decisão
    liga(ax, 2.6, 10.9, 2.6, 10.4, "evento", dx=0.1)
    # decisão <-> banco
    liga(ax, 5.6, 9.5, 6.2, 9.5)
    rot(ax, 5.9, 9.78, "SQL", ha="center")
    # decisão -> Mosquitto
    liga(ax, 3.1, 7.4, 3.1, 6.9, "comando (nível, validade)", dx=0.1)
    # frota <-> Mosquitto
    liga(ax, 6.2, 6.15, 5.4, 6.15)
    rot(ax, 5.8, 6.43, "MQTT", ha="center")
    # decisão -> adaptador (proposto)
    seta(ax, [(5.6, 7.75), (9.75, 7.75), (9.75, 8.35), (10.1, 8.35)], ls=PONT)
    rot(ax, 7.75, 7.95, "proposto: comando ao adaptador", ha="center")
    # adaptador -> telegestão
    liga(ax, 11.9, 7.6, 11.9, 6.9, "TALQ (proposto)", ls=PONT, dx=0.1)
    # Mosquitto <-> firmware
    liga(ax, 3.9, 5.45, 3.9, 2.8, L("MQTT sobre TLS:", "comando"), pos=0.35, dx=-0.1, ha="right")
    liga(ax, 5.1, 2.8, 5.1, 5.45, L("telemetria: duty,", "lux, nível anterior"), pos=0.65, dx=0.1)

    legenda(ax, 10.1, 3.4, [("implementado", "implementado"),
                            ("emulado", L("emulado (no lugar de", "sistema real)")),
                            ("simulado", "simulado (demonstração)"),
                            ("externo", "externo, sem integração"),
                            ("proposto", "proposto, não implementado")])
    fig.savefig(saida, bbox_inches="tight", pad_inches=0.08, facecolor="white")


def ref(saida):
    fig, ax = plt.subplots(figsize=(7.2, 8.0), dpi=300)
    ax.set_xlim(0, 13.2); ax.set_ylim(0, 14.5); ax.axis("off")

    comp(ax, 0.2, 13.1, 3.9, 1.2, "externo", "Plataforma de monitoramento",
         L("publica volume e ocorrência", "no formato especificado"))
    comp(ax, 8.8, 13.1, 4.1, 1.2, "externo", "Provedor de identidade",
         "do município (OpenID Connect)")

    no_uml(ax, 0.2, 2.35, 12.7, 9.85, "«ambiente de execução»",
           L("Kubernetes em várias", "zonas (nuvem ou centro", "de dados municipal)"))
    comp(ax, 0.45, 8.85, 3.6, 1.55, "proposto", "Portal de API", L("Kong Gateway: certificado", "de cliente, limite de taxa"))
    comp(ax, 4.35, 8.85, 3.7, 1.55, "proposto", "Registro de eventos", L("Apache Kafka, particionado", "pelo código do trecho"))
    comp(ax, 8.35, 8.85, 4.3, 1.55, "proposto", "Painel com acesso controlado", L("perfis de operador;", "token de curta duração"))
    comp(ax, 0.45, 5.75, 4.6, 2.5, "proposto", "Serviço de decisão replicado",
         L("réplicas sem estado, por partição;", "decisão por grupo de controle;", "inferência e verificação normativa",
           "(mesma base de regras)"))
    comp(ax, 5.35, 6.85, 3.2, 1.4, "proposto", "Estado compartilhado", L("Redis: último comando,", "ocorrências, réguas"))
    comp(ax, 8.85, 6.85, 3.8, 1.4, "proposto", "Previsão em lote", L("por trecho, a cada 15 min;", "modelos versionados (MLflow)"))
    comp(ax, 5.35, 4.95, 3.2, 1.45, "proposto", "Cadastro e classes", L("PostgreSQL gerenciado,", "com réplica"))
    comp(ax, 8.85, 4.95, 3.8, 1.45, "proposto", "Eventos, decisões, telemetria", L("série temporal (TimescaleDB),", "retenção"))
    comp(ax, 0.45, 2.6, 4.6, 1.65, "proposto", "Adaptador de telegestão", L("comando idempotente por", "identificador da decisão; por grupo"))
    comp(ax, 5.35, 2.6, 3.2, 1.65, "proposto", "Segredos", L("cofre (HashiCorp Vault", "ou equivalente)"))
    comp(ax, 8.85, 2.6, 3.8, 1.65, "proposto", "Observabilidade", L("OpenTelemetry, Prometheus,", "Grafana"))

    comp(ax, 0.2, 0.15, 5.6, 1.45, "externo", "Central de telegestão e controladores",
         L("da concessionária (contratados); agenda", "residente na falta de comando"))

    liga(ax, 3.45, 13.1, 3.45, 10.4, "HTTPS/REST", pos=0.1, dx=0.1)
    liga(ax, 4.05, 9.6, 4.35, 9.6)
    liga(ax, 4.7, 8.85, 4.7, 8.25, "consome", dx=0.1)
    liga(ax, 10.6, 13.1, 10.6, 10.4, "OIDC", pos=0.1, dx=0.1)
    liga(ax, 5.05, 7.4, 5.35, 7.4)
    liga(ax, 8.85, 7.6, 8.55, 7.6)
    liga(ax, 5.05, 6.05, 5.35, 6.05)
    liga(ax, 2.7, 5.75, 2.7, 4.25, "nível, validade, id", dx=0.1)
    liga(ax, 2.7, 2.6, 2.7, 1.6, "TALQ (REST/JSON)", dx=0.1)
    legenda(ax, 6.4, 1.3, [("proposto", "proposto, não implementado"), ("externo", "externo, existente ou contratado")])
    fig.savefig(saida, bbox_inches="tight", pad_inches=0.08, facecolor="white")


if __name__ == "__main__":
    {"poc": poc, "ref": ref}[sys.argv[1]](sys.argv[2])
