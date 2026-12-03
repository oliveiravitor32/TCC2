# Plano das correções da banca

**Prazo: 09/12/2026.** Versão de partida: **v81**. Cada fase gera uma versão nova (v82, v83, …), nunca sobrescreve a anterior.
Itens citados como `N` ou `N.k` = numeração de `DEVOLUTIVA.md`.

Estados: `a fazer` · `em análise` · `decidido` (registrado em DECISOES.md) · `aplicado vNN` · `revisado` (só os autores marcam) · `rebuttal ok`

> **Versão de trabalho atual: v81** (atualize esta linha a cada versão nova, com a numeração de capítulos em vigor).

---

## Cronograma (7 dias)

| Dia | Texto (Word) | Implementação / bancada (em paralelo) |
|---|---|---|
| **02/12 qua** | Fase 0 (feita) · Fase 1: decisões de enquadramento (4, 7, 8, 11) | — |
| **03/12 qui** | Fase 2: reestruturação em 7 capítulos → **v82** (só mover, sem reescrever) | Levantar o que já existe para 5, 6 e 24 (testes, logs, CTs) e planejar a campanha de falhas |
| **04/12 sex** | Fase 3: textos fáceis (3, 4 propagado, 10, 14, 18, 20, 21, 29) → v83 | Campanha de falhas na bancada (6.11–6.16) com logs |
| **05/12 sáb** | Fase 4: dados (1, 2, 16) e fuzzy (17) → v84 | Testes do fuzzy (17.13) e matriz IoT com evidências (5) |
| **06/12 dom** | 15, 22, 23, 24, 19 → v85 | Fechar evidências que faltarem |
| **07/12 seg** | 9 (referências conferidas), 25, 26, 27, 28 → v86 | — |
| **08/12 ter** | 30 (ABNT, F9), Resumo/Abstract, matriz de atendimento com páginas → **versão final** | — |
| **09/12 qua** | Entrega | — |

Se atrasar, o que **não** pode cair: 4, 7, 11, 26, 27, 28 (enquadramento e conclusões, fáceis de conferir por uma IA), 5, 6, 24 (a banca diz que texto não basta) e a matriz de atendimento.

---

## Fase 1 — Enquadramento (decisões dos autores; guiam todo o resto)

| Item | Tarefa | Onde (v81) | Dific. | Estado |
|---|---|---|---|---|
| 4 | Caracterizar como **prova de conceito**: título (decidir se muda), Resumo, Abstract, 1.3, objetivos, metodologia, resultados, conclusões. Distinguir as 5 viabilidades (4.9–4.13) | capa, 1.3, 1.5, 3.1, Cap. 4, Cap. 6 | F | decidido (D-05 a D-07) |
| 7 | **Pergunta de pesquisa** explícita, coerente com o que foi testado (sem integração real); resposta explícita nas Conclusões | 1.4 → nova subseção | F | decidido (D-08 a D-11) |
| 8 | Revisar **objetivos** para o que foi feito e validado; sem esconder requisito | 1.5 | M | decidido (D-12 a D-15) |
| 11 | **Hipóteses** para a Introdução (depois dos objetivos, antes da justificativa), com variáveis, métrica e critério de aceitação; procedimento por hipótese na Metodologia | 2.10 → 1.x; 3.9 | M | decidido (D-16 a D-19) |

> **Fase 1 decidida em 02/12/2026 (D-05 a D-19), ainda não aplicada no .docx.** Na Fase 2 (v82, só mover) já reservar o lugar das subseções novas: "Pergunta de pesquisa" (depois do problema), "Caracterização como prova de conceito" (na delimitação), "Hipóteses" (depois dos objetivos, antes da justificativa) e "Procedimentos de avaliação das hipóteses" (Metodologia). A redação (título, Resumo/Abstract, objetivos, hipóteses, quadros e ajustes de tom) entra na v83, com os itens correspondentes no REVISAR.

## Fase 2 — Estrutura (v82, só mover)

| Item | Tarefa | Dific. | Estado |
|---|---|---|---|
| 13 | Estrutura de 7 capítulos: Introdução, Fundamentação, Metodologia, **Desenvolvimento** (novo), Resultados, Análise, Conclusões. Compatível com o guia da UNIP (exige só introdução, desenvolvimento e conclusão: `referencia/manual_normalizacao_unip_2025.txt`) | M | a fazer |
| 12 | Mover os trechos da tabela 12.T1–12.T24 (separar seção que mistura procedimento/resultado) | M | a fazer |
| 22 (parte) | Banco de dados → Desenvolvimento | F | a fazer |
| 23 (parte) | Privacidade (3.10) → Fundamentação | F | a fazer |
| 12.T22 | Cronograma (3.12.8) → Apêndice | F | a fazer |

## Fase 3 — Texto (boa parte já existe: explicitar e separar)

| Item | Tarefa | Já existe (conferir) | Dific. | Estado |
|---|---|---|---|---|
| 3 | Quadro "sistema externo × disponível × implementado × emulado × real × simulado × futuro × condição de implantação" (3.1–3.9) | 3.3 (Quadros 2 e 3), 5.3 | F | a fazer |
| 10 | Justificativa sem repetir 1.1; lacuna; benefícios como **esperados/potenciais** | 1.6, 2.9 | F | a fazer |
| 14 | Separar arquitetura **implementada** (PoC) × **de referência**; diagrama de componentes/implantação UML marcando implementado/emulado/futuro | Fig. 4, 3.12.6.4 | M | a fazer |
| 18 | Normas: o que se avalia em bancada × o que só em campo (uniformidade, luminância etc. → "não avaliável na PoC") | 2.5, 3.8 | F | a fazer |
| 20 | Energia: medido × estimado; relação luz × potência fundamentada; projeções condicionadas | 3.11, 4.5 | M | a fazer |
| 21 | GeoSampa: SRC, data, critérios, contagens (36→35→34), não associados, "representação para a PoC" | 3.5.2 | F | a fazer |
| 29 | Trabalhos futuros na ordem de prioridade 29.1–29.11 | 6.1 | F | a fazer |

## Fase 4 — Dados, previsão e fuzzy

| Item | Tarefa | Já existe (conferir) | Dific. | Estado |
|---|---|---|---|---|
| 2 | **Catálogo de fontes de dados** (2.1–2.11) + classificação em 6 tipos (2.12–2.17), mantida em todo o texto | Apêndice B (Quadro 20), 3.5, 3.6 | M | a fazer |
| 1 | Representatividade para SP: justificar uso de Melbourne/Zurique, limitações, **nunca** apresentar como SP; buscar dado oficial de SP para comparar perfil (a pesquisar, nada afirmado ainda) | 3.6, 5.3 | D | a fazer |
| 16 | Previsão documentada (16.1–16.15) + impacto dos dados de outra cidade | 3.6, 4.1, 4.6 | M | a fazer |
| 17 | Fuzzy: universos, conjuntos, defuzzificação, justificativa das pertinências; **testes** por condição (movimento, horário, demanda, sem dado) | 3.7, Apêndice G, suíte de cenários | M | a fazer |

## Fase 5 — Implementação e evidência (texto não basta)

| Item | Tarefa | Já existe (conferir) | Dific. | Estado |
|---|---|---|---|---|
| 5 | **Matriz de atendimento aos requisitos de IoT**: os 16 elementos de 5.1–5.16 × componente × funcionalidade × teste × evidência (não há documento da UNIP: usar a lista da própria banca) | nó, firmware, MQTT/TLS, ACL, banco, painel | M | a fazer |
| 6 | Fluxo completo demonstrado (6.1–6.10) e **falhas validadas** (6.11–6.16): dados indisponíveis, perda de comunicação, falha do dispositivo, sem confirmação, dado inconsistente, decisão indisponível | CT15–CT20, failsafe, last will, 422, diagnóstico | D | a fazer |
| 24 | Casos de teste com os 13 campos (24.1–24.13) e as 11 áreas (24.14–24.24) | Quadro 15, 3.12.9, 281 testes | D | a fazer |
| 15 | Requisitos revisados por tipo + **matriz de rastreabilidade** objetivo → requisito → funcionalidade → caso de uso → teste → evidência, com situação atendido/parcial/não | Quadros 10, 11, 15 | M | a fazer |
| 19 | Fotometria: instrumentos, posição, distância, ambiente, estabilização, nº de medições, repetibilidade, **incerteza** | 3.4.2–3.4.4, sessões de conferência | M | a fazer |
| 22 | Banco: dicionário de dados, integridade, rastreabilidade; implementado × futuro (Apêndice F → futuro?) | 3.13, Quadros 16–17 | F | a fazer |
| 23 | Segurança e privacidade: LGPD, minimização, agregados, TLS, ACL, auditoria | 3.10, RNF06, RNF08 | M | a fazer |

## Fase 6 — Análise, conclusões e fechamento

| Item | Tarefa | Dific. | Estado |
|---|---|---|---|
| 9 | Referências nas seções 1.1, 1.2, 1.4, 1.6, 3.2, 3.7, 3.9, 3.12.6, 3.12.6.4, 3.13.1, 5.2, 5.4; **decisões dos autores identificadas como tais**. Só fonte aberta e conferida | D | a fazer |
| 25 | Discussão: comparar com correlatos, causa comprovada × possível explicação | M | a fazer |
| 26 | **Avaliação individual dos objetivos específicos** (integral/parcial/não) | F | a fazer |
| 27 | **Síntese conclusiva da avaliação das hipóteses** (sustentada/parcial/não/não testada) | F | a fazer |
| 28 | Conclusões em subseções 28.1–28.12, com a resposta à pergunta | M | a fazer |
| 30 | ABNT, sumário, listas, siglas, referências cruzadas, F9 | M | a fazer |
| final | **Matriz de atendimento às correções** (item, providência, evidência, página) = rebuttal | M | a fazer |

---

## Lista "da mais fácil para a mais difícil" (pedida pelo professor)

Fáceis: 29, 21, 18, 3, 10, 4, 7, 26, 27, 22, 23 (movimentação), 12.T22
Médias: 8, 11, 13, 12, 14, 20, 2, 16, 17, 15, 19, 23, 25, 28, 30, 5
Difíceis: 1 (representatividade), 6 (falhas validadas), 24 (testes completos), 9 (referências)

Ordem de execução **não** é esta lista pura: o enquadramento (4, 7, 8, 11) e a estrutura (13, 12) vêm antes porque o resto depende deles, e 5/6/24 começam cedo porque exigem bancada.
