# Carta de resposta à banca (rebuttal) e matriz de atendimento às correções

> Rascunho acumulado: um bloco por item, escrito quando o item é aplicado. As páginas são preenchidas no fim (depois do F9 da versão final). A versão de entrega vira um documento separado (Word/PDF).

## Abertura (rascunho)

Agradecemos à banca examinadora a leitura cuidadosa do trabalho e as recomendações recebidas. A seguir, para cada apontamento da devolutiva, indicamos a providência adotada, a evidência produzida e a página da versão final em que ela pode ser conferida.

## Matriz de atendimento

| Item | Apontamento | Providência adotada | Evidência | Seção / página |
|---|---|---|---|---|
| 1 | Origem e representatividade dos dados | | | |
| 2 | Identificação das fontes de dados | | | |
| 3 | Delimitação e proposta de integração | | | |
| 4 | Caracterização como prova de conceito | | | |
| 5 | Requisitos e níveis de IoT | | | |
| 6 | Integração protótipo × decisão; falhas | | | |
| 7 | Pergunta de pesquisa | | | |
| 8 | Objetivos | | | |
| 9 | Fundamentação bibliográfica | | | |
| 10 | Justificativa e lacuna | | | |
| 11 | Hipóteses | | | |
| 12 | Reorganização dos conteúdos | Os 24 trechos da tabela 12.T1–12.T24 levados ao capítulo indicado; seções mistas separadas em procedimento (Metodologia), implementação (Desenvolvimento), resultado (Resultados) e interpretação (Análise), sem duplicar texto | Quadro de correspondência 12.Tk → seção, abaixo | 2.2, 2.9, 1.6, 3.5, 3.8, 3.9, Cap. 4, 5.1–5.3, 5.6, 6.2, 6.3, Apêndice H / p. |
| 13 | Estrutura acadêmica | Monografia reorganizada nos 7 capítulos propostos, com o capítulo novo de Desenvolvimento; compatível com o Guia da UNIP, que exige introdução, desenvolvimento e conclusão | Sumário | Caps. 1–7 / p. |
| 14 | Arquitetura | | | |
| 15 | Requisitos e rastreabilidade | | | |
| 16 | Modelo preditivo | | | |
| 17 | Inferência fuzzy | | | |
| 18 | Conformidade normativa | | | |
| 19 | Metodologia experimental e fotometria | | | |
| 20 | Consumo energético | | | |
| 21 | Associação espacial e GeoSampa | | | |
| 22 | Banco de dados | (parte) Documentação do banco movida para o Desenvolvimento, nos modelos conceitual, lógico (diagrama entidade-relacionamento) e físico <!-- pendente (Fase 5): dicionário de dados, 22.5–22.14 e implementado × futuro --> | Quadros 16 e 17, Figura 11 | 4.9 / p. |
| 23 | Segurança e privacidade | (parte) Fundamentação sobre privacidade, reconhecimento facial e desvio de finalidade movida para a Fundamentação; mecanismos implementados no Desenvolvimento <!-- pendente (Fase 5): 23.1–23.12 e procedimentos de avaliação na Metodologia --> | — | 2.9, 4.8 / p. |
| 24 | Casos de teste | | | |
| 25 | Discussão científica | | | |
| 26 | Avaliação dos objetivos específicos | | | |
| 27 | Síntese das hipóteses | | | |
| 28 | Conclusões | | | |
| 29 | Trabalhos futuros | | | |
| 30 | ABNT e revisão documental | | | |

## Parágrafos por item

<!-- Um bloco "### Item N — título" por item, com 3 a 5 frases: agradecimento, o que mudou, onde. -->

### Item 12 — Reorganização dos capítulos e dos conteúdos

Agradecemos à banca a indicação precisa, trecho a trecho, do que estava fora do lugar. Cada um dos 24 trechos da tabela foi levado ao capítulo indicado, conforme o quadro abaixo. As seções que reuniam conteúdos de naturezas diferentes foram separadas: o procedimento permaneceu na Metodologia, a implementação passou ao Desenvolvimento, o valor medido aos Resultados e a interpretação à Análise dos Resultados. A separação foi feita por movimentação do texto existente, sem duplicações; onde um parágrafo misturava procedimento e resultado, ele foi dividido entre os dois capítulos.

| Trecho | Conteúdo | Destino na versão final |
|---|---|---|
| 12.T1 | Termos-chave (cidades inteligentes, IoT, IA) | Fundamentação, 2.2 |
| 12.T2 | Afirmações sobre viabilidade, benefícios e segurança | Mantidas na delimitação (1.4), cada uma qualificada pelo nível de viabilidade e pela evidência que a apoia; a resposta com evidências está nas Conclusões |
| 12.T3 | Procedimento de estimativa do consumo | Metodologia, 3.8 |
| 12.T4 | Hipóteses | Introdução, 1.6 |
| 12.T5 | Arquitetura e decisões de projeto | Desenvolvimento, 4.2 |
| 12.T6 | Do protótipo à implantação | Desenvolvimento, 4.3 |
| 12.T7 | Nó de demonstração: hardware, firmware e funcionamento | Desenvolvimento, 4.4 |
| 12.T8 | Critérios de seleção e alternativas | Desenvolvimento, 4.4.1 |
| 12.T9 | Resultados do dimensionamento fotométrico | Resultados, 5.1 (procedimento em 3.5.1) |
| 12.T10 | Resultados da estabilização | Resultados, 5.1 (procedimento em 3.5.2) |
| 12.T11 | Resultados da calibração e dispersão | Resultados, 5.1 (procedimento em 3.5.3) |
| 12.T12 | Funções de diagnóstico | Desenvolvimento, 4.4.2 |
| 12.T13 | Interface por trecho e associação espacial | Desenvolvimento, 4.5 |
| 12.T14 | Resultado da associação com o GeoSampa | Resultados, 5.2 |
| 12.T15 | Implementação da camada de previsão | Desenvolvimento, 4.6 (coleta, preparação e protocolo de treino em 3.3) |
| 12.T16 | Comparação de modelos e sensibilidade | Resultados, 5.3 |
| 12.T17 | Inferência nebulosa, regras e pertinências | Desenvolvimento, 4.7 (a comparação com a tabela em degraus foi para a Discussão, 6.2) |
| 12.T18 | Interpretação sobre robustez e limitações | Análise dos Resultados, 6.3 |
| 12.T19 | Fundamentação sobre privacidade e desvio de finalidade | Fundamentação, 2.9 |
| 12.T20 | Engenharia de Software: requisitos, arquitetura, interfaces | Desenvolvimento, 4.1 e 4.2 (especificação dos casos de teste em 3.9) |
| 12.T21 | Arquitetura de referência para operação em escala | Desenvolvimento, 4.10, separada da arquitetura implementada |
| 12.T22 | Cronograma | Apêndice H |
| 12.T23 | Execução dos casos de teste | Resultados, 5.6 |
| 12.T24 | Banco de dados | Desenvolvimento, 4.9 |

### Item 13 — Estrutura acadêmica

Agradecemos a recomendação de estrutura. A monografia passou a ter os sete capítulos propostos: Introdução; Fundamentação Teórica e Revisão Bibliográfica; Metodologia da Pesquisa; Desenvolvimento, capítulo novo que reúne a Engenharia de Software, a arquitetura, o nó de Internet das Coisas, as interfaces, a previsão, a inferência e o banco de dados; Resultados; Análise dos Resultados; e Conclusões e Trabalhos Futuros. A Introdução segue a ordem indicada pela banca — contextualização, problema, pergunta de pesquisa, delimitação, objetivos, hipóteses e justificativa —, e o histórico de atividades passou a apêndice. A estrutura é compatível com o Guia de Normalização da UNIP, que exige introdução, desenvolvimento e conclusão.

### Item 22 — Banco de dados (movimentação)

Agradecemos a orientação. A documentação do banco de dados passou ao capítulo de Desenvolvimento (4.9), como parte da Engenharia de Software da solução, organizada em modelo conceitual (4.9.1), modelo lógico com o diagrama entidade-relacionamento (4.9.2) e modelo físico (4.9.3).
<!-- completar na Fase 5: dicionário de dados e 22.5–22.14; distinção implementado × futuro (Apêndice F → trabalhos futuros) -->

### Item 23 — Segurança e privacidade (movimentação)

Agradecemos a observação. A fundamentação sobre privacidade, reconhecimento facial e risco de desvio de finalidade passou ao capítulo de Fundamentação Teórica (2.9), e os mecanismos de proteção de dados efetivamente implementados — publicação apenas de descritores agregados, ausência de atributo pessoal no banco e sensor que mede luz e não pessoas — ao capítulo de Desenvolvimento (4.8).
<!-- completar na Fase 5: 23.1–23.12, procedimentos de avaliação na Metodologia e a demonstração de operação só com dado agregado -->
