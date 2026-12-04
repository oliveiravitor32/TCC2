# Plano das correções da banca

**Prazo: 09/12/2026.** Versão de partida: **v81**. Cada fase gera uma versão nova (v82, v83, …), nunca sobrescreve a anterior.
Itens citados como `N` ou `N.k` = numeração de `DEVOLUTIVA.md`.

Estados: `a fazer` · `em análise` · `decidido` (registrado em DECISOES.md) · `aplicado vNN` · `revisado` (só os autores marcam) · `rebuttal ok`

> **Versão de trabalho atual: v84** (03/12/2026) — gerada por `ferramentas_docx/rev_v84.py` a partir da v83 salva pelos autores: título novo (D-31), frase do perfil de consumo em 5.8 (20.8) e **ficha catalográfica** gerada pelo sistema da UNIP (página 3, logo depois da folha de rosto, sem contar nem numerar; manual da UNIP 3.2.1.2 e 2.5). Orientador com o nome da ficha, "Prof. Me. Marco Antonio Gomes", na folha de rosto, na folha de aprovação e no Apêndice A (decisão dos autores, 03/12/2026); palavras-chave do Resumo e do Abstract iguais aos assuntos da ficha, na mesma ordem ("lógica nebulosa" / "fuzzy logic" dão lugar a "inteligência artificial" / "artificial intelligence"; manter assim quando o Resumo for reescrito na Fase 6). **Capa, folha de rosto e folha de aprovação como os modelos do manual** (3.1.1, 3.2.1.1, 3.2.1.4 e 2.2): título em maiúsculas e negrito e subtítulo em minúsculas na linha de baixo ("uma prova de conceito para o município de São Paulo"); nomes em negrito; SÃO PAULO e 2026 em negrito; a capa ficou só com instituição ("UNIVERSIDADE PAULISTA"), autores, título, cidade e ano (saíram curso/semestre, os RAs e "TRABALHO DE CONCLUSÃO DE CURSO"; os RAs saíram também da folha de rosto). **Sumário** (NBR 6027; manual 3.2.1.14): indicativo numa coluna e título alinhado a 1,5 cm; Referências, Bibliografia e Apêndices alinhados pela margem dos títulos. Isso mexe no resultado do campo: no Word, atualizar o sumário com **"Atualizar apenas os números de página"** (a tabela inteira desfaz o ajuste; se acontecer, a próxima rev_vNN precisa reaplicar o bloco "Sumario" do rev_v84.py, inclusive na versão final). **Agradecimentos** (manual 3.2.1.6, opcional): folha nova entre a folha de aprovação e o Resumo, título como o do RESUMO (fora do sumário), texto ditado pelos autores e redigido pela IA (Deus; familiares; orientador) — **redação aprovada pelo autor em 03/12/2026**. **Lista de siglas** completada por varredura do texto (+ EPSG, HTTPS, LGPD, MOSFET, PoC, SIRGAS, UML, UNI, UTM, WFS; 54 no total); listas de quadros e de figuras separadas, como o manual permite (3.2.1.10). **Listas de quadros, figuras e tabelas** no formato do template da UNIP (`Downloads/template_trabalhos_academicos_unip.docx`): rótulo numa coluna de 2,75 cm e título alinhado, com a continuação embaixo da primeira palavra; como o sumário, atualizar no Word só os números de página, e a próxima rev_vNN reaplica o bloco "Listas" do rev_v84.py depois de entrarem quadros e figuras novos. O template serve de conferência, não de base: onde ele diverge do manual (recuo 1,5 cm, citação em fonte 11, folha de rosto sem negrito), vale o manual. Paginação: a Introdução (página física 16, com os Agradecimentos) passa a ser numerada 14 (capa e ficha não se contam; o início fixo 12 vinha um abaixo). **Na versão final:** conferir o início da numeração de novo (as listas pré-textuais podem crescer) e gerar a ficha de novo com o número de folhas certo (a ficha diz 179 f., mas a v84 tem agora **180 páginas**, ou seja, **178 f.** — capa e ficha não contam; refazer a ficha no sistema da UNIP com o número da versão final). **Referências** (pedido dos autores, 03/12/2026, dados conferidos pela IA no navegador do autor; fontes no REVISAR, C72): local em 16 artigos de periódico; Pasolini com os 8 autores e Shikakura com o periódico em negrito (ambos com local); Chen e Guestrin e Grinsztajn no formato de evento do manual; Nogueira com 112 f., "Mestrado em Computação", programa e instituto (pela ficha da própria dissertação); ABCIP citada sempre por extenso; São Paulo 2018b (nunca citada) passou para a Bibliografia consultada como 2018, e a 2018a virou 2018 (decisões dos autores, 03/12/2026). **Citações entre parênteses em maiúsculas e minúsculas** (NBR 10520:2023; pedido dos autores, 03/12/2026): 66 nomes convertidos por tabela fixa no script, por exemplo (São Paulo, 2015) e (Askola et al., 2022); OASIS fica como está (o nome é a sigla). **Título em negrito** nas 21 entradas que estavam sem destaque (11 nas Referências, 10 na Bibliografia consultada), pelo mesmo critério das demais (título até os dois-pontos; nos atos normativos, a identificação do ato). Citações e referências: nada pendente da auditoria, além de conferir de novo na versão final as citações que entrarem nas Fases 4 a 6 (já no formato novo). **Apêndices conferidos contra o manual** (03/12/2026): o script SQL do Apêndice F virou o **Quadro 29** (moldura, fonte 10), e a base de regras do Apêndice G passou a **Quadro 30** (chamadas em 4.7, no Quadro 26 e no Apêndice G; 30 quadros no total); recuo de 1,25 cm no texto corrido do Apêndice A; data da declaração 09/12/2026; títulos dos apêndices com "–" (como as legendas). Lembrete aos autores: os campos de CPF da declaração (REVISAR C73). **Conferência geral contra o manual** (03/12/2026; página, margens, paginação, fontes, títulos, texto corrido, ilustrações e referências conformes): corrigidos a página do capítulo 4 que ficava só com o título (o 4.1 tinha quebra de página antes), o Resumo e o Abstract em espaço simples (agora 1,5), a pergunta de pesquisa formatada como citação (agora parágrafo comum) e os traços internos das Tabelas 1 a 4 (IBGE: só topo, cabeçalho e fim). Numeração de seções e figuras igual à da v83; quadros iguais até o 28.  Texto por seção em `tcc_v84/`; lista em `v84_trocas.md`. **A v84 foi salva pelos autores no Word em 03/12/2026 (23h24)**: não regerar pelo script (ele agora recusa); o que vier entra na v85, a partir do arquivo salvo.

> Versão anterior: **v83** (03/12/2026) — gerada por `ferramentas_docx/rev_v83.py` a partir da v82 salva pelos autores, com a Fase 1 (D-05 a D-19) e D-20 a D-23. Texto por seção em `tcc_v83/`; lista antes → depois em `v83_trocas.md`. **Quadros e figuras novos (Fase 1: Quadros 1 e 2; Fase 3: Quadros 5, 8, 14, 16 e 24 e Figuras 4 e 13): a v83 tem 29 quadros e 16 figuras.** Quadros da v82 → v83: 1→3, 2→4, 3→6, 4→7, 5→9, 6→10, 7→11, 8→12, 9→13, 10→15, 11→17, 12→18, 13→19, 14→20, 15→21, 16→22, 17→23, 18→25, 19→26, 20→27, 21→28, 22→29; figuras da v82 → v83: 1–3 iguais, 4–11 → 5–12, 12–14 → 14–16. Citar seções, parágrafos `[n]` e quadros pela v83. A Fase 3 (D-24 a D-30) já está nela. **A v83 foi salva pelos autores no Word em 03/12/2026 (20h48, F9)**: não regerar pelo script; o que vier entra na v84 (o Quadro 14 e as Figuras 4 e 13 foram corrigidos sobre o arquivo salvo).
>
> Versão anterior: **v82** (03/12/2026) — **a v82 salva pelos autores no Word é a base da v83** (não regerar pelo script), já na estrutura de 7 capítulos: 1 Introdução · 2 Fundamentação teórica e revisão bibliográfica · 3 Metodologia da pesquisa · 4 Desenvolvimento · 5 Resultados · 6 Análise dos resultados · 7 Conclusões e trabalhos futuros · Apêndice H = cronograma. Texto por seção em `tcc_v82/`; mapa de títulos, quadros, figuras e remissões v81 → v82 em `v82_remissoes.md`. **A partir daqui, citar seções e parágrafos `[n]` pela v82.** (Decisões D-05 a D-19 citam parágrafos da v81: usar o mapa.)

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
| 4 | Caracterizar como **prova de conceito**: título (decidir se muda), Resumo, Abstract, 1.3, objetivos, metodologia, resultados, conclusões. Distinguir as 5 viabilidades (4.9–4.13) | capa, 1.3, 1.5, 3.1, Cap. 4, Cap. 6 | F | decidido (D-05 a D-07) · aplicado v83 |
| 7 | **Pergunta de pesquisa** explícita, coerente com o que foi testado (sem integração real); resposta explícita nas Conclusões | 1.4 → nova subseção | F | decidido (D-08 a D-11) · aplicado v83 |
| 8 | Revisar **objetivos** para o que foi feito e validado; sem esconder requisito | 1.5 | M | decidido (D-12 a D-15) · aplicado v83 |
| 11 | **Hipóteses** para a Introdução (depois dos objetivos, antes da justificativa), com variáveis, métrica e critério de aceitação; procedimento por hipótese na Metodologia | 2.10 → 1.x; 3.9 | M | decidido (D-16 a D-19) · aplicado v83 |

> **Fase 1 aplicada na v83 (03/12/2026).** Ficam para depois: resposta à pergunta nas Conclusões (D-11, itens 27/28), número de decisões em que a verificação atuou (D-19, item 27 ou 24), avaliação parcial dos objetivos f) e i) (D-15, item 26), as duas remissões em amarelo (matrizes dos itens 5 e 15). Texto original da nota: **Fase 1 decidida em 02/12/2026 (D-05 a D-19).** Na Fase 2 (v82, só mover) já reservar o lugar das subseções novas: "Pergunta de pesquisa" (depois do problema), "Caracterização como prova de conceito" (na delimitação), "Hipóteses" (depois dos objetivos, antes da justificativa) e "Procedimentos de avaliação das hipóteses" (Metodologia). A redação (título, Resumo/Abstract, objetivos, hipóteses, quadros e ajustes de tom) entra na v83, com os itens correspondentes no REVISAR.

## Fase 2 — Estrutura (v82, só mover)

| Item | Tarefa | Dific. | Estado |
|---|---|---|---|
| 13 | Estrutura de 7 capítulos: Introdução, Fundamentação, Metodologia, **Desenvolvimento** (novo), Resultados, Análise, Conclusões. Compatível com o guia da UNIP (exige só introdução, desenvolvimento e conclusão: `referencia/manual_normalizacao_unip_2025.txt`) | M | aplicado v82 · revisado (03/12, pelos autores) · rebuttal ok |
| 12 | Mover os trechos da tabela 12.T1–12.T24 (separar seção que mistura procedimento/resultado) | M | aplicado v82 (12.T2: [212]–[213] ficam em 1.4, por D-07) · revisado (03/12, pelos autores) · rebuttal ok |
| 22 (parte) | Banco de dados → Desenvolvimento | F | aplicado v82 (4.9) · revisado (03/12, pelos autores) · rebuttal parcial |
| 23 (parte) | Privacidade (3.10) → Fundamentação | F | aplicado v82 (fundamentação em 2.9; mecanismos em 4.8) · revisado (03/12, pelos autores) · rebuttal parcial |
| 12.T22 | Cronograma (3.12.8) → Apêndice | F | aplicado v82 (Apêndice H) · revisado (03/12, pelos autores) · rebuttal ok |

### Fase 2 — como foi feito e o que fica para a v83

- `ferramentas_docx/rev_v82.py`: só move. Fora a ordem, mudaram: numeração dos títulos; 4 títulos renomeados com o termo da banca (capítulos 2, 3 e 7; 7.1 "Trabalhos futuros"); 9 títulos novos (1.3, 1.4.1, 3.7 reservados da Fase 1, **vazios**; 2.9, 3.3, 3.5, 4, 5.1, 5.2); o título "3.5.1 Conjuntos de dados…" caiu (ficou sozinho); 5 parágrafos divididos no ponto final de uma frase ([242], [370], [384], [391], [427] da v81); 466 remissões digitadas (seção, capítulo, quadro, figura) trocadas pelo mapa, 6 delas acertadas na revisão do autor (B2 de `REVISAO_v82.md`); roteiro de revisão em `REVISAO_v82.md`; "em 3.12.8" → "no Apêndice H". Conferido por script: palavras do texto corrido idênticas às da v81 (fora as remissões), 14 imagens, 26 tabelas e 40 legendas SEQ.
- **Aplicado na v83 (03/12/2026):** D-20 (12 frases), D-21, D-22 e D-23 — 1.6 "Encerrada a revisão", 4.1 "Esta subseção", fim de 1.8, abertura de 3.6 (com as letras novas dos objetivos), abertura de 5, 5.3 remete a 3.3, 6.2 "A escolha da inferência nebulosa (4.7)", 4.2.1 remete aos elementos de 4.2; 4.1.2 já remetia ao Apêndice H. **Fica para os autores (exige cortar texto, D-23):** 6.3 v83 [725]–[727] (v82 [704]–[706]: dois parágrafos comuns no meio da lista e a frase "não padece dessa limitação" repetida) e a repetição 6.2 [716]×[717] (v82 [695]×[696]).
- **Nota original (para a v83):** "Foi o que ocorreu na bancada" abrindo 5.1 (v82 [639]); "Encerrada a revisão" nas hipóteses (1.6); "Esta subseção" em 4.1; v82 [240] (fim de 1.8), [379] (abertura de 3.6, "etapas… construção do sistema") e [637] (abertura de 5) descrevem a estrutura antiga; 4.1.2 precisa remeter ao Apêndice H; repetições 4.7 × 6.2 ([443] da v81 × [695]), 3.3 × 5.3 (troca Melbourne → Zurique), 4.2 × 4.2.1; [469]–[470] da v81 ficaram como parágrafos comuns no meio da lista de limitações de 6.3; 3.7 (vazia) e 1.3/1.4.1 recebem o texto da Fase 1. **Também na v83: D-22 (abertura de 5.1), D-23 (demais frases órfãs, aprovadas de antemão; listar antes → depois), D-21 (tirar o valor da sessão de 3.5.1 e do Quadro 3) e as 12 frases da D-20** (custo/investimento/extrapolação/"economia" estimada), já aprovadas.

## Fase 3 — Texto (boa parte já existe: explicitar e separar)

| Item | Tarefa | Já existe (conferir) | Dific. | Estado |
|---|---|---|---|---|
| 3 | Quadro "sistema externo × disponível × implementado × emulado × real × simulado × futuro × condição de implantação" (3.1–3.9) | 3.3 (Quadros 2 e 3), 5.3 | F | decidido (D-24) · aplicado v83 |
| 10 | Justificativa sem repetir 1.1; lacuna; benefícios como **esperados/potenciais** | 1.6, 2.9 | F | decidido (D-25) · aplicado v83 |
| 14 | Separar arquitetura **implementada** (PoC) × **de referência**; diagrama de componentes/implantação UML marcando implementado/emulado/futuro | Fig. 4, 3.12.6.4 | M | decidido (D-26) · aplicado v83 |
| 18 | Normas: o que se avalia em bancada × o que só em campo (uniformidade, luminância etc. → "não avaliável na PoC") | 2.5, 3.8 | F | decidido (D-27) · aplicado v83 |
| 20 | Energia: medido × estimado; relação luz × potência fundamentada; projeções condicionadas | 3.11, 4.5 | M | decidido (D-28) · aplicado v83 |
| 21 | GeoSampa: SRC, data, critérios, contagens (36→35→34), não associados, "representação para a PoC" | 3.5.2 | F | decidido (D-29) · aplicado v83 |
| 29 | Trabalhos futuros na ordem de prioridade 29.1–29.11 | 6.1 | F | decidido (D-30) · aplicado v83 |

> **Fase 3 aplicada na v83 (03/12/2026)**, conforme `PROPOSTA_FASE3.md` (aprovada pelos autores). Ajustes de lugar e numeração na nota de aplicação em DECISOES.md. Rebuttal dos sete itens em REBUTTAL.md; textos da IA no REVISAR (C70). **Conferência de 03/12 contra a devolutiva: falta só o 20.8 (perfil de consumo), que não aparece com esse nome: entra na v84 com uma frase em 5.8 remetendo à Figura 16 (sob a proporcionalidade, o perfil de consumo de uma noite acompanha o nível emitido).**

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
| 30 | ABNT, sumário, listas, siglas, referências cruzadas, F9 | M | a fazer (adiantado na v84: capa, rosto, aprovação, ficha, agradecimentos, sumário, paginação e lista de siglas com +10 siglas; na versão final, varrer as siglas de novo) |
| final | **Matriz de atendimento às correções** (item, providência, evidência, página) = rebuttal | M | a fazer |

---

## Lista "da mais fácil para a mais difícil" (pedida pelo professor)

Fáceis: 29, 21, 18, 3, 10, 4, 7, 26, 27, 22, 23 (movimentação), 12.T22
Médias: 8, 11, 13, 12, 14, 20, 2, 16, 17, 15, 19, 23, 25, 28, 30, 5
Difíceis: 1 (representatividade), 6 (falhas validadas), 24 (testes completos), 9 (referências)

Ordem de execução **não** é esta lista pura: o enquadramento (4, 7, 8, 11) e a estrutura (13, 12) vêm antes porque o resto depende deles, e 5/6/24 começam cedo porque exigem bancada.
