# Checkup da v107 contra os itens 1 a 10 da devolutiva

Data: 07/12/2026. Fonte do texto: `CORRECOES_BANCA/tcc_v107/` (parágrafos `[n]`). Leitura do pedido ao pé da letra, nos termos da devolutiva (`DEVOLUTIVA.md`), conferindo a matriz e os parágrafos dos itens 1 a 10 do `REBUTTAL.md`. Decisões registradas (DECISOES.md, PENDENTES_v107.md) não foram reabertas; onde uma delas causa problema, ela é citada.

Números conferidos nos arquivos de resultado, sem divergência: tercis 0,0693/0,2946 e erro 0,042 (`modelo/resultados/metricas_zurique.json`); 10,94 %, 62,35 % → 68,31 % (`impacto_localidade.json`); 1.168.268 e 404.211 linhas (idem `metricas_zurique.json`); aderência 98,2 / 58,0 / 72,2 % e 9 cenários, 13.440 passos (`cenarios/resultados/suite_aderencia_regimes.json`); 62,4 % e 78,6 % (= 37,6 % e 21,4 % menos) nas noites reais (`avaliacao_ia_metricas.json`); 565,3/746,7 Wh = 75,7 % (Tabela 4); 613.440 + 53.760 = 667.200; 81 pares e 19 postes em três ou mais trechos (Quadro 34); latência 2,63 s e decisão `601fa1c9` (`bancada/resultados/falhas_fluxo_20261205_132840.json`); 842 decisões do CT33 (`auditoria/resultados/ct33b_20261205_225224.json`).

Legenda da situação: **atendido**, **parcial**, **não atendido**. Severidade dos achados: **A** defeito real; **B** ponto que um avaliador hostil exploraria; **C** questão de gosto.

---

## Item 1 — Origem, procedência e representatividade dos dados

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 1.1 | Identificar todas as fontes | 3.2.1 Quadro 4 [451]; Apêndice H, Quadro 50 [1276] (9 conjuntos) | parcial | Faltam os dados de entrada do teste de carga (CT31, 87.600 itens) e das publicações dos ensaios de bancada (CT17, CT21–CT26) — D1-04 |
| 1.2 | Instituição responsável | Quadro 50, linha "Instituição" de cada conjunto | atendido | "Stadt Zürich, Tiefbauamt"; "City of Melbourne Open Data Team" |
| 1.3 | Abrangência geográfica | Quadro 50, "Abrangência geográfica" | atendido | "Zurique, Suíça; 14 pontos de contagem retidos" |
| 1.4 | Período de coleta | Quadro 50, "Período de referência" | atendido | "Arquivo de 02/12/2009 a 06/06/2026; empregada a janela de 2016 a 2019" |
| 1.5 | Quantidade de registros | Quadro 50, "Quantidade de registros" | atendido | "15.508.605 registros no arquivo; 5.243.407 na janela" (confere com `metricas_zurique.json`) |
| 1.6 | Variáveis disponíveis | Quadro 50, "Variáveis utilizadas" | atendido | O pedido é "variáveis disponíveis"; o catálogo dá as utilizadas e diz o que não se usa ("os campos de ciclistas não são empregados") — suficiente |
| 1.7 | Metodologia de coleta original | Quadro 50, "Metodologia de coleta original" | atendido | Zurique: "sensor de radiação infravermelha passiva"; Melbourne: "a página do conjunto não descreve a tecnologia" (declarado) |
| 1.8 | Unidades de medida | Quadro 50, "Unidades de medida" | atendido | "Pedestres por intervalo de 15 min, em cada sentido" |
| 1.9 | Critérios de seleção e tratamento | Quadro 50; 3.3 [468]; Quadro 5 | atendido | "pontos com ao menos 730 dias de registro e cobertura de 95 % ou mais" |
| 1.10 | Avaliar a representatividade em relação a SP | 3.2.4 [459]–[462]; 5.3 [882] | parcial | Avalia grandeza e patamar e mede a sensibilidade à cidade de origem, mas não confronta o contexto urbano (periferia residencial do Jardim Helena × pontos de Zurique, latitude e duração da noite, período pré-pandemia) — D1-10 |
| 1.11 | Limitações de usar dados de outras localidades | 3.2.4 [461]–[462]; 6.3; 7.9 [1078]; Quadro 50 "Limitações" | atendido | "Outra cidade, que não representa São Paulo; contagem de passagens, e não ocupação média" |
| (§ final) | Priorizar dado oficial; justificar fonte alternativa; adaptação | 3.3 [464]; 3.2.4 [459]–[460] | atendido | Busca no portal declarada; três procedimentos de adaptação |
| (§ final) | Não apresentar dado de outra localidade como se fosse de SP | 3.2.4 [462]; 5 [856]; Resumo [103]; Abstract [108] | parcial | No corpo, sempre "Zurique"; no Resumo e no Abstract, "noites reais" sem a cidade, num texto que abre com São Paulo — D1-05 |

**REBUTTAL, item 1.** Matriz e parágrafo verdadeiros nas seções e quadros citados (3.2.1, 3.2.2, 3.2.4, 6.3, Quadros 4 e 50). A frase "em nenhum ponto do texto ela é apresentada como dado de São Paulo" é literalmente verdadeira, mas o Resumo a enfraquece (D1-05).

**Problema novo perto da correção.** 3.2 [438] ainda remete a "série … adotada em 4.6" (D1-03). 3.3 [465] diz que a série "mede o mesmo fenômeno que a classe P … disciplina", formulação mais forte que 3.2.4 [461] ("a grandeza difere") — D1-10.

---

## Item 2 — Catálogo e classificação dos dados

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 2.1 | Nome do conjunto | Quadro 50 | atendido | — |
| 2.2 | Instituição | Quadro 50 | atendido | — |
| 2.3 | Endereço eletrônico | Quadro 50; Apêndice B [1229] | atendido | Conjuntos 4 a 8 dão "Repositório do trabalho, pasta …" sem o endereço; o endereço só está no Apêndice B — C (D1-22) |
| 2.4 | Data de obtenção | Quadro 50 | parcial | Conjuntos 5 e 6 não têm data ("Cenários e envelopes fixados antes da execução"; "Protocolos fixados antes de cada execução"); Conjunto 7 dá "execução de 18/10/2026", mas a reexecução citada em 5.6 [892] é de 05/12/2026 — D1-17 |
| 2.5 | Período de referência | Quadro 50 | atendido | — |
| 2.6 | Abrangência geográfica | Quadro 50 | atendido | — |
| 2.7 | Quantidade de registros | Quadro 50 | atendido | — |
| 2.8 | Variáveis utilizadas | Quadro 50 | atendido | — |
| 2.9 | Finalidade | Quadro 50 | atendido | Conjunto 2 (Zurique) não lista 5.8 (energia nas noites reais), que o Quadro 4 lista — C |
| 2.10 | Licença | Quadro 50 | atendido | CC BY-SA 4.0, CC0, CC BY 4.0 |
| 2.11 | Limitações | Quadro 50 | atendido | — |
| 2.12–2.17 | Seis tipos de dado distinguidos | 3.2.1 [443]–[448]; Quadro 4 | atendido | Definições claras, com o caso de mais de um tipo ([449]) |
| (§ final) | Classificação mantida em Metodologia, Resultados, Análise e Conclusões | 5 [856]; fontes das Tabelas 3 a 6; 6.2 [985]; 7.9 [1078] | parcial | Três inconsistências: Quadro 22 chama de "sintéticos" os volumes da avaliação (D1-02); "nenhum resultado se apoia nos dados simulados" é desmentido pelo CT33 e pelo CT31 (D1-01); Tabelas 1 e 2 e Quadros 38 e 39 sem o tipo na fonte (D1-19) |

**REBUTTAL, item 2.** Diz "os nove conjuntos empregados" (há conjuntos fora do catálogo, D1-04) e "as fontes das tabelas do Capítulo 5 indicam o tipo de dado de cada resultado" (Tabelas 1 e 2 não indicam, D1-19). O restante confere.

---

## Item 3 — Delimitação e proposta de integração

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 3.1 | Sistemas externos considerados | 4.3 Quadro 22 [711], linhas Smart Sampa e telegestão | atendido | "Real; sem acesso, não integrado" |
| 3.2 | Informação efetivamente disponível | Quadro 22, coluna "O que está disponível ou foi feito" | atendido | "interface não publicada" |
| 3.3 | Interfaces implementadas | Quadro 22 (REST, intermediário MQTT) | atendido | — |
| 3.4 | Interfaces emuladas | Quadro 22, "Implementada; emula a plataforma" | atendido | — |
| 3.5 | Dados de fontes reais | Quadro 22 (GeoSampa, contratos, série de outra localidade) | atendido | As medições da bancada (dado real, coletado pelo protótipo) não aparecem no quadro — C |
| 3.6 | Dados simulados | Quadro 22, linha "Volumes e ocorrências por trecho" | parcial | "Sintéticos, na suíte e na avaliação" contradiz o Quadro 4 (noites de Zurique = de outra localidade) — D1-02 |
| 3.7 | Componentes desenvolvidos | Quadro 22 (serviço, banco, painel, nó) | atendido | — |
| 3.8 | Componentes só propostos | Quadro 22, "Adaptador de telegestão e arquitetura de referência — Propostos; não implementados" | atendido | — |
| 3.9 | Condições para implantação real | Quadro 22, última coluna; 7.11 [1082] | atendido | — |
| (§ final) | Reconhecer explicitamente a falta de acesso | 1.1 [283]; 1.4 [303]; 1.4.1 [305]; 4.3 [709] | atendido | "Nenhum sistema do município foi integrado" |
| (§ final) | Evitar afirmações que induzam a ler integração operante | 1.1 [283]; 1.4 [302]; Resumo [103]; Abstract [108] | parcial | "O trabalho constrói essa ligação"; "constrói a camada de decisão que a realiza"; "the layer that connects them" — D1-07 |

**REBUTTAL, item 3.** Seções e quadro corretos. "a frase de 1.1 que podia sugerir integração já feita foi revista": revista, mas [283] ainda abre com "O trabalho constrói essa ligação" (D1-07).

---

## Item 4 — Caracterização como prova de conceito

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 4.1 | No título | Capa [15]; folha de rosto [39] | atendido | "uma prova de conceito para o município de São Paulo" |
| 4.2 | No Resumo e no Abstract | [103]; [108] | atendido | "propõe e demonstra, como prova de conceito (PoC)" |
| 4.3 | Na Introdução | 1.1 [283] | atendido | "a demonstra como prova de conceito, sem integração efetiva" |
| 4.4 | Na delimitação | 1.4 [303]; 1.4.1 [305] | atendido | — |
| 4.5 | Nos objetivos | 1.5.1 [312] | atendido | — |
| 4.6 | Na Metodologia | 3.1 [435] | atendido | "Quanto ao produto, trata-se de prova de conceito" |
| 4.7 | Nos Resultados | 5 [856] | atendido | "os de uma prova de conceito, obtidos em condições experimentais controladas" |
| 4.8 | Nas Conclusões | 7.1 [1050]; 7.3 [1058]; 7.8 | atendido | — |
| (§) | Finalidade: investigar e demonstrar aspectos da viabilidade técnica em condições controladas | 1.4.1 [305] | atendido | Quase nas palavras da banca |
| 4.9–4.13 | Distinguir as cinco viabilidades | Quadro 1 [307] | atendido | Definições "adotadas pelos autores" declaradas; Quadro 1 omite o resultado adverso do teste de carga na linha de escala — D1-15 |
| (§) | Não extrapolar resultados de bancada | 1.4.1 [309]; Resumo [103]; 3.8; 6.4 [1044] | atendido | Uma afirmação ainda mais forte que a evidência em 1.4 [301] — D1-16 |
| (§) | PoC não exime dos requisitos de IoT | 1.4.1 [309] | atendido | — |

**REBUTTAL, item 4.** Confere. O título citado no parágrafo ("Uma Prova de Conceito para o Município de São Paulo") não tem a grafia da capa ("uma prova de conceito para o município de São Paulo") — D1-20. A matriz lista 6.4 entre as seções da PoC; 6.4 não usa o termo, mas foi onde se reviram frases de extrapolação, que é o que a matriz diz.

---

## Item 5 — Requisitos e níveis de IoT

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 5.1 | Dispositivos físicos conectados | Quadro 40 [956], linha 1; [958] | atendido | Um dispositivo físico; declarado ("Há um único dispositivo físico") — D1-12 |
| 5.2 | Sensores e aquisição | Quadro 40 | atendido | BH1750 e interface de dados |
| 5.3 | Atuadores | Quadro 40 | atendido | — |
| 5.4 | Firmware | Quadro 40; 4.4 | atendido | — |
| 5.5 | Infraestrutura de conectividade | Quadro 40 | atendido | Rede sem fio; LPWAN não avaliada ([958]) |
| 5.6 | Protocolos | Quadro 40 | atendido | MQTT/TLS, REST, I²C |
| 5.7 | Identificação dos dispositivos | Quadro 40 | atendido | Credencial e tópicos por nó; placa do GeoSampa |
| 5.8 | Transmissão e recepção | Quadro 40 | atendido | — |
| 5.9 | Armazenamento | Quadro 40 | atendido | — |
| 5.10 | Processamento | Quadro 40 | atendido | — |
| 5.11 | Integração com aplicações | Quadro 40 | atendido | "emuladas na prova de conceito" |
| 5.12 | Tomada de decisão | Quadro 40 | atendido | — |
| 5.13 | Monitoramento remoto | Quadro 40 | atendido | — |
| 5.14 | Atuação sobre os dispositivos | Quadro 40 | atendido | — |
| 5.15 | Segurança | Quadro 40 | atendido | — |
| 5.16 | Informação ao usuário | Quadro 40 | atendido | — |
| (§) | Matriz com **níveis exigidos**, componentes, funcionalidades, testes e evidências | Quadro 40 (colunas: Elemento, Componente, Funcionalidade, Casos de teste, Evidência) | parcial | Não há "níveis exigidos" nem a razão de não haver; a declaração pedida na D-02 saiu do texto pela C86 — D1-11 |
| (§) | Comprovar efetivamente, não só classificar | Quadro 40 → CT15–CT26 (5.6, 5.11) | atendido | Cada linha remete a caso executado |
| (§) | Complementar o que faltar | 5.11; alerta novo (4.4.2) | parcial | Feito (alerta de ausência de confirmação, campanha), mas não é dito como resposta a este parágrafo; continua um único nó físico — D1-12 |

**REBUTTAL, item 5.** Matriz: "Quadro 40; casos do Quadro 12 e fichas do Apêndice I | 1.4, 5.12" — confere (1.4.1 [309] remete a 5.12). Parágrafo verdadeiro.

---

## Item 6 — Integração protótipo × decisão e falhas

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 6.1 | Recebimento dos dados urbanos | Quadro 38 [943], linha 1 | atendido | "Três publicações de volume … eventos 250421 a 250423" |
| 6.2 | Processamento e preparação | Quadro 38 | atendido | Faixa horária "início da noite" às 13 h 28 min, explicada em [941] — C (D1-25) |
| 6.3 | Execução do modelo preditivo | Quadro 38 | atendido | "xgboost-zurique-15min-v1: 0,0" |
| 6.4 | Mecanismo de decisão | Quadro 38 | atendido | "R5 e R7 com grau 1, degrau 1,5" |
| 6.5 | Determinação do nível | Quadro 38 | atendido | 0,625 pretendido = emitido |
| 6.6 | Transmissão do comando | Quadro 38 | atendido | Decisão gravada 1,5 s após as publicações, sem explicação — D1-09 |
| 6.7 | Atuação sobre a luminária | Quadro 38 | atendido | Pela porta serial do nó |
| 6.8 | Medição da condição resultante | Quadro 38, "9,85 lux no nível aplicado na chegada do comando, o pleno" | parcial | Mede o estado **antes** da rampa; o nível 0,625 não foi medido na campanha — D1-08 |
| 6.9 | Registro do estado | Quadro 38 | atendido | — |
| 6.10 | Interface de monitoramento | Quadro 38; Figura 14 | atendido | — |
| (§) | Realimentação: confirmar que o comando foi executado | Quadro 38, última linha; alerta de ausência de confirmação (CT23, CT25) | parcial | Na descida, a telemetria confirma recepção e estado inicial, não a execução — D1-08 |
| 6.11 | Indisponibilidade dos dados urbanos | Quadro 39 [950], CT22 | atendido | — |
| 6.12 | Perda de comunicação | Quadro 39, CT23 | atendido | — |
| 6.13 | Falha do dispositivo | Quadro 39, CT24; [952] | atendido | "a luminária apagou" — declarado como limitação |
| 6.14 | Ausência de confirmação | Quadro 39, CT25 | atendido | Executado duas vezes, declarado |
| 6.15 | Dados inconsistentes | Quadro 39, CT26 | atendido | — |
| 6.16 | Indisponibilidade do mecanismo de decisão | Quadro 39, CT18 (sessão de 10/10/2026); 5.5 [890] | atendido | Ensaio de outra sessão, declarado |
| (§) | Comportamento documentado e validado experimentalmente | 5.11 [940], [948]–[952] | atendido | Critérios fixados antes; uma execução por falha, declarado |

**REBUTTAL, item 6.** Verdadeiro, inclusive a ressalva do 6.16 e a limitação do controlador sem energia. "acompanhamos uma decisão por todo o fluxo pedido … com a confirmação da execução pela telemetria" é mais forte que o Quadro 38 sustenta para uma descida (D1-08).

---

## Item 7 — Pergunta de pesquisa

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| (§) | Pergunta formulada explicitamente | 1.3 [292]–[297] | atendido | Pergunta principal e P1–P4 |
| 7.1 | Coerência com o problema | 1.2 [289] → 1.3 [291] | parcial | 1.2 tem duas formulações do problema, uma em forma de pergunta indireta ([286] "é como aproveitar…") — D1-13 |
| 7.2 | Com a delimitação | 1.4 / 1.4.1 | atendido | — |
| 7.3 | Com o objetivo geral | 1.5.1 [312] | atendido | Mesmo enunciado |
| 7.4 | Com os objetivos específicos | Quadro 2; Quadro 41 | atendido | — |
| 7.5 | Com as hipóteses | [293]; Quadro 2 | atendido | — |
| 7.6 | Com a metodologia | 3.6; 3.7 | atendido | — |
| 7.7 | Com os experimentos | Quadro 12; Cap. 5 | atendido | — |
| 7.8 | Com os resultados | 7.2 [1053]–[1056] | atendido | — |
| (§) | Compatível com as condições avaliadas, sem pressupor integração real | 1.3 [292] | parcial | "no formato que a plataforma municipal de monitoramento já é obrigada a produzir" — o contrato obriga ao descritor (contagem de pessoas por área), não ao formato especificado — D1-06 |
| (§) | Resposta explícita nas Conclusões | 7.2 [1052]–[1056] | atendido | "A resposta é afirmativa nas condições a que a pergunta se restringe, com uma qualificação" |

**REBUTTAL, item 7.** "problema reescrito como enunciado afirmativo, para não haver duas perguntas" — o [289] é afirmativo, mas o [286] continua a formular o problema como "como aproveitar…" (D1-13). Tabela de coerência confere.

---

## Item 8 — Objetivos

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| (§) | Objetivos revistos pelo que foi feito | 1.5.1 [312]; 1.5.2 [314]–[323] | atendido | Dez objetivos, com o de IoT (f) explícito |
| 8.1–8.3 | Objetivo → requisito → funcionalidade | Quadro 41 [962] | atendido | — |
| 8.4 | Procedimentos metodológicos | 3.6 ("Produz o objetivo específico …"); Quadro 44, coluna "Procedimentos realizados" | atendido | Ligação existe, mas fora da matriz — D1-23 |
| 8.5 | Experimentos | 3.6; Quadro 44 | atendido | Idem |
| 8.6 | Casos de teste | Quadro 41, "Casos de teste" | atendido | — |
| 8.7 | Resultados | Quadro 41; Quadro 44 | atendido | — |
| 8.8 | Evidências | Quadro 41; Quadro 44 | atendido | — |
| (§) | Reformular objetivos de implantação municipal, integração real e benefício em escala | 1.5.2 b) [315], j) [323] | atendido | b) limitado à emulação; j) "sem extrapolação ao parque" |
| (§) | Reformulação não pode ocultar o não implementado | 7.4 [1064] | atendido | Explicita que a integração "não foi realizada, não integra os objetivos"; risco residual — D1-18 |

**REBUTTAL, item 8.** Verdadeiro: Quadros 41 e 44, seções 1.5, 3.6, 5.13, 7.4 conferem. A limitação de Quadro 44 f) ("cada falha provocada uma vez") ficou desatualizada — D1-21.

---

## Item 9 — Fundamentação bibliográfica (numeração da v81 → v107, conforme `ANALISE_ITEM9.md`)

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 9.1 | 1.1 Contextualização | 1.1 [282] | atendido | São Paulo (2015, 2021, 2022, 2026b, 2026c) |
| 9.2 | 1.2 Termos-chave | 2.2 [357]–[364] | atendido | Definição da UIT (apud Alves; Dias; Seixas, 2019) |
| 9.3 | 1.4 Problema | 1.2 [285], [287] | atendido | ABNT (2024, 6.10); Dizon e Pranggono (2022) |
| 9.4 | 1.6 Justificativa | 1.7 [336]–[343] | atendido | Literatura em sete dos oito pontos |
| 9.5 | 3.2 Arquitetura | 4.2 | atendido | MQTT pela especificação (OASIS) |
| 9.6 | 3.7 Mecanismo de decisão | 4.7 | atendido | 9 marcas de "critério/decisão dos autores" |
| 9.7 | 3.9 Procedimentos e avaliação | 3.6 | atendido | Hyndman e Athanasopoulos (2021) |
| 9.8 | 3.12.6 Desenho da arquitetura | 4.2 | atendido | — |
| 9.9 | 3.12.6.4 Arquitetura de referência | 4.10 | atendido | Apache Software Foundation, Sakimura et al., Jones; Bradley; Sakimura, Kubernetes |
| 9.10 | 3.13.1 Modelo conceitual | 4.9.1 | atendido | PostgreSQL Global Development Group (2026) |
| 9.11 | 5.2 Discussão | 6.2 [993] e Quadro 42 | atendido | Parágrafo novo: Belloni, Askola, França Filho e Tavares, Galič e Gellert |
| 9.12 | 5.4 Implicações | 6.4 [1045] | atendido | Alshiekh et al. (2017) |
| (§) | Decisões dos autores identificadas e justificadas | 4.5 [761]; Quadro 34 | parcial | O raio de 25 m é marcado "definido pelos autores" (Quadro 34), mas sem justificativa — D1-24 |

**REBUTTAL, item 9.** As sete referências novas estão citadas no texto e nas Referências (conferido por busca). Seções da matriz conferem com a correspondência v81 → v107.

---

## Item 10 — Justificativa e lacuna

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| (§) | Sem repetir a contextualização | 1.7 [336], [337], [343] | parcial | [336] repete 1.2 [285] (fluxo pleno, horário fixo e Sheffield); [337] repete Sheffield; [343] repete 1.1 [282] — D1-14 |
| 10.1 | Limitações das abordagens convencionais | 1.7 [336] | atendido | Dizon e Pranggono (2022) |
| 10.2 | Limitações da telegestão existente | 1.7 [337] | atendido | Dizon e Pranggono (2022); Alves, Dias e Seixas (2019) |
| 10.3 | Desafios da integração de dados urbanos | 1.7 [338] | atendido | Anthony Jnr (2024); Galič e Gellert (2021) |
| 10.4 | Relevância da iluminação adaptativa | 1.7 [339] | atendido | Pasolini et al. (2024); Askola et al. (2022); norma remetida a 2.6 |
| 10.5 | Modelos preditivos | 1.7 [340] | atendido | Lana et al. (2018); Belloni et al. (2024) |
| 10.6 | Contribuição da IoT | 1.7 [341] | atendido | Lin et al. (2017) |
| 10.7 | Lacuna | 1.7 [342]; 2.11 [427]–[432] | atendido | — |
| 10.8 | Relevância para o cenário | 1.7 [343] | atendido | Fundamentação documental (1.1, 2.4), sem literatura — aceitável |
| (§) | Benefícios como esperados, salvo demonstração | 1.7 [343]; 1.4 [301] | parcial | [343] correto; 1.2 [286] fixa como problema "obter mais segurança", grandeza não medida — D1-13 |

**REBUTTAL, item 10.** Verdadeiro. "sem repetir a contextualização" é discutível (D1-14).

---

## Achados

### D1-01 — "Nenhum resultado se apoia nos dados simulados" é desmentido pelo CT33 e pelo CT31
- **Severidade:** A
- **Onde:** 5 [856]; 3.2.1 [446]; Apêndice H, Conjunto 8, "Critérios de seleção" e "Limitações"; Quadro 22, linha "Demais pontos de luz".
- **O que está escrito:** "Nenhum resultado se apoia nos dados simulados da demonstração" (5 [856]); "nenhum resultado numérico se apoia nesses dados" (Conjunto 8); "não entram em resultado" (Quadro 22).
- **Por que é problema:** o item 2 pede a classificação mantida ao longo da monografia. O CT33 reexecuta 842 decisões do ambiente implantado, e a população do protocolo inclui "as dos postes simulados da frota". O CT31 usa os 33 postes simulados ([895], [958]). Um avaliador que abrir o protocolo acha a contradição.
- **Evidência:** `Codigo/auditoria/PROTOCOLO_CT33_CT34.md`, linhas 19–21; `auditoria/resultados/ct33b_20261205_225224.json` (842 decisões, 00:51–01:51 UTC de 06/12); 5.6 [897]; 5.12 [958].
- **Proposta:** em 5 [856]: "Nenhum resultado de iluminação, de energia ou de previsão se apoia nos dados simulados da demonstração; eles entram só nos casos CT20, CT31 e CT33, que verificam o funcionamento do sistema." Ajustar no mesmo sentido o [446], o Conjunto 8 e o Quadro 22.

### D1-02 — Quadro 22 classifica como "sintéticos" os volumes da avaliação dos componentes
- **Severidade:** A
- **Onde:** 4.3, Quadro 22 [711], linha "Volumes e ocorrências por trecho (dado)".
- **O que está escrito:** "Sintéticos, na suíte e na avaliação; simulados, na demonstração".
- **Por que é problema:** a avaliação dos componentes usa noites reais de Zurique, que o Quadro 4 e o Apêndice H (Conjunto 6) classificam como "de outra localidade" e de emulação. É o quadro que responde aos subitens 3.5 e 3.6, e contradiz a classificação do item 2.
- **Evidência:** Quadro 4 [451], linha "Série de contagem de pedestres de Zurique"; Apêndice H, Conjunto 6, "Tipo de dado".
- **Proposta:** "Sintéticos, na suíte; de outra localidade (Zurique) e sintéticos, na avaliação dos componentes; simulados, na demonstração; todos entram como dado de emulação".

### D1-03 — Remissão errada em 3.2 [438]
- **Severidade:** A
- **Onde:** 3.2 [438].
- **O que está escrito:** "noites reais da série de contagem de pedestres adotada em 4.6 (3.6)".
- **Por que é problema:** a série é adotada em 3.3; a 4.6 trata da régua em operação. A troca A3 (PENDENTES, item 40) corrigiu 13 remissões, mas não esta.
- **Evidência:** 3.3 [465] "Adota-se, por isso, a série de Zurique"; 4.6 [765].
- **Proposta:** "adotada em 3.3".

### D1-04 — Catálogo sem os dados de entrada dos ensaios e do teste de carga
- **Severidade:** B
- **Onde:** Quadro 4 [451]; Apêndice H; REBUTTAL, item 2 ("os nove conjuntos empregados").
- **O que está escrito:** nove conjuntos. Não constam os 87.600 itens publicados no CT31, as publicações "bancada-fluxo" da campanha de 5/12 nem as ocorrências das 30 repetições de latência (CT17).
- **Por que é problema:** o subitem 1.1 pede "todas as fontes". O Conjunto 4 cobre as medições da bancada, não as entradas publicadas na interface. Um avaliador que cruzar o Quadro 12 com o catálogo acha o CT31 sem fonte.
- **Evidência:** 5.6 [895]; `bancada/resultados/falhas_fluxo_20261205_132840.json` (origem `bancada-fluxo`); `carga/resultados/carga_20261205_151558.json`.
- **Proposta:** uma linha no Quadro 4 e um conjunto no Apêndice H: "Publicações dos ensaios e do teste de carga (CT17, CT21 a CT26, CT31) — sintético; de emulação — entradas construídas pelos autores para provocar cada caso".

### D1-05 — Resumo e Abstract não dizem de que cidade são as "noites reais"
- **Severidade:** B
- **Onde:** Resumo [103]; Abstract [108]; também 6.4 [1044].
- **O que está escrito:** "avaliado numa suíte de cenários, em noites reais de contagem de pedestres e na bancada"; "37,6 % menor nas noites reais".
- **Por que é problema:** o Resumo começa com "São Paulo já dispõe…" e não nomeia Zurique em nenhum ponto. É o descuido mais grave para o item 1, que proíbe apresentar dado de outra localidade "como se representasse diretamente a realidade do município". O Resumo é o trecho que a IA do orientador lerá primeiro.
- **Evidência:** grep: "Zurique"/"Zurich" não aparecem em `00_pre-textuais.md`; 7.2 [1055] diz "noites reais de Zurique".
- **Proposta:** Resumo: "em noites reais de contagem de pedestres de Zurique, dado de outra cidade,"; Abstract: "on real nights of pedestrian counts from Zurich (data from another city)". Em 6.4 [1044]: "37,6 % nas noites reais de Zurique".

### D1-06 — Pergunta e objetivo geral pressupõem um formato que o contrato não exige
- **Severidade:** B
- **Onde:** 1.3 [292]; 1.5.1 [312]; 7.3 [1058].
- **O que está escrito:** "dados urbanos emulados no formato que a plataforma municipal de monitoramento já é obrigada a produzir".
- **Por que é problema:** o Termo de Referência obriga ao analítico de "contagem de pessoas por área" (2.4), não ao formato especificado no Quadro 36 (volume por trecho, média de 5 min, REST). O próprio texto diz "no formato que a plataforma municipal precisaria publicar" (1.4.1 [305]) e "teria de publicar … na interface especificada" (7.11 [1082]). O item 7 pede uma pergunta que não pressuponha integração real.
- **Evidência:** 2.4 [381]; 4.2 ("o termo de referência trata o acesso por interface de programação caso a caso"); 1.4.1 [305].
- **Proposta:** "alimentada por dados urbanos emulados, derivados do descritor que a plataforma municipal de monitoramento já é obrigada a produzir, no formato especificado neste trabalho". Aplicar a mesma troca em 1.5.1 e 7.3.

### D1-07 — Verbos de integração realizada
- **Severidade:** B
- **Onde:** 1.1 [283]; 1.4 [302]; Resumo [103]; Abstract [108].
- **O que está escrito:** "O trabalho constrói essa ligação e a demonstra como prova de conceito, sem integração efetiva"; "constrói a camada de decisão que a realiza"; "demonstra … a camada que as liga"; "the layer that connects them".
- **Por que é problema:** o item 3 pede para "evitar afirmações que possam induzir o leitor a interpretar que a solução se encontra operacionalmente integrada". "Constrói essa ligação … sem integração efetiva" é contraditório na mesma frase.
- **Evidência:** 4.3 [709] "Nenhum sistema do município foi integrado".
- **Proposta:** [283] "O trabalho constrói a camada que faria essa ligação e a demonstra como prova de conceito, sem integração efetiva"; [302] "que a realizaria"; Resumo "a camada que as ligaria"; Abstract "the layer that would connect them".

### D1-08 — A "medição da condição resultante" no Quadro 38 é a do estado anterior à rampa
- **Severidade:** B
- **Onde:** 5.11, Quadro 38 [943], linhas "Medição da condição resultante" e "Realimentação"; [941].
- **O que está escrito:** "9,85 lux no nível aplicado na chegada do comando, o pleno"; "Realimentação: confirmação da execução — Telemetria com o mesmo identificador da decisão".
- **Por que é problema:** a banca pede (6.8) a condição resultante e uma realimentação que verifique "se o comando enviado foi efetivamente executado". Na decisão rastreada, o nível 0,625 nunca foi medido. A telemetria confirma a recepção e o estado inicial: o nó só mede ao receber comando, e a rampa não tem leitura (5.8 [919]). A telemetria seguinte encontrou 0,976, ainda no início da rampa ([941]). Um avaliador hostil dirá que a descida não tem realimentação.
- **Evidência:** `falhas_fluxo_20261205_132840.json`: `nivel_aplicado 1.0`, `nivel_antes 1.0`, `lux_medido 9.85`; a única descida com o fim medido é a de 10/10 (5.6 [893]: "estado anterior, de 0,625 e 6,23 lux, 0,3 % abaixo do esperado").
- **Proposta:** na linha "Medição", acrescentar: "o alvo, atingido ao fim da rampa, é medido na telemetria do comando seguinte, como estado anterior (5.6: 0,625 e 6,23 lux)". Em [941], dizer que, na descida, a telemetria confirma o recebimento e o ponto de partida, e o fim da rampa fica registrado no comando seguinte.

### D1-09 — Tempos da decisão rastreada sem explicação
- **Severidade:** B
- **Onde:** 5.11 [941] e Quadro 38; Resumo [103].
- **O que está escrito:** publicações recebidas às 13 h 28 min 16 s, comando publicado às 13 h 28 min 18 s; telemetria "2,6 s após a gravação do evento". Em 5.5 [886]: "a decisão foi registrada em até 8 ms após o evento". No Resumo: "a latência entre o evento e a medição foi de 1,03 s a 1,47 s".
- **Por que é problema:** a decisão `601fa1c9` foi gravada 1,5 s depois das publicações, e o percurso levou 2,6 s, acima da faixa que o Resumo dá como "a latência". O texto explica o 1,9 s da ocorrência ("execução isolada, fora da série"), mas não o 1,5 s nem o 2,6 s. Para RNF03 (180 s) é irrelevante, mas a contradição com os "8 ms" é fácil de explorar.
- **Evidência:** `falhas_fluxo_20261205_132840.json`: `recebido_em` 16:28:16,068; `criado_em` 16:28:17,586; telemetria `recebido_em` 16:28:18,698.
- **Proposta:** os autores conferirem a causa nos logs e acrescentá-la ao [941]. No Resumo: "nas trinta repetições, a latência … foi de 1,03 s a 1,47 s".

### D1-10 — A representatividade não confronta o contexto urbano
- **Severidade:** B
- **Onde:** 3.2.4 [459]–[462]; 3.3 [465].
- **O que está escrito:** a avaliação trata de patamar, grandeza (passagem × ocupação) e fronteiras das faixas. Em 3.3: "A série mede o mesmo fenômeno que a classe P da ABNT NBR 5101 disciplina".
- **Por que é problema:** a banca fala em "realidade geográfica, urbana e operacional" e pede avaliar a representatividade (1.10). Não se diz em que tipo de via estão os contadores de Zurique, contra ruas locais residenciais da periferia (Quadro 34). Também faltam a latitude e a duração da noite (a suíte usa 18 h–6 h) e o período pré-pandemia. A frase de 3.3 soa como afirmação de equivalência.
- **Evidência:** Quadro 34, "ruas locais residenciais"; Apêndice H, Conjunto 2, "Limitações" (só "período anterior à pandemia").
- **Proposta:** uma frase em [461]: "Também não foram comparados o tipo de via e o uso do solo dos pontos de contagem com as ruas locais do recorte, a duração da noite, que muda com a latitude e a estação, nem os hábitos noturnos das duas cidades." Em 3.3: "A série registra a circulação de pedestres em via urbana, fenômeno que a classe P disciplina, medida por passagem (3.2.4)."

### D1-11 — A matriz de IoT não identifica "níveis exigidos" e já não diz por quê
- **Severidade:** B
- **Onde:** 5.12 [954], Quadro 40; 4.1.6, Quadro 15, RI07.
- **O que está escrito:** "Esta subseção demonstra o atendimento aos requisitos de Internet das Coisas em dezesseis elementos". No RI07, a fonte é "Avaliação do trabalho".
- **Por que é problema:** a devolutiva pede a matriz "conforme o modelo de níveis de IoT adotado pela instituição", "identificando os níveis exigidos". A D-02 decidiu usar os 16 elementos "declarando isso no texto"; a C86 (PENDENTES, item 15) tirou essa declaração. O leitor não sabe por que não há coluna de nível.
- **Evidência:** DECISOES.md, D-02; PENDENTES_v107.md, item 15.
- **Proposta:** como os autores decidiram tirar a frase do texto, pôr no parágrafo do item 5 do REBUTTAL: "Não localizamos documento da instituição que fixe um modelo de níveis de Internet das Coisas; por isso, os dezesseis elementos da própria devolutiva foram tomados como os requisitos, e cada um é um nível da matriz."

### D1-12 — Item 5: um único nó físico, e o REBUTTAL não diz o que foi complementado
- **Severidade:** B
- **Onde:** 5.12 [958]; REBUTTAL, item 5.
- **O que está escrito:** "Há um único dispositivo físico, o nó de bancada, que realiza cada elemento".
- **Por que é problema:** a banca escreveu que o nó, "isoladamente, não comprova a implementação de uma arquitetura IoT completa" e pede "complementações necessárias na solução". A resposta segue com um nó físico; o que mudou na solução está espalhado entre os itens 6 e 15 e não aparece no parágrafo do item 5. As decisões D-02 e D-57 não são reabertas aqui.
- **Evidência:** REBUTTAL, item 5 (só a matriz e os limites).
- **Proposta:** uma frase no REBUTTAL, item 5: "Na solução, foram complementados o alerta de comando sem confirmação, a telemetria com o estado do nó antes do comando e a campanha de ensaios do nó ligado ao ambiente implantado (5.11)."

### D1-13 — Duas formulações do problema em 1.2, uma delas com "mais segurança"
- **Severidade:** B
- **Onde:** 1.2 [286] e [289].
- **O que está escrito:** [286] "O problema investigado neste trabalho é como aproveitar essa infraestrutura já instalada para obter mais segurança que a atenuação por horário fixo e menos consumo que o fluxo pleno." [289] "O problema de pesquisa é, assim, a ausência de uma camada que…".
- **Por que é problema:** o REBUTTAL (item 7) diz que o problema foi reescrito como enunciado afirmativo, "para não haver duas perguntas"; o [286] é uma pergunta indireta e um segundo enunciado do problema. "Mais segurança" não é medida: o trabalho mede déficit de iluminância, e o item 10 pede segurança urbana como benefício esperado.
- **Evidência:** 5.9 e 6.4 medem "2 lux ou mais abaixo do nível pedido", não segurança.
- **Proposta:** [286], segunda frase → "Essa infraestrutura poderia oferecer mais luz que a atenuação por horário fixo quando a via está ocupada e consumir menos que o fluxo pleno quando ela está vazia."

### D1-14 — A justificativa repete o problema e a contextualização
- **Severidade:** B
- **Onde:** 1.7 [336], [337], [343].
- **O que está escrito:** [336] repete o [285] (fluxo pleno acima do necessário; horário fixo que atenua com a via ocupada; Sheffield, Dizon e Pranggono); [337] volta a Sheffield; [343] retoma "as duas infraestruturas descritas em 1.1 e em 2.4".
- **Por que é problema:** a primeira frase do item 10 pede para evitar "repetições de argumentos já apresentados na contextualização". Dizon e Pranggono (2022) aparece três vezes em quatro parágrafos.
- **Evidência:** 1.2 [285]; 1.1 [282].
- **Proposta:** [336] → "O primeiro ponto são as limitações dos regimes convencionais, expostas em 1.2: nenhum dos dois responde ao que acontece na via." Em [337], manter Sheffield só aqui. [343] → começar em "O que este trabalho propõe para o uso conjunto das duas infraestruturas (2.4) é uma camada de software…".

### D1-15 — Quadro 1 omite o resultado adverso do teste de carga
- **Severidade:** B
- **Onde:** 1.4.1, Quadro 1 [307], linha "Escala municipal".
- **O que está escrito:** "cerca de 170 mensagens por segundo, por cálculo".
- **Por que é problema:** o CT31 testou essa taxa e mostrou que "o serviço de decisão … não acompanhou o ritmo das publicações" (5.6 [896]). O quadro de viabilidade cita só o cálculo, favorável. Um avaliador hostil lerá a omissão como seleção de evidência.
- **Evidência:** 5.6 [895]–[896]; 7.10 [1080].
- **Proposta:** "cerca de 170 mensagens por segundo, por cálculo; no teste de carga, a interface as aceitou e o serviço de decisão não acompanhou o ritmo (5.6)".

### D1-16 — "não pode transgredir os limites da ABNT NBR 5101"
- **Severidade:** B
- **Onde:** 1.4 [301], terceira afirmação.
- **O que está escrito:** "o comportamento adaptativo resultante é auditável decisão a decisão e não pode transgredir os limites da ABNT NBR 5101, porque a verificação normativa é interposta entre a decisão e a atuação".
- **Por que é problema:** a taxa é aplicada pelo nó (4.7 [787]); no CT24 a luz de bancada apagou; o próprio 7.2 [1054] diz "no parque, a taxa dependeria do controlador de telegestão". "Não pode" é mais forte que a evidência, justamente no trecho 12.T2 que a banca apontou como antecipação de conclusão.
- **Evidência:** 4.7 [787]; Quadro 39 (CT24); 7.2 [1054].
- **Proposta:** "não transgrediu os limites da ABNT NBR 5101 em nenhuma decisão avaliada, porque a verificação normativa é interposta entre a decisão e a atuação".

### D1-17 — Catálogo: data de obtenção ausente em dois conjuntos e divergente em um
- **Severidade:** B
- **Onde:** Apêndice H, Conjuntos 5, 6 e 7, "Data de obtenção".
- **O que está escrito:** "Cenários e envelopes fixados antes da execução"; "Protocolos fixados antes de cada execução (Quadro 47)"; "execução de 18/10/2026".
- **Por que é problema:** o subitem 2.4 pede a data. Os resultados da suíte e das noites são de 09/10/2026, e os testes automatizados foram reexecutados em 05/12/2026 (5.6 [892]), não em 18/10.
- **Evidência:** `cenarios/resultados/suite_antecipado.json` e `avaliacao_ia_zurique_antecipado.json`: `gerado_em` 2026-10-09; 5.6 [892].
- **Proposta:** Conjunto 5: "Executada em 09/10/2026, com cenários e envelopes fixados antes"; Conjunto 6: "Executados em 09/10/2026 …" (os autores conferem as demais execuções do Quadro 47); Conjunto 7: "reexecução de 05/12/2026".

### D1-18 — Objetivo b) "integralmente atendido" com a integração restrita à emulação
- **Severidade:** C (risco residual; decisão já tomada e explicada)
- **Onde:** 7.4, Quadro 44, linha b); [1064].
- **O que está escrito:** "Integralmente atendido, no escopo delimitado pelo enunciado; a integração efetiva não foi realizada".
- **Por que é problema:** o item 8 adverte que a reformulação "não deverá ser utilizada para ocultar funcionalidades não implementadas". O texto já se antecipa ([1064]) e o REBUTTAL (item 26) explica. Nada a mudar; só estar pronto para a objeção.
- **Evidência:** [1064].
- **Proposta:** nenhuma.

### D1-19 — Fontes de tabelas do Cap. 5 sem o tipo de dado
- **Severidade:** C
- **Onde:** 5.1, Tabelas 1 [864] e 2 [869]; 5.11, Quadros 38 [944] e 39 [951].
- **O que está escrito:** "com os registros das sessões de calibração e de conferência"; "com os registros da campanha de 5 de dezembro de 2026".
- **Por que é problema:** o REBUTTAL, item 2, afirma que "as fontes das tabelas do Capítulo 5 indicam o tipo de dado de cada resultado"; as Tabelas 3 a 6 indicam, a 1 e a 2 não.
- **Evidência:** comparar com Tabela 4 [917], "com dados sintéticos da suíte de cenários e dados de outra localidade".
- **Proposta:** "com dados coletados pelo protótipo (registros das sessões …)"; nos Quadros 38 e 39, "com dados coletados pelo protótipo e dados de emulação (registros da campanha …)".

### D1-20 — Título citado no REBUTTAL com grafia diferente da capa
- **Severidade:** C
- **Onde:** REBUTTAL, item 4.
- **O que está escrito:** "Integração de Sistemas de Monitoramento Urbano e Telegestão da Iluminação Pública: Uma Prova de Conceito para o Município de São Paulo".
- **Por que é problema:** a capa e a ficha usam "…: uma prova de conceito para o município de São Paulo". Uma IA que compare as duas acusa "título divergente".
- **Evidência:** 00_pre-textuais [15], [38].
- **Proposta:** citar o título como está na folha de rosto.

### D1-21 — Quadro 44 f) ainda diz "cada falha provocada uma vez"
- **Severidade:** C
- **Onde:** 7.4, Quadro 44, linha f), coluna "Limitações".
- **O que está escrito:** "Um único nó físico; cada falha provocada uma vez".
- **Por que é problema:** a troca A5 (PENDENTES, item 42) corrigiu a mesma frase em 6.2.5, 6.3 e 7.8 ("uma execução reportada cada"), porque o CT25 foi executado duas vezes; a linha f) ficou de fora. A A6 manteve a linha f) só quanto às sessões.
- **Evidência:** 5.11 [952].
- **Proposta:** "cada falha com uma execução reportada".

### D1-22 — Endereço eletrônico dos conjuntos produzidos pelos autores
- **Severidade:** C
- **Onde:** Apêndice H, Conjuntos 4 a 8, "Endereço eletrônico de acesso".
- **O que está escrito:** "Repositório do trabalho, pasta …".
- **Por que é problema:** o subitem 2.3 pede o endereço; ele está só no Apêndice B.
- **Evidência:** Apêndice B [1229].
- **Proposta:** na primeira ocorrência, "Repositório público do trabalho (endereço no Apêndice B), pasta …".

### D1-23 — A cadeia do item 8 está repartida em três lugares
- **Severidade:** C
- **Onde:** Quadro 41 (objetivo → requisito → funcionalidade → caso de uso → teste → resultado); Quadro 44 (procedimentos); 3.6 (etapas → objetivos).
- **O que está escrito:** o Quadro 41 não tem colunas de procedimento e de experimento.
- **Por que é problema:** a banca enumerou oito elos (8.1–8.8); um avaliador literal procura uma única tabela.
- **Evidência:** [960]; [1062]; 3.6.
- **Proposta:** uma frase em [960]: "Os procedimentos e os experimentos de cada objetivo estão nas etapas de 3.6 e na coluna correspondente do Quadro 44."

### D1-24 — Raio de 25 m identificado como dos autores, mas sem justificativa
- **Severidade:** C
- **Onde:** 4.5 [761]; Quadro 34, "Limitações".
- **O que está escrito:** "Cada ponto de luz associa-se a todo trecho cuja linha passe a até 25 m de sua posição"; "Raio definido pelos autores".
- **Por que é problema:** o item 9 pede que as decisões dos autores sejam "identificadas e justificadas como tais"; a identificação existe, a razão não. Com ele, 19 dos 35 postes caem em três ou mais trechos.
- **Evidência:** 5.2 [871].
- **Proposta:** os autores darem em [761] a razão da escolha (por exemplo, a relação com a distância usual entre postes ou com a largura da via), sem fonte nova.

### D1-25 — Ensaio às 13 h tratado como "início da noite"
- **Severidade:** C
- **Onde:** 5.11 [941]; Quadro 38, "Processamento e preparação".
- **O que está escrito:** "O ensaio foi feito à tarde, quando o relógio do serviço trata o horário como início da noite".
- **Por que é problema:** sem dizer a regra (a faixa horária é limitada ao intervalo noturno), parece erro de tratamento do dado.
- **Evidência:** `falhas_fluxo_…json`: `horas_desde_18h` 0,0 às 13 h 28 min.
- **Proposta:** "… como início da noite, porque a faixa horária, contada a partir das 18 h, é limitada ao período noturno (4.7)" — se for essa a regra do código.

### Observação sobre o repositório (sem severidade no texto)
Em `Codigo/cenarios/resultados/avaliacao_ia_metricas.json`, as noites de Zurique estão sob a chave `"melbourne"`; há também arquivos `avaliacao_ia_melbourne_*.json`. Quem conferir o repositório, como o texto convida (Apêndices B e H), pode achar que os números de 5.9 vêm de Melbourne. Vale uma nota no README dos resultados.

---

## Contagem por severidade

| Severidade | Quantidade | Achados |
|---|---|---|
| A | 3 | D1-01, D1-02, D1-03 |
| B | 14 | D1-04 a D1-17 |
| C | 8 | D1-18 a D1-25 |
| **Total** | **25** | |

Situação dos subitens (itens 1 a 10, contando os parágrafos "(§)" das tabelas): a maioria está **atendida**; **parciais**: 1.1, 1.10, "não apresentar como SP" (1), 2.4, classificação mantida (2), 3.6, afirmações de integração (3), níveis exigidos e complementação (5), 6.8 e realimentação (6), 7.1 e "sem pressupor integração" (7), justificativa de decisões dos autores (9), repetição e benefícios (10). Nenhum subitem ficou **não atendido**.

## Os 5 achados mais importantes

1. **D1-05 (B)** — Resumo e Abstract falam em "noites reais" sem dizer que são de Zurique, num texto que abre com São Paulo: toca na proibição central do item 1.
2. **D1-01 (A)** — "Nenhum resultado se apoia nos dados simulados" é falso para o CT33 (população inclui os postes simulados, pelo próprio protocolo) e para o CT31: quebra a classificação pedida no item 2.
3. **D1-08 (B)** — A "medição da condição resultante" do Quadro 38 é o estado anterior à rampa; a descida rastreada não tem realimentação medida (itens 6.8 e realimentação).
4. **D1-06 (B)** — Pergunta, objetivo geral e 7.3 dizem que o formato emulado é o que a plataforma "já é obrigada a produzir", o que o contrato não diz e o próprio 1.4.1 desmente (item 7).
5. **D1-02 (A)** — Quadro 22, que responde ao item 3, chama de "sintéticos" os volumes da avaliação, que são dado real de Zurique.
