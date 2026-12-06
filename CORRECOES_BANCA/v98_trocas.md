# Trocas da v98 (gerado por ferramentas_docx/rev_v98.py)

Fase 5, item 19 (D-60). Parágrafos `[n]` e quadros do 'antes' pela **v97**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 3.5.2 (parágrafo novo, D-60)

- **Antes:** —
- **Depois:** O anteparo é uma caixa de polipropileno preto fosco de 43,7 cm × 31 cm × 24 cm, mantida fechada durante as medições. O segmento fica numa das paredes menores, a 8 cm do fundo, com o difusor de papel encostado nele, e o sensor na parede oposta, a 10 cm do fundo; os dois são centralizados na largura da parede e alinhados entre si, de modo que o conjunto do segmento com o difusor cobre aproximadamente a altura do sensor. A distância entre o segmento e o sensor é de 0,437 m, e o sensor fica voltado para o segmento: mede, portanto, a iluminância num plano vertical voltado para a fonte, e não sobre a malha de pontos no plano da via prevista pela norma (3.5.1). Os componentes não têm fixação mecânica, e qualquer deslocamento do sensor, do segmento ou do difusor altera a leitura; a salvaguarda contra essa alteração é a conferência da calibração antes de cada sessão (3.5.3). A bancada fica num quarto, sem controle nem registro de temperatura.

### 3.5.2 [476] (D-60)

- **Antes:** Antes de cada sessão, a bancada é mantida a ciclo de trabalho pleno até estabilizar, considerada estável quando a média de um minuto difere menos de 0,1 % da do minuto anterior.
- **Depois:** O tempo de estabilização é determinado por ensaio próprio: a bancada, partindo apagada, é levada a ciclo de trabalho pleno e lida continuamente, e considera-se estável a partir do instante em que a média de um minuto difere menos de 0,1 % da do minuto anterior. O ensaio foi feito na primeira caixa e repetido na atual, este com protocolo registrado antes da execução (Apêndice B); as sessões de medição não registram o aquecimento que as precedeu, e o efeito possível é avaliado em 5.1.

### 3.5.3 (parágrafos e quadro novos, D-60)

- **Antes:** —
- **Depois:** A incerteza das leituras é estimada segundo o guia para a expressão da incerteza de medição (Joint Committee for Guides in Metrology, 2008). Para cada nível — o pleno da classe e o piso —, combinam-se em quadratura (item 5.1.2 do guia) a repetibilidade, avaliada pelo desvio-padrão das três repetições com apagamento entre elas (avaliação do tipo A, item 2.3.2); a resolução do sensor, de 0,113 lux por contagem no modo adotado (Rohm Co., Ltd., 2011, p. 11), tratada como distribuição retangular com a largura de uma contagem (item F.2.2.1); e a residual, lida como zero e, portanto, compreendida entre zero e uma contagem, com o mesmo tratamento (avaliações do tipo B, item 2.3.3). Essas três componentes formam a incerteza da medida relativa, de que dependem os resultados do trabalho. Para a medida absoluta, acrescenta-se a exatidão declarada pelo fabricante, de ±20 % em torno da leitura típica (Rohm Co., Ltd., 2011, p. 1-2), tratada como distribuição retangular (item 4.3.7). A incerteza expandida é a combinada multiplicada pelo fator de abrangência k = 2 (item 6.2.1), que corresponde a nível de confiança de aproximadamente 95 % quando a distribuição é aproximadamente normal (item 6.3.3); com três repetições por nível, a componente do tipo A tem poucos graus de liberdade, e o fator é adotado como convenção. O cálculo é feito por programa do repositório (Apêndice B). | O Quadro 9 reúne a caracterização da bancada experimental: para cada aspecto, o procedimento ou a especificação adotada e o lugar em que estão os valores medidos. | Bancada experimental · Anteparo de polipropileno preto fosco de 43,7 cm × 31 cm × 24 cm, fechado; segmento de três emissores de fita 5050 de 12 V, com difusor de papel encostado; nó com microcontrolador ESP32 e modulação a 5 kHz e 12 bits (3.5.1, 3.5.2) · Quadro 8; 4.4; 5.1 / Instrumentos · Sensor de iluminância BH1750FVI no modo de alta resolução 2, com o registrador de tempo de medição em 254: 0,113 lux por contagem, integração de cerca de 440 ms, faixa de 1 lux a 65.535 lux e resposta espectral próxima à do olho humano, com pico em 560 nm (Rohm Co., Ltd., 2011); sem luxímetro de referência · 4.4 / Calibração e verificação · Calibração: residual, varredura de 33 degraus em três séries e localização do pleno e do piso por bisseção; conferência antes de cada sessão nos níveis 1,0, 0,75 e 0,5, com recalibração se reprovada (3.5.3) · 5.1; Tabela 1 / Posicionamento do sensor · Na parede oposta ao segmento, a 10 cm do fundo, centralizado, alinhado com o segmento e voltado para ele, o que mede a iluminância em plano vertical; segmento a 8 cm do fundo; sem fixação mecânica (3.5.2) · — / Distância entre o sensor e a fonte · Segmento e sensor em paredes opostas do anteparo · 0,437 m / Condições ambientais · Quarto, sem controle nem registro de temperatura · 6.3 / Influência da iluminação externa · Anteparo fechado; residual medida antes de cada sessão e subtraída das leituras; sessão descartada se a residual exceder 5 % do valor da classe (3.5.2) · 5.1 / Estabilização · Ensaio de aquecimento a ciclo pleno, partindo da bancada apagada, com o critério de 0,1 % entre médias de minutos consecutivos; descarte das duas primeiras leituras após cada troca de ciclo (3.5.2) · 5.1 / Quantidade de medições · Residual: média de 10 leituras. Calibração: 33 degraus × 3 séries × 3 leituras, bisseção com média de 3 leituras por passo e três repetições do pleno e do piso. Conferência: média de 5 leituras por nível. Ensaio de aquecimento: leitura contínua · 5.1 / Repetibilidade · Dispersão entre séries e entre repetições na sessão de calibração; razão entre a iluminância medida e a esperada nas conferências de dias diferentes · 5.1; Tabela 1 / Incerteza · Avaliações do tipo A e do tipo B combinadas em quadratura, com fator de abrangência k = 2 (Joint Committee for Guides in Metrology, 2008), para a medida relativa e para a absoluta (3.5.3) · 5.1; Tabela 2 / Limitações dos instrumentos · Exatidão declarada de ±20 %, sem calibração rastreável e com cadeia de medição única; resolução de 0,113 lux, 2,3 % do piso; medição num único ponto, em plano vertical · 6.3

### 5.1 [807] (D-60)

- **Antes:** Na sessão adotada, feita na caixa atual, 10 lux
- **Depois:** Na sessão adotada para os casos CT15 a CT20, feita na caixa atual em 10 de outubro de 2026, 10 lux

### 5.1 [807] (D-60, medida explicitada)

- **Antes:** a maior dispersão entre séries na faixa de operação foi de 0,86 %
- **Depois:** a maior amplitude entre séries na faixa de operação foi de 0,86 % da média, com desvio-padrão relativo de 0,50 %

### 4.4.2 [696] (D-60, medida explicitada)

- **Antes:** três vezes a maior dispersão relativa entre séries, apurada na sessão de calibração mais recente e restrita
- **Depois:** três vezes o maior desvio-padrão relativo entre séries, apurado na sessão de calibração mais recente e restrito

### 5.1 (parágrafos e tabelas novos, D-60)

- **Antes:** —
- **Depois:** Depois da sessão adotada, a calibração da caixa atual foi refeita três vezes, e a Tabela 1 reúne as cinco calibrações e as conferências feitas com cada uma. Das doze conferências, seis foram aprovadas, com razão entre a iluminância medida e a esperada de 0,981 a 1,027, e seis reprovadas, com razões de 0,18 a 1,40, uma em 10 de outubro e cinco em 22 de novembro de 2026. As reprovações são atribuídas pelos autores a deslocamentos do sensor e do segmento, que não têm fixação mecânica, e a ajustes no difusor; em todas, a calibração foi refeita antes de a sessão prosseguir, como prevê 3.5.3. A calibração vigente desde 22 de novembro, usada na campanha de falhas de 5 de dezembro (5.11), foi aprovada nas três conferências seguintes, e no ensaio de estabilização de 6 de dezembro a leitura média a ciclo pleno foi de 19,86 lux, contra 19,85 lux na calibração: o arranjo não se deslocou nesse intervalo. | A residual foi de 0,00 lux em todas as calibrações e conferências, abaixo de uma contagem do sensor, e nenhuma sessão foi descartada por ela. No ensaio de estabilização da caixa atual, feito em 6 de dezembro de 2026, as 2.697 leituras dos vinte minutos com o segmento apagado foram todas de 0,00 lux. Nos quinze minutos seguintes, a ciclo de trabalho pleno, a leitura variou entre 19,69 e 19,92 lux, faixa de 1,2 % da média: subiu nos primeiros minutos e satisfez o critério de 3.5.2 aos 199 s; desceu depois lentamente, cerca de 0,45 % a partir do sexto minuto, o que interrompeu o critério entre 319 s e 817 s; e o satisfez sem interrupção a partir de 818 s. As sessões não registram aquecimento prévio dessa duração; a deriva observada, de até 1,2 %, fica abaixo da tolerância do diagnóstico, mas é comparável à incerteza relativa no piso, e entra entre as limitações (6.3). | A Tabela 2 apresenta a incerteza das leituras, estimada pelo procedimento de 3.5.3 para a calibração vigente. Nas cinco calibrações, a incerteza expandida da medida relativa ficou entre 0,9 % e 1,0 % no pleno e entre 1,9 % e 2,4 % no piso, abaixo da tolerância de 3,4 % do diagnóstico (4.4.2); a da medida absoluta, dominada pela exatidão declarada pelo fabricante, ficou em cerca de 23 %. Os resultados do trabalho que dependem do sensor — a razão entre a iluminância medida e a esperada, a trajetória normalizada do fluxo e o diagnóstico — são medidas relativas, e nenhum depende do valor absoluto em lux. | 72 (24/09/2026) · Primeira · 1,79 · 57,4; 29,7 · 1,46 · 1 aprovada (1,021 a 1,027) / 113 (10/10/2026) · Atual · 1,57 · 65,6; 34,0 · 0,86 · 1 reprovada (1,10 a 1,11) / 115 (10/10/2026) · Atual · 1,71 · 60,1; 31,1 · 0,51 · 1 aprovada (0,996); 3 reprovadas (0,18 a 1,13) / 120 (22/11/2026) · Atual · 1,87 · 54,9; 28,2 · 2,18 · 1 aprovada (0,996); 2 reprovadas (1,07 a 1,40) / 124 (22/11/2026) · Atual · 1,99 · 51,3; 26,3 · 0,54 · 3 aprovadas (0,981 a 1,000) | Repetibilidade: desvio-padrão das três repetições · Tipo A · 0,000 lux · 0,021 lux / Resolução do sensor: uma contagem, de 0,113 lux · Tipo B, retangular · 0,033 lux · 0,033 lux / Residual lida como zero: entre zero e uma contagem · Tipo B, retangular · 0,033 lux · 0,033 lux / Incerteza combinada da medida relativa · — · 0,046 lux (0,46 %) · 0,051 lux (1,02 %) / Incerteza expandida da medida relativa, k = 2 · — · 0,92 % · 2,03 % / Exatidão declarada pelo fabricante: ±20 % · Tipo B, retangular · 1,154 lux · 0,578 lux / Incerteza expandida da medida absoluta, k = 2 · — · 23,1 % · 23,2 %

### 6.3 [928] (D-60)

- **Antes:** e não exatidão absoluta em iluminância, nos termos de 3.5.3.
- **Depois:** e não exatidão absoluta em iluminância, nos termos de 3.5.3. A exatidão declarada pelo fabricante do sensor é de ±20 % (Rohm Co., Ltd., 2011, p. 1), o que leva a incerteza expandida da medida absoluta a cerca de 23 % e não afeta as medidas relativas (5.1). O sensor, voltado para o segmento, mede a iluminância num plano vertical, e não sobre a malha de pontos no plano da via (3.5.1). A temperatura do recinto não foi controlada nem registrada, os componentes da bancada não têm fixação mecânica, e as sessões não registram o aquecimento prévio que o ensaio de 5.1 indica ser de cerca de catorze minutos; a deriva de aquecimento medida, de até 1,2 %, é comparável à incerteza relativa no piso.

### Apêndice B, Quadro 42 (D-60)

- **Antes:** Registro em bancada/resultados/sessao_113.json.
- **Depois:** Registros em bancada/resultados/sessao_113.json, sessao_115.json, sessao_120.json e sessao_124.json, e conferências em conferencia_*.json.

### Apêndice B, Quadro 42 (linha nova, D-60)

- **Antes:** —
- **Depois:** 3.5.2, 3.5.3 e 5.1 — estabilização e incerteza

### Referências (D-60)

- **Antes:** —
- **Depois:** JOINT COMMITTEE FOR GUIDES IN METROLOGY. JCGM 100:2008: evaluation of measurement data – guide to the expression of uncertainty in measurement. [S. l.]: JCGM, 2008. Disponível em: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6. Acesso em: 6 dez. 2026. | ROHM CO., LTD. BH1750FVI: ambient light sensor IC series: digital 16bit serial output type ambient light sensor IC. Technical note n. 11046EDT01, rev. D. [S. l.]: Rohm, 2011. Disponível em: https://www.mouser.com/datasheet/2/348/bh1750fvi-e-186247.pdf. Acesso em: 6 dez. 2026.

### Lista de quadros

- **Antes:** 49
- **Depois:** 50: entrada nova (9), rótulos renumerados

### Lista de tabelas

- **Antes:** 4
- **Depois:** 6: entradas novas (1 e 2), rótulos renumerados

### Lista de figuras

- **Antes:**  acompanhamento: a decisão rastreada no Quadro 37
- **Depois:** Quadro 38

## Remissões renumeradas

- …s luminárias, nem operação em via pública. O Quadro 21 (4.3) ind… → `Quadro 22`
- …especificações (2.4), cadeia de implantação (Quadro 23) e especi… → `Quadro 24`
- …ão (Quadro 23) e especificação da interface (Quadro 35)… → `Quadro 36`
- …segundo, por cálculo; cadeia de implantação (Quadro 23)… → `Quadro 24`
- …entada na matriz de rastreabilidade de 5.13 (Quadro 40).… → `Quadro 41`
- …ela qual não se desenvolve aplicativo móvel (Quadro 17). O benef… → `Quadro 18`
- …O Quadro 45, no Apênd… → `Quadro 46`
- …failsafe (CT18). Os casos são o CT21 a CT26 (Quadro 11), e os cr… → `Quadro 12`
- …nor potência da faixa do Caderno, conforme o Quadro 9.… → `Quadro 10`
- …O Quadro 10 reúne, gr… → `Quadro 11`
- …Caderno de Encargos (Quadro 9)… → `Quadro 10`
- …O Quadro 11 resume os… → `Quadro 12`
- …das cargas trafegadas prevista para o RNF08 (Quadro 13).… → `Quadro 14`
- …ramento e a norma —, e a coluna de origem do Quadro 12 registra,… → `Quadro 13`
- … cada requisito a ao menos um caso de teste (Quadro 11), executa… → `Quadro 12`
- …Os requisitos funcionais, relacionados no Quadro 12, descreve… → `Quadro 13`
- …a condição que os casos de teste associados (Quadro 11) verifica… → `Quadro 12`
- …s requisitos não funcionais, relacionados no Quadro 13, estão cl… → `Quadro 14`
- …e uso, derivado dos requisitos funcionais do Quadro 12. Quatro a… → `Quadro 13`
- …tos de origem institucional, relacionados no Quadro 14 em dois g… → `Quadro 15`
- …As restrições tecnológicas, relacionadas no Quadro 15, não são … → `Quadro 16`
- …O Quadro 16 distribui… → `Quadro 17`
- …RF01 a RF12 (Quadro 12)… → `Quadro 13`
- …RNF01 a RNF09 (Quadro 13)… → `Quadro 14`
- …RI01 a RI08 (Quadro 14)… → `Quadro 15`
- …RI07, detalhado nos dezesseis elementos do Quadro 39 (5.12); R… → `Quadro 40`
- …09; contratos de mensagens e da interface no Quadro 20… → `Quadro 21`
- … especificação da interface de integração no Quadro 35… → `Quadro 36`
- …RT01 a RT06 (Quadro 15)… → `Quadro 16`
- …Coluna do Quadro 12 e forma d… → `Quadro 13`
- …oluna do Quadro 12 e forma de verificação do Quadro 13; critério… → `Quadro 14`
- …O Quadro 17 responde … → `Quadro 18`
- …relacional em contêiner, com as entidades do Quadro 30 e o model… → `Quadro 31`
- …O Quadro 18 discrimin… → `Quadro 19`
- …O Quadro 19 relaciona… → `Quadro 20`
- …O Quadro 20 especific… → `Quadro 21`
- …eta, para a luminária de referência de 40 W (Quadro 9), a potên… → `Quadro 10`
- …ão de cada elemento envolvido no trabalho. O Quadro 21 indica, p… → `Quadro 22`
- …volume e ocorrência por trecho no formato do Quadro 35, com base… → `Quadro 36`
- …Substituído pelo controlador da luminária (Quadro 22)… → `Quadro 23`
- … proposto para implantação em via pública. O Quadro 22 separa o … → `Quadro 23`
- …nstrado operasse sobre o parque municipal. O Quadro 23 percorre … → `Quadro 24`
- …racterizar o comportamento de componentes. O Quadro 24 lista seu… → `Quadro 25`
- …operações capaz de satisfazer o requisito. O Quadro 25 sintetiza… → `Quadro 26`
- … de luz não dispõe de sensor de iluminância (Quadro 22), e a gra… → `Quadro 23`
- …orta as grandezas elétricas do ponto de luz (Quadro 23). A compa… → `Quadro 24`
- …ão é exigida na especificação de integração (Quadro 35) e não fo… → `Quadro 36`
- … o método de agregação e de defuzificação. O Quadro 26 discrimin… → `Quadro 27`
- …O Quadro 27 reúne os … → `Quadro 28`
- …a, o que permite explicá-la regra a regra. O Quadro 44, no Apênd… → `Quadro 45`
- …ada como atributo de cada classe, conforme o Quadro 30.… → `Quadro 31`
- …O Quadro 28 sintetiza… → `Quadro 29`
- …Quadro 26… → `Quadro 27`
- …Quadro 27… → `Quadro 28`
- …Quadro 27… → `Quadro 28`
- …4.7 e Quadro 27… → `Quadro 28`
- …Quadro 44… → `Quadro 45`
- …O Quadro 30 explicita… → `Quadro 31`
- … e o banco não tem atributo onde guardá-los (Quadro 31).… → `Quadro 32`
- …gurança da informação completa a proteção. O Quadro 29 relaciona… → `Quadro 30`
- …Quadro 31; CT01… → `Quadro 32`
- …Quadro 35… → `Quadro 36`
- …CT01; Quadro 31… → `Quadro 32`
- …O Quadro 30 discrimin… → `Quadro 31`
- …Luminárias do Quadro 9, lidas pe… → `Quadro 10`
- …ada entidade estão registradas em 4.9.1 e no Quadro 30; o que a … → `Quadro 31`
- …stico e luminária de referência) constam dos Quadros 30 e 31.… → `Quadros 31 e 32`
- …O Quadro 31, dicionár… → `Quadro 32`
- …Luminárias de 40 W e 440 W do Quadro 9, lidas pe… → `Quadro 10`
- …s restrições de domínio e de consistência do Quadro 31, como a q… → `Quadro 32`
- …O Quadro 32 relaciona… → `Quadro 33`
- …e valida cada item contra a especificação do Quadro 35. Os itens… → `Quadro 36`
- …O Quadro 33 documenta… → `Quadro 34`
- …os em 10 de outubro de 2026, na caixa atual (Quadro 24), com a a… → `Quadro 25`
- … forma de verificação do RNF04 e do RNF05 no Quadro 13 nunca tin… → `Quadro 14`
- …O Quadro 34 relaciona… → `Quadro 35`
- …O Quadro 35 consolida… → `Quadro 36`
- …ergia estimada na luminária de referência do Quadro 9, somada s… → `Quadro 10`
- …As grandezas do Quadro 10 assumem, … → `Quadro 11`
- …dos a cada alteração do código (CT03 a CT05, Quadro 11), o mecan… → `Quadro 12`
- …cumentar o comportamento descrito adiante. O Quadro 36 reúne os … → `Quadro 37`
- …O Quadro 37 acompanha… → `Quadro 38`
- …el de acompanhamento: a decisão rastreada no Quadro 37… → `Quadro 38`
- …O Quadro 38 reúne o c… → `Quadro 39`
- …ante da gravação, o ensaio foi repetido, e o Quadro 38 reporta a… → `Quadro 39`
- …isponibilização de informações ao usuário. O Quadro 39 relaciona… → `Quadro 40`
- …rrespondente, aos casos de teste executados (Quadro 11) e à evid… → `Quadro 12`
- …Quadro 24; Figuras … → `Quadro 25`
- …Quadro 24; Figuras 11 e 15; Quadro 37… → `Quadro 38`
- …Quadros 8 e 24; Quadro 3… → `Quadros 8 e 25`
- …Quadros 8 e 24; Quadro 35; registro… → `Quadro 36`
- …Quadro 24; Quadro 3… → `Quadro 25`
- …Quadro 24; Quadro 37… → `Quadro 38`
- …4.4; Quadro 38; registro… → `Quadro 39`
- …Figura 4; Quadros 37 e 38… → `Quadros 38 e 39`
- …Quadro 20; Figura 5… → `Quadro 21`
- …Quadro 33; Quadro 3… → `Quadro 34`
- …Quadro 33; Quadro 38… → `Quadro 39`
- …Quadro 37; latência… → `Quadro 38`
- …4.9; Quadros 30 e 31; Figura 1… → `Quadros 31 e 32`
- …Quadros 20 e 33… → `Quadros 21 e 34`
- …Quadro 38; Figura 9… → `Quadro 39`
- …Quadro 37; registro… → `Quadro 38`
- …4.8; Quadro 38… → `Quadro 39`
- …Os elementos do Quadro 39 são categ… → `Quadro 40`
- …ongo alcance relacionadas para a telegestão (Quadro 25): o proto… → `Quadro 26`
- …A matriz de rastreabilidade do Quadro 40 liga cada… → `Quadro 41`
- …do diagrama da Figura 2, aos casos de teste (Quadro 11), ao resu… → `Quadro 12`
- …ual ao esperado em todas as condições (5.10; Quadro 36)… → `Quadro 37`
- …mado pela telemetria da mesma decisão (5.11; Quadro 37)… → `Quadro 38`
- …ertas encerrados na recuperação (5.5 e 5.11; Quadro 38)… → `Quadro 39`
- …te de sete regras em linguagem natural (4.7; Quadro 44); regra a… → `Quadro 45`
- …mando forjado recusados; canal cifrado (5.6; Quadro 38)… → `Quadro 39`
- …Interface especificada (Quadro 35) e exerci… → `Quadro 36`
- …Os dezesseis elementos do Quadro 39… → `Quadro 40`
- …Os do Quadro 39… → `Quadro 40`
- …uxo completo, da publicação ao painel (5.11; Quadro 37)… → `Quadro 38`
- …fica como ausente é a publicação descrita no Quadro 35 e uma cam… → `Quadro 36`
- …ligência Artificial Generativa, detalhada no Quadro 41.… → `Quadro 42`
- …Na última coluna do Quadro 41, o percen… → `Quadro 42`
- …s atesta essa ordem pelos identificadores do Quadro 42. Os sorte… → `Quadro 43`
- …Os comandos do Quadro 42 são execu… → `Quadro 43`
- …trole —, e não resultou de teste de carga. O Quadro 43 discrimin… → `Quadro 44`
- …uma das noites reais da avaliação de 5.9. No Quadro 44, as movim… → `Quadro 45`
- …elevação, independentemente da movimentação (Quadro 26)… → `Quadro 27`
- …ínio: faixa horária como evidência de apoio (Quadro 26)… → `Quadro 27`
- … livre; associação sem conferência em campo (Quadro 33)… → `Quadro 34`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 42)… → `Quadro 43`
- …Protocolos fixados antes de cada execução (Quadro 42)… → `Quadro 43`
- …nco); parâmetros da luminária de referência (Quadro 9); capacid… → `Quadro 10`
- …e referência (3.8) e interface especificada (Quadro 35)… → `Quadro 36`
- …te apêndice especifica cada caso de teste do Quadro 11 nos campo… → `Quadro 12`
- …cedimento e o local das evidências — está no Quadro 46, e as fic… → `Quadro 47`
- …ada/resultados, com o registro de cada caso (Quadro 42)… → `Quadro 43`
- …cenarios/resultados (Quadro 42)… → `Quadro 43`
- …modelo/resultados e cenarios/resultados (Quadro 42)… → `Quadro 43`
- …Programas da pasta auditoria (Quadro 42)… → `Quadro 43`
- …auditoria/resultados (Quadro 42)… → `Quadro 43`
- …Nos casos automatizados (Quadro 47), o resul… → `Quadro 48`
- …Os casos executados com o nó físico estão no Quadro 48, com os c… → `Quadro 49`
- … experimento sobre dados e de desempenho, no Quadro 49.… → `Quadro 50`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Luminária de referência na tabela (Quadro 9)… → `Quadro 10`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A1 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …orrência levou ao pleno, telemetria a 1,9 s (Quadro 37)… → `Quadro 38`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A2 (Quadro 46)… → `Quadro 47`
- …A3 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A3 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A3 (Quadro 46)… → `Quadro 47`
- …A4 (Quadro 46)… → `Quadro 47`
- …A4 (Quadro 46)… → `Quadro 47`
- …Quinze de quinze casos com o nível esperado (Quadro 36)… → `Quadro 37`
- …A2 (Quadro 46)… → `Quadro 47`
- …A5 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A5 (Quadro 46)… → `Quadro 47`
- …Como no ambiente A5 (Quadro 46)… → `Quadro 47`
- …A6 (Quadro 46)… → `Quadro 47`
- …A6 (Quadro 46)… → `Quadro 47`
- …e com os mesmos dados somados por hora (5.9, Tabela 4). O crité… → `Tabela 6`
- …sto, com a inferência nebulosa e a previsão (Tabela 2).… → `Tabela 4`
- …rios, em 3.2, com o envelope de cada caso na Tabela 1; e os pro… → `Tabela 3`
- … 12 deles com dados no ano de teste, está na Tabela 4, em 5.9: … → `Tabela 6`
- …A Tabela 1 apresenta… → `Tabela 3`
- …A Tabela 2 apresenta… → `Tabela 4`
- …o de violações do piso e da taxa foi zero. A Tabela 3 reúne o q… → `Tabela 5`
- …xadas antes das execuções, as comparações da Tabela 3 resultam … → `Tabela 5`
- …A Tabela 4 apresenta… → `Tabela 6`
- …is no acerto da faixa; somada por hora, não (Tabela 4).… → `Tabela 6`
- …arece quando a série é somada por hora (5.9, Tabela 4); uma pre… → `Tabela 6`
- …Tabela 3 — noites … → `Tabela 5`
- …Tabela 3 — déficit… → `Tabela 5`
- …Tabela 3 — média s… → `Tabela 5`
- …Tabela 4 e conferê… → `Tabela 6`
- …Tabela 3 — mudança… → `Tabela 5`
