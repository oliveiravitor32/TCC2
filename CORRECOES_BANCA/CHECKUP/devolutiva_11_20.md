# Checkup da v107 — itens 11 a 20 da devolutiva

Data: 07/12/2026. Só leitura: nenhum arquivo além deste foi alterado.

**Fontes lidas:** `DEVOLUTIVA.md` (itens 11–20), `REBUTTAL.md` (matriz e parágrafos dos itens 11–20 e o quadro 12.Tk), `tcc_v107/` (1.3–1.6, 2.7, 3.3–3.8, 4.1.6–4.2.2, 4.6, 4.7, 5 (abertura), 5.1, 5.3, 5.7–5.10, 5.13, 6.1–6.3, 7.5, 7.12, Apêndice F), `DECISOES.md` (D-06, D-07, D-16 a D-19, D-46, D-47, D-56, D-57, D-60).

**Números conferidos no código:** `modelo/resultados/metricas_zurique.json`, `comparacao_modelos.json`, `impacto_localidade.json`, `conferencia_teto_arvores.json`; `cenarios/resultados/suite_*.json` e `conferencia_h3_verificacao.json`; `bancada/resultados/sessao_*.json`, `conferencia_*.json`, `incerteza_20261206_013834.json`, `energia_bancada_*.json`, `diagnostico_*_20261206_*.json`; `auditoria/resultados/ct33_20261205_170544.json`; `decisao/regras/v6-zurique.toml`; `figuras/figura_implantacao_uml.py`.

**Batem com os arquivos:** MAE e RMSE de 5.3; acerto da faixa; 3,0 % e 11/12 contra a floresta aleatória; 34 % contra a regressão linear; tempos de treino; tercis; 10,94 % do impacto da localidade; teto de árvores; vértices do Quadro 28; razões da Tabela 4; incertezas da Tabela 2 e de [866]; energia de bancada (37,7 mWh; 75,9 %; 1,3 %); 27,9 % × 23,3 % da H3.

**Limite deste checkup:** as figuras não aparecem na extração em texto. A Figura 4 foi conferida pelo script que a gera, não pela imagem do docx.

Situação: **atendido** · **parcial** · **não atendido**. Os `[n]` seguem `tcc_v107/`.

---

## Item 11 — Hipóteses

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 11.0a | Hipóteses na Introdução, depois dos objetivos e antes da justificativa | 1.6 [325]–[333], entre 1.5 e 1.7 | Atendido | — |
| 11.0b | Procedimentos experimentais por hipótese, na Metodologia | 3.7 [539]–[543] | Atendido | 3.7 é curta (262 palavras) e remete às etapas de 3.6, que trazem o detalhe. O procedimento da H3 na suíte ([534], [543]) não tem resultado publicado (D2-01). |
| 11.1 | Identificação individual | 1.6 [327]–[329]: H1, H2, H3 | Atendido | — |
| 11.2 | Fundamentação científica | Quadro 2, linha "Fundamentação": 2.7, 2.6 e 2.8; [326] | Atendido | — |
| 11.3 | Relação com os objetivos específicos | Quadro 2: "P1; objetivos d) e j)" etc. | Atendido | — |
| 11.4 | Variáveis envolvidas | Quadro 2: variável independente e dependente | Atendido | — |
| 11.5 | Procedimentos experimentais | 3.7 e 3.6 (etapas 4, 6, 7 e execuções complementares) | Atendido | Ver D2-01. |
| 11.6 | Métricas de avaliação | Quadro 2: "Variável dependente (métrica)" | Atendido | — |
| 11.7 | Critérios de aceitação | Quadro 2: "Critério de aceitação" | Parcial | O critério da H1 foi fixado depois da execução, e o texto o declara ([541]: "foi explicitado depois da execução"). O REBUTTAL diz o contrário no espírito (D2-02). |
| 11.8 | Resultados obtidos | 6.1 [967]–[969]; 7.5, Quadro 45 | Parcial | O resultado da H3 na suíte, que faz parte do escopo declarado no Quadro 2, não aparece em lugar nenhum (D2-01). |
| 11.9 | Limitações dos experimentos | 6.1; Quadro 45, coluna "Não verificado em condição real"; Quadro 2, "Escopo" | Atendido | — |
| 11.10 | Cada hipótese avaliável por evidência experimental | Quadro 2 + 3.7 | Atendido | — |
| 11.11 | Não sustentar hipótese que dependa de condição não investigada | 7.5 [1066]: critério das quatro categorias; Quadro 45 | Atendido | A H2 é dada como "sustentada" para "os limites da ABNT NBR 5101", mas só piso e taxa foram verificados; o RI01, sobre a mesma norma, está "parcialmente atendido" (D2-03). |
| REBUTTAL | Matriz e parágrafo do item 11 | Linha 11; "### Item 11" | Parcial | Seções e quadros corretos (1.6, 3.7, 7.5; Quadros 2 e 45). O parágrafo diz "com a mesma substância, para não formular hipótese depois do resultado", mas não informa que o critério comparativo da H1 foi explicitado depois da execução (D2-02). |

## Item 12 — Reorganização dos conteúdos

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 12.T1 | Termos-chave → Fundamentação | 2.2 | Atendido | Conferido pelo título; conteúdo não relido. |
| 12.T2 | Afirmações sobre viabilidade, benefícios e segurança → Justificativa ou Conclusões | Ficaram em 1.4 [301], qualificadas (D-07); Quadro 1 em 1.4.1 | **Não atendido ao pé da letra** | A Introdução continua a antecipar resultados: Quadro 1 traz "667.200 passos verificados sem violação; latência de 1,03 s a 1,47 s", e [301] diz que o comportamento "não pode transgredir os limites da ABNT NBR 5101" (D2-05). A matriz do REBUTTAL diz que os 24 trechos foram levados ao destino indicado (D2-04). |
| 12.T3 | Estimativa de consumo → Metodologia | 3.8; 1.7 [343] só cita benefícios esperados | Atendido | — |
| 12.T4 | Hipóteses → Introdução | 1.6 | Atendido | — |
| 12.T5–T8 | Arquitetura, implantação, nó, critérios de seleção → Desenvolvimento | 4.2, 4.3, 4.4, 4.4.1 | Atendido | T5 e T6 conferidos no texto; T7 e T8 pelo título. |
| 12.T9–T11 | Resultados fotométricos, estabilização, calibração → Resultados | 5.1 (procedimentos em 3.5) | Atendido | 3.5 ficou só com procedimento e especificação. |
| 12.T12 | Diagnóstico → Desenvolvimento | 4.4.2 | Atendido | Pelo título. |
| 12.T13 | Especificação das interfaces e associação espacial → Desenvolvimento | 4.5 e Quadro 21 (4.2.3); **Quadro 36 "Especificação da interface de integração" em 5.7 (Resultados)** | Parcial | A especificação consolidada ficou nos Resultados. O REBUTTAL diz "Desenvolvimento, 4.5" (D2-06). |
| 12.T14 | Resultado da associação com o GeoSampa → Resultados | 5.2 | Atendido | — |
| 12.T15 | Implementação da previsão → Desenvolvimento | 4.6 (operação); treino em 3.3 | Atendido | Coerente com a regra da banca: o treino fica na Metodologia. |
| 12.T16 | Comparação de modelos e sensibilidade → Resultados | 5.3 e 5.9 | Parcial | 3.3 ainda traz resultados: [465] (o resultado do experimento de Zurique) e [469] (melhor iteração 1.999; 0,04164 → 0,04151; 91,42 % → 91,44 %) (D2-07). |
| 12.T17 | Inferência, regras e pertinências → Desenvolvimento | 4.7; confronto com a tabela em 6.2.4 | Atendido | A remissão de 2.7 [405] ainda aponta 4.7 para o confronto (D2-14). |
| 12.T18 | Robustez e limitações → Análise | 6.3 | Atendido | — |
| 12.T19 | Privacidade → Fundamentação | 2.9 | Atendido | Pelo título. |
| 12.T20, T21, T24 | Engenharia de software, arquitetura de referência, banco → Desenvolvimento | 4.1, 4.10, 4.9 | Atendido | — |
| 12.T22 | Cronograma → Apêndice | Apêndice G | Atendido | — |
| 12.T23 | Execução dos testes → Resultados | 5.6 | Atendido | — |
| Regra geral | Separar seções mistas, sem duplicar | — | Parcial | Restam o Quadro 1 com resultados na Introdução, o Quadro 36 nos Resultados e resultados em 3.3. |
| REBUTTAL | Matriz e parágrafo | Linha 12; "### Item 12" e quadro 12.Tk | Parcial | A matriz e o parágrafo dizem que os 24 trechos foram levados ao destino ("Cada um dos 24 trechos da tabela foi levado ao capítulo indicado"); o quadro do próprio REBUTTAL diz que o 12.T2 foi mantido em 1.4 (D2-04). |

## Item 13 — Estrutura acadêmica

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| Cap. 1 | Contextualização, problema, pergunta, delimitação, objetivos, hipóteses, justificativa | 1.1 a 1.7 (+ 1.8 Público-alvo) | Atendido | Na ordem pedida. |
| Cap. 2 | Conceitos, normas, correlatos, lacuna | 2.1 a 2.11 | Atendido | — |
| Cap. 3 | Classificação, fontes, procedimentos, instrumentos, cenários, métricas, critérios, testes | 3.1 a 3.9 | Atendido | Ver D2-07 (resultados em 3.3). |
| Cap. 4 | ES, requisitos, arquitetura, tecnologias, modelos, hardware, firmware, IoT, interfaces, decisão, banco | 4.1 a 4.10 | Atendido | — |
| Cap. 5 | Resultados, testes, medições, falhas, correções | 5.1 a 5.13 | Atendido | 5.7 mistura a concordância com o envelope e a especificação da interface (D2-06). |
| Cap. 6 | Interpretação, hipóteses, literatura, limitações, implicações | 6.1 a 6.4 | Atendido | — |
| Cap. 7 | Síntese, objetivos, pergunta, hipóteses, contribuições, futuros | 7.1 a 7.12 | Atendido | — |
| Guia UNIP | Compatibilidade | — | Atendido | Não reconferido aqui (fora do escopo; ver verificação final). |
| REBUTTAL | Linha 13 e parágrafo | — | Atendido | — |

## Item 14 — Arquitetura

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| Geral | Distinguir implementado, emulado e futuro | Figura 4 (legenda com cinco situações), Quadro 20 "Situação", Figura 13 | Atendido | — |
| 14.1–14.16 | Os 16 elementos | Quadro 20 [657], uma linha por elemento; Figura 4 (pelo script `figura_implantacao_uml.py`) | Atendido | [645] diz que a interface é "a única parte da arquitetura que não corresponde a sistema existente", mas a Figura 4 marca também "Frota e gerador" como simulados (D2-08). |
| Diagramas | UML de componentes ou implantação | Figuras 4 e 13, de implantação UML | Atendido | — |
| 14.17 | Arquitetura implementada, em separado | 4.2.2, Figura 4 | Atendido | — |
| 14.18 | Arquitetura de referência, em separado | 4.10, Figura 13, toda "proposto" | Atendido | — |
| REBUTTAL | Linha 14 e parágrafo | Figuras 4 e 13; Quadro 20; 4.2, 4.2.2, 4.10 | Atendido | Números e seções conferem. |

## Item 15 — Requisitos e matriz de rastreabilidade

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 15.1 | Funcionais | Quadro 13 (RF01–RF12), com critério de aceitação | Atendido | — |
| 15.2 | Não funcionais | Quadro 14 (RNF01–RNF09) | Atendido | — |
| 15.3 | Institucionais | 4.1.6, Quadro 15 (RI01–RI08) | Atendido | — |
| 15.4 | IoT | Quadro 17; RI07 → Quadro 40 | Atendido | — |
| 15.5 | Segurança | Quadro 17 | Atendido | — |
| 15.6 | Comunicação | Quadro 17; Quadro 21 | Atendido | — |
| 15.7 | Desempenho | Quadro 17: RNF03/RI02; CT31 | Atendido | — |
| 15.8 | Integração | Quadro 17; Quadro 36 | Atendido | — |
| 15.9 | Restrições tecnológicas | Quadro 16 (RT01–RT06) | Atendido | — |
| 15.10 | Critérios de aceitação | Quadro 13 (coluna), Quadro 14, Apêndice I | Atendido | — |
| Matriz | Objetivo → requisito → funcionalidade → caso de uso → teste → evidência | 5.13, Quadro 41 | Atendido | — |
| Situação | Integral, parcial ou não atendido, com evidência | Quadro 41, última coluna; critério em [960] | Atendido | RNF04 "Atendido" apoia-se só na 2ª execução do CT33; a 1ª, sobre 668.096 decisões da base vigente, foi reprovada, e o arquivo está citado no Apêndice B (D2-10, D2-11). |
| Obrigatórios não atendidos | Complementar e validar | [964]: nenhum não atendido; 2 parciais (RI01, RI03), que dependem de instalação real | Atendido | — |
| REBUTTAL | Linha 15 e parágrafo | Quadros 13, 15, 16, 17 e 41; 4.1.3, 4.1.6, 4.1.7, 5.13 | Parcial | Números e quadros conferem. A frase "As decisões gravadas foram reconstituídas exatamente" é mais ampla que a evidência (D2-10). |

## Item 16 — Modelo preditivo

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 16.1 | Origem e características dos dados | Quadro 5; 3.3 [465], [468]; Apêndice H | Atendido | — |
| 16.2 | Variáveis independentes | Quadro 5: "17 atributos"; [468] | Atendido | Conferido: 17 no `metricas_zurique.json`. |
| 16.3 | Variável-alvo | Quadro 5; [468] | Atendido | — |
| 16.4 | Granularidade temporal | Quadro 5 | Atendido | — |
| 16.5 | Granularidade espacial | Quadro 5 | Atendido | — |
| 16.6 | Preparação dos dados | Quadro 5; [468] | Atendido | — |
| 16.7 | Justificativa dos modelos | Quadro 5; 2.8 | Atendido | — |
| 16.8 | Parâmetros e hiperparâmetros | [469]; Quadro 5 | Atendido | Sem busca de hiperparâmetros, declarado (6.3 [1013]). |
| 16.9 | Estratégia de treinamento | [469]; Quadro 5 | Atendido | — |
| 16.10 | Validação e teste | Quadro 5; 5.3 | Atendido | 404.211 blocos conferidos. |
| 16.11 | Separação temporal | Quadro 5; [468] | Atendido | — |
| 16.12 | Métricas | Quadro 5; 5.3 | Parcial | O Quadro 5 promete MAE e RMSE "em todas as horas e à noite"; 5.3 só dá os de todas as horas (D2-12). |
| 16.13 | Comparação entre modelos | 5.3 [878]–[880]; Tabela 6 | Atendido | Números conferidos. |
| 16.14 | Testes de sensibilidade | 5.3 [881]–[882]; 3.3 [469] | Atendido | Parte dos números está em 3.3 (D2-07). |
| 16.15 | Limitações | 6.3 [1012]–[1013]; 3.2.4 | Atendido | — |
| Outras localidades | Investigar o impacto de dados de outra localidade ou emulados | 5.3 [882] (10,94 % dos blocos mudam de faixa); 6.3 [1012] | Atendido | Análise descritiva feita depois, declarada como tal (D-47). |
| SP | Cenários representativos de SP, se possível | 3.2.4; 3.3 [464] (não há série municipal) | Atendido | Justificado. |
| Restrição das conclusões | Conclusões restritas às condições avaliadas | 6.3 [1012]: "restritas às condições experimentais avaliadas" | Atendido | — |
| REBUTTAL | Linha 16 e parágrafo | Quadro 5; 3.3, 5.3, 6.3 | Atendido | "um em cada nove" ≈ 10,94 %. "Os dados emulados não entram…" está em 6.3 [1012]. |

## Item 17 — Inferência fuzzy

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 17.1 | Justificativa da escolha | 2.7 [403]–[406]; Quadro 29 | Atendido | [405] remete o confronto com a tabela a 4.7, que não o contém (D2-14). Os próprios resultados (5.9, 6.2.4) dizem que a pertinência parcial é substituível; o texto o declara. |
| 17.2 | Variáveis de entrada | Quadro 27; Quadro 29 | Atendido | — |
| 17.3 | Variáveis de saída | [779]; Quadro 28 | Atendido | — |
| 17.4 | Universos de discurso | Quadro 28 | Atendido | — |
| 17.5 | Conjuntos fuzzy | Quadro 28 | Atendido | "Madrugada" e "pré-amanhecer" não entram em regra nenhuma (D2-16). |
| 17.6 | Funções de pertinência | Quadro 28; [774] | Atendido | Vértices conferidos no `v6-zurique.toml`. |
| 17.7 | Base de regras | [781]; Quadro 49 (Apêndice F) | Atendido | A origem das regras é descrita de três formas diferentes (D2-15). |
| 17.8 | Método de inferência | [781]; Quadro 29 | Atendido | — |
| 17.9 | Defuzificação | Quadro 29: centroide, 1.001 pontos | Atendido | Conferido em `inferencia.py`. |
| 17.10 | Critérios dos níveis | [779]; Quadro 29 | Atendido | — |
| 17.11 | Restrições normativas | [784]–[787]; Quadro 29 | Atendido | — |
| 17.12 | Situações excepcionais | [788]–[789]; Quadro 29 | Atendido | — |
| Justificativa técnica | Funções de pertinência e regras tecnicamente justificadas | [772]–[775]; Quadro 49 | Parcial | Faixa horária e meia largura da rampa declaradas como critério dos autores (correto). R1 e R7 têm origem "Domínio", com justificativa que remete ao Quadro 27 (D2-15). O "56 %" de [772] não foi achado em arquivo de resultado (D2-13). |
| Testes por condição | Movimentação, horário, demanda, indisponibilidade de dados | 5.10, Quadro 37 (15 casos) | Atendido | — |
| Coerência | Decisões coerentes com os critérios | 5.10 [937]–[938]; 6.3 [1037]; 7.12 [1107] | Atendido | A não monotonia está declarada (D-46). |
| REBUTTAL | Linha 17 e parágrafo | Quadros 28, 29 e 37; 4.7, 5.10, 6.3, 7.12 | Atendido | Tudo confere. |

## Item 18 — Conformidade normativa

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| Normas | Identificar as normas, com a edição da NBR 5101 | 3.4 [482] | Atendido | — |
| Consideração | Como os requisitos entram no mecanismo | Quadro 7, coluna "Como o trabalho o considera"; 4.7 | Atendido | — |
| 18.1 | Classificação das vias | [477]; Quadro 7 | Atendido | No Quadro 7, "(Tabela 6)" é da norma, mas pode ser lida como a Tabela 6 do TCC (5.9). |
| 18.2 | Tráfego de veículos | Quadro 7 | Atendido | Declarado como fora da decisão. |
| 18.3 | Pedestres | Quadro 7 | Atendido | — |
| 18.4 | Iluminância ou luminância | Quadro 7 | Atendido | — |
| 18.5 | Uniformidade | Quadro 7: "Não tratada" | Atendido | Declarado. |
| 18.6 | Visibilidade | Quadro 7 | Atendido | — |
| 18.7 | Limites operacionais | Quadro 7; 4.7 | Atendido | — |
| 18.8 | Segurança | Quadro 7 | Atendido | — |
| Bancada × instalação | Distinguir o que é verificável em bancada | Quadro 7, duas últimas colunas | Atendido | — |
| Não-comprovação | Bancada não comprova conformidade | [486]; [489] | Atendido | A pergunta (1.3), o objetivo geral (1.5.1) e a H2 continuam a falar em não violar "a ABNT NBR 5101" ou "os limites da ABNT NBR 5101", sem restringir a piso e taxa (D2-03). |
| REBUTTAL | Linha 18 e parágrafo | Quadro 7; 3.4 | Atendido | — |

## Item 19 — Metodologia experimental e fotometria

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 19.1 | Características da bancada | 3.5.2 [506]; Quadro 9; Quadro 8 | Atendido | — |
| 19.2 | Especificação dos instrumentos | Quadro 9, linha "Instrumentos" | Atendido | — |
| 19.3 | Calibração ou verificação | 3.5.3 [515]–[516]; 5.1, Tabela 1 | **Parcial** | Falta na Tabela 1 a calibração de 06/12/2026 (sessão 130), com duas conferências reprovadas e uma aprovada (D2-17). |
| 19.4 | Posição dos sensores | [506]; Quadro 9 | Atendido | — |
| 19.5 | Distância sensor–fonte | [506]: 0,437 m | Atendido | — |
| 19.6 | Condições ambientais | [506]; Quadro 9 | Atendido | Declaradas como não controladas (limitação em 6.3). |
| 19.7 | Iluminação externa | [507]; Quadro 9; 5.1 [865] | Atendido | — |
| 19.8 | Estabilização | [508]; 5.1 [859], [865] | Atendido | — |
| 19.9 | Quantidade de medições | Quadro 9 | Atendido | — |
| 19.10 | Repetibilidade | [514]–[515]; 5.1 [860], Tabela 1 | Parcial | [514] promete que a curva da varredura "é levantada e reportada" para monotonicidade e linearidade; 5.1 não a reporta (D2-18). |
| 19.11 | Incertezas | [518]–[522]; Tabela 2 | Parcial | Feita só para as cinco calibrações até 22/11, e a Tabela 2 chama de "vigente" a calibração de 22/11, que foi substituída em 06/12 (D2-17). |
| 19.12 | Limitações dos instrumentos | Quadro 9; 6.3 | Atendido | — |
| Lugar | Procedimento na Metodologia, valores nos Resultados | 3.5 só procedimento; 5.1 valores | Atendido | — |
| Reprodução | Permitir reproduzir e avaliar a confiabilidade | 3.5; Apêndice B | Atendido | — |
| REBUTTAL | Linha 19 e parágrafo | Quadro 9; Tabelas 1 e 2; 3.5.2, 3.5.3, 5.1, 6.3 | **Parcial** | "A Seção 5.1 reúne agora as cinco calibrações e as doze conferências feitas": no repositório há seis e quinze (D2-17). |

## Item 20 — Consumo energético

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 20.1 | Convencional | Tabela 4: fluxo pleno constante; [562] | Atendido | — |
| 20.2 | Programação horária | Tabela 4: horário fixo 0 h–5 h | Atendido | — |
| 20.3 | Adaptativa | Tabela 4: "Adaptativo, com tabela em degraus e previsão"; [562] | Parcial | A "atenuação por regras fixas" é a mesma base de regras e a mesma previsão, sem a pertinência parcial; não é um regime adaptativo independente. O nome muda entre [562], a Tabela 4 e o REBUTTAL (D2-21). |
| 20.4 | Mecanismo proposto | Tabela 4: adaptativo com previsão | Atendido | — |
| 20.5 | Potência | Quadro 10; Quadro 11; [919] | Atendido | — |
| 20.6 | Tempo de funcionamento | [920]: ~18,7 h na suíte; 8 × 12 h | Atendido | 13.440 × 5 s = 18,67 h, confere. |
| 20.7 | Níveis de intensidade | Quadro 11; 3.4 | Atendido | — |
| 20.8 | Perfil de consumo | [920]; Figura 17 | Atendido | Perfil em fração do pleno, sob a proporcionalidade (declarado). |
| 20.9 | Luminárias | Quadro 10 | Atendido | — |
| 20.10 | Relação luz × potência | [547]; [565]; [920]; Quadro 11 | Parcial | Na bancada, potência ∝ ciclo é argumento da modulação (não medido), e luz ∝ ciclo é sustentada por dois pontos de uma calibração, com 3,5 % de diferença (D2-22). |
| 20.11 | Premissas | Quadro 10; Quadro 11; [565] | Atendido | — |
| 20.12 | Cálculo | Equações (4) a (8); [560] | Atendido | — |
| 20.13 | Resultados das medições | Quadro 11: "Nenhum valor medido" | Não atendido (justificado) | Sem medição elétrica; declarado. Só a iluminância é medida (D2-24). |
| 20.14 | Estimativas de economia | 5.8 [918], [920] | Atendido | — |
| 20.15 | Limitações | [565]–[567]; 6.3 [1014] | Atendido | — |
| Medido × estimado | Distinguir | Quadro 11, coluna "Natureza" | Atendido | — |
| Não proporcionalidade automática | Fundamentar luz × consumo | [565]; equação (8); [920] | Atendido | — |
| Projeção municipal | Como projeção condicionada, não resultado | [567]: não feita | Atendido | Ainda há "projeção para o parque" ([1014]) e "valores absolutos de economia" ([561]) (D2-23). |
| REBUTTAL | Linha 20 e parágrafo | Quadro 11; Tabela 4; 3.8, 5.8 | Atendido | — |

---

## Achados

### D2-01 — Resultado da H3 na suíte não aparece no texto
- **Severidade:** A
- **Onde:** Quadro 2 (1.6), linha "Escopo da avaliação", H3; 3.6 [534]; 3.7 [543]; 6.1 [969]; Quadro 45; 7.2 [1055].
- **O que está escrito:** o escopo da H3 é "Noites reais de outra cidade e suíte de cenários". Em 3.6 [534], a primeira execução complementar repete a suíte sem previsão e "compara-se a fração da janela de baixa demanda consumida em transição, métrica de H3". Os resultados (6.1, Quadro 45, 7.2) só dão as noites reais: 27,9 % × 23,3 %.
- **Por que é problema:** há procedimento declarado sem resultado. Um avaliador hostil pergunta se o resultado foi omitido por ser ruim. Não foi: tem o mesmo sentido.
- **Evidência:** `Codigo/cenarios/resultados/conferencia_h3_verificacao.json`, bloco "suite" (somado de `suite_antecipado.json` e `suite_reativo.json`, de 09/10/2026): `fracao_em_transicao_antecipado` 0,4718 e `_reativo` 0,4044; nível antecipado nunca abaixo do reativo nos 13.440 passos. Busca por "47,2" e "40,4" na v107: nada.
- **Proposta:** em 5.9 (ou em 5.7) e em 6.1 [969], acrescentar: "Na suíte de cenários, a fração foi de 47,2 % com a previsão e de 40,4 % no modo reativo." No Quadro 45, coluna "Evidências" da H3, citar também a suíte.

### D2-02 — Critério da H1 fixado depois da execução: o REBUTTAL e o Quadro 45 não dizem
- **Severidade:** B
- **Onde:** 3.7 [541]; Quadro 45 (H1); REBUTTAL, "### Item 11".
- **O que está escrito:** 3.7: "o critério comparativo […] foi explicitado depois da execução, na revisão do texto". REBUTTAL: "com a mesma substância, para não formular hipótese depois do resultado: a H1 foi operacionalizada pela aderência ao envelope esperado".
- **Por que é problema:** a avaliação da H1 combina critério escolhido depois do resultado com envelope definido pelos autores. O texto declara isso em 3.7; o REBUTTAL e a síntese (Quadro 45) não. Um leitor que lê só a carta e a síntese vê o contrário do que 3.7 diz. Decisão de origem: D-17 (que mandou declarar).
- **Evidência:** [541]; D-17 em `DECISOES.md`.
- **Proposta:** no REBUTTAL, depois de "operacionalizada pela aderência ao envelope esperado", acrescentar: "; o critério comparativo foi explicitado nesta revisão, depois da execução, como o texto declara em 3.7". No Quadro 45, justificativa da H1, acrescentar: "o critério comparativo foi explicitado depois da execução (3.7)".

### D2-03 — "Limites da ABNT NBR 5101" mais amplo que o verificado
- **Severidade:** B
- **Onde:** H2 [328]; pergunta 1.3 [292]; objetivo geral [312]; Quadro 45 (H2: "Sustentada"); Quadro 41, RI01 ("Parcialmente atendido").
- **O que está escrito:** H2: "impede, em todas as decisões, a violação dos limites da ABNT NBR 5101". O que se verifica é piso e taxa de dimerização (Quadro 2, métrica).
- **Por que é problema:** a mesma norma aparece como hipótese "sustentada" (H2) e como requisito "parcialmente atendido" (RI01). O Quadro 7 mostra que média, uniformidade e visibilidade não foram avaliadas. A banca (item 18) proíbe apresentar a bancada como comprovação de conformidade. O enunciado da H2 foi fixado em D-16, mas a contradição com o RI01 é real.
- **Evidência:** Quadro 2 (métrica da H2); Quadro 7; Quadro 41 (RI01); [964].
- **Proposta:** sem mudar o enunciado (D-16), escrever no Quadro 45, coluna "Justificativa" da H2: "Os limites verificados são os de dimerização — piso da classe mínima e taxa de decréscimo; média, uniformidade e visibilidade dependem da instalação (RI01, Quadro 7)". Na pergunta e no objetivo geral, se os autores aceitarem: "sem violar os limites de dimerização da ABNT NBR 5101".

### D2-04 — REBUTTAL do item 12 diz que os 24 trechos foram movidos; o 12.T2 não foi
- **Severidade:** A
- **Onde:** REBUTTAL, linha 12 da matriz ("Os 24 trechos da tabela 12.T1–12.T24 levados ao capítulo indicado") e parágrafo do item 12 ("Cada um dos 24 trechos da tabela foi levado ao capítulo indicado").
- **O que está escrito:** o quadro logo abaixo, no mesmo REBUTTAL: "12.T2 | … | Mantidas na delimitação (1.4)".
- **Por que é problema:** a carta se contradiz. A banca pediu Justificativa ou Conclusões, e o trecho ficou na Introdução por decisão (D-07).
- **Evidência:** REBUTTAL, linhas 26, 85 e 90; 1.4 [301]; PLANO, linha do item 12 ("12.T2: [212]–[213] ficam em 1.4, por D-07").
- **Proposta:** matriz: "23 dos 24 trechos levados ao capítulo indicado; as três afirmações do 12.T2 mantidas na delimitação, qualificadas pela evidência". Parágrafo: "Cada trecho foi levado ao capítulo indicado, salvo as três afirmações do 12.T2, que permanecem na delimitação, cada uma marcada com o nível de viabilidade e a evidência, e cuja resposta está nas Conclusões."

### D2-05 — A Introdução ainda antecipa resultados
- **Severidade:** B
- **Onde:** 1.4 [301] ("não pode transgredir os limites da ABNT NBR 5101"); Quadro 1 em 1.4.1, linha "Técnica experimental" ("667.200 passos verificados sem violação; latência de 1,03 s a 1,47 s") e linha "Escala municipal" ("cerca de 170 mensagens por segundo").
- **O que está escrito:** ver acima.
- **Por que é problema:** a crítica 12 da banca é literal: "A Introdução incorpora conceitos teóricos e antecipa conclusões". Os resultados numéricos no Quadro 1 são o exemplo mais visível. Decisão de origem: D-06 (conteúdo do Quadro 1) e D-07 (manter as afirmações). Não se pede reabrir a decisão de manter o quadro, só tirar os números.
- **Evidência:** [307], [301].
- **Proposta:** no Quadro 1, trocar os números pelo que foi feito e pela remissão: "Fluxo completo em bancada; verificação do piso e da taxa em todas as decisões da suíte; latência medida; diagnóstico; retorno ao pleno na falta de comando; MQTT com TLS (resultados em 5.4, 5.5 e 5.11)". Em [301]: "não pode transgredir" → "foi concebido para não transgredir os limites de dimerização da ABNT NBR 5101, o que se verifica em 5.4".

### D2-06 — Especificação da interface (Quadro 36) nos Resultados, contra o 12.T13
- **Severidade:** B
- **Onde:** 5.7 [903]–[906]; REBUTTAL, quadro 12.Tk, linha 12.T13 ("Desenvolvimento, 4.5").
- **O que está escrito:** "5.7 Concordância com o envelope esperado e especificação da interface"; Quadro 36 – "Especificação da interface de integração".
- **Por que é problema:** a banca mandou "Especificação das interfaces e associação espacial → Desenvolvimento". A especificação consolidada ficou nos Resultados, e o REBUTTAL indica só 4.5. Há defesa possível: a especificação é produto do objetivo b) ([618], [532]). Mas ela precisa estar escrita.
- **Evidência:** [904]–[906]; REBUTTAL, linha 101.
- **Proposta (mínima):** no REBUTTAL, linha 12.T13: "Desenvolvimento, 4.5 e Quadro 21; a especificação consolidada, produto do objetivo b), em 5.7 (Quadro 36)". Alternativa: levar o Quadro 36 para 4.5 e deixar em 5.7 só a remissão.

### D2-07 — Resultados da previsão dentro da Metodologia (3.3)
- **Severidade:** B
- **Onde:** 3.3 [465] ("a vantagem do modelo sobre a melhor referência simples aparece na resolução de 15 min e desaparece com os mesmos dados somados por hora"); [469] ("A melhor iteração foi a de número 1.999 […] o erro absoluto médio no ano de teste caiu 0,3 %, de 0,04164 para 0,04151, e o acerto da faixa à noite passou de 91,42 % para 91,44 %"); Quadro 5, linha "Estratégia de treinamento".
- **Por que é problema:** a regra geral do item 12 diz que valores medidos vão para Resultados. O REBUTTAL do item 12 diz que procedimento e resultado foram separados "sem duplicar". A conferência do teto está em 3.3 e em 6.3 [1013], mas não em 5.3. Decisão de origem: D-47 ("resultado em 3.3, no Quadro 5 e em 6.3").
- **Evidência:** [469]; 5.3 não traz o teto de árvores.
- **Proposta:** em 3.3, deixar o procedimento ("a conferência repete o treino com teto de 5.000 árvores"). Levar os números para 5.3: "Com teto de 5.000 árvores, a parada atuou na iteração 2.542, e o erro absoluto médio caiu 0,3 % (0,04164 → 0,04151)". Em [465], trocar o resultado por "(resultado na Tabela 6, 5.9)".

### D2-08 — "Única parte" que não corresponde a sistema existente
- **Severidade:** C
- **Onde:** 4.2.2 [645].
- **O que está escrito:** "É o componente que emula a plataforma municipal e a única parte da arquitetura que não corresponde a sistema existente".
- **Por que é problema:** o Quadro 20 lista também o formulário do painel, a suíte e os nós simulados como emulados ou simulados, e a Figura 4 marca "Frota e gerador" como "simulado". Vai contra a distinção pedida no item 14.
- **Proposta:** "a única parte da arquitetura que ocupa o lugar de um sistema municipal existente".

### D2-09 — Remissão a 4.2.2 dentro de 4.2.2
- **Severidade:** C
- **Onde:** 4.2.2 [650]: "a da plataforma ou a do formulário de demonstração do painel, distinta dela (4.2.2)".
- **Proposta:** retirar "(4.2.2)" ou trocar por "([649])".

### D2-10 — REBUTTAL do item 15: "As decisões gravadas foram reconstituídas exatamente"
- **Severidade:** A
- **Onde:** REBUTTAL, "### Item 15", penúltima frase.
- **O que está escrito:** "As decisões gravadas foram reconstituídas exatamente".
- **Por que é problema:** a frase vale para todas as decisões gravadas. A evidência cobre as 842 decisões de uma hora de 05/12 e as 648 do CT34, gravadas depois da mudança de precisão da entrada. A 1ª execução do CT33 cobriu as 668.096 decisões da base vigente gravadas de 10/10 a 05/12 e foi **reprovada**: 8.437 com nível emitido diferente em 0,001; 48.611 com degrau e 70.976 com ativações diferentes. O arquivo dessa execução está citado no Apêndice B. Decisão de origem: D-57 ("coloca só a aprovação"); a frase da carta vai além dela.
- **Evidência:** `Codigo/auditoria/resultados/ct33_20261205_170544.json` (`criterio_ct33.situacao: "reprovado"`; `v6-zurique.emitido_divergente: 8437`); Apêndice B [linha "5.6 — reconstituição…"]; 5.6 [897].
- **Proposta:** "As 842 decisões do ambiente implantado e as 648 da suíte, gravadas com a entrada em precisão total, foram reconstituídas exatamente".

### D2-11 — 6.3 declara a divergência da base anterior e cala a da base vigente
- **Severidade:** B
- **Onde:** 6.3 [1033]; Quadro 41, RNF04.
- **O que está escrito:** "foi o que ocorreu com as 180.679 decisões tomadas com a base anterior […], das quais 126 […] divergiram".
- **Por que é problema:** quem abrir o arquivo citado no Apêndice B lê "reprovado" na população principal (v6), que é a da maioria dos resultados. O texto só fala da v4, e o leitor pode concluir que a omissão foi seletiva. Pelo critério de [960], o RNF04 continua "Atendido", porque o CT33 aprovado o satisfaz. Mas a limitação está incompleta. Decisão de origem: D-57, que levou a 6.3 "só como fato" a divergência v4.
- **Evidência:** a mesma do D2-10.
- **Proposta (uma frase, depois de "…cabe ao nó (Apêndice B)."):** "Nas decisões da base vigente gravadas até 5 de dezembro de 2026, a entrada tinha quatro casas decimais, e 8.437 das 668.096 diferem da reexecução em 0,001 no nível; a entrada passou a ser gravada com precisão total, e a reconstituição exata vale a partir daí (5.6)."

### D2-12 — Quadro 5 promete métricas noturnas que 5.3 não dá
- **Severidade:** C
- **Onde:** Quadro 5, linha "Métricas de desempenho" ("em todas as horas e à noite"); 5.3 [878].
- **Por que é problema:** o erro noturno do modelo em operação não aparece em 5.3. O 0,023 da Tabela 6 é do experimento, com outro protocolo.
- **Evidência:** `metricas_zurique.json`: `mae_noite` 0,0228 (XGBoost), 0,0390 (média sazonal), 0,0469 (persistência), 0,0357 (semana anterior).
- **Proposta:** em 5.3 [878], acrescentar: "À noite, o erro absoluto médio foi de 0,023, contra 0,036 da semana anterior, 0,039 da média sazonal e 0,047 da persistência." Ou tirar "e à noite" do Quadro 5.

### D2-13 — "56 % dos blocos do treino na faixa baixa" sem arquivo de origem localizado
- **Severidade:** C
- **Onde:** 4.7 [772].
- **O que está escrito:** "no período noturno, em que o sistema decide, 56 % dos blocos do treino ficam na faixa baixa". 5.3 [882] dá 62,35 % para os blocos noturnos do teste, sem as rampas.
- **Por que é problema:** os dois números são de populações diferentes (treino × teste), mas o leitor tende a compará-los. Não achei o 56 % em `modelo/resultados/*.json` nem nos protocolos.
- **Proposta:** os autores conferem a origem do 56 %. Em [772], "56 % dos blocos noturnos do treino (2016–2018)" e, em [882], manter "do ano de teste", para separar as duas populações.

### D2-14 — 2.7 remete a 4.7 um confronto que saiu de lá
- **Severidade:** A
- **Onde:** 2.7 [405].
- **O que está escrito:** "razão pela qual a escolha é confrontada com essa alternativa em 4.7 e em 5.9".
- **Por que é problema:** 4.7 não tem o confronto com a tabela em degraus. Ele foi para 6.2.4 [989], como diz o próprio REBUTTAL (12.T17: "a comparação com a tabela em degraus foi para a Discussão, 6.2").
- **Evidência:** busca de "degraus" em 4.7: só [772] e [779], sobre degraus de classe.
- **Proposta:** "em 5.9 e em 6.2.4".

### D2-15 — A origem das regras é descrita de três formas
- **Severidade:** B
- **Onde:** 2.7 [404] ("prescrição normativa ou critério de projeto dos autores"); 4.7 [780] ("tem duas origens: as prescrições da ABNT NBR 5101 […] e critérios de projeto dos autores"); Quadro 29 ("origem declarada na norma, na literatura ou no domínio"); Quadro 49 (R3 e R6 "Literatura"; R1 e R7 "Domínio").
- **Por que é problema:** o item 17 pede que as regras sejam "tecnicamente justificadas". "Domínio" não diz de quem é o critério, e a justificativa de R1 e R7 remete ao Quadro 27, também dos autores. Um avaliador hostil chama isso de justificativa circular.
- **Proposta:** Quadro 49: "Domínio:" → "Critério dos autores:" nas linhas R1 e R7. Em [780] e [404]: "três origens: prescrições da ABNT NBR 5101, literatura de previsão de demanda e critérios de projeto dos autores". Quadro 29: "na norma, na literatura ou em critério dos autores".

### D2-16 — Conjuntos da faixa horária sem uso; descrição repetida
- **Severidade:** C
- **Onde:** Quadro 28 (madrugada e pré-amanhecer); Quadro 29 ("Conjuntos nebulosos"); 4.7 [775] e [781].
- **O que está escrito:** a faixa horária "participa de uma única regra" (R7, início da noite). Mesmo assim, madrugada e pré-amanhecer têm parâmetros publicados. [781] repete [775]: "A faixa horária é medida em horas desde as 18 h e dividida em início da noite, madrugada e pré-amanhecer".
- **Por que é problema:** dois conjuntos com vértices declarados não influem em nenhuma decisão, o que contraria a base "pequena e legível" defendida em 2.7.
- **Proposta:** no Quadro 28, nota: "madrugada e pré-amanhecer não figuram em regra da base vigente". Retirar a frase repetida de [781].

### D2-17 — Calibração e conferências de 06/12 fora da Tabela 1; "calibração vigente" desatualizada
- **Severidade:** A
- **Onde:** 5.1 [861], Tabela 1, [866], Tabela 2 (título e fonte); REBUTTAL, "### Item 19".
- **O que está escrito:** "a Tabela 1 reúne as cinco calibrações […] Das doze conferências, seis foram aprovadas […] e seis reprovadas"; "A calibração vigente desde 22 de novembro […] foi aprovada nas três conferências seguintes, e no ensaio de estabilização de 6 de dezembro […] o arranjo não se deslocou nesse intervalo"; Tabela 2: "na calibração vigente", com os registros de 22/11. REBUTTAL: "A Seção 5.1 reúne agora as cinco calibrações e as doze conferências feitas".
- **Por que é problema:** em 06/12, às 14h32 e 14h34, duas conferências com a calibração de 22/11 (sessão 124) foram **reprovadas** (razão 0,95–0,96). Às 14h39, a sessão 130 recalibrou a bancada, e a conferência seguinte foi aprovada (0,996–1,009). O ensaio do diagnóstico de 06/12 (5.5 [889], base do objetivo i e do item 26) foi feito às 14h49 e 15h09, **com a calibração 130**, que o texto não menciona. São seis calibrações e quinze conferências (sete aprovadas, oito reprovadas). A frase "o arranjo não se deslocou" é desmentida no mesmo dia, e a "calibração vigente" da Tabela 2 já não é a vigente.
- **Evidência:** `bancada/resultados/conferencia_20261206_143202.json` e `_143427.json` (`aprovada: false`, tabela 124); `sessao_130.json` (17:39 UTC; teto 1,902; ciclo 2192/4095 = 53,5 % e 1126/4095 = 27,5 %); `conferencia_20261206_143957.json` (aprovada, tabela 130); `diagnostico_falha_20261206_144950.json`; `incerteza_20261206_013834.json` (gerado às 01h38 de 06/12, antes da sessão 130, por isso sem ela).
- **Proposta:**
  1. Tabela 1: linha nova "130 (06/12/2026) | Atual | 1,90 | 53,5; 27,5 | [a calcular] | 1 aprovada (0,996 a 1,009)". Na linha 124: "3 aprovadas (0,981 a 1,000); 2 reprovadas (0,95 a 0,96)".
  2. [861]: "refeita quatro vezes", "seis calibrações", "Das quinze conferências, sete foram aprovadas […] e oito reprovadas, […] uma em 10 de outubro, cinco em 22 de novembro e duas em 6 de dezembro de 2026". Trocar "o arranjo não se deslocou nesse intervalo" por "na tarde do mesmo dia, antes do ensaio do diagnóstico (5.5), duas conferências foram reprovadas e a calibração foi refeita".
  3. Tabela 2: dizer "calibração de 22 de novembro de 2026" em vez de "vigente", ou recalcular com a 130 por `bancada/incerteza.py`. Em [866], "Nas seis calibrações".
  4. REBUTTAL, item 19: "as seis calibrações e as quinze conferências".

### D2-18 — A curva da varredura é prometida e não é reportada
- **Severidade:** A
- **Onde:** 3.5.3 [514]; [517]; 5.1.
- **O que está escrito:** [514]: "o ciclo de trabalho é varrido em degraus ao longo de toda a excursão, e a curva de iluminância resultante é levantada e reportada, por ser a propriedade de que dependem as afirmações relativas". [517]: "Afirma repetibilidade, monotonicidade e consistência interna da escala".
- **Por que é problema:** 5.1 não traz a curva, nenhuma medida de monotonicidade nem de linearidade. A busca por "monoton" e "linearidade" fora de 3.5 só acha a não monotonia da base de regras. Os subitens 19.3 e 19.10 tocam exatamente esse ponto, e a proporcionalidade usada na energia ([920]) depende dele.
- **Evidência:** os arquivos `sessao_*.json` trazem `monotona: true` e as séries da varredura; o texto não as usa.
- **Proposta:** em 5.1, depois de [860]: "Em todas as calibrações, a iluminância cresceu monotonamente com o ciclo de trabalho nos 33 degraus das três séries; a curva da sessão adotada está no repositório (Apêndice B)". Se os autores quiserem, acrescentar um número de linearidade calculado das séries. Ou, em [514], trocar "é levantada e reportada" por "é levantada e conferida quanto à monotonia".

### D2-19 — A conferência seguinte à sessão adotada para CT15–CT20 foi reprovada
- **Severidade:** B
- **Onde:** 5.1 [860], [861]; Tabela 1, linha 113.
- **O que está escrito:** "Na sessão adotada para os casos CT15 a CT20 […] 10 lux correspondem a 65,6 %"; Tabela 1: "113 (10/10/2026) | … | 1 reprovada (1,10 a 1,11)".
- **Por que é problema:** a calibração usada nos casos de bancada não teve nenhuma conferência aprovada. A seguinte, no mesmo dia e depois dos casos, deu 10 % acima. Um avaliador hostil conclui que a bancada já estava deslocada durante os casos. Há defesa: os casos medem tempo e razão, e [512]–[513] já argumenta a insensibilidade ao erro de escala. Mas o texto não liga as duas coisas.
- **Evidência:** `conferencia_20261010_162137.json` (19:21 UTC, tabela 113, reprovada); `ct15_ct17_latencia_20261010_002653.json` e `energia_bancada_rampa_20261010.json` (madrugada de 10/10, antes da conferência).
- **Proposta:** em [861], acrescentar: "A conferência da sessão adotada, feita na tarde de 10 de outubro, depois dos casos CT15 a CT20, foi reprovada; os resultados desses casos são de tempo e de razão relativa, insensíveis a um fator de escala constante (3.5.3)." Os autores confirmam a ordem dos horários.

### D2-20 — "Três subseções seguintes" em 3.5.1
- **Severidade:** C
- **Onde:** 3.5.1 [489]: "antes de expor os procedimentos das três subseções seguintes".
- **Por que é problema:** a frase está dentro de 3.5.1, e depois dela só vêm 3.5.2 e 3.5.3.
- **Proposta:** "desta e das duas subseções seguintes".

### D2-21 — O regime "adaptativo" do item 20 é o próprio mecanismo sem a pertinência parcial
- **Severidade:** B
- **Onde:** 3.8 [562]; Tabela 4 (linha "Adaptativo, com tabela em degraus e previsão"); REBUTTAL, item 20 ("a atenuação adaptativa por regras fixas").
- **O que está escrito:** [562]: "o regime adaptativo é avaliado em duas formas, a atenuação por regras fixas, com a tabela em degraus de 5.9, análoga à comutação entre classes relatada por Pasolini et al. (2024), e o mecanismo proposto".
- **Por que é problema:** o 20.3 pede "iluminação adaptativa" como regime distinto do 20.4. A "tabela em degraus" usa a mesma base de regras, os mesmos tercis e a mesma previsão. A comparação isola só a pertinência parcial e não mede um regime adaptativo convencional, como a comutação por contagem de Pasolini et al., em que não há previsão. O nome também varia: "regras fixas" em [562], "tabela em degraus e previsão" na Tabela 4.
- **Proposta:** Tabela 4: "Atenuação adaptativa por regras fixas (tabela em degraus, com previsão)". Em [562], acrescentar: "Por usar a mesma base, os mesmos tercis e a mesma previsão, essa forma isola o efeito da pertinência parcial, e não representa um regime adaptativo de outra concepção."

### D2-22 — A proporcionalidade luz × potência na bancada repousa em dois pontos e num argumento
- **Severidade:** B
- **Onde:** 5.8 [920]; Quadro 11, linha "Relação entre luz e potência" ("Fundamentada na bancada").
- **O que está escrito:** "A proporcionalidade […] é sustentada na bancada pela calibração: 10 lux a 65,6 % do ciclo e 5 lux a 34,0 % correspondem a 15,2 e a 14,7 lux por unidade de ciclo, diferença de 3,5 %".
- **Por que é problema:** o 20.10 pede a relação entre intensidade e potência "demonstrada ou fundamentada". A potência nunca foi medida: potência ∝ ciclo é argumento físico da modulação ([547]). Luz ∝ ciclo é mostrada com dois pontos de uma calibração, embora a varredura de 33 degraus exista (D2-18). "Sustentada" é forte para isso.
- **Proposta:** "é coerente, na bancada, com a calibração […]; a proporcionalidade entre ciclo e potência decorre da modulação (3.8) e não foi medida". Se os autores quiserem, usar a varredura de 33 degraus no lugar dos dois pontos.

### D2-23 — "Projeção para o parque" e "valores absolutos de economia"
- **Severidade:** C
- **Onde:** 6.3 [1014] ("A projeção para o parque adota luminária de referência"); 3.8 [548] ("A projeção é legítima"); 3.8 [561] ("produz os menores valores absolutos de economia").
- **Por que é problema:** o trabalho diz que não projeta para o parque ([567]) e trocou "economia" por "consumo estimado" em outras partes (item 4). Essas três frases destoam.
- **Proposta:** [1014]: "A estimativa em luminária de referência adota…". [548]: "A transposição para a luminária de referência é legítima…". [561]: "os menores valores absolutos de redução estimada".

### D2-24 — 20.13 ("resultados das medições") sem resposta explícita no REBUTTAL
- **Severidade:** C
- **Onde:** REBUTTAL, linha 20 e parágrafo; Quadro 11.
- **O que está escrito:** "Todo consumo do trabalho é estimado, e não medido".
- **Por que é problema:** a banca pede "resultados das medições" (20.13). A carta responde pela via correta (não houve medição), mas sem citar o subitem nem dizer o que falta para a medição. O avaliador vai procurar o 20.13.
- **Proposta:** no parágrafo do item 20, acrescentar: "O subitem 20.13 não pôde ser atendido com medição elétrica, por ausência de instrumento na bancada; a medição rastreável em equipamento viário está nos trabalhos futuros (7.12)."

---

## Contagem por severidade

| Severidade | Quantidade | Achados |
|---|---|---|
| A — defeito real | 6 | D2-01, D2-04, D2-10, D2-14, D2-17, D2-18 |
| B — explorável por avaliador hostil | 10 | D2-02, D2-03, D2-05, D2-06, D2-07, D2-11, D2-15, D2-19, D2-21, D2-22 |
| C — gosto ou acabamento | 8 | D2-08, D2-09, D2-12, D2-13, D2-16, D2-20, D2-23, D2-24 |
| **Total** | **24** | |

## Os 5 achados mais importantes

1. **D2-17 (A):** a calibração de 06/12 (sessão 130) e duas conferências reprovadas nesse dia não estão na Tabela 1. O ensaio do diagnóstico rodou com essa calibração. A frase "o arranjo não se deslocou" e o "cinco calibrações e doze conferências" do texto e do REBUTTAL ficam falsos para quem abrir o repositório.
2. **D2-01 (A):** a H3 declara a suíte no escopo e no procedimento, mas o resultado da suíte (47,2 % × 40,4 %) não aparece. Basta uma frase em 5.9 e em 6.1.
3. **D2-10 + D2-11 (A/B):** o REBUTTAL diz que "as decisões gravadas foram reconstituídas exatamente". O arquivo citado no Apêndice B mostra a 1ª execução do CT33 reprovada para 668.096 decisões da base vigente, e 6.3 só declara a divergência da base anterior (D-57).
4. **D2-04 (A):** o REBUTTAL afirma, na matriz e no parágrafo, que os 24 trechos foram movidos. O próprio quadro do REBUTTAL mostra o 12.T2 mantido em 1.4 (D-07), e a Introdução ainda traz resultados numéricos no Quadro 1 (D2-05).
5. **D2-18 (A):** 3.5.3 promete reportar a curva da varredura (monotonicidade e linearidade), e 5.1 não a reporta. É a base da proporcionalidade usada na energia (D2-22).
