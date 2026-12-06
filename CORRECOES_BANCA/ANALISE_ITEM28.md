# Análise do item 28 — Reorganização e aprimoramento das conclusões

> **Decidido (D-68, 06/12/2026):** os autores aprovaram as recomendações (opção A, resposta em parágrafos, objetivo geral "atingido" com a qualificação, rascunhos como ponto de partida, frase de abertura). Aplicado na v106 (`ferramentas_docx/rev_v106.py`), com os textos do item 4 (7.7 e 7.11 em parágrafo corrido).

Versão de partida: **v105** (gerada, ainda não salva pelos autores). Numeração da v105.

## 1. O que a banca pede

O capítulo de Conclusões reorganizado, **sem concentrar num único parágrafo** a avaliação dos objetivos, das hipóteses e dos resultados, em parágrafos ou subseções distintas para:

- 28.1 retomada do problema de pesquisa;
- 28.2 resposta à pergunta de pesquisa;
- 28.3 avaliação do objetivo geral;
- 28.4 avaliação individual dos objetivos específicos;
- 28.5 síntese da avaliação das hipóteses;
- 28.6 principais resultados obtidos;
- 28.7 contribuições científicas e tecnológicas;
- 28.8 limitações da prova de conceito;
- 28.9 limitações relacionadas aos dados;
- 28.10 limitações da infraestrutura IoT;
- 28.11 condições necessárias para uma implantação real;
- 28.12 recomendações para trabalhos futuros.

Além disso, a banca pede duas coisas:

- reconhecer **explicitamente** que a ausência de integração com os sistemas municipais e o uso de dados emulados limitam o alcance das conclusões;
- apresentar a contribuição **na proporção das evidências** efetivamente produzidas.

## 2. Como está na v105

| Item | Onde está hoje | Situação |
|---|---|---|
| 28.1 problema | — | Não há retomada no Cap. 7 |
| 28.2 resposta à pergunta | — | **Falta.** O 1.3 [300] promete: "A resposta à pergunta e a cada subpergunta é dada nas conclusões". A D-11 já decidiu: subseção própria, com sim/não/em parte por subpergunta e as evidências |
| 28.3 objetivo geral | 1ª frase do parágrafo único [1051] | Misturado com objetivos, hipóteses, energia e viabilidade |
| 28.4 objetivos específicos | 7.1 + Quadro 44 (item 26) | Pronto |
| 28.5 hipóteses | 7.2 + Quadro 45 (item 27) | Pronto |
| 28.6 resultados | Frases de energia e de previsão/nebulosa no [1051] | Incompleto (faltam latência, falhas, diagnóstico, reconstituição) |
| 28.7 contribuições | Uma frase no [1051] ("O ganho da proposta está…"); 2.11 [434] e 6.4 | Não está nas Conclusões |
| 28.8–28.10 limitações | 6.3 (47 parágrafos), sem síntese no Cap. 7 | Não estão nas Conclusões |
| 28.11 condições de implantação | Espalhado em 6.4, Quadro 24, 4.10 e 6.3 | Não está nas Conclusões |
| 28.12 trabalhos futuros | 7.3, já na ordem de prioridade (item 29, D-30) | Pronto (só muda o número) |

## 3. Estrutura proposta

**Opção A (recomendada): uma subseção por item da banca, 7.1 a 7.12, na ordem da devolutiva.** Assim a banca confere um a um, e o REBUTTAL mapeia 28.k → 7.k.

| Nova | Conteúdo | Origem |
|---|---|---|
| 7 (abertura) | Uma frase com a ordem do capítulo | nova |
| 7.1 Retomada do problema de pesquisa | 1 parágrafo | nova |
| 7.2 Resposta à pergunta de pesquisa | 5 parágrafos: pergunta principal + P1 a P4 | nova (D-11) |
| 7.3 Avaliação do objetivo geral | 1 parágrafo | sai do [1051] |
| 7.4 Avaliação dos objetivos específicos | igual à 7.1 atual | 7.1 → 7.4 |
| 7.5 Síntese da avaliação das hipóteses | igual à 7.2 atual | 7.2 → 7.5 |
| 7.6 Principais resultados obtidos | 1 parágrafo | sai do [1051] + nova |
| 7.7 Contribuições científicas e tecnológicas | 1 parágrafo, por grau de evidência | nova |
| 7.8 Limitações da prova de conceito | 1 parágrafo, síntese de 6.3 | nova |
| 7.9 Limitações relacionadas aos dados | 1 parágrafo, com a frase exigida pela banca | nova |
| 7.10 Limitações da infraestrutura de Internet das Coisas | 1 parágrafo | nova |
| 7.11 Condições necessárias para uma implantação real | 1 parágrafo | nova |
| 7.12 Trabalhos futuros | igual à 7.3 atual | 7.3 → 7.12 |

O parágrafo único [1051] **sai** e tem o conteúdo redistribuído entre 7.3 e 7.6. Nenhum quadro novo entra, então não há renumeração de quadros.

Remissões a trocar no texto e no REBUTTAL:

- 7.1 → 7.4;
- 7.2 → 7.5 (1.6 e 3.1);
- 7.3 → 7.12 (cerca de 22);
- 1.3 [300]: "nas conclusões, no Capítulo 7" passa a "em 7.2".

O sumário ganha as subseções novas.

**Opção B:** 8 subseções, agrupando:

- 7.1 problema e resposta;
- 7.2 objetivo geral;
- 7.3 objetivos específicos;
- 7.4 hipóteses;
- 7.5 resultados e contribuições;
- 7.6 limitações (7.6.1 prova de conceito, 7.6.2 dados, 7.6.3 IoT);
- 7.7 condições de implantação;
- 7.8 trabalhos futuros.

O capítulo fica mais compacto, mas o mapeamento com a devolutiva fica menos direto.

**Para não repetir a 6.3:** as três subseções de limitação são **sínteses de um parágrafo** com remissão a 6.3, e não cópias dela.

## 4. Rascunho dos textos novos (redação da IA → REVISAR)

Todos os números abaixo já estão no texto (Cap. 5 e 6 e Quadros 44 e 45), e nenhum é novo.

### 7 (abertura)

Este capítulo retoma o problema de pesquisa, responde à pergunta que orientou a investigação, avalia o objetivo geral, os objetivos específicos e as hipóteses, reúne os principais resultados e as contribuições, delimita as limitações e as condições para uma implantação real e relaciona os trabalhos futuros.

### 7.1 Retomada do problema de pesquisa

O problema investigado foi a ausência de uma camada que, a partir dos dados urbanos já produzidos no município, determine por inteligência artificial o nível de iluminação pública conforme o uso observado da via, sem transgredir os limites da ABNT NBR 5101 (1.2). Em São Paulo, a capacidade de observar a via, pela plataforma de monitoramento, e a de comandar a intensidade de cada luminária, pela telegestão da concessão, estão contratadas, sem que nada as ligue (2.4). Operada em fluxo pleno, a iluminação oferece mais luz do que a situação pede quando a via está vazia; atenuada por horário fixo, pode oferecer menos do que a situação pede quando a via continua ocupada. O trabalho construiu e avaliou essa camada como prova de conceito, com dados emulados no formato que a plataforma precisaria publicar e um nó de bancada no lugar da luminária.

### 7.2 Resposta à pergunta de pesquisa

A pergunta de 1.3 indagava se, em prova de conceito sob condições experimentais controladas, uma camada de decisão baseada em inteligência artificial, alimentada por dados urbanos emulados, consegue ajustar o nível de um nó de Internet das Coisas de forma coerente com o uso observado da via, sem violar os limites da ABNT NBR 5101 e dentro do limite de latência especificado. A resposta é afirmativa nas condições a que a pergunta se restringe, com uma qualificação: a coerência com o uso observado foi medida contra envelope definido pelos autores, em cenários emulados, e está por isso parcialmente sustentada (7.5). A resposta não se estende à operação no parque: sem integração com a plataforma municipal e com a telegestão, e com dados emulados e de outras cidades, ela vale para o ambiente avaliado. As subperguntas têm as respostas a seguir.

P1 — Em parte. As decisões ficaram dentro do envelope esperado em todos os passos da suíte sem a previsão, e em 98,2 % deles com ela, contra 58,0 % do fluxo pleno e 72,2 % do horário fixo (5.7). A coerência foi medida em cenários emulados, contra envelope dos autores, e a mesma base, operada como tabela em degraus, alcançou concordância equivalente (5.9).

P2 — Sim. Não houve violação do piso nem da taxa em 667.200 passos verificados, nem nos casos aleatórios do CT05, e a rampa conteve a descida em 10.203 passos (5.4). A garantia vale para o ambiente avaliado; no parque, a taxa dependeria do controlador de telegestão.

P3 — Não. Nas oito noites reais de Zurique, a fração da janela de baixa demanda em transição foi de 27,9 % com a previsão e de 23,3 % no modo reativo (5.9), pela decisão de projeto de exigir que observação e previsão concordem para atenuar (6.2.3).

P4 — A latência do percurso completo variou de 1,03 s a 1,47 s, com mediana de 1,25 s, contra o prazo de 180 s (5.5). Ante o fluxo pleno, o consumo estimado foi 24,3 % menor na suíte de cenários e 37,6 % menor nas noites reais; ante o horário fixo, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais (5.8). Na bancada, a descida ao piso consumiu 75,9 % do pleno.

### 7.3 Avaliação do objetivo geral

O objetivo geral (1.5.1) foi atingido na prova de conceito, para a classe de iluminação de pedestres adotada (P3, com atenuação até P5). A camada de decisão foi desenvolvida e avaliada: dados urbanos emulados no formato que a plataforma de monitoramento já é obrigada a produzir foram convertidos, pela previsão e pela inferência nebulosa, em comandos que o nó de bancada aplicou por Internet das Coisas, sem violação da ABNT NBR 5101 e com latência muito inferior à especificada. A coerência com o uso observado, parte do enunciado, está parcialmente sustentada, pelas razões de 7.5. Nos termos do Quadro 1, a viabilidade técnica experimental foi demonstrada, a operacional foi parcialmente indicada, a conceitual foi argumentada por análise documental, e a econômica e a de escala municipal não foram avaliadas.

### 7.6 Principais resultados obtidos

Os resultados de maior peso são cinco. Primeiro, a garantia normativa: nenhuma violação do piso ou da taxa em 667.200 passos verificados, por construção, com a verificação no caminho do comando (5.4). Segundo, o percurso completo em bancada, da publicação do evento à luz medida, com latência de 1,03 s a 1,47 s, com o nó indo ao pleno na falta de comando e recusando conexão sem credencial e comando forjado (5.5 e 5.11), e com o diagnóstico detectando a falha total e a perda de controle provocadas (5.5). Terceiro, a aderência ao envelope esperado, de 98,2 %, contra 58,0 % do fluxo pleno e 72,2 % do horário fixo, com redução estimada do consumo ante o fluxo pleno em todas as avaliações e sem deixar a via 2 lux ou mais abaixo do nível pedido (5.7 a 5.9). Quarto, a decisão reconstituível: as decisões reexecutadas, 842 do ambiente implantado e 648 da suíte, coincidiram com as gravadas (5.6). Quinto, dois resultados negativos sobre os componentes de inteligência artificial: a previsão só se distinguiu das referências simples com série de 15 min, e a inferência nebulosa foi igualada por uma tabela com as mesmas regras (5.9); no sistema, o papel medido da previsão foi o de segunda evidência contra a falha de contagem, e não o de antecipação (6.2.3). O ganho da proposta, nos resultados obtidos, está na luz adequada à situação com garantia normativa por construção, mais do que na redução de consumo ante a programação horária, que depende do padrão de uso da via.

### 7.7 Contribuições científicas e tecnológicas

As contribuições são apresentadas na medida da evidência que cada uma tem.

- **Demonstrada, em bancada e em simulação (tecnológica):** o arranjo identificado como lacuna em 2.11. É a camada de decisão que consome o dado de uma plataforma urbana concebida para outra finalidade, seguida de verificação normativa separável, no caminho do comando, que garantiu a conformidade independentemente da qualidade da inferência, com registro que permite reconstituir cada decisão.
- **Propostas, sem validação junto aos órgãos responsáveis:** a especificação da interface de publicação por trecho (Quadro 36), a arquitetura de referência para operação em escala (4.10) e a redação de termo aditivo para o indicador contratual (6.4).
- **Análise documental, sem verificação nos sistemas reais:** a caracterização da infraestrutura contratada no município (2.4).
- **Científica, empírica e de alcance delimitado:** com os dados avaliados, a previsão e a pertinência parcial mostraram-se substituíveis por alternativas mais simples, e a antecipação da descida mostrou-se em conflito com a contenção que protege contra a falha de contagem (6.2).

Nenhuma contribuição foi demonstrada em campo, e nenhuma redução de consumo é afirmada para o parque.

(No texto, esses grupos viram um parágrafo corrido, sem tópicos.)

### 7.8 Limitações da prova de conceito

A prova de conceito tem um único nó físico, em escala reduzida e em bancada, com os demais pontos de luz simulados. Não há verificação fotométrica normativa: a medição indica a correspondência entre o nível decidido e o entregue, sem exatidão absoluta em iluminância (3.5.3). O consumo é estimado, e não medido. O envelope esperado e os tercis das faixas de movimentação são critério dos autores onde a norma não fixa valores. Os ensaios de falha foram feitos uma vez cada, e os do diagnóstico, com poucas repetições. As demais limitações estão discriminadas em 6.3.

### 7.9 Limitações relacionadas aos dados

Nenhum resultado provém de movimentação medida em São Paulo. Os volumes da suíte são sintéticos. A previsão e as faixas de movimentação foram obtidas de séries de pedestres de Zurique e de Melbourne, que contam passagens, e não a ocupação que a interface especifica (3.2.4), e a troca de uma cidade pela outra mudou a faixa de cerca de um em cada nove blocos noturnos (5.3). A associação entre câmera e trecho é atribuída à plataforma e não foi verificada, e a cobertura das vias por câmeras não foi levantada. A ausência de integração com os sistemas municipais e o uso de dados emulados limitam o alcance de todas as conclusões: elas valem para o ambiente avaliado e teriam de ser refeitas com os dados do município.

### 7.10 Limitações da infraestrutura de Internet das Coisas

Há um único dispositivo físico, ligado por rede sem fio, e não pelas tecnologias de longo alcance relacionadas para a telegestão. O comando chega por MQTT diretamente ao nó, e não pela central e pelo controlador da concessionária, cujo comando por grupo, agenda residente e capacidade de mensagens não foram avaliados (6.3). O acionamento é por modulação de largura de pulso sobre fita de LED, e não por driver de 0 V a 10 V. Sem alimentação no controlador, a luminária de bancada apaga, e o retorno ao pleno não age. O diagnóstico usa sensor de iluminância, que o ponto de luz de campo não tem. Os serviços residem numa única máquina virtual, com ponto único de falha, e, no teste de carga, o serviço de decisão não acompanhou o ritmo das publicações (5.6).

### 7.11 Condições necessárias para uma implantação real

A implantação real dependeria de condições que este trabalho não verificou:

1. a plataforma de monitoramento teria de publicar o volume e as ocorrências por trecho na interface especificada (Quadro 36), com a associação entre câmera e trecho;
2. o sistema de telegestão teria de aceitar comando externo, por ponto ou por grupo, com a rampa e a validade aplicadas no controlador, que passaria a responder pela taxa (4.10);
3. o uso dos dados exigiria acordo com os órgãos responsáveis e tratamento jurídico de proteção de dados, com relatório de impacto, sobretudo diante de plataforma que opera reconhecimento facial (2.9);
4. o indicador contratual de iluminância teria de definir contra qual classe se afere o ponto dimerizado, por termo aditivo como o proposto em 6.4;
5. o modelo de previsão e as faixas de movimentação teriam de ser recalculados com dados do município;
6. a arquitetura de referência teria de ser implantada e ensaiada em carga, em falha de componente e em segurança, antes de uma implantação experimental em trechos autorizados, com grupo de controle (7.12).

(No texto, a lista vira um parágrafo corrido.)

## 5. Outros pontos

- **Resumo e Abstract:** não mudo além do que entrou no item 27. Eles já dizem que a viabilidade em campo depende da plataforma e da telegestão e que os resultados de bancada não se extrapolam ao parque.
- **Item 29 (trabalhos futuros):** já resolvido na v83 (D-30). A 7.12 fica igual à 7.3 atual.
- **Objetivo geral "atingido":** o rascunho mantém "atingido na prova de conceito", como no [1051] atual, e registra que a coerência está parcialmente sustentada. A alternativa é "parcialmente atingido", por causa da cláusula "de forma coerente com o uso observado". Recomendo manter "atingido": o objetivo é desenvolver e avaliar a camada, e as duas coisas foram feitas; a qualificação fica explícita na mesma subseção.

## 6. Decisões para os autores

1. **Estrutura:** A (7.1 a 7.12, uma por item, recomendada) ou B (8 subseções agrupadas)?
2. **Resposta à pergunta:** em parágrafos, um por subpergunta (recomendado), ou num quadro (pergunta · resposta · evidência), que renumeraria os quadros de novo?
3. **Objetivo geral:** "atingido na prova de conceito", com a qualificação (recomendado), ou "parcialmente atingido"?
4. **Textos do item 4:** aprovam como ponto de partida, para conferir depois pelo REVISAR, ou preferem ajustar algum antes de eu aplicar?
5. **Abertura do capítulo:** com a frase da ordem do capítulo (recomendado) ou sem ela?

Tudo o que é resposta, avaliação, contribuição e condição aqui é proposta da IA. Ao aplicar, entra como **C101** no REVISAR.
