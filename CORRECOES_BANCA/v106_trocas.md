# Trocas da v106 (gerado por ferramentas_docx/rev_v106.py)

Fase 6, item 28 (D-68). Parágrafos `[n]` do 'antes' pela **v105**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 7 (parágrafo único da abertura, removido; conteúdo redistribuído em 7.3 e 7.6)

- **Antes:** O objetivo geral foi atingido na prova de conceito, para a classe de iluminação de pedestres adotada no trabalho (P3, com atenuação até P5): dados urbanos sintéticos e de outra localidade, emulados no formato que a plataforma de monitoramento já é obrigada a produzir, foram transformados por inteligência artificial em decisões de iluminação executadas por um nó físico, sem nenhuma violação da ABNT NBR 5101 em 667.200 passos verificados e com latência de 1,03 s a 1,47 s, ainda sem integração efetiva com a plataforma. Os dez objetivos específicos foram integralmente atendidos, nos limites de cada enunciado (7.1, Quadro 44). Das três hipóteses, a H2 foi sustentada, a H1 parcialmente sustentada e a H3 não sustentada (7.2, Quadro 45). Ante o fluxo pleno, o consumo estimado foi 24,3 % menor na suíte de cenários e 37,6 % menor nas noites reais de Zurique; ante o horário fixo, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais, mas o sistema manteve o nível esperado em 98,2 % do tempo, contra 72,2 %. A previsão só se distinguiu das alternativas simples com dados de 15 min, e a inferência nebulosa foi igualada por uma tabela de regras. O ganho da proposta está, portanto, na luz adequada à situação com garantia normativa por construção, a partir de dados emulados no formato que a plataforma do município já é obrigada a produzir. Na prova de conceito, a viabilidade técnica experimental foi demonstrada, a operacional foi parcialmente indicada, a conceitual foi argumentada por análise documental, e a econômica e a de escala municipal não foram avaliadas (Quadro 1).
- **Depois:** —

### 7 (abertura, parágrafo novo)

- **Antes:** —
- **Depois:** Este capítulo retoma o problema de pesquisa, responde à pergunta que orientou a investigação, avalia o objetivo geral, os objetivos específicos e as hipóteses, reúne os principais resultados e as contribuições, delimita as limitações e as condições para uma implantação real e relaciona os trabalhos futuros.

### 1.3 [300]

- **Antes:** A resposta à pergunta e a cada subpergunta é dada nas conclusões, no Capítulo 7.
- **Depois:** A resposta à pergunta e a cada subpergunta é dada nas conclusões, em 7.2.

### 7.1 Retomada do problema de pesquisa (subseção nova, D-68)

- **Antes:** —
- **Depois:** O problema investigado foi a ausência de uma camada que, a partir dos dados urbanos já produzidos no município, determine por inteligência artificial o nível de iluminação pública conforme o uso observado da via, sem transgredir os limites da ABNT NBR 5101 (1.2). Em São Paulo, a capacidade de observar a via, pela plataforma de monitoramento, e a de comandar a intensidade de cada luminária, pela telegestão da concessão, estão contratadas, sem que nada as ligue (2.4). Operada em fluxo pleno, a iluminação oferece mais luz do que a situação pede quando a via está vazia; atenuada por horário fixo, pode oferecer menos do que a situação pede quando a via continua ocupada. O trabalho construiu e avaliou essa camada como prova de conceito, com dados emulados no formato que a plataforma precisaria publicar e um nó de bancada no lugar da luminária.

### 7.2 Resposta à pergunta de pesquisa (subseção nova, D-68)

- **Antes:** —
- **Depois:** A pergunta de 1.3 indagava se, em prova de conceito sob condições experimentais controladas, uma camada de decisão baseada em inteligência artificial, alimentada por dados urbanos emulados, consegue ajustar o nível de um nó de Internet das Coisas de forma coerente com o uso observado da via, sem violar os limites da ABNT NBR 5101 e dentro do limite de latência especificado. A resposta é afirmativa nas condições a que a pergunta se restringe, com uma qualificação: a coerência com o uso observado foi medida contra envelope definido pelos autores, em cenários emulados, e está por isso parcialmente sustentada (7.5). A resposta não se estende à operação no parque: sem integração com a plataforma municipal e com a telegestão, e com dados emulados e de outras cidades, ela vale para o ambiente avaliado. As subperguntas têm as respostas a seguir. ¶ P1 — Em parte. As decisões ficaram dentro do envelope esperado em todos os passos da suíte sem a previsão, e em 98,2 % deles com ela, contra 58,0 % do fluxo pleno e 72,2 % do horário fixo (5.7). A coerência foi medida em cenários emulados, contra envelope dos autores, e a mesma base, operada como tabela em degraus, alcançou concordância equivalente (5.9). ¶ P2 — Sim. Não houve violação do piso nem da taxa em 667.200 passos verificados, nem nos casos aleatórios do CT05, e a rampa conteve a descida em 10.203 passos (5.4). A garantia vale para o ambiente avaliado; no parque, a taxa dependeria do controlador de telegestão. ¶ P3 — Não. Nas oito noites reais de Zurique, a fração da janela de baixa demanda em transição foi de 27,9 % com a previsão e de 23,3 % no modo reativo (5.9), pela decisão de projeto de exigir que observação e previsão concordem para atenuar (6.2.3). ¶ P4 — A latência do percurso completo variou de 1,03 s a 1,47 s, com mediana de 1,25 s, contra o prazo de 180 s (5.5). Ante o fluxo pleno, o consumo estimado foi 24,3 % menor na suíte de cenários e 37,6 % menor nas noites reais; ante o horário fixo, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais (5.8). Na bancada, a descida ao piso consumiu 75,9 % do pleno.

### 7.3 Avaliação do objetivo geral (subseção nova, D-68)

- **Antes:** —
- **Depois:** O objetivo geral (1.5.1) foi atingido na prova de conceito, para a classe de iluminação de pedestres adotada (P3, com atenuação até P5). A camada de decisão foi desenvolvida e avaliada: dados urbanos emulados no formato que a plataforma de monitoramento já é obrigada a produzir foram convertidos, pela previsão e pela inferência nebulosa, em comandos que o nó de bancada aplicou por Internet das Coisas, sem violação da ABNT NBR 5101 e com latência muito inferior à especificada. A coerência com o uso observado, parte do enunciado, está parcialmente sustentada, pelas razões de 7.5. Nos termos do Quadro 1, a viabilidade técnica experimental foi demonstrada, a operacional foi parcialmente indicada, a conceitual foi argumentada por análise documental, e a econômica e a de escala municipal não foram avaliadas.

### 7.6 Principais resultados obtidos (subseção nova, D-68)

- **Antes:** —
- **Depois:** Os resultados de maior peso são cinco. Primeiro, a garantia normativa: nenhuma violação do piso ou da taxa em 667.200 passos verificados, por construção, com a verificação no caminho do comando (5.4). Segundo, o percurso completo em bancada, da publicação do evento à luz medida, com latência de 1,03 s a 1,47 s, com o nó indo ao pleno na falta de comando e recusando conexão sem credencial e comando forjado (5.5 e 5.11), e com o diagnóstico detectando a falha total e a perda de controle provocadas (5.5). Terceiro, a aderência ao envelope esperado, de 98,2 %, contra 58,0 % do fluxo pleno e 72,2 % do horário fixo, com redução estimada do consumo ante o fluxo pleno em todas as avaliações e sem deixar a via 2 lux ou mais abaixo do nível pedido (5.7 a 5.9). Quarto, a decisão reconstituível: as decisões reexecutadas, 842 do ambiente implantado e 648 da suíte, coincidiram com as gravadas (5.6). Quinto, dois resultados negativos sobre os componentes de inteligência artificial: a previsão só se distinguiu das referências simples com série de 15 min, e a inferência nebulosa foi igualada por uma tabela com as mesmas regras (5.9); no sistema, o papel medido da previsão foi o de segunda evidência contra a falha de contagem, e não o de antecipação (6.2.3). O ganho da proposta, nos resultados obtidos, está na luz adequada à situação com garantia normativa por construção, mais do que na redução de consumo ante a programação horária, que depende do padrão de uso da via.

### 7.7 Contribuições científicas e tecnológicas (subseção nova, D-68)

- **Antes:** —
- **Depois:** As contribuições são apresentadas na medida da evidência que cada uma tem. A contribuição tecnológica, demonstrada em bancada e em simulação, é o arranjo identificado como lacuna em 2.11: a camada de decisão que consome o dado de uma plataforma urbana concebida para outra finalidade, seguida de verificação normativa separável, no caminho do comando, que garantiu a conformidade independentemente da qualidade da inferência, com registro que permite reconstituir cada decisão. São propostas, sem validação junto aos órgãos responsáveis, a especificação da interface de publicação por trecho (Quadro 36), a arquitetura de referência para operação em escala (4.10) e a redação de termo aditivo para o indicador contratual (6.4). A caracterização da infraestrutura contratada no município (2.4) é análise documental, sem verificação nos sistemas reais. A contribuição científica é empírica e de alcance delimitado: com os dados avaliados, a previsão e a pertinência parcial mostraram-se substituíveis por alternativas mais simples, e a antecipação da descida mostrou-se em conflito com a contenção que protege contra a falha de contagem (6.2). Nenhuma contribuição foi demonstrada em campo, e nenhuma redução de consumo é afirmada para o parque.

### 7.8 Limitações da prova de conceito (subseção nova, D-68)

- **Antes:** —
- **Depois:** A prova de conceito tem um único nó físico, em escala reduzida e em bancada, com os demais pontos de luz simulados. Não há verificação fotométrica normativa: a medição indica a correspondência entre o nível decidido e o entregue, sem exatidão absoluta em iluminância (3.5.3). O consumo é estimado, e não medido. O envelope esperado e os tercis das faixas de movimentação são critério dos autores onde a norma não fixa valores. Os ensaios de falha foram feitos uma vez cada, e os do diagnóstico, com poucas repetições. As demais limitações estão discriminadas em 6.3.

### 7.9 Limitações relacionadas aos dados (subseção nova, D-68)

- **Antes:** —
- **Depois:** Nenhum resultado provém de movimentação medida em São Paulo. Os volumes da suíte são sintéticos. A previsão e as faixas de movimentação foram obtidas de séries de pedestres de Zurique e de Melbourne, que contam passagens, e não a ocupação que a interface especifica (3.2.4), e a troca de uma cidade pela outra mudou a faixa de cerca de um em cada nove blocos noturnos (5.3). A associação entre câmera e trecho é atribuída à plataforma e não foi verificada, e a cobertura das vias por câmeras não foi levantada. A ausência de integração com os sistemas municipais e o uso de dados emulados limitam o alcance de todas as conclusões: elas valem para o ambiente avaliado e teriam de ser refeitas com os dados do município.

### 7.10 Limitações da infraestrutura de Internet das Coisas (subseção nova, D-68)

- **Antes:** —
- **Depois:** Há um único dispositivo físico, ligado por rede sem fio, e não pelas tecnologias de longo alcance relacionadas para a telegestão. O comando chega por MQTT diretamente ao nó, e não pela central e pelo controlador da concessionária, cujo comando por grupo, agenda residente e capacidade de mensagens não foram avaliados (6.3). O acionamento é por modulação de largura de pulso sobre fita de LED, e não por driver de 0 V a 10 V. Sem alimentação no controlador, a luminária de bancada apaga, e o retorno ao pleno não age. O diagnóstico usa sensor de iluminância, que o ponto de luz de campo não tem. Os serviços residem numa única máquina virtual, com ponto único de falha, e, no teste de carga, o serviço de decisão não acompanhou o ritmo das publicações (5.6).

### 7.11 Condições necessárias para uma implantação real (subseção nova, D-68)

- **Antes:** —
- **Depois:** A implantação real dependeria de condições que este trabalho não verificou. A plataforma de monitoramento teria de publicar o volume e as ocorrências por trecho na interface especificada (Quadro 36), com a associação entre câmera e trecho. O sistema de telegestão teria de aceitar comando externo, por ponto ou por grupo, com a rampa e a validade aplicadas no controlador, que passaria a responder pela taxa (4.10). O uso dos dados exigiria acordo com os órgãos responsáveis e tratamento jurídico de proteção de dados, com relatório de impacto, sobretudo diante de plataforma que opera reconhecimento facial (2.9). O indicador contratual de iluminância teria de definir contra qual classe se afere o ponto dimerizado, por termo aditivo como o proposto em 6.4. O modelo de previsão e as faixas de movimentação teriam de ser recalculados com dados do município. E a arquitetura de referência teria de ser implantada e ensaiada em carga, em falha de componente e em segurança, antes de uma implantação experimental em trechos autorizados, com grupo de controle (7.12).

### Sumário

- **Antes:** 7.1 · 7.2 · 7.3
- **Depois:** 7.1 a 7.12 (subseções novas e renumeradas)

## Remissões renumeradas

- …tem o resultado declarado em 6.1 e sintetizado em 7.2.… → `7.5`
- …o de cada uma é declarado em 6.1 e sintetizado em 7.2, inc… → `7.5`
- …o correspondente figura entre as recomendações de 7.3, e a… → `7.12`
- …dos do município figura entre as recomendações de 7.3.… → `7.12`
- …s com pista e calçada ficam para trabalho futuro (7.3)… → `7.12`
- …tetura distinta, figura entre as recomendações de 7.3. A d… → `7.12`
- …rica rastreável, figura entre as recomendações de 7.3.… → `7.12`
- …o entre as limitações e entre as recomendações de 7.3.… → `7.12`
- …eração. Fica registrada entre as recomendações de 7.3.… → `7.12`
- …escala de parque figura entre as recomendações de 7.3.… → `7.12`
- …ões. Ficam fora dele, entre os trabalhos futuros (7.3), o … → `7.12`
- … tempo e com política de retenção, como recomenda 7.3. Da … → `7.12`
- …tre as limitações (6.3) e entre as recomendações (7.3).… → `7.12`
- …integração efetiva e de implantação experimental (7.3).… → `7.12`
- …desse precedência à antecipação não foi avaliada (7.3).… → `7.12`
- …amente instalado figura entre as recomendações de 7.3.… → `7.12`
- …ecusada em 2.7 e figura entre as recomendações de 7.3.… → `7.12`
- …trica rastreável figura entre as recomendações de 7.3.… → `7.12`
- …os de 4.4.2, que figura entre as recomendações de 7.3.… → `7.12`
- …ecução da avaliação, e fica como trabalho futuro (7.3). A … → `7.12`
- …demais trabalhos em sequência são relacionados em 7.3.… → `7.12`
- …7.1 Aval… → `7.4`
- …os objetivos e figura entre os trabalhos futuros (7.3). Pe… → `7.12`
- …7.2 Sínt… → `7.5`
- …desse precedência à antecipação não foi avaliada (7.3).… → `7.12`
- …7.3 Trab… → `7.12`
- …erceira restrição da camada de verificação (6.3 e 7.3). A … → `7.12`
