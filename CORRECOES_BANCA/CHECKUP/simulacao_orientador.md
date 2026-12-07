# Simulação da IA do orientador sobre a v107 (07/12/2026)

Só leitura: nada foi alterado no docx, no REBUTTAL nem no repositório. Parágrafos `[n]` como em `CORRECOES_BANCA/tcc_v107/`. Os números citados foram conferidos nos arquivos de `Codigo/` indicados na tabela. Decisões registradas são citadas pelo número (D-NN) e não foram reabertas: onde uma delas pode ser explorada, a proposta mexe só na forma de declarar.

**Passo 1 (leitura de avaliador):** `DEVOLUTIVA.md`, `00_pre-textuais.md`, Cap. 1 (01–09), Cap. 7 (62–74) e `REBUTTAL.md`.
**Passo 2 (conferência):** grep e leitura no documento inteiro (`tcc_v107/`) e nos resultados (`Codigo/cenarios/resultados`, `Codigo/modelo/resultados`, `Codigo/cenarios/avaliacao_ia`).

---

## Passo 1 — o que cada avaliador diria

### (a) Gentil — "verifique se as correções foram atendidas"

Tom: confere item a item e aponta o que falta, sem procurar defeito.

1. A caracterização como prova de conceito está no título, no Resumo, no Abstract, em 1.4.1 (com o Quadro 1 das cinco viabilidades), no objetivo geral, em 3.1, na abertura do Cap. 5 e em 7.3. Item 4 atendido. → O-29
2. A pergunta de pesquisa tem subseção própria (1.3), com quatro subperguntas, e é respondida uma a uma em 7.2. Item 7 atendido. → O-30
3. As hipóteses foram para 1.6, com o Quadro 2; os objetivos são avaliados um a um em 7.4 (Quadro 44); as hipóteses são sintetizadas em 7.5 (Quadro 45); as conclusões têm doze subseções. Itens 11, 26, 27 e 28 atendidos. → O-31
4. A matriz de IoT (Quadro 40) e a matriz de rastreabilidade (Quadro 41) existem e são citadas no REBUTTAL. Itens 5 e 15 atendidos. → O-32
5. "Senti falta de dizer no Resumo de onde vêm as noites reais de contagem de pedestres; no texto está claro que são de Zurique." → O-01
6. "A matriz de atendimento ainda está sem as páginas, e o item 30 tem pendências anotadas." → O-19
7. "Os parágrafos do REBUTTAL estão fora da ordem dos itens; fica difícil conferir." → O-20
8. "A declaração do Apêndice A está com os CPFs e as assinaturas em branco." → O-21

### (b) Profissional — "avalie criticamente se cada item foi atendido e aponte o que falta"

Tom: técnico, um ponto por item, com a correção esperada.

1. **Item 1 e 2.12–2.17 no Resumo e no Abstract.** A banca pediu que a classificação dos dados fosse mantida em toda a monografia e que dados de outra localidade não fossem apresentados como se fossem de São Paulo. O Resumo começa por São Paulo e fala em "noites reais de contagem de pedestres" sem dizer que são de Zurique, nem que os volumes da suíte são sintéticos e que não há integração com os sistemas do município. → O-01
2. **Item 18 (último parágrafo).** "Em 667.200 passos verificados não houve violação da norma": a camada verifica piso e taxa, e o próprio texto dá o RI01 como parcialmente atendido (uniformidade e iluminância média não verificadas). → O-02
3. **Itens 10, 25 e 30.12.** O Resumo traz a redução ante o fluxo pleno, mas omite que, na suíte, o adaptativo consumiu 6,7 % mais que a programação horária, o que 7.2 e 5.8 dizem. → O-03
4. **Item 11.5 a 11.8.** O Quadro 2 põe a suíte de cenários no escopo da H3, e 3.7 [543] descreve sua execução, mas nenhum resultado da H3 na suíte aparece no Cap. 5, em 6.1 ou em 7.5. → O-07
5. **Item 12.T2.** A banca pediu que as afirmações sobre viabilidade, benefícios e segurança saíssem da delimitação. Elas continuam em 1.4 [301], e o Quadro 1, na Introdução, traz resultados (667.200 passos; 1,03 s a 1,47 s). → O-08
6. **Item 8 ("não ocultar") e item 26.** Os dez objetivos estão "integralmente atendidos". O critério de 7.4 [1060] ("objetivo de avaliação é atendido qualquer que seja o resultado"; "nos limites do próprio enunciado") e a reescrita dos objetivos tornam o resultado previsível. → O-09
7. **Item 26 (dados) e coerência interna.** No Quadro 44, a linha c) diz "16 trechos e 35 postes associados", e 5.2 diz 34 dos 35. → O-06
8. **Itens 5 e 6.** Há um único nó físico, e cada situação de falha tem uma execução reportada; a banca pediu comportamento "validado experimentalmente". → O-16
9. **Item 3.** A integração efetiva com o Smart Sampa e com a telegestão não foi feita. → O-17
10. **Item 27.** O Resumo diz "uma sustentada, uma parcialmente sustentada" sem dizer quais. → O-18
11. **Item 1 (dados oficiais).** O texto diz que o portal não publica a série, mas não diz se houve pedido formal à Prefeitura. → O-14
12. **Objetivo i).** O enunciado diz "tolerância derivada da dispersão do instrumento", e o Quadro 44 e a 5.5 dizem "pela resolução do sensor". → O-28

### (c) Hostil — "encontre todas as falhas, mesmo pequenas, para justificar exigências adicionais"

Tom: procura contradição, número escolhido a dedo e critério feito depois do resultado.

1. "O Resumo esconde que os dados são de Zurique e sintéticos e abre com São Paulo: é exatamente o que a banca proibiu no item 1." → O-01
2. "'Nenhuma violação da norma' é falso: só se verificaram duas grandezas da norma." → O-02
3. "Na suíte, o sistema gastou mais energia que um temporizador, e o Resumo não diz." → O-03
4. "A manchete do Resumo ('nunca 2 lux abaixo') usa um limiar que a Metodologia não define: 3.6 só define o déficit com margem de 0,02." → O-04
5. "Nas noites reais, o sistema ficou abaixo do nível pedido 195 min, mais que o dobro dos 87 min do horário fixo; o corte de 2 lux foi escolhido para inverter a comparação." → O-05
6. "Quadro 44: 35 postes associados; 5.2: 34. Os números não fecham." → O-06
7. "A H3 seria avaliada também na suíte (Quadro 2 e 3.7). Onde está o resultado? Foi omitido porque também deu contra?" → O-07
8. "A Introdução continua antecipando resultados, contra o item 12, e o REBUTTAL admite que não moveu as afirmações (12.T2)." → O-08
9. "Dez de dez objetivos integralmente atendidos, com objetivos reescritos depois dos resultados: é a reformulação para ocultar que o item 8 proíbe." → O-09
10. "A H1 é circular: os envelopes saem das mesmas classes das regras, e o critério comparativo foi definido depois da execução (3.7 [541]). 100 % de aderência é obtido por construção." → O-10
11. "A H3 nunca poderia ser sustentada, porque a base não tem regra que desça pela previsão. Pelo critério da própria banca (27.4), é não testada, e não 'não sustentada'." → O-11
12. "A H2 é verdadeira por construção, porque um limitador não viola o limite. Isso testa a implementação, não uma hipótese, e o piso nem chegou a ser acionado fora dos casos aleatórios." → O-12
13. "A série de treino foi trocada (Melbourne → Zurique) depois de ver os resultados." → O-13
14. "Os autores dizem que buscaram dado de São Paulo, mas não há registro de pedido formal." → O-14
15. "3.2.4 diz que 'transfere-se a forma do ciclo diário' e, no parágrafo seguinte, que 'não se transfere a forma do ciclo noturno'. Transfere ou não?" → O-15
16. "Um nó e uma execução por falha não são validação experimental." → O-16
17. "O REBUTTAL está sem páginas, com pendências em comentário, e a ficha diz 179 f. num documento de 268 páginas." → O-19
18. "O REBUTTAL dá o subtítulo como 'Uma Prova de Conceito', com maiúsculas, e o documento como 'uma prova de conceito'." → O-22
19. "'Grupo de controle' significa duas coisas diferentes: a unidade de decisão (4.2, 4.10) e o grupo experimental de comparação (7.11, 7.12)." → O-23
20. "Um RNF de 180 s para um percurso de 1,5 s não discrimina nada, e o critério do CT30 foi 'fixado depois da medição' (Apêndice I)." → O-24
21. "O trabalho é 'baseado em inteligência artificial', mas a previsão e a pertinência nebulosa foram substituíveis por alternativas simples. Onde está a contribuição de IA?" → O-25
22. "No teste de carga, o serviço de decisão não acompanhou as publicações, e mesmo assim os requisitos de desempenho estão 'atendidos'." → O-26
23. "'A previsão reduz a luz perdida': 0,318 contra 0,343 do pleno, em pares sintéticos, sem incerteza." → O-27

---

## Coerência entre Resumo, Abstract, Capítulo 1 e Capítulo 7

| Elemento | Resumo / Abstract | Cap. 1 | Cap. 7 | Situação |
|---|---|---|---|---|
| Classificação das hipóteses | "uma sustentada, uma parcialmente, a da antecipação não" (só a H3 identificada) | Enunciados em 1.6 | H2 sustentada, H1 parcialmente, H3 não (7.5, Quadro 45) | Coerente; o Resumo não diz qual é qual (O-18) |
| Situação dos objetivos | Não mencionada | 1.5 (dez objetivos) | Dez integralmente atendidos (7.4) | Coerente |
| 667.200 passos, zero violações | Sim ("da norma") | Quadro 1 | 7.2 P2, 7.6 ("piso ou taxa") | Número igual; formulação mais ampla no Resumo (O-02). Conferido: `conferencia_h3_verificacao.json`, total 667.200, 0 + 0 violações |
| Latência de 1,03 s a 1,47 s | Sim | Quadro 1 | 7.2 P4, 7.6 | Coerente |
| Consumo ante o pleno, 24,3 % e 37,6 % | Sim | — | 7.2 P4, 7.4 j) | Coerente (Tabela 4: 75,7 % do pleno; noites, 62,4 %) |
| Consumo ante o horário fixo, +6,7 % na suíte e −21,4 % nas noites | **Não** | — | 7.2 P4, 7.4 j) | Divergência por omissão (O-03) |
| "Nunca 2 lux abaixo" e déficit médio de 0,8 lux | Sim | 1.2 remete a 5.9 | 7.6 | Coerente com `avaliacao_ia_deficit.json` (0,78 e 0,81 lux; 0 min ≥ 0,2); limiar não definido na Metodologia (O-04) |
| H3: 27,9 % × 23,3 % | Só a classificação | — | 7.2 P3, 7.5 | Coerente com o JSON (0,279 × 0,2331); suíte (0,4718 × 0,4044) ausente do texto (O-07) |
| Escopo de prova de conceito | PoC, vias de pedestres, nó de bancada | 1.4, 1.4.1, Quadro 1 | 7.3, 7.8 | Coerente |
| Origem dos dados | **Não diz**: nem emulados, nem sintéticos, nem Zurique | 1.4.1 (emulados), 1.5.2 c) ("outras cidades") | 7.9 (Zurique e Melbourne; suíte sintética) | **Divergência** (O-01) |
| O que não foi feito | Só "viabilidade em campo depende…" e "não se extrapolam ao parque" | 1.4 [303]: sem integração efetiva, sem coordenação de múltiplas luminárias, sem via pública | 7.8 a 7.11 | Resumo incompleto: falta "sem integração efetiva" (O-01) |
| Dimensões de viabilidade | "compatível por análise documental"; campo não avaliado | Quadro 1 | 7.3 (mesmas cinco situações) | Coerente |

---

## Passo 2 — conferência

Situação: **já respondido** / **difícil de achar** (respondido, mas difícil de achar) / **não respondido**.
Severidade: **A** defeito real · **B** ponto que um avaliador hostil exploraria · **C** questão de gosto (ou ponto já bem respondido).

| id | avaliador | ponto | situação | onde | proposta | severidade |
|---|---|---|---|---|---|---|
| O-01 | a, b, c | O Resumo e o Abstract não dizem que os dados urbanos são emulados, que os volumes da suíte são sintéticos, que as "noites reais" são de Zurique, nem que não há integração com os sistemas do município. O texto abre com São Paulo (itens 1, 2.12–2.17, 3 e 4.2) | não respondido (no Resumo e no Abstract); o corpo responde em 1.4.1 [305], 3.2.4 [459], 7.9 [1078] | `00_pre-textuais` [103], [108] | Resumo: "O sistema foi avaliado numa suíte de cenários, em noites reais de contagem de pedestres e na bancada" → "Sem integração com os sistemas do município e com dados urbanos emulados, o sistema foi avaliado numa suíte de cenários sintéticos, em oito noites reais de contagem de pedestres de Zurique e na bancada". Abstract: "Without integration with the city's systems and with emulated urban data, the system was evaluated on a synthetic scenario suite, on eight real nights of pedestrian counts from Zurich and on the bench". O Resumo tem 348 palavras; com cerca de 15 a mais, continua abaixo de 500 | **A** |
| O-02 | b, c | "Não houve violação da norma" / "no violation of the standard": verificam-se piso e taxa, e o RI01 está parcialmente atendido (item 18, último parágrafo) | difícil de achar (o limite está em 5.4, no Quadro 7 e no RI01 do Quadro 41) | [103], [108]; 5.13 RI01; Quadro 7 | "não houve violação da norma" → "não houve violação do piso nem da taxa de redução"; "there was no violation of the standard" → "there was no violation of the minimum level or of the dimming rate" | B |
| O-03 | b, c | O Resumo omite que, na suíte, o adaptativo consumiu 6,7 % mais que a programação horária (item 30.12) | difícil de achar (está em 5.8 [918], 6.2 [973] e 7.2 P4, mas não no Resumo) | [103]; Tabela 4 (`suite_*`: 565,3 Wh × 530,0 Wh) | Depois de "37,6 % menor nas noites reais", acrescentar: "; ante a programação horária, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais". No Abstract: "; against the fixed schedule, it was 6.7% higher in the suite and 21.4% lower on real nights" | B |
| O-04 | c | O limiar "2 lux ou mais abaixo do nível pedido" (Resumo, 6.2 [973], 6.4, 7.6 [1072], Tabela 5) não é definido na Metodologia. 3.6 [536] define só o déficit com margem de 0,02. O limiar 0,2 do pleno está em `Codigo/cenarios/avaliacao_ia/PROTOCOLO_SUAVIDADE.md` (l. 41) e em `analisar_suavidade.py` (`DEFICIT_2LUX = 0.2`). "Nível pedido" também é critério dos autores (tercis) | não respondido | 3.6 [536]; Tabela 5 | Em 3.6 [536], depois da primeira métrica: "Reportam-se à parte os minutos com déficit de 0,2 do pleno ou mais, 2 lux na classe P3, critério dos autores." **Conferir** se o limiar foi fixado antes da apuração da primeira linha da Tabela 5. Se não foi, acrescentar "…, apurados depois da execução" | **A** |
| O-05 | c | Nas oito noites reais, o adaptativo ficou abaixo do nível pedido em 195 min, contra 87 min do horário fixo. O Resumo e 7.6 citam só o recorte de 2 lux, que favorece o adaptativo | difícil de achar (só na Tabela 5) | 5.9, Tabela 5; `avaliacao_ia_deficit.json` (194,7 × 87,3 min) | 7.6 [1072], última frase: depois de "o sistema adaptativo, em nenhum", acrescentar "embora tenha ficado ligeiramente abaixo, a menos de 2 lux, em 97 min da suíte e 195 min das noites reais (5.9)" | B |
| O-06 | b, c | No Quadro 44, a linha c) diz "16 trechos e 35 postes associados"; 5.2 [871] e o Quadro 34 dizem 34 dos 35 (1 poste a mais de 25 m) | não respondido (contradição) | 7.4, Quadro 44 c); 5.2 [871], Quadro 34 | "16 trechos e 35 postes associados" → "16 trechos e 34 dos 35 postes associados" | **A** |
| O-07 | b, c | A H3 tem a suíte no escopo (Quadro 2), e 3.7 [543] descreve essa execução, mas o resultado na suíte não aparece no Cap. 5, em 6.1, em 7.2 nem em 7.5. Pelo registro, ele vai na mesma direção: 47,2 % com a previsão × 40,4 % sem ela | não respondido (procedimento declarado sem resultado) | 3.7 [543]; Quadro 2; `Codigo/cenarios/resultados/conferencia_h3_verificacao.json` (`h3.suite`: 0,4718 × 0,4044) | Em 6.1 [969], depois de "…23,3 % no modo reativo (5.9)", acrescentar: "na suíte de cenários, 47,2 % e 40,4 %". O mesmo vai para a justificativa da H3 no Quadro 45. **Conferir a origem:** o JSON é uma conferência posterior (D-64). Se a fração da suíte não estava nos resultados originais, declarar "apurada depois, sobre os registros" | **A** |
| O-08 | b, c | 12.T2: as três afirmações continuam em 1.4 [301]; o Quadro 1 (Introdução) traz resultados (667.200; 1,03 s a 1,47 s); 1.2 [285] remete ao déficit medido em 5.9 (crítica do item 12: "a Introdução antecipa conclusões") | já respondido, por decisão (D-07); o REBUTTAL (tabela do item 12) diz que as afirmações foram mantidas, mas não diz por quê | 1.4 [301]; Quadro 1; REBUTTAL, item 12, linha 12.T2 | Não reabrir a D-07. No REBUTTAL, linha 12.T2: "Mantidas na delimitação, por enunciarem o que o trabalho se propõe a sustentar, cada uma com o nível de viabilidade e a evidência correspondente; a resposta com evidência está em 7.2 e 7.3." Opcional, a decidir pelos autores: no Quadro 1, trocar os números da linha "Técnica experimental" por remissões ("piso e taxa verificados em todos os passos (5.4); latência medida (5.5)") | B |
| O-09 | b, c | Dez de dez objetivos "integralmente atendidos", com objetivos reescritos e o critério "objetivo de avaliação é atendido qualquer que seja o resultado" (item 8, "não ocultar") | já respondido: 7.4 [1060] (critério), [1064] (b, e, f), item 26 da devolutiva (emulação delimitada) | 7.4 [1060], [1064]; REBUTTAL, itens 8 e 26 | No REBUTTAL, parágrafo do item 8, acrescentar: "Nenhuma funcionalidade foi retirada dos objetivos: a integração efetiva, que não foi realizada, está declarada como tal em 1.4, 7.4 e 7.12, e os requisitos que dependem dela estão como parcialmente atendidos (RI01, RI03)" | B |
| O-10 | c | Circularidade da H1: os envelopes decorrem das classes das próprias regras, e o critério comparativo foi explicitado depois da execução | difícil de achar: está em 3.6 [538], 3.7 [541] e 6.3 [1000], mas a justificativa da H1 no Quadro 45, onde o avaliador olha, só diz "julgamento dos autores" | 7.5, Quadro 45 (H1); 3.7 [541]; 6.3 [1000] | Na justificativa da H1 no Quadro 45, acrescentar: "o critério comparativo foi explicitado depois da execução (3.7), e os envelopes decorrem das classes associadas às próprias regras (6.3)" | B |
| O-11 | c | A H3 não pode ser sustentada na base adotada, porque nenhuma regra desce pela previsão; um hostil pede "não testada / inconclusiva" (27.4) | já respondido (6.2.3 [986]; 7.5 [1070]: "uma base que desse precedência à antecipação não foi avaliada"); classificação fixada na D-64, com as opções B e C descartadas | 6.2.3; 7.5 | Nenhuma: a D-64 decide, e o texto declara a causa | B |
| O-12 | c | A H2 é verdadeira por construção; o piso não foi acionado fora do CT05 | já respondido (6.1 [968]: "garantia estrutural… e não estatística"; Quadro 44 g); 6.2.4 [990]) | 6.1 [968]; 6.2.4 [990] | Nenhuma | C |
| O-13 | c | A série foi trocada (Melbourne → Zurique) depois dos primeiros resultados | já respondido (3.3 [465], [473]; 5.3 [880]: a troca e o motivo são narrados, e o critério de leitura foi fixado antes do experimento) | 3.3 [465], [473]; Tabela 6 | Nenhuma | B |
| O-14 | b, c | Não há registro de pedido formal de dados de contagem à Prefeitura; 3.2.4 [459] só diz que o portal não publica a série e que a plataforma não publica a contagem | não respondido | 3.2.4 [459] | Declarar o que aconteceu: se houve pedido, com a data e o órgão; se não houve, uma frase como "Não se formalizou pedido de acesso aos dados de contagem da plataforma municipal." O motivo, se houver, é dos autores | B |
| O-15 | c | Em 3.2.4, o [460] diz "transfere-se… a forma do ciclo diário e semanal", e o [461] diz "não se transferem… a forma do seu ciclo noturno" | difícil de achar (a intenção é distinguir o que o modelo aprende do que se afirma sobre São Paulo, mas a redação parece contraditória) | 3.2.4 [460]–[461] | [461], início: "Não foram medidos no município, e por isso não se supõe que coincidam com os de Zurique, o volume de pedestres de uma via paulistana em cada hora da noite e a forma do seu ciclo noturno: a forma transferida é a que o modelo aprende, e não uma afirmação sobre São Paulo." | B |
| O-16 | b, c | Um único nó físico; cada falha com uma execução reportada (itens 5 e 6, "validado experimentalmente") | já respondido (declarado em 5.11, 5.12 [958], 7.8 [1076] e 7.10 [1080]; o diagnóstico teve 5 + 3 repetições, em 5.5 [889]) | 5.11; 5.12; 7.8; 7.10 | Nenhuma no texto. Se houver tempo de bancada antes de 09/12, repetir as falhas de maior peso (perda de comunicação e falha do dispositivo) seria a única resposta que muda o ponto; a decisão é dos autores | B |
| O-17 | b | A integração efetiva com o Smart Sampa e com a telegestão não foi feita (item 3; "complementação" das considerações finais) | já respondido (1.4 [303], Quadro 22, 7.9, 7.11, 7.12 [1088]–[1089]); a banca aceita isso como limitação, desde que declarada | 1.4; 4.3; 7.9–7.12 | Nenhuma | C |
| O-18 | b | O Resumo e o Abstract não dizem qual hipótese foi sustentada e qual foi parcialmente sustentada | difícil de achar (está em 7.5) | [103], [108] | "Das três hipóteses, uma foi sustentada, uma parcialmente sustentada e a da antecipação pela previsão não foi sustentada" → "Das três hipóteses, a da verificação normativa foi sustentada, a da coerência das decisões, parcialmente, e a da antecipação pela previsão não foi sustentada"; Abstract no mesmo sentido | C |
| O-19 | a, c | REBUTTAL sem páginas ("/ p."); item 30 com pendências em comentário (30.9, 30.11, 30.12); ficha catalográfica com "179 f." | não respondido (pendência conhecida, D-72) | REBUTTAL, matriz e item 30; ficha [59] | Preencher depois do F9 da versão final e **conferir as listas de quadros e tabelas**: na extração, os Quadros 35 a 45 estão todos na p. 131 e os Quadros 49 a 54 na p. 176, sinal de campos não atualizados | **A** (se ficar para a entrega) |
| O-20 | a | Os parágrafos por item do REBUTTAL seguem a ordem de aplicação (1, 2, 16, 17, 5, 15, 6, 24, 12, 4, 7, 8, 11, 13, 22, 23, 19, 3, 9, 25, 26, 27, 28, 10, 14, 18, 20, 21, 29, 30) | não respondido | `REBUTTAL.md`, "Parágrafos por item" | Na versão de entrega (Word/PDF), ordenar os parágrafos de 1 a 30 | B |
| O-21 | a | Apêndice A com os CPFs ([1194]–[1196]) e as assinaturas em branco | não respondido (pode ser de propósito, para preencher à mão) | Apêndice A | Os autores conferem se a entrega é impressa e assinada; se for só digital, preencher antes de gerar o PDF | B |
| O-22 | c | O REBUTTAL (item 4) dá o subtítulo como "Uma Prova de Conceito", com maiúsculas; a capa traz "uma prova de conceito" | não respondido | REBUTTAL, item 4; capa [15] | Escrever como na capa: "…: uma prova de conceito para o município de São Paulo" | C |
| O-23 | c | "Grupo de controle" tem dois sentidos: a unidade de decisão (4.2 [674], 4.10 [841], RI03) e o grupo experimental de comparação (7.11 [1082], 7.12 [1098]) | não respondido | 7.11 [1082]; 7.12 [1098] | Em 7.11 e 7.12 [1098], "com grupo de controle operado no regime vigente" → "com trechos de comparação operados no regime vigente" | C |
| O-24 | c | RNF03 de 180 s contra 1,5 s medidos; o critério do CT30 foi "fixado depois da medição" | já respondido (4.1, Quadro 14: o prazo vem do Caderno de Encargos, item 7.2.1; já era 180 s na v81); difícil de achar em 1.5.2 h) e 7.2 P4, que só dizem "prazo de 180 s" | 4.1 Quadro 14; 1.5.2 h); 7.2 P4 | 7.2 P4: "contra o prazo de 180 s (5.5)" → "contra o prazo de 180 s do RNF03, tirado do Caderno de Encargos (4.1; 5.5)" | C |
| O-25 | c | O trabalho se apresenta como "baseado em IA", mas a previsão horária e a pertinência foram substituíveis | já respondido (6.2.4; 7.6, quinto resultado; 7.7: a contribuição científica é dada como empírica e negativa) | 6.2.4; 7.6 [1072]; 7.7 [1074] | Nenhuma | B |
| O-26 | c | Teste de carga: o serviço de decisão não acompanhou o ritmo, e os requisitos de desempenho estão "atendidos" | já respondido (5.6 [895], 6.3 [1028], 7.10 [1080], 7.12 [1101]; o critério do CT31, p95 ≤ 180 s, foi satisfeito) | 5.6; 6.3; 7.10 | Nenhuma | B |
| O-27 | c | "A previsão reduz a luz perdida" (6.1 [969]): 0,318 × 0,343 do pleno, em pares sintéticos | difícil de achar (os números estão na Tabela 5, e não em 6.1) | 6.1 [969]; Tabela 5 | 6.1 [969]: "e reduz a luz perdida quando a contagem falha no início da noite" → "e reduz ligeiramente a luz perdida quando a contagem falha no início da noite (0,318 contra 0,343 do pleno, em pares sintéticos)" | B |
| O-28 | b | O objetivo i) fala em tolerância "derivada da dispersão do instrumento"; o Quadro 44 e a 5.5 [888] dizem "pela resolução do sensor" | já respondido (4.4.2 [749]: τ vem da dispersão ou da resolução, a que for maior) | 4.4.2 [749]; 5.5 [888] | Quadro 44 i): "Tolerância de 3,4 % pela resolução do sensor sobre o piso" → "Tolerância de 3,4 %, derivada do instrumento, que na sessão adotada é dada pela resolução do sensor sobre o piso (4.4.2)" | C |
| O-29 | a | PoC no título, no Resumo, no Abstract, na Introdução, nos objetivos, na Metodologia, nos Resultados e nas Conclusões (item 4) | já respondido, fácil de achar (capa; [103]; 1.4.1; 1.5.1; 3.1; abertura do Cap. 5; 7.3; Quadro 1) | — | Nenhuma | C |
| O-30 | a | Pergunta de pesquisa explícita e respondida (item 7) | já respondido, fácil de achar (1.3 [292]–[297]; 7.2) | — | Nenhuma | C |
| O-31 | a | Hipóteses na Introdução, síntese das hipóteses, avaliação dos objetivos e conclusões em doze subseções (itens 11, 26, 27 e 28) | já respondido, fácil de achar (1.6; 7.4; 7.5; 7.1 a 7.12) | — | Nenhuma | C |
| O-32 | a | Matriz de IoT e matriz de rastreabilidade (itens 5 e 15) | já respondido, fácil de achar (5.12, Quadro 40; 5.13, Quadro 41; 27 de 29 requisitos atendidos e 2 parcialmente, em 5.13 [964]) | — | Nenhuma | C |

---

## Contagem por severidade

| Severidade | Quantidade | Pontos |
|---|---|---|
| **A** (defeito real) | 5 | O-01, O-04, O-06, O-07, O-19 |
| **B** (um hostil exploraria) | 16 | O-02, O-03, O-05, O-08, O-09, O-10, O-11, O-13, O-14, O-15, O-16, O-20, O-21, O-25, O-26, O-27 |
| **C** (gosto, ou já bem respondido) | 11 | O-12, O-17, O-18, O-22, O-23, O-24, O-28, O-29, O-30, O-31, O-32 |
| **Total** | 32 | |

| Situação | Quantidade | Pontos |
|---|---|---|
| Não respondido | 10 | O-01, O-04, O-06, O-07, O-14, O-19, O-20, O-21, O-22, O-23 |
| Respondido, mas difícil de achar | 8 | O-02, O-03, O-05, O-10, O-15, O-18, O-24, O-27 |
| Já respondido | 14 | O-08, O-09, O-11, O-12, O-13, O-16, O-17, O-25, O-26, O-28, O-29, O-30, O-31, O-32 |

Nenhum ponto exige reabrir decisão registrada. O-08 (D-07) e O-11 (D-64) mexem só na forma de declarar.

## Os 10 pontos mais importantes

1. **O-01 (A):** O Resumo e o Abstract não dizem que os dados são emulados ou sintéticos, que as noites reais são de Zurique, nem que não há integração com os sistemas do município. É o primeiro texto que a IA do orientador lê, e a banca deu ao item 1 o peso maior. Proposta: uma frase em cada um.
2. **O-07 (A):** O resultado da H3 na suíte (47,2 % × 40,4 %) não está no texto, embora o Quadro 2 e o 3.7 prometam essa avaliação. Proposta: uma frase em 6.1 e no Quadro 45, conferindo a origem do número.
3. **O-04 (A):** O limiar de "2 lux ou mais abaixo do nível pedido", que é a manchete do Resumo, não está definido na Metodologia. Proposta: uma frase em 3.6 [536], declarando se o limiar foi fixado antes ou depois.
4. **O-06 (A):** O Quadro 44 c) diz 35 postes associados, e o Quadro 34 diz 34. Correção de uma palavra.
5. **O-19 (A):** O REBUTTAL está sem páginas, com pendências no item 30, a ficha tem 179 f., e as listas mostram páginas repetidas. Fazer depois do F9.
6. **O-03 (B):** O Resumo omite o consumo 6,7 % maior que o horário fixo na suíte; 7.2 diz isso. Proposta: uma oração.
7. **O-02 (B):** "Não houve violação da norma" → "do piso nem da taxa", no Resumo e no Abstract (item 18, último parágrafo).
8. **O-10 (B):** A circularidade da H1 e o critério explicitado depois da execução estão em 3.7 e 6.3, mas não no Quadro 45, onde o avaliador procura. Proposta: uma oração.
9. **O-05 (B):** O adaptativo ficou abaixo do nível pedido 195 min contra 87 min do horário fixo nas noites reais, e só o recorte de 2 lux aparece em 7.6. Proposta: uma oração em 7.6.
10. **O-08 (B):** 12.T2 (D-07): a Introdução mantém as afirmações e o Quadro 1 traz resultados. Sem reabrir a decisão, a proposta é justificar a escolha no REBUTTAL e, se os autores quiserem, trocar os números do Quadro 1 por remissões.

Logo depois desses dez: O-14 (declarar se houve pedido formal de dados à Prefeitura), O-15 (redação contraditória em 3.2.4) e O-20 (REBUTTAL em ordem de 1 a 30).
