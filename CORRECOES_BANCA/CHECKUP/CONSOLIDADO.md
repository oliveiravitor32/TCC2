# Checkup da v107: achados consolidados (07/12/2026)

Esta lista junta os cinco relatórios desta pasta:
- `devolutiva_01_10.md` (D1-nn);
- `devolutiva_11_20.md` (D2-nn);
- `devolutiva_21_30.md` (D3-nn);
- `revisor_hostil.md` (H-nn);
- `simulacao_orientador.md` (O-nn).

Os 133 achados viram 72 itens. O mesmo problema apontado por mais de uma sessão aparece uma vez só, com todas as origens. Ficaram de fora os pontos que as sessões deram como "já respondido" sem proposta (O-11 a O-13, O-17, O-25, O-26, O-29 a O-32, D1-18).

**Conferido nesta sessão, nos arquivos:**
- 7.7 [1074], "a previsão e a pertinência parcial mostraram-se substituíveis";
- 3.5.2 [506], "8 cm", contra a D-60, "10 cm";
- `sessao_130.json` e as conferências de 06/12, `143202` e `143427`;
- `ct33_20261205_170544.json`, reprovado;
- o limiar de 2 lux, fixado no `PROTOCOLO_SUAVIDADE.md` (commit de 01/10/2026, antes da execução);
- o `5.2 [871]`, "de 30 m a 100 m".

Coluna "Rec.": **S** = recomendo aprovar; **S?** = aprovar se os autores confirmarem o fato; **N** = recomendo não mexer.

## Grupo 1 — precisa de informação ou decisão dos autores (decidir um a um)

| # | Origem | Problema | Proposta | Rec. |
|---|---|---|---|---|
| 1 | H-02 | O firmware e a API publicados têm o modo `imediato` (modo de teste do painel): o nó vai ao alvo **sem rampa**. O texto diz que a taxa é garantida "por construção" (6.1, 7.6) e não menciona esse modo. | (a) declarar em 6.3 o modo de teste da demonstração, fora dos resultados; ou (b) tirar o campo do firmware e da API antes da entrega. Nos dois casos, desligar o `MODO_TESTE` após a entrega. | S (a) |
| 2 | H-03, D2-10, D2-11 | A 1ª execução do CT33 (668.096 decisões da base vigente) foi **reprovada**: 8.437 divergem em 0,001. O texto só relata a 2ª. O REBUTTAL do item 15 diz "as decisões gravadas foram reconstituídas exatamente". | 5.6 e 6.3: relatar a 1ª execução e a correção da gravação. REBUTTAL: "as 842 … e as 648 …, gravadas com precisão total, foram reconstituídas exatamente". RNF04: manter "Atendido" com a ressalva ou passar a "Parcialmente atendido". | S |
| 3 | D2-17, D2-19, H-20 | 5.1 e a Tabela 1 falam em "cinco calibrações e doze conferências". Faltam a calibração 130 e duas conferências reprovadas de 06/12, e o diagnóstico de 06/12 rodou com a 130. A frase "o arranjo não se deslocou" é falsa no mesmo dia. A calibração dos CT15–CT20 (113) só teve conferência reprovada, feita depois dos casos. | Completar a Tabela 1 e o [861] (seis calibrações, quinze conferências); a Tabela 2 passa a dizer "calibração de 22/11"; dizer que a conferência da 113 foi feita depois dos casos. REBUTTAL do item 19 no mesmo sentido. | S? |
| 4 | H-19 | 3.5.2: segmento "a 8 cm do fundo" contra a D-60, "10 cm", e "alinhados entre si". | Os autores confirmam a medida. | S? |
| 5 | D1-09, H-09 | Decisão rastreada (Quadro 38): 1,5 s entre o evento e a decisão, e telemetria 2,6 s depois. O Resumo diz que a latência foi de 1,03 a 1,47 s, e 5.5 dá 8 ms para a decisão. | Resumo, 7.2, 7.6 e RI02: "nas trinta repetições". Explicar os 1,5 s em [941]; a causa está no log do serviço, e os autores conferem. | S? |
| 6 | O-14 | Não se diz se houve pedido formal de dados de contagem à Prefeitura. | Os autores dizem se houve; uma frase em 3.2.4. | ? |
| 7 | D2-13, H-28 | "56 % dos blocos do treino na faixa baixa" (4.7) sem arquivo de origem; 5.3 dá 62,35 % (teste). | Os autores conferem a origem; rotular treino × teste. | S? |
| 8 | D1-24 | Raio de 25 m identificado como dos autores, mas sem razão. | Os autores dão a razão em [761], sem fonte nova. | ? |
| 9 | O-21 | Apêndice A com CPFs e assinaturas em branco. | Conferir se a entrega é impressa e assinada. | ? |
| 10 | O-16 | Um nó físico; cada falha com uma execução reportada. | Repetir na bancada antes de 09/12 só se houver tempo. | N |

## Grupo 2 — defeitos reais (contradição, número errado, remissão)

| # | Origem | Onde | Antes → depois (resumo) | Rec. |
|---|---|---|---|---|
| 11 | D3-01, H-04 | 7.7 [1074] | "a previsão e a pertinência parcial mostraram-se substituíveis" → "a pertinência parcial mostrou-se substituível por tabela, e a previsão só se distinguiu das referências simples com série de 15 min" (5.3 e 5.9 dizem que o modelo não é substituível) | S |
| 12 | D3-03, H-06, O-06 | Quadro 44 c) | "35 postes associados" → "34 dos 35 postes associados" | S |
| 13 | D1-21, H-07 | Quadro 44 f) | "cada falha provocada uma vez" → "cada falha com uma execução reportada" (resíduo da A5) | S |
| 14 | D1-03, D3-21 | 3.2 [438] | "adotada em 4.6" → "adotada em 3.3" (resíduo da A3) | S |
| 15 | D2-14 | 2.7 [405] | "confrontada … em 4.7 e em 5.9" → "em 5.9 e em 6.2.4" | S |
| 16 | D3-04 | 5.2 [871] e Quadro 34 | "segmentos de 30 m a 100 m" → "de 25 m a 178 m, metade com menos de 70 m" (medido no recorte) | S? |
| 17 | D2-01, D3-07, O-07 | 5.9 ou 6.1, Quadro 45 | H3 tem a suíte no escopo e o resultado da suíte não aparece: acrescentar "na suíte, 47,2 % com a previsão e 40,4 % no modo reativo" (conferência posterior, D-64: dizer "apurada depois, sobre os registros") | S |
| 18 | H-01 | Resumo, Abstract, 2.7 [405], RF04 (Quadros 12 e 41), Quadro 38 | A taxa é imposta pelo nó, não pela camada de verificação (4.7, 6.1): "impõe o piso … e envia ao nó a taxa, que ele aplica a cada passo da rampa" | S |
| 19 | D1-01 | 5 [856], 3.2.1 [446], Apêndice H (Conjunto 8), Quadro 22 | "Nenhum resultado se apoia nos dados simulados" é falso para o CT31 e o CT33 → "nenhum resultado de iluminação, energia ou previsão; os simulados entram só nos casos CT20, CT31 e CT33, que verificam o funcionamento" | S |
| 20 | D1-02 | Quadro 22 | "Sintéticos, na suíte e na avaliação" → "sintéticos, na suíte; de outra localidade (Zurique) e sintéticos, na avaliação; simulados, na demonstração" | S |
| 21 | D3-12 | 4.8 [801] | "99,8 % delas sintéticas" → "simuladas" (classificação do Quadro 4) | S |
| 22 | D3-02 | 6.2.2 [980]; 7.7 [1074] | "comandada por dado que o município já produz" → "por dado emulado no formato que a plataforma municipal já é obrigada a produzir"; em 7.7, "consome dado no formato de uma plataforma … aqui emulada" | S |
| 23 | H-05 | 6.3 [1022] | "O pior caso é luz a mais" → "o pior caso é a atenuação indevida até a classe mínima, ou o encerramento indevido de uma ocorrência, sempre limitados pelo piso" | S |
| 24 | H-11 | Quadros 42 e 43 | "a aderência é a mesma" → "equivalente, 98,2 % contra 100 % (Tabela 4)" (resíduo da C7) | S |
| 25 | H-10 | 5.9 [931] | F1 0,733 (conferência) e 0,728 (Tabela 6) → "0,733 do modelo retreinado na conferência (0,728 na Tabela 6)" | S |
| 26 | D2-18 | 3.5.3 [514]; 5.1 | Diz que a curva da varredura "é levantada e reportada", e 5.1 não a reporta → frase em 5.1: "em todas as calibrações, a iluminância cresceu monotonamente com o ciclo nos 33 degraus das três séries" (os arquivos têm `monotona: true`) | S |
| 27 | D2-20 | 3.5.1 [489] | "três subseções seguintes" → "desta e das duas subseções seguintes" | S |
| 28 | D2-09 | 4.2.2 [650] | Remete a 4.2.2 dentro da própria 4.2.2: retirar "(4.2.2)" | S |
| 29 | H-26 | 6.3 [1007] | "cerca de catorze minutos" → "… na caixa atual (5.1)" (5.1 dá três minutos para a caixa anterior) | S |

## Grupo 3 — Resumo e Abstract (proposta única)

| # | Origem | Problema | Proposta | Rec. |
|---|---|---|---|---|
| 30 | D1-05, D3-05, O-01 | Não diz que os dados urbanos são emulados, que as noites reais são de Zurique nem que não há integração. Abre com São Paulo. | "Sem integração com os sistemas do município e com dados urbanos emulados, o sistema foi avaliado numa suíte de cenários sintéticos, em oito noites reais de contagem de pedestres de Zurique e na bancada"; equivalente no Abstract. | S |
| 31 | O-02, D2-03 | "não houve violação da norma" | → "do piso nem da taxa de redução" | S |
| 32 | O-03 | Omite que, na suíte, consumiu 6,7 % mais que o horário fixo. | Acrescentar "; ante a programação horária, 6,7 % maior na suíte e 21,4 % menor nas noites reais". | S |
| 33 | O-18 | "uma sustentada, uma parcialmente…" sem dizer qual. | Nomear as hipóteses. | S |
| 34 | D1-07 | "a camada que as liga" | → "a camada que as ligaria" (sem integração efetiva) | S |
| 35 | H-09 | Latência | "nas trinta repetições" (item 5) | S |
| 36 | H-12 | "nível pedido" é critério dos próprios autores. | "nível que o critério dos autores pede" ou nota em 6.3 (item 44) | S |

## Grupo 4 — afirmações mais fortes que a evidência

| # | Origem | Onde | Proposta | Rec. |
|---|---|---|---|---|
| 37 | D1-06 | 1.3 [292], 1.5.1 [312], 7.3 | "dados emulados no formato que a plataforma já é obrigada a produzir" → "derivados do descritor que a plataforma já é obrigada a produzir, no formato especificado neste trabalho" | S |
| 38 | D1-07 | 1.1 [283], 1.4 [302] | "constrói essa ligação" → "constrói a camada que faria essa ligação"; "que a realiza" → "que a realizaria" | S |
| 39 | D1-13, H-16 | 1.2 [286] | "obter mais segurança que a atenuação por horário fixo" → "mais luz aderente ao uso da via que o horário fixo, sem transgredir a norma, e menos consumo que o fluxo pleno" | S |
| 40 | D1-16, D2-05 | 1.4 [301] | "não pode transgredir os limites" → "não transgrediu os limites de dimerização da ABNT NBR 5101 em nenhuma decisão avaliada (5.4)" | S |
| 41 | D2-05, O-08 | Quadro 1 (Introdução) | Trocar os números de resultado (667.200; 1,03–1,47 s; 170 msg/s) por remissões a 5.4, 5.5 e 5.6, e mencionar o resultado adverso do teste de carga (D1-15) | S |
| 42 | D2-03, D3-08 | Quadro 45 (H2), [1070] | Dizer que os limites verificados são os de dimerização (piso e taxa); média e uniformidade dependem da instalação (RI01); a aplicação da taxa no controlador de campo é condição de implantação | S |
| 43 | D3-06, O-05 | 6.2.1 [973], 6.4 [1044], 7.6 [1072] | Dizer que, nas noites reais, o adaptativo ficou mais tempo ligeiramente abaixo do pedido (195 × 87 min), sempre a menos de 2 lux | S |
| 44 | H-12, O-04 | 3.6 [536], 6.3 [1038] | Definir em 3.6 o limiar de 2 lux (0,2 do pleno, fixado no protocolo antes da execução); em 6.3, "o nível pedido é definido pelas mesmas classes que as regras empregam: o déficit mede a distância ao critério do sistema adaptativo, não a um padrão externo" | S |
| 45 | H-13 | 6.3 [1036], 6.2.4 [989] | Suavidade do Mamdani: menor variação só nos cenários de ruído (17,4 × 19,6; saltos 43 × 44); nas noites reais, mais variação e inversões | S |
| 46 | D3-10, O-27 | Quadro 43; 6.1 [969] | Coluna "O que a isolaria" → "O que falta verificar"; "reduz a luz perdida" → "reduz ligeiramente … (0,318 × 0,343, em dois pares sintéticos)" | S |
| 47 | H-17 | 6.3 | "As comparações nas oito noites e nos pares de falha não têm intervalo de confiança nem teste de significância; diferenças pequenas não permitem afirmar efeito." | S |
| 48 | H-08 | Quadro 14 e 41, RNF01 | RNF01 dito em iluminância e verificado em fração → enunciar em fração do pleno | S |
| 49 | H-14 | 4.9 [808] | "conformidade comprovada decisão a decisão" → piso pelo registro; taxa pela regra comum ao serviço e ao nó e, na bancada, pela serial | S |
| 50 | D2-22 | 5.8 [920], Quadro 11 | "sustentada na bancada" → "coerente, na bancada, com a calibração; ciclo × potência decorre da modulação e não foi medida" | S |
| 51 | D2-23 | 6.3 [1014], 3.8 [548], [561] | "projeção para o parque" → "estimativa em luminária de referência"; "valores absolutos de economia" → "de redução estimada" | S |
| 52 | H-27 | 6.4 [1044] | Tirar "24,1 % na descida registrada em bancada" da lista de reduções (é uma rampa só) | S |
| 53 | H-21, D3-13 | 3.3 [465], 6.2.4, 6.3, 7.4 [1064] | "desaparece com a série horária" → "fica abaixo do critério fixado"; "a previsão superou as referências simples" → "… com a série de 15 min" | S |
| 54 | D3-09 | 7.2 [1052] | "resposta afirmativa" → "afirmativa quanto à norma e à latência, e em parte quanto à coerência com o uso observado" | S |
| 55 | D3-11 | 6.2.3 [982] | "comprovada experimentalmente … por decorrer da construção" → "por comparação controlada ou, quando decorre da construção, por conferência em todos os passos" | S |
| 56 | D2-21 | 3.8 [562], Tabela 4 | Dizer que a tabela em degraus usa a mesma base e a mesma previsão e isola só a pertinência parcial | S |
| 57 | D2-08 | 4.2.2 [645] | "a única parte … que não corresponde a sistema existente" → "que ocupa o lugar de um sistema municipal existente" | S |
| 58 | H-22 | 5.3 [879] | XGBoost × floresta: "equivalência no acerto da faixa, que é o que as regras leem" | S |

## Grupo 5 — declarações que faltam e acabamento

| # | Origem | Onde | Proposta | Rec. |
|---|---|---|---|---|
| 59 | D1-10, O-15 | 3.2.4 [460]–[461]; 3.3 [465] | Uma frase: tipo de via e uso do solo dos contadores, duração da noite e hábitos não comparados; desfazer a aparente contradição "transfere-se a forma do ciclo" × "não se transfere a forma do ciclo noturno" | S |
| 60 | H-18 | 7.10 | Ciclo de vida do nó: firmware, calibração e certificado gravados por acesso físico; atualização remota, revogação de credenciais e provisionamento em escala não implementados | S |
| 61 | D1-08, H-29, D1-25 | Quadro 38, [941] | Na descida, a telemetria confirma o recebimento e o ponto de partida, e o fim da rampa é medido no comando seguinte (5.6: 0,625 e 6,23 lux); à tarde, a faixa horária é tomada como início da noite | S |
| 62 | D2-15 | Quadro 49, 4.7 [780], 2.7 [404], Quadro 29 | Origem das regras com nome único: "Domínio" → "Critério dos autores"; "três origens: norma, literatura de previsão e critério dos autores" | S |
| 63 | D2-16 | Quadro 28; 4.7 [781] | Nota: madrugada e pré-amanhecer não figuram em regra da base vigente; tirar a frase repetida | S |
| 64 | D2-12 | 5.3 [878] | Erro noturno do modelo em operação: 0,023 contra 0,036 / 0,039 / 0,047 (ou tirar "e à noite" do Quadro 5) | S |
| 65 | H-15, O-23 | 7.11 [1082], 7.12 [1098] | "com grupo de controle operado no regime vigente" → "com trechos de comparação operados no regime vigente" | S |
| 66 | H-25 | 1.4 [303] | "a um nó único … sem controle coordenado de múltiplas luminárias" → "a um nó físico único … nem controle coordenado entre pontos de luz vizinhos" | S |
| 67 | D1-04, D1-17, D1-19, D1-22, D3-17 | Quadro 4, Apêndice H, Tabelas 1 e 2, Quadros 34, 38 e 39 | Catálogo: conjunto das publicações dos ensaios e do teste de carga; datas de execução dos Conjuntos 5–7; tipo de dado na fonte das Tabelas 1 e 2 e dos Quadros 38 e 39; endereço do repositório; "a camada de trechos não informa data de atualização" | S |
| 68 | D2-07, D2-06 | 3.3 [469], [465]; 5.7 (Quadro 36) | Números do teto de árvores de 3.3 para 5.3 e "resultado na Tabela 6" em [465]; o Quadro 36 fica em 5.7 (produto do objetivo b), explicado no REBUTTAL | S |
| 69 | H-24 | [774], [892], [897], [898] | Narrações do processo de correção ("Na versão que primeiro adotou…", "Uma primeira reexecução… acusou quatro falhas") → redação neutra | S |
| 70 | D3-16, D3-18, D3-19, D3-20, H-30, O-24, O-28 | 4.9.1, 5.2, 7.12, 7.3, Ap. B, 7.2, Quadro 44 i) | Acabamentos: entidades com nome de tabela, "um recorte de 210 m × 210 m", termo aditivo na lista de prioridades, "integralmente atendido", "broker" → "intermediário de mensagens", RNF03 do Caderno de Encargos, tolerância "derivada do instrumento" | S |

## Grupo 6 — REBUTTAL (não precisa gerar a v107 de novo)

| # | Origem | Proposta | Rec. |
|---|---|---|---|
| 71 | D2-02, D2-04, D2-06, D2-24, D1-11, D1-12, D1-20, O-08, O-09, O-10, D3-14, D3-22 | Item 11: critério da H1 explicitado depois (3.7). Item 12: "23 dos 24 trechos; o 12.T2 mantido na delimitação, com a razão" e o 12.T13 com 5.7. Item 20: 20.13 sem medição elétrica. Item 5: por que não há coluna de nível e o que foi complementado na solução. Item 4: título como na capa. Item 8: nenhuma funcionalidade retirada dos objetivos. Quadro 45: H1 com o critério posterior. Linha 24: "Quadros 12, 35 e 51–54". Item 25: "par camada de verificação e rampa do nó". | S |
| 72 | D3-15, O-19, O-20 | Páginas da matriz depois do F9; tirar "(parte)" da linha 23; texto do item 30 (30.9, 30.11, 30.12); parágrafos em ordem de 1 a 30 na versão de entrega; conferir as listas de quadros depois do F9 (na extração, Quadros 35–45 aparecem todos na p. 131). | S |

## Observação fora do texto
- `cenarios/resultados/avaliacao_ia_metricas.json` guarda as noites de Zurique sob a chave `"melbourne"` (D1, observação final). Quem abrir o repositório pode achar que 5.9 é de Melbourne. Uma nota no README dos resultados resolve; não mexe no TCC.
