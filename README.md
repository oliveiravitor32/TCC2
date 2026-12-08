# Integração de sistemas de monitoramento urbano e telegestão da iluminação pública

**Uma prova de conceito para o município de São Paulo**

Trabalho de Conclusão de Curso (Bacharelado em Ciência da Computação, Universidade Paulista – UNIP, 2026) de **[Vitor Oliveira dos Santos](https://github.com/oliveiravitor32)**, **[Lucas de Araujo Vergara](https://github.com/LucasAVerg)** e **[Bruno Bonavigo Dacal](https://github.com/Bonavigo)**, com orientação do Prof. Me. Marco Antonio Gomes.

Este repositório reúne o código do protótipo, os protocolos de avaliação e os arquivos de resultado citados no **Apêndice B** do TCC (Quadro 47). As referências a seções, quadros e tabelas abaixo seguem a versão final do texto, entregue em dezembro de 2026, já com as correções pedidas pela banca.

---

## Sumário

1. [O que é o projeto](#1-o-que-é-o-projeto)
2. [Como funciona](#2-como-funciona)
3. [Fotos do protótipo e do painel](#3-fotos-do-protótipo-e-do-painel)
4. [Principais resultados](#4-principais-resultados)
5. [Dados usados](#5-dados-usados)
6. [Tecnologias](#6-tecnologias)
7. [O que tem em cada pasta](#7-o-que-tem-em-cada-pasta)
8. [Como o projeto foi desenvolvido](#8-como-o-projeto-foi-desenvolvido)
9. [Como reproduzir os resultados](#9-como-reproduzir-os-resultados)
10. [Limites do trabalho](#10-limites-do-trabalho)
11. [Contribuidores](#11-contribuidores)

---

## 1. O que é o projeto

São Paulo já dispõe de **câmeras que observam o uso das vias** e já contratou **luminárias de intensidade regulável a distância** (telegestão), mas os dois sistemas não se comunicam.

Este trabalho propõe e demonstra, como **prova de conceito**, a camada que os ligaria, para a iluminação de vias de pedestres: um serviço em nuvem recebe o volume de pessoas e as ocorrências de cada trecho de via, decide o nível de luz de cada ponto de luz e **nunca** deixa esse nível ficar abaixo do mínimo da norma brasileira de iluminação pública, a **ABNT NBR 5101**.

Na prática:
- via com movimento ou com ocorrência registrada → **classe da via** (no recorte, P3, 10 lux);
- via vazia de madrugada → a luz **desce devagar**, no máximo 10 % do pleno por minuto, até a classe mínima admitida (P5, 5 lux);
- poste sem comando válido → ele **volta sozinho ao pleno** quando a validade do último comando vence (failsafe).

O protótipo foi demonstrado num **nó físico de bancada** (um ESP32 que controla uma fita de LED e mede a luz com um sensor) e em pontos de luz simulados, sobre o cadastro real de trechos e postes do **Jardim Helena**, em São Paulo.

> **O que este trabalho não é:** não houve integração com os sistemas do município. Os dados urbanos foram **emulados** (sintéticos ou de outras cidades), e a viabilidade em campo depende de a plataforma publicar os dados na interface especificada e de a telegestão aceitar os comandos (TCC 7.11). Os resultados de bancada não se extrapolam ao parque.

---

## 2. Como funciona

![Arquitetura do sistema](Docs/Figuras/figura1_arquitetura.png)

O caminho de uma decisão:

1. **A plataforma publica um evento.** É o volume de pessoas no trecho (média de 5 min, válida por 15 min) ou uma ocorrência (segurança, trânsito ou encerrada). A publicação chega por uma interface REST (`POST /eventos`), item a item ou em pacote.
2. **A previsão estima o movimento da próxima hora.** O modelo é um XGBoost treinado com contagens reais de pedestres de Zurique, em blocos de 15 min (`xgboost-zurique-15min-v1`).
3. **As regras decidem o nível.** São 7 regras de inferência nebulosa do tipo Mamdani (base `v6-zurique`), legíveis, por exemplo: *"movimentação observada baixa e prevista baixa, sem ocorrência → classe mínima"*. Toda regra que desce de classe exige ausência de ocorrência.
4. **A camada de verificação normativa confere a decisão.** Ela impõe o piso da classe mínima, lido do banco, antes de qualquer comando. Essa camada está **sempre** no caminho: nenhuma decisão chega ao poste sem passar por ela.
5. **O comando segue para o poste** por MQTT, com TLS e credencial por dispositivo, levando o nível, o piso, a taxa máxima de descida e a validade.
6. **O poste aplica a luz.** Ele desce no máximo 0,1 do pleno por minuto, em passos de 5 s, e devolve a luz medida e o estado em que estava quando o comando chegou (telemetria).
7. **Tudo fica gravado no banco** — nível pretendido, nível emitido, restrição aplicada, versão das regras e ativações — e aparece no painel, com a explicação regra a regra.

Postes que enxergam os mesmos trechos de rua formam um **grupo de controle** e recebem a mesma decisão, calculada uma vez só.

![Implantação da prova de conceito](Docs/Figuras/figura_implantacao_poc.png)

---

## 3. Fotos do protótipo e do painel

### Nó de bancada (montado pelos autores)

| Visão geral | Por dentro da caixa | Vista de trás |
|---|---|---|
| ![Nó montado](Docs/Fotos/marcadas/Hardware_Visao_panoramica_marcada.jpg) | ![Interior](Docs/Fotos/marcadas/Hardware_Visao_de_cima_da_caixa_marcada.jpg) | ![Traseira](Docs/Fotos/marcadas/Hardware_Visao_panoramica_de_tras_da_caixa_marcada.jpg) |

O nó tem:
- um ESP32 DevKit;
- um sensor de luz BH1750 (modo de alta resolução 2);
- um módulo MOSFET D4184, com PWM de 5 kHz e 12 bits;
- um segmento de 6 cm de fita de LED branca de 12 V.

A fita e o sensor ficam dentro de uma caixa fechada, frente a frente, para que a luz ambiente não interfira. A conversão de nível em ciclo de trabalho usa uma tabela de calibração **medida**, gravada no banco e na memória do ESP32.

### Painel de acompanhamento

A decisão rastreada no Quadro 38 do TCC, como o painel a apresenta (campanha de 05/12/2026):

![Decisão explicada no painel](Codigo/bancada/resultados/painel_decisao_601fa1c9_BANCADA-01.png)

| Monitoramento | Consumo estimado | Registro de decisões |
|---|---|---|
| ![Painel monitoramento](Docs/Fotos/painel_monitoramento.jpg) | ![Consumo](Docs/Fotos/painel_consumo.jpg) | ![Registro](Docs/Fotos/painel_registro.jpg) |

O mapa do bairro do painel mostra **postes simulados** com volumes **inventados** por um gerador de demonstração. Esses dados servem só para mostrar o painel e **nunca** entram nos resultados.

---

## 4. Principais resultados

Os números abaixo estão no **Capítulo 5** do TCC; a discussão, no Capítulo 6. A seção 9 deste README mostra como obter cada um.

### Segurança normativa (TCC 5.4)

| O que foi medido | Resultado |
|---|---|
| Passos de 5 s verificados (suíte de 9 cenários em 4 modos + avaliação dos componentes de IA) | **667.200** |
| Violações do piso da norma ou da taxa de descida | **zero** |

### Bancada (nó físico)

| O que foi medido | Resultado | Seção |
|---|---|---|
| Latência do evento até a telemetria do nó, 30 repetições (10/10/2026) | **1,03 s a 1,47 s** (mediana 1,25 s; limite do RNF03: 180 s) | 5.5 |
| Failsafe: serviço de decisão interrompido com o nó no piso | nó no pleno no vencimento da validade; sensor confirmou 2,3 s depois | 5.5 |
| Diagnóstico: falha total (5 vezes) e perda de controle (3 vezes), 06/12/2026 | todos os alertas abertos e encerrados pelos critérios fixados antes | 5.5 |
| Casos de teste de bancada CT15 a CT20 | **todos satisfeitos** | 5.6 |
| Campanha de falhas CT21 a CT26 (dados suspensos, rede caída, controlador sem energia, sensor desligado, dados inconsistentes, comando forjado), 05/12/2026 | **todos satisfeitos**; em nenhuma situação a luz ficou abaixo do nível decidido, exceto com o controlador sem energia (a fita apaga) | 5.11 |

### Software

| O que foi medido | Resultado | Seção |
|---|---|---|
| Testes automatizados (casos CT01 a CT14 e CT32), reexecutados em 05/12/2026 | **304 aprovados** | 5.6 |
| Teste de carga (CT31): 87.600 itens publicados, até 500 por segundo | todos aceitos, sem erro; a 170 itens/s, dado na decisão em até 1,11 s (percentil 95) | 5.6 |
| Decisões reexecutadas a partir do banco (CT33): 842 do ambiente implantado e 648 da suíte | **todas coincidiram** com as gravadas | 5.6 |
| Regra alterada (CT34) | versão nova registrada e usada sem mudar o código | 5.6 |

O teste de carga também mostrou um limite: o serviço de decisão processou de 36 a 47 decisões por segundo e não esvaziou a fila de avisos. O dado novo chegou à decisão mesmo assim, mas o trabalho redundante cresce sob carga sustentada (TCC 5.6 e 7.10).

### Energia estimada e luz adequada (TCC 5.7 a 5.9)

A energia é **estimada** numa luminária de referência de 40 W (e de 440 W), a partir da trajetória do nível, **sem medição elétrica**.

| Regime | Energia na suíte (40 W) | Aderência ao envelope esperado |
|---|---|---|
| Fluxo pleno a noite toda | 746,7 Wh (base) | 58,0 % |
| Horário fixo (reduz das 0 h às 5 h) | 530,0 Wh | 72,2 % |
| **Adaptativo (este projeto)** | **565,3 Wh** | **98,2 %** |

- **Redução estimada** do consumo ante o fluxo pleno: **24,3 %** na suíte de cenários e **37,6 %** em oito noites reais de contagem de Zurique.
- Ante o horário fixo, o regime adaptativo consumiu **6,7 % a mais** na suíte e **21,4 % a menos** nas noites reais.
- A diferença para o horário fixo foi mais de **luz** do que de energia: o horário fixo deixou a via 2 lux ou mais abaixo do nível pedido em 343 min da suíte e em 85 min das noites reais; o adaptativo, em nenhum (déficit médio de 0,8 lux).
- O trabalho **não** afirma economia anual, de parque ou em reais.

### Previsão (TCC 5.3 e 5.9, Zurique, ano de teste 2019)

| Modelo | Erro absoluto médio | Acerto da faixa à noite |
|---|---|---|
| **XGBoost** | **0,042** | **91,4 %** |
| Floresta aleatória | 0,043 | 91,2 % |
| Regressão linear | 0,063 | 87,4 % |
| Mesmo horário na semana anterior | 0,071 | 87,2 % |
| Média sazonal | 0,069 | 84,3 % |
| Persistência | 0,076 | — |

Pela regra fixada antes do treino, o XGBoost superou a floresta aleatória (erro 3,0 % menor, melhor em 11 de 12 pontos), mas as duas são equivalentes no acerto da faixa, que é o que as regras leem.

### Hipóteses (TCC 6.1 e 7.5)

| Hipótese | Resultado |
|---|---|
| H1: a inferência sobre variáveis urbanas produz decisões mais aderentes ao envelope que o fluxo pleno e o horário fixo | **parcialmente sustentada** (cenários emulados, envelope definido pelos autores, e uma tabela com as mesmas regras alcança o mesmo) |
| H2: a camada de verificação impede qualquer violação da NBR 5101 | **sustentada** no ambiente avaliado (simulação e bancada); não comprovada para a operação real |
| H3: antecipar pela previsão reduz o tempo em transição | **não sustentada** (27,9 % com previsão × 23,3 % reativo nas noites reais) |

### O que aprendemos sobre os componentes de IA (resultados negativos, declarados no texto)

- A **previsão** só se distinguiu das referências simples com série de **15 min**. Com os mesmos dados somados por hora, uma referência simples a substitui (Tabela 6).
- A **inferência nebulosa** foi igualada por uma **tabela em degraus** com as mesmas regras. O valor do sistema está nas regras e na verificação normativa, não na pertinência parcial.
- O papel medido da previsão foi o de **segunda evidência** contra a falha de contagem, e não o de antecipação.

---

## 5. Dados usados

| Dado | Tipo (TCC 3.2.1) | Origem | Para quê | No repositório? |
|---|---|---|---|---|
| Contagem de pedestres de **Zurique**, a cada 15 min | De outra localidade | Portal de dados abertos de Zurique, baixada em 30/09/2026 | Treino e avaliação da previsão, faixas de movimentação e noites reais da avaliação | Não (cerca de 60 MB). Baixar pelo comando da seção 9.2 |
| Contagem de pedestres de **Melbourne**, por hora | De outra localidade | Portal de dados abertos de Melbourne, extraída em 23/09/2026 | Versões anteriores da previsão e comparação que motivou a troca de série | Não. Baixar por `python -m modelo.baixar_dados` |
| Cadastro de **trechos de via e postes** do Jardim Helena | Real, de fonte oficial | GeoSampa (Prefeitura de São Paulo) | Associar cada poste aos trechos que ilumina (até 25 m) | Sim, em `Codigo/cadastro/` e `Codigo/db/seed_cadastro.sql` |
| Classes de iluminação P3 a P6 | Real, de fonte oficial (documental) | ABNT NBR 5101:2024 | Piso e taxa da camada de verificação | Sim, em `Codigo/db/seed.sql` |
| Medições do nó de bancada | Coletado pelo protótipo | Sessões de 10/10, 22/11, 05/12 e 06/12/2026 | Calibração, latência, failsafe, diagnóstico, falhas e energia da bancada | Sim, em `Codigo/bancada/resultados/` |
| Suíte de cenários e cenários de falha e de ruído | Sintético | Gerados pelos autores, com sementes fixas | Invariante de segurança, aderência, energia e hipóteses | Sim, em `Codigo/cenarios/` |

O catálogo completo das fontes está no **Apêndice H** do TCC.

**Nenhum dado pessoal** é usado ou guardado: não há imagem, áudio nem identificação de pessoas, só contagens agregadas por trecho (RNF08).

---

## 6. Tecnologias

| Parte | Tecnologia |
|---|---|
| Interface de eventos (entrada dos dados urbanos) | Python + FastAPI |
| Previsão | XGBoost (Chen e Guestrin, 2016) |
| Regras de decisão | scikit-fuzzy (inferência Mamdani) |
| Verificação normativa | módulo próprio em Python, que lê os limites da tabela `classe_iluminacao` |
| Mensageria | MQTT com TLS e credencial por dispositivo (Mosquitto); o nó usa MQTT 3.1.1 |
| Banco de dados | PostgreSQL 16 |
| Painel | Vite + React + Tailwind 4 + lucide-react + Leaflet, publicado na Vercel |
| Firmware do nó | C++/Arduino no ESP32 (core esp32 3.3.x) |
| Implantação | Docker Compose numa máquina virtual da Oracle Cloud (camada gratuita), com Caddy e DuckDNS |
| Testes | pytest |

**Onde está o código do broker?** Não há código próprio: o broker é o Mosquitto pronto (imagem `eclipse-mosquitto:2`). O que é dos autores é a configuração de segurança, em `Codigo/deploy/broker/` (porta 8883 só com TLS e senha; lista de controle de acesso em que cada nó só lê e publica os próprios tópicos). Senhas e certificados ficam só na máquina virtual, fora do git. Quem grava a telemetria no banco é o serviço de decisão, que assina `iluminacao/+/telemetria` (`decisao/servico.py`).

---

## 7. O que tem em cada pasta

```
TCC2/
├── README.md                     ← este arquivo
├── Docs/
│   ├── Fotos/                    ← fotos do nó e capturas do painel
│   ├── Figuras/                  ← diagramas (gerados por Codigo/figuras)
│   ├── Entregavel2/              ← Guia do Usuário e Manual de Operação
│   └── Pre-projeto/, TCC-Desenvolvimento/  ← versões anteriores do trabalho
├── CORRECOES_BANCA/              ← devolutiva da banca, decisões e carta de resposta
└── Codigo/
    ├── api_eventos/   ← interface REST: recebe volumes e ocorrências; expõe trechos, decisões, telemetria, alertas e explicações
    ├── decisao/       ← previsão, inferência, verificação, ciclo, grupos, diagnóstico e energia
    │   └── regras/    ← bases de regras versionadas (.toml); a vigente é a v6-zurique
    ├── modelo/        ← download dos dados, treino do XGBoost, protocolos e resultados (resultados/*.json)
    ├── cenarios/      ← suíte de cenários (suite/*.json), executor e avaliação dos componentes de IA
    ├── bancada/       ← calibração, conferência, ensaios e sessões do nó físico (resultados/)
    ├── firmware/no/   ← código do ESP32 (no.ino) e tabela de calibração
    ├── simulador/     ← nó simulado, frota do bairro e gerador de volumes de demonstração
    ├── cadastro/      ← recorte do GeoSampa e associação poste ↔ trecho
    ├── db/            ← schema.sql, cargas iniciais (seed) e migrações
    ├── carga/         ← teste de carga (CT31): protocolo, executor e resultados
    ├── auditoria/     ← reconstituição das decisões e alteração de regra (CT33 e CT34)
    ├── tests/         ← testes automatizados e relatório por caso de teste
    ├── broker/        ← configuração do Mosquitto local
    ├── painel/        ← painel web (React)
    ├── deploy/        ← roteiro e arquivos da implantação na máquina virtual
    ├── figuras/       ← scripts que desenham os diagramas do TCC
    ├── custo/         ← estimativa de custo da arquitetura em escala (Apêndice D)
    ├── DIVERGENCIAS_TCC.txt   ← diário das decisões técnicas, numeradas e datadas
    ├── docker-compose.yml     ← banco e broker para rodar localmente
    └── docker-compose.prod.yml ← implantação na máquina virtual
```

---

## 8. Como o projeto foi desenvolvido

O desenvolvimento foi **iterativo e incremental**: a cada rodada, uma parte da especificação virava código, era testada e voltava para o texto. O histórico do git registra a ordem real das atividades, e o cronograma está no Apêndice G do TCC.

Divisão por área de responsabilidade:
- **Vitor:** nó, firmware, comunicação segura, nuvem e banco.
- **Lucas:** módulo de inteligência (previsão, regras, métricas).
- **Bruno:** requisitos, normas, dados urbanos e operação (painel e alertas).

**Uso de IA generativa.** De 13/09/2026 a 09/12/2026, o trabalho usou o **Claude Opus 5 e o Claude Opus 5.5 (Anthropic)**, pelo aplicativo Claude e pela ferramenta Claude Code, em **programação em par** com papéis fixos:
- **A IA foi a executora:** escreveu código, scripts, protocolos e versões de texto.
- **Os autores foram os navegadores:**
  - definiram o problema, os requisitos e a arquitetura;
  - aprovaram cada critério **antes** de rodar cada experimento;
  - conferiram cada saída contra o protótipo, os dados e as fontes;
  - rejeitaram ou corrigiram o que não se sustentava.

Práticas que mantiveram o trabalho dos autores:
- **Protocolo antes do resultado.** Cada experimento tem um `PROTOCOLO_*.md` registrado no repositório **antes** da execução; o histórico do git permite comparar a data do protocolo com a do resultado (Apêndice B).
- **Lista de revisão.** Tudo o que a IA propôs como critério, interpretação, conclusão ou fonte entrou numa lista de revisão, e só os autores marcaram como conferido.
- **Fontes conferidas.** Cada fonte citada foi conferida contra o trecho que o texto usa.
- **Resultado ruim também é publicado.** H3 não sustentada, previsão substituível com dados por hora e inferência nebulosa igualada por tabela estão declaradas no texto.
- **Declaração completa.** O Apêndice A do TCC (Quadro 46) diz, por seção, o que a IA gerou e quanto os autores conferiram, alteraram ou refizeram.

---

## 9. Como reproduzir os resultados

Os comandos abaixo correspondem ao **Quadro 47 (Apêndice B)** do TCC, que lista o programa, os dados, o comando e o arquivo de resultado de cada número. Os sorteios e os treinos usam sementes fixas.

### 9.1 Preparar o ambiente (uma vez)

Você precisa de:
- **Python 3.11 ou mais novo** (o projeto foi rodado com 3.12);
- **Docker Desktop**;
- **Git**;
- **Node.js**, só se quiser rodar o painel.

```bash
git clone https://github.com/oliveiravitor32/TCC2.git
cd TCC2/Codigo
python -m venv .venv
```

Ative o ambiente (Windows, Git Bash):

```bash
source .venv/Scripts/activate
```

No Linux ou no macOS:

```bash
source .venv/bin/activate
```

Instale as dependências (o `matplotlib` só é usado para desenhar as figuras):

```bash
pip install -r requirements-dev.txt matplotlib
```

**Todos os comandos a seguir rodam dentro da pasta `Codigo`, com o ambiente ativado.**

### 9.2 Baixar os dados

**Zurique (série principal, cerca de 60 MB):**

```bash
curl -L -o modelo/dados/zurique_pedestres_15min.parquet "https://data.stadt-zuerich.ch/dataset/ted_taz_verkehrszaehlungen_werte_fussgaenger_velo/download/verkehrszaehlungen_werte_fussgaenger_velo_alle_jahre.parquet"
```

O portal de Zurique **atualiza esse arquivo**. A cópia usada no TCC tem o resumo SHA-256 `34a41dceb3a145fae5ae2b52d63bc91f540c761161e231dbf1d95bd60f04c42d`, registrado em `modelo/dados/zurique_extracao.json`. Confira o seu arquivo com:

```bash
sha256sum modelo/dados/zurique_pedestres_15min.parquet
```

Se o resumo for diferente, o arquivo é mais novo, e os números podem mudar um pouco.

**Melbourne (série anterior, por hora):**

```bash
python -m modelo.baixar_dados
```

O portal de Melbourne também cresce com o tempo; a extração do TCC é de 23/09/2026 (`modelo/dados/extracao.json`).

### 9.3 Previsão (TCC 3.3, 5.3 e Tabela 6)

Estes comandos **não precisam do banco**.

| Resultado | Comando | Onde sai |
|---|---|---|
| Erro do XGBoost × floresta aleatória × regressão linear × referências (Zurique) e tercis | `python -m modelo.treinar_zurique` | `modelo/resultados/metricas_zurique.json` |
| Comparação de modelos em Melbourne | `python -m modelo.comparar_modelos` | `modelo/resultados/comparacao_modelos.json` |
| Sensibilidade da régua ao percentil | `python -m modelo.sensibilidade_percentil` | `modelo/resultados/sensibilidade_percentil.json` |
| Impacto da cidade de origem nas faixas de movimentação | `python -m modelo.impacto_localidade` | `modelo/resultados/impacto_localidade.json` |
| Conferência do teto de árvores | `python -m modelo.conferencia_teto_arvores` | `modelo/resultados/conferencia_teto_arvores.json` |
| Tabela 6: 15 min × 1 hora, e conferências posteriores | `python -m modelo.experimento_zurique` e depois `python -m modelo.conferencia_zurique` | `modelo/resultados/` |

### 9.4 Suíte de cenários e avaliação da IA (TCC 5.4, 5.7 a 5.10 e Tabelas 4 e 5)

Esta parte **precisa do banco**. Suba o banco e o broker; na primeira vez, o comando cria as tabelas e carrega as classes da norma e o cadastro do Jardim Helena.

```bash
docker compose up -d
```

**Suíte principal** — modo em operação, sem previsão (H3) e com a tabela em degraus no lugar do Mamdani:

```bash
python -m cenarios.executar --serie
```

```bash
python -m cenarios.executar --serie --reativo
```

```bash
python -m cenarios.executar --serie --degraus
```

Aderência ao envelope dos três regimes (adaptativo, pleno e horário fixo):

```bash
python -m cenarios.aderencia_regimes
```

**Noites reais e falha de contagem (Tabela 5).** Rode as execuções nos modos descritos em `cenarios/avaliacao_ia/PROTOCOLO.md` e depois a análise:

```bash
python -m cenarios.executar --pasta avaliacao_ia/zurique --serie
```

```bash
python -m cenarios.executar --pasta avaliacao_ia/camera --serie
```

```bash
python -m cenarios.avaliacao_ia.analisar
```

Déficit de luz em relação ao nível pedido:

```bash
python -m cenarios.avaliacao_ia.deficit
```

**Substitutos simples (média sazonal no lugar do XGBoost; ruído nos tercis):**

```bash
python -m cenarios.executar --pasta avaliacao_ia/zurique --serie --previsao media-sazonal
```

```bash
python -m cenarios.executar --pasta avaliacao_ia/camera --serie --previsao media-sazonal
```

```bash
python -m cenarios.executar --pasta avaliacao_ia/ruido --serie
```

```bash
python -m cenarios.executar --pasta avaliacao_ia/ruido --serie --degraus
```

```bash
python -m cenarios.avaliacao_ia.analisar_substitutos
```

**Mudanças perceptíveis de nível (Mamdani × tabela × tabela com histerese):**

```bash
python -m cenarios.executar --pasta avaliacao_ia/suavidade --serie
```

```bash
python -m cenarios.executar --pasta avaliacao_ia/suavidade --serie --degraus
```

```bash
python -m cenarios.executar --pasta avaliacao_ia/suavidade --serie --degraus --histerese 0.05
```

```bash
python -m cenarios.avaliacao_ia.analisar_suavidade
```

**Inferência por condição (TCC 5.10) e conferência da H3 sobre os registros:**

```bash
python -m cenarios.testes_inferencia_condicao
```

```bash
python -m cenarios.conferencia_h3_verificacao
```

Os relatórios saem em `cenarios/resultados/`. Os modos exatos de cada experimento estão nos protocolos de `cenarios/avaliacao_ia/` (`PROTOCOLO.md`, `PROTOCOLO_SUBSTITUTOS.md` e `PROTOCOLO_SUAVIDADE.md`).

### 9.5 Testes automatizados, carga e reconstituição (TCC 5.6 e Apêndice I)

Com o banco ligado, o relatório por caso de teste (CT01 a CT14 e CT32):

```bash
python tests/relatorio_casos.py
```

Esperado: **304 testes aprovados** (execução de 05/12/2026, em `tests/resultados/casos_de_teste_20261205_234042.json`). Sem o banco, o `pytest` coleta só os 147 testes que não dependem dele.

Teste de carga (CT31), num banco separado com os postes simulados, pelo protocolo `carga/PROTOCOLO_CARGA.md`:

```bash
python -m carga.executar
```

Reconstituição das decisões e alteração de uma regra (CT33 e CT34), pelo protocolo `auditoria/PROTOCOLO_CT33_CT34.md`:

```bash
python -m auditoria.reexecutar_b
```

```bash
python -m auditoria.regra_alterada
```

Os resultados guardados estão em `carga/resultados/` e `auditoria/resultados/`.

### 9.6 Rodar o sistema completo localmente (com nó simulado)

O script abaixo sobe o banco, o broker, a API, o serviço de decisão, um nó simulado e o painel:

```bash
./subir.sh
```

Na primeira vez, para o painel funcionar, instale as dependências dele:

```bash
cd painel && npm install && cd ..
```

Publique um evento de teste, por exemplo uma média de 0,2 pessoa no trecho nos últimos 5 min (as outras opções estão no início do script):

```bash
./evento.sh volume 0.2
```

Para encerrar tudo:

```bash
./parar.sh
```

Com o sistema no ar:
- a API responde em `http://localhost:8000/docs`;
- o painel abre no endereço que o Vite mostrar no terminal.

### 9.7 Bancada com o nó físico (TCC 3.5, 5.1, 5.5, 5.6, 5.8 e 5.11)

Esta parte **exige o hardware** (ESP32, BH1750, módulo MOSFET D4184 e fita de LED de 12 V, ligados como em `firmware/no/no.ino`) e o ambiente implantado. O passo a passo está em [`Codigo/deploy/ROTEIRO.md`](Codigo/deploy/ROTEIRO.md) e nos roteiros de `Codigo/bancada/` ([CT15 a CT20](Codigo/bancada/ROTEIRO_SESSAO_CT15_CT20.md), [diagnóstico](Codigo/bancada/ROTEIRO_DIAGNOSTICO.md) e [falhas](Codigo/bancada/ROTEIRO_FALHAS.md)).

1. Grave o firmware pela Arduino IDE: placa "DOIT ESP32 DEVKIT V1", core esp32 3.3.x. Antes, copie `segredos.exemplo.h` para `segredos.h` e preencha seu Wi-Fi e sua credencial.
2. Faça a calibração:

   ```bash
   python -m bancada.calibrar teto
   ```

   ```bash
   python -m bancada.calibrar completa --vm --comprimento-cm 6
   ```

3. Antes de cada sessão, confira a calibração (cerca de 1 min; se reprovar, o programa recalibra e grava a tabela no ESP32):

   ```bash
   python -m bancada.conferir --vm
   ```

4. Ensaios:
   - estabilização e incerteza das leituras:

     ```bash
     python -m bancada.ensaio_aquecimento
     ```

     ```bash
     python -m bancada.incerteza
     ```

   - casos CT15 a CT20 (latência, piso e failsafe, credencial, alertas):

     ```bash
     python -m bancada.sessao_ct latencia
     ```

     ```bash
     python -m bancada.sessao_ct piso
     ```

     ```bash
     python -m bancada.sessao_ct credencial
     ```

     ```bash
     python -m bancada.sessao_ct alertas
     ```

   - diagnóstico (falha total e perda de controle):

     ```bash
     python -m bancada.sessao_diagnostico todas
     ```

   - fluxo completo e situações de falha (CT21 a CT26):

     ```bash
     python -m bancada.sessao_falhas todas
     ```

   - estado do nó antes do comando:

     ```bash
     python -m bancada.teste_estado_antes
     ```

**Sem o hardware**, dá para conferir os números pelos registros brutos versionados em `bancada/resultados/`: `ct*_20261010*` (CT15 a CT20), `sessao_113.json` a `sessao_124.json` (calibrações), `diagnostico_*_20261206_*`, `falhas_*_20261205_*`, `aquecimento_20261206_*.csv`, `incerteza_20261207_191617.json` e `energia_bancada_rampa_20261010.json`.

### 9.8 Figuras e custo

Desenhar os diagramas (arquitetura, sequência, banco e casos de uso):

```bash
python figuras/figura1_arquitetura.py ../Docs/Figuras/figura1_arquitetura.png
```

Os outros usam o mesmo formato: `figura2_sequencia.py`, `figura3_er.py` e `figura_casos_uso.py`. Os diagramas de implantação UML:

```bash
python figuras/figura_implantacao_uml.py poc ../Docs/Figuras/figura_implantacao_poc.png
```

```bash
python figuras/figura_implantacao_uml.py ref ../Docs/Figuras/figura_implantacao_referencia.png
```

Estimativa de custo da arquitetura de referência na AWS (Apêndice D):

```bash
python -m custo.estimativa_aws
```

---

## 10. Limites do trabalho

O TCC declara estes limites em 6.3 e de 7.8 a 7.11:

- **Prova de conceito.** Há um único nó físico, em escala reduzida e em bancada, ligado por Wi-Fi; os demais pontos de luz são simulados. **Não houve teste em via pública** nem integração com a plataforma de monitoramento ou com a telegestão da concessionária.
- **Dados.** Nenhum resultado vem de movimentação medida em São Paulo. A previsão e as faixas de movimentação vêm de contagens de pedestres de Zurique e de Melbourne, que contam passagens, e não a ocupação que a interface especifica. Para uso real, teriam de ser recalculadas com dados do município.
- **Energia e luz.** O consumo é **estimado**, não medido eletricamente, e a medição da bancada não é verificação fotométrica normativa: ela mostra a correspondência entre o nível decidido e o entregue, sem exatidão absoluta em lux.
- **Critérios dos autores.** Onde a norma não fixa valores, o envelope esperado e os tercis das faixas de movimentação são critério dos autores.
- **Infraestrutura.** Sem alimentação no controlador, a luminária de bancada apaga, e o failsafe não age. Atualização remota de firmware e troca de credenciais em escala não foram implementadas. Os serviços rodam numa única máquina virtual, e, no teste de carga, o serviço de decisão não acompanhou o ritmo das publicações.
- **Implantação real.** Dependeria de a plataforma publicar os dados na interface especificada, de a telegestão aceitar comando externo com rampa e validade no controlador, de acordo com os órgãos responsáveis e de tratamento jurídico de proteção de dados (TCC 7.11).

---

## 11. Contribuidores

<table>
  <tr>
    <td align="center" width="160">
      <a href="https://github.com/oliveiravitor32">
        <img src="https://github.com/oliveiravitor32.png?size=240" width="120" height="120" alt="Vitor Oliveira dos Santos"><br>
        <sub><b>Vitor Santos</b></sub>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/LucasAVerg">
        <img src="https://github.com/LucasAVerg.png?size=240" width="120" height="120" alt="Lucas de Araujo Vergara"><br>
        <sub><b>Lucas Vergara</b></sub>
      </a>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/Bonavigo">
        <img src="https://github.com/Bonavigo.png?size=240" width="120" height="120" alt="Bruno Bonavigo Dacal"><br>
        <sub><b>Bruno Dacal</b></sub>
      </a>
    </td>
  </tr>
</table>
