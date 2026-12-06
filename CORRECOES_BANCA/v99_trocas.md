# Trocas da v99 (gerado por ferramentas_docx/rev_v99.py)

D-61: equações destacadas e numeradas, E_v para iluminância, lista de símbolos. Parágrafos `[n]` pela **v98**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**; `‖` separa os parágrafos novos.

## Equações

- (1) E_v = Φ/(Ω h²) — 3.5.1
- (2) u_c = √(u_A² + u_q² + u_r²) — 3.5.3
- (3) U = k u_c — 3.5.3
- (4) d = (a − b)/0,1 — 3.8
- (5) E = P [(a + b)/2 · d + b (Δt − d)]/60, se Δt ≥ d — 3.8
- (6) E = P (a − 0,05 Δt) Δt/60, se Δt < d — 3.8
- (7) E = P b Δt/60 — 3.8
- (8) R_real = (1 − f) R_prop — 3.8
- (9) τ = máx(3 s_r; 1,5 q / E_v,piso) — 4.4.2

## Texto

### 3.5.1 [464] (D-61, equação 1)

- **Antes:** A bancada precisa situar a faixa normativa na região central da excursão do acionamento, e o cálculo que segue serve apenas para chegar à ordem de grandeza correta antes da montagem. A iluminância no eixo vale E = Φ/(Ω h²), em que Φ é o fluxo do segmento, Ω o ângulo sólido correspondente ao ângulo de abertura declarado pelo fabricante e h a distância ao plano de medição. Fixada a distância, o comprimento do segmento é a variável de projeto.
- **Depois:** A bancada precisa situar a faixa normativa na região central da excursão do acionamento, e o cálculo que segue serve apenas para chegar à ordem de grandeza correta antes da montagem. A iluminância no eixo vale ‖ [equação: E_v = Φ/(Ω h²)] ‖ em que Ev é a iluminância, em lux, Φ o fluxo do segmento, em lúmens, Ω o ângulo sólido, em esferorradianos, correspondente ao ângulo de abertura declarado pelo fabricante, e h a distância ao plano de medição, em metros. Fixada a distância, o comprimento do segmento é a variável de projeto.

### 3.5.3 [490] (D-61, equações 2 e 3)

- **Antes:** A incerteza das leituras é estimada segundo o guia para a expressão da incerteza de medição (Joint Committee for Guides in Metrology, 2008). Para cada nível — o pleno da classe e o piso —, combinam-se em quadratura (item 5.1.2 do guia) a repetibilidade, avaliada pelo desvio-padrão das três repetições com apagamento entre elas (avaliação do tipo A, item 2.3.2); a resolução do sensor, de 0,113 lux por contagem no modo adotado (Rohm Co., Ltd., 2011, p. 11), tratada como distribuição retangular com a largura de uma contagem (item F.2.2.1); e a residual, lida como zero e, portanto, compreendida entre zero e uma contagem, com o mesmo tratamento (avaliações do tipo B, item 2.3.3). Essas três componentes formam a incerteza da medida relativa, de que dependem os resultados do trabalho. Para a medida absoluta, acrescenta-se a exatidão declarada pelo fabricante, de ±20 % em torno da leitura típica (Rohm Co., Ltd., 2011, p. 1-2), tratada como distribuição retangular (item 4.3.7). A incerteza expandida é a combinada multiplicada pelo fator de abrangência k = 2 (item 6.2.1), que corresponde a nível de confiança de aproximadamente 95 % quando a distribuição é aproximadamente normal (item 6.3.3); com três repetições por nível, a componente do tipo A tem poucos graus de liberdade, e o fator é adotado como convenção. O cálculo é feito por programa do repositório (Apêndice B).
- **Depois:** A incerteza das leituras é estimada segundo o guia para a expressão da incerteza de medição (Joint Committee for Guides in Metrology, 2008). Para cada nível — o pleno da classe e o piso —, combinam-se em quadratura (item 5.1.2 do guia) a repetibilidade, avaliada pelo desvio-padrão das três repetições com apagamento entre elas (avaliação do tipo A, item 2.3.2); a resolução do sensor, de 0,113 lux por contagem no modo adotado (Rohm Co., Ltd., 2011, p. 11), tratada como distribuição retangular com a largura de uma contagem (item F.2.2.1); e a residual, lida como zero e, portanto, compreendida entre zero e uma contagem, com o mesmo tratamento (avaliações do tipo B, item 2.3.3). Essas três componentes formam a incerteza combinada da medida relativa, de que dependem os resultados do trabalho: ‖ [equação: u_c = √(u_A² + u_q² + u_r²)] ‖ em que uA é o desvio-padrão das repetições, uq = q/√12 a componente da resolução e ur = q/√12 a da residual, sendo q a largura de uma contagem do sensor. Para a medida absoluta, acrescenta-se a exatidão declarada pelo fabricante, de ±20 % em torno da leitura típica (Rohm Co., Ltd., 2011, p. 1-2), tratada como distribuição retangular (item 4.3.7) e somada em quadratura às três componentes. A incerteza expandida é a combinada multiplicada pelo fator de abrangência k (item 6.2.1): ‖ [equação: U = k u_c] ‖ com k = 2, que corresponde a nível de confiança de aproximadamente 95 % quando a distribuição é aproximadamente normal (item 6.3.3); com três repetições por nível, a componente do tipo A tem poucos graus de liberdade, e o fator é adotado como convenção. O cálculo é feito por programa do repositório (Apêndice B).

### 3.8 [520] (D-61, equações 4 a 7; integração a cada passo)

- **Antes:** Com a luminária de referência, a energia não precisa ser inferida da telemetria da bancada: decorre do próprio registro de decisões. Entre duas decisões consecutivas, o nível emitido segue trajetória linear por partes, imposta pela taxa máxima de decréscimo — a elevação é imediata, e a atenuação é rampeada à taxa máxima de um décimo do fluxo pleno por minuto até atingir o novo nível, no qual permanece. A integral dessa trajetória tem forma fechada. Sejam a e b os níveis anterior e novo, expressos como fração do fluxo pleno, P a potência nominal em watts e Δt o intervalo até a decisão seguinte, em minutos. Numa atenuação, a rampa dura d = (a − b)/0,1 minutos, e a energia consumida no intervalo, em watt-hora, é E = P × [(a + b)/2 × d + b × (Δt − d)] / 60. Numa elevação, E = P × b × Δt / 60. Quando a decisão seguinte chega antes do fim da rampa, integra-se apenas o trecho percorrido. Cada decisão registrada produz, assim, um valor de energia, e a energia de um cenário é a soma desses valores. A título de ordem de grandeza, a descida completa de P3 a P5, que a norma obriga a durar ao menos cinco minutos, consome 2,50 Wh na luminária de referência, contra 3,33 Wh no mesmo intervalo em fluxo pleno.
- **Depois:** Com a luminária de referência, a energia não precisa ser inferida da telemetria da bancada: decorre do próprio registro de decisões. Entre duas decisões consecutivas, o nível emitido segue trajetória linear por partes, imposta pela taxa máxima de decréscimo — a elevação é imediata, e a atenuação é rampeada à taxa máxima de um décimo do fluxo pleno por minuto até atingir o novo nível, no qual permanece. A integral dessa trajetória tem forma fechada. Sejam a e b os níveis anterior e novo, expressos como fração do fluxo pleno, P a potência nominal, em watts, e Δt o intervalo até a decisão seguinte, em minutos. Numa atenuação, a rampa dura, em minutos, ‖ [equação: d = (a − b)/0,1] ‖ e a energia E consumida no intervalo, em watt-hora, é ‖ [equação: E = P [(a + b)/2 · d + b (Δt − d)]/60, se Δt ≥ d] ‖ Quando a decisão seguinte chega antes do fim da rampa (Δt < d), integra-se apenas o trecho percorrido, do nível a ao nível a − 0,1 Δt: ‖ [equação: E = P (a − 0,05 Δt) Δt/60, se Δt < d] ‖ Numa elevação, o nível novo vale desde o início do intervalo: ‖ [equação: E = P b Δt/60] ‖ A energia de um cenário é a soma desses valores. Na suíte de cenários, a soma é feita sobre a trajetória do nó registrada a cada passo de 5 s, e não apenas nos instantes de decisão: como a descida num passo, de no máximo 0,1 × 5/60 ≈ 0,008 do pleno, termina dentro do próprio passo, as equações (5) e (7) valem para cada passo sem aproximação. A título de ordem de grandeza, a descida completa de P3 a P5, que a norma obriga a durar ao menos cinco minutos, consome 2,50 Wh na luminária de referência, contra 3,33 Wh no mesmo intervalo em fluxo pleno.

### 3.8 [525] (D-61, equação 8)

- **Antes:** Delimita-se, por fim, o alcance das duas estimativas. A de bancada vale para o arranjo em que a corrente é limitada por resistores integrados ao módulo de luz. A da luminária de referência herda a hipótese de proporcionalidade, e é nela que a hipótese pesa: a eficiência do regulador de corrente de um ponto de luz viário pode variar com o nível de saída, e há ainda uma parcela fixa no próprio regulador e no controlador de telegestão, que não se reduz com a dimerização e que não é aqui quantificada, por não haver valor público para o equipamento instalado. Os dois efeitos, se presentes, atuam no mesmo sentido — a redução de consumo real é menor que a proporcional à redução de fluxo —, e a parcela fixa pesa tanto mais quanto menor a potência nominal. A estimativa é, portanto, um limite superior otimista, e assim é reportada. O efeito da parcela fixa pode ser expresso de forma simples: se uma fração f do consumo no pleno não se reduz com a dimerização, a redução real é (1 − f) vezes a redução estimada sob proporcionalidade. O valor de f do equipamento instalado não é conhecido, e por isso a estimativa não é corrigida; o efeito é ilustrado em 5.8. Não se afirma economia anual, economia em escala de parque nem valor monetário: a suíte de cenários não constitui perfil anual de ocupação do município, e multiplicar seu resultado pelo número de pontos do parque atribuiria à suíte uma representatividade que ela não tem. A quantificação em equipamento viário, com medição elétrica rastreável, figura entre as recomendações de 7.1.
- **Depois:** Delimita-se, por fim, o alcance das duas estimativas. A de bancada vale para o arranjo em que a corrente é limitada por resistores integrados ao módulo de luz. A da luminária de referência herda a hipótese de proporcionalidade, e é nela que a hipótese pesa: a eficiência do regulador de corrente de um ponto de luz viário pode variar com o nível de saída, e há ainda uma parcela fixa no próprio regulador e no controlador de telegestão, que não se reduz com a dimerização e que não é aqui quantificada, por não haver valor público para o equipamento instalado. Os dois efeitos, se presentes, atuam no mesmo sentido — a redução de consumo real é menor que a proporcional à redução de fluxo —, e a parcela fixa pesa tanto mais quanto menor a potência nominal. A estimativa é, portanto, um limite superior otimista, e assim é reportada. O efeito da parcela fixa pode ser expresso de forma simples: se uma fração f do consumo no pleno não se reduz com a dimerização, a redução real de consumo é ‖ [equação: R_real = (1 − f) R_prop] ‖ em que Rprop é a redução estimada sob proporcionalidade. O valor de f do equipamento instalado não é conhecido, e por isso a estimativa não é corrigida; o efeito é ilustrado em 5.8. Não se afirma economia anual, economia em escala de parque nem valor monetário: a suíte de cenários não constitui perfil anual de ocupação do município, e multiplicar seu resultado pelo número de pontos do parque atribuiria à suíte uma representatividade que ela não tem. A quantificação em equipamento viário, com medição elétrica rastreável, figura entre as recomendações de 7.1.

### 4.4.2 [705] (D-61, equação 9)

- **Antes:** A tolerância não é arbitrada: é fixada acima da dispersão apurada no ensaio de repetibilidade de 3.5.3, e nunca abaixo da resolução do instrumento no menor nível operado, de modo que o alerta não seja disparado pelo próprio instrumento. Adota-se o maior valor entre três vezes o maior desvio-padrão relativo entre séries, apurado na sessão de calibração mais recente e restrito à faixa de operação, e um degrau e meio do sensor dividido pela iluminância do piso — 3,4 % na sessão adotada. Vale aqui a propriedade estabelecida naquela subseção — o diagnóstico opera sobre razão entre iluminâncias, e um erro sistemático de escala cancela-se na razão —, o que torna a função exequível com a cadeia de medição disponível, apesar de a exatidão absoluta do sensor não ser verificada.
- **Depois:** A tolerância não é arbitrada: é fixada acima da dispersão apurada no ensaio de repetibilidade de 3.5.3, e nunca abaixo da resolução do instrumento no menor nível operado, de modo que o alerta não seja disparado pelo próprio instrumento. Adota-se como tolerância ‖ [equação: τ = máx(3 s_r; 1,5 q / E_v,piso)] ‖ em que sr é o maior desvio-padrão relativo entre séries, apurado na sessão de calibração mais recente e restrito à faixa de operação, q a largura de uma contagem do sensor e Ev,piso a iluminância do piso; na sessão adotada, τ = 3,4 %. Vale aqui a propriedade estabelecida naquela subseção — o diagnóstico opera sobre razão entre iluminâncias, e um erro sistemático de escala cancela-se na razão —, o que torna a função exequível com a cadeia de medição disponível, apesar de a exatidão absoluta do sensor não ser verificada.

### 5.8 [869] (D-61)

- **Antes:** Os valores decorrem do registro de decisões, pela fórmula de 3.8,
- **Depois:** Os valores decorrem da trajetória registrada do nível, pelas equações (4) a (7) de 3.8,

### 5.8 [874] (D-61)

- **Antes:** proporção próxima da obtida pela fórmula fechada de 3.8 para a rampa de P3 a P5
- **Depois:** proporção próxima da obtida pela equação (5) de 3.8 para a rampa de P3 a P5

### 5.8 [875] (D-61)

- **Antes:** uma parcela fixa de 10 % do consumo no pleno diminuiria
- **Depois:** uma parcela fixa de 10 % do consumo no pleno diminuiria, pela equação (8),

### Lista de símbolos (nova, D-61)

- **Antes:** —
- **Depois:** 23 símbolos, entre a lista de siglas e o sumário

### Lista de tabelas (correção da v98)

- **Antes:** três inícios do campo da lista (entradas 1, 2 e 3)
- **Depois:** um só início, na entrada 1

