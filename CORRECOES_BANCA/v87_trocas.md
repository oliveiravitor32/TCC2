# Trocas da v87 (gerado por ferramentas_docx/rev_v87.py)

Fase 4, itens 17 (D-46), 16 (D-47) e 1 (D-48). Parágrafos `[n]` e quadros do 'antes' pela **v86**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 4.7, depois de [677] (D-46; novo)

- **Antes:** (novo)
- **Depois:** O Quadro 24 reúne os universos de discurso e os parâmetros das funções de pertinência da base vigente. Cada trapézio é dado por seus quatro vértices, em ordem: início da rampa de subida, início e fim do patamar de pertinência plena e fim da rampa de descida. A faixa horária é medida em horas desde as 18 h e dividida em três conjuntos que se sobrepõem por uma a duas horas, para que a passagem entre eles seja gradual: início da noite, com pertinência plena das 18 h às 21 h; madrugada, das 0 h às 3 h; e pré-amanhecer, das 4 h às 6 h. Esses limites são critério dos autores: a norma não define faixas horárias de utilização da via, e a faixa horária participa de uma única regra, como evidência de apoio, condicionada à movimentação observada baixa e à ausência de ocorrência. Quadro 24: Variável; Universo de discurso; Conjunto; Função de pertinência (vértices) | Volume observado e movimentação prevista; 0 a 1, nível normalizado pela régua do trecho (4.6), adimensional e limitado a 1; Baixa; Trapezoidal (0; 0; 0,052; 0,087) | Média; Trapezoidal (0,052; 0,087; 0,277; 0,312) | Alta; Trapezoidal (0,277; 0,312; 1; 1) | Faixa horária; 0 a 12 h, contadas a partir das 18 h; Início da noite; Trapezoidal (0; 0; 3; 5): plena das 18 h às 21 h, decresce até as 23 h | Madrugada; Trapezoidal (4; 6; 9; 10): cresce das 22 h às 0 h, plena até as 3 h, decresce até as 4 h | Pré-amanhecer; Trapezoidal (9; 10; 12; 12): cresce das 3 h às 4 h, plena até as 6 h | Ocorrência reportada; Sim ou não; Sim; não; Categórica: pertinência 1 ou 0 | Classe da via; Atributo do ponto de luz; —; Não nebulosa: fixa o nível de cada degrau, lido da tabela de classes (Quadro 5) | Saída: degrau de classe; −1 a 3, com o resultado limitado a 0 a 2 (as bordas existem para que o centroide de cada conjunto caia no degrau); Classe da via; Triangular (−1; 0; 1) | Uma classe abaixo; Triangular (0; 1; 2) | Classe mínima; Triangular (1; 2; 3)

### 4.7, depois de [689] (D-46; novo)

- **Antes:** (novo)
- **Depois:** O Quadro 25 sintetiza o mecanismo de inferência nos elementos que o definem e indica onde cada um é detalhado. O comportamento do mecanismo em cada condição de operação é testado em 5.10. Quadro 25: Justificativa da escolha da lógica fuzzy — Composição de evidências parciais, resposta gradual junto às fronteiras e rastreabilidade de cada decisão às regras que a produziram; modelo interpretável, que dispensa decisões rotuladas pelos autores — 2.7 | Variáveis de entrada — Volume observado, movimentação prevista, ocorrência reportada, faixa horária e classe da via — Quadro 22 | Variáveis de saída — Degrau de classe: 0, a classe da via; 1, uma classe abaixo; 2, a classe mínima; convertido em fração do fluxo pleno — 4.7 | Universos de discurso — Nível normalizado de 0 a 1; horas desde as 18 h, de 0 a 12; degrau de −1 a 3, limitado a 0 a 2 — Quadro 24 | Conjuntos fuzzy — Baixa, média e alta, na movimentação observada e na prevista; início da noite, madrugada e pré-amanhecer; classe da via, uma classe abaixo e classe mínima, na saída — Quadro 24 | Funções de pertinência — Trapezoidais nas entradas, com fronteiras nos tercis da série e rampas de meia largura 0,017; triangulares na saída, centradas em cada degrau — 4.7 e Quadro 24 | Base de regras — Sete regras ligadas por E, cada uma com origem declarada na norma, na literatura ou no domínio — Quadro 31 | Método de inferência — Mamdani: conjunção e implicação pelo mínimo, agregação pelo máximo — 4.7 | Método de defuzificação — Centroide, sobre o universo de saída discretizado em 1.001 pontos — 4.7 | Critérios de determinação dos níveis de iluminação — Cada degrau corresponde a uma classe da ABNT NBR 5101 (P3, P4 e P5 para a via de classe P3), lida da tabela de classes; o degrau defuzificado é convertido em fração do pleno por interpolação linear entre as classes; nenhum valor normativo reside no código — 4.7 e Quadro 5 | Restrições normativas — Piso da classe mínima de dimerização e decréscimo de no máximo 0,1 do fluxo pleno por minuto, impostos pela camada de verificação e pelo nó, fora do alcance da inferência — 4.7 e 5.4 | Estratégias de tratamento de situações excepcionais — Ocorrência reportada suspende a atenuação; sem volume observado, o nível é o pleno; sem previsão, a observada ocupa o lugar dela; sem comando válido, o nó reverte ao pleno — 4.7 e 5.10

### 3.3, depois de [418] (D-47; novo)

- **Antes:** (novo)
- **Depois:** O modelo de reforço de gradiente é treinado com até 2.000 árvores, taxa de aprendizado de 0,05, profundidade máxima de 8 níveis, amostragem de 80 % das linhas e de 80 % dos atributos em cada árvore, peso mínimo de 5 por folha e perda quadrática, com semente fixa, para que o treino seja reproduzível. Os valores foram fixados na primeira versão do modelo, sem busca de hiperparâmetros, e mantidos na troca de série. A estratégia de treinamento reserva os últimos 10 % do período de treino, em ordem cronológica, como conjunto de validação, usado apenas na parada antecipada: o treino termina quando o erro absoluto médio na validação deixa de melhorar por 50 árvores seguidas. A parada não chegou a atuar. A melhor iteração foi a de número 1.999, junto ao teto de 2.000, o que indicava que o erro na validação ainda diminuía no fim do treino. Numa conferência feita depois dos resultados, com os mesmos dados e o teto elevado a 5.000 árvores, a parada atuou na iteração 2.542, e o erro absoluto médio no ano de teste caiu 0,3 %, de 0,0416 para 0,0415, e o acerto da faixa à noite passou de 91,42 % para 91,44 %; o modelo em operação foi mantido. O ano de teste não participa do treino, da validação, da régua nem dos tercis. Os dois modelos de comparação usam a mesma partição e os mesmos atributos, sem ajuste, e são treinados sobre todo o período de treino: a floresta aleatória, com 200 árvores, mínimo de 5 amostras por folha, metade dos atributos considerada em cada divisão e 30 % das linhas sorteadas para cada árvore, valores fixados antes do treino para que ele coubesse na memória e durasse minutos; e a regressão linear, com a hora e o dia da semana representados por variáveis indicadoras.

### 3.3, depois de [420] (D-47; novo)

- **Antes:** (novo)
- **Depois:** O Quadro 5 reúne a especificação do modelo de previsão, um elemento por linha, com a seção em que cada um é tratado. Quadro 5: Origem e características dos dados — Contagem automática de pedestres de Zurique (Stadt Zürich, 2026), dado real de outra localidade, sob licença aberta, em blocos de 15 min, de 2016 a 2019; 14 pontos com ao menos 730 dias de registro e cobertura de 95 % ou mais; cópia de 30/09/2026, com resumo SHA-256 registrado — 3.2, 3.3 e Apêndice I | Variáveis independentes — 17 atributos: nível de 15, 30, 45 e 60 min, de 2 h, de 24 h e de 7 dias antes; médias da última hora, das últimas 3 h e das últimas 24 h; hora, quarto de hora, instante do dia em seno e cosseno, dia da semana, fim de semana e feriado — 3.3 | Variável-alvo — Nível médio dos 60 min seguintes: contagem de pedestres dividida pelo percentil 99 do ponto no treino, limitada a 1 — 3.3 | Granularidade temporal — Blocos de 15 min, com horizonte de 60 min; em operação, a série é montada com as médias de 5 min publicadas pela interface — 3.3 e 4.6 | Granularidade espacial — Ponto de medição: um único modelo para todos os pontos, cada um na escala da própria régua; em operação, o trecho de logradouro e, no ponto de luz servido por vários trechos, o maior nível entre eles — 3.3 e 4.6 | Procedimentos de preparação dos dados — Carimbos repetidos na mudança de horário combinados pela média; intervalos ausentes não preenchidos, com descarte das linhas que dependem deles; zero por 8 h ou mais com horário diurno tratado como sensor travado; percentil 99 e tercis calculados só no treino; feriados do cantão de Zurique — 3.3 | Justificativa dos modelos selecionados — Regressão sobre dados tabulares, em que modelos de árvores superam redes neurais (Grinsztajn; Oyallon; Varoquaux, 2022); reforço de gradiente (Chen; Guestrin, 2016), confrontado nos próprios dados com a floresta aleatória e a regressão linear — 2.8 e 3.3 | Parâmetros e hiperparâmetros — Reforço de gradiente: até 2.000 árvores, taxa de aprendizado de 0,05, profundidade máxima de 8, 80 % das linhas e dos atributos por árvore, peso mínimo de 5 por folha, perda quadrática. Floresta aleatória: 200 árvores, 5 amostras por folha, metade dos atributos por divisão, 30 % das linhas por árvore. Sem busca de hiperparâmetros — 3.3 | Estratégia de treinamento — Treino de 2016 a 2018; parada antecipada depois de 50 árvores sem melhora do erro absoluto médio nos últimos 10 % do treino; melhor iteração 1.999 de 2.000 (teto atingido); com teto de 5.000, parada na iteração 2.542 e erro 0,3 % menor — 3.3 | Procedimentos de validação e teste — Validação usada só na parada antecipada; teste no ano de 2019, com 404.211 blocos de 12 pontos, fora do treino, da régua e dos tercis; regra de leitura registrada antes do treino — 3.3 e 5.3 | Critérios de separação temporal dos dados — Partição cronológica, sem embaralhamento: treino até 31/12/2018, teste em 2019 e validação no fim do treino; atributos calculados só com valores anteriores ao instante da previsão — 3.3 | Métricas de desempenho — Erro absoluto médio e raiz do erro quadrático médio, em todas as horas e à noite; acerto da faixa de movimentação à noite; precisão, revocação e medida F1 da previsão de saída da faixa baixa — 3.3 e 5.3 | Comparação entre os modelos avaliados — Persistência, média sazonal, mesmo horário da semana anterior, regressão linear e floresta aleatória; superioridade com erro ao menos 2 % menor e menor na maioria dos pontos; no sistema, a média sazonal do próprio ponto — 5.3 e 5.9 | Testes de sensibilidade — Percentil da régua (95, 99,5 e 99,9 no lugar de 99); resolução da série (15 min e hora); localidade de origem da série (tercis de Zurique e de Melbourne); teto de árvores (2.000 e 5.000) — 3.3, 5.3 e 5.9 | Análise das limitações — Série de outra cidade, de contadores de passagem, que não representa São Paulo; tercis dependentes da cidade de origem; régua inicial arbitrada; sem busca de hiperparâmetros — 3.2.4 e 6.3

### 5.3, depois de [766] (D-47; novo)

- **Antes:** (novo)
- **Depois:** Os tercis que delimitam as faixas de movimentação dependem da série de que são calculados: com a série horária de Melbourne, eram 0,1038 e 0,4053; com a de Zurique, são 0,0693 e 0,2946. Aplicados aos 201.360 blocos noturnos, das 18 h às 6 h, do ano de teste de Zurique, pelas fronteiras dos tercis e sem as rampas das funções de pertinência, os tercis de Melbourne mudaram a faixa de 10,9 % dos blocos, sempre para a faixa de baixo: 6,0 % passaram de média para baixa, e 5,0 %, de alta para média. A faixa baixa passou de 62,4 % para 68,3 % dos blocos, e a alta, de 13,8 % para 8,8 %. Essa comparação foi feita depois dos resultados, sem critério de aprovação fixado antes, e é apenas descritiva.

### 6.3, depois de [842] (D-47; novo)

- **Antes:** (novo)
- **Depois:** A cidade de origem da série afeta também a inferência, e não só a previsão: os tercis que delimitam as faixas de movimentação são calculados sobre a série de treino, e a troca de Melbourne por Zurique os deslocou o bastante para mudar a faixa de cerca de um em cada nove blocos noturnos (5.3). Com os tercis de Melbourne, o sistema leria mais blocos como movimentação baixa e atenuaria mais. Não se sabe em que direção se deslocariam os tercis de uma via paulistana, porque não há série do município com que calculá-los (3.3). Os dados emulados não alteram essa leitura: nenhuma métrica de erro da previsão é calculada sobre eles, e eles não participam do treino, da régua de treino nem dos tercis. As conclusões sobre a previsão e sobre as faixas da inferência ficam, por isso, restritas às condições experimentais avaliadas (as séries de Zurique e de Melbourne, normalizadas por ponto, e os cenários sintéticos), e a sua validade para São Paulo depende de recalcular a régua, os tercis e o modelo sobre dados do município.

### 6.3, depois de [842] (D-47; novo, segundo parágrafo)

- **Antes:** (novo)
- **Depois:** Os hiperparâmetros dos modelos de previsão não foram ajustados por busca. A limitação vale para o modelo de reforço de gradiente, para a floresta aleatória e para a regressão linear, e impede afirmar que o desempenho reportado em 5.3 é o melhor que cada modelo alcançaria. O treino do modelo de reforço de gradiente atingiu o teto de 2.000 árvores; repetido com teto de 5.000, parou na iteração 2.542, e o erro absoluto médio no ano de teste caiu 0,3 % (3.3).

### Apêndice I, catálogo, Conjunto 1 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Não conhecida pelos autores: o serviço consultado publica os registros do cadastro municipal, cada poste com a data de carga, sem descrever o levantamento | Unidades de medida: Coordenadas e distâncias em metros (SIRGAS 2000, UTM, fuso 23 Sul); datas do calendário civil | Critérios de seleção e tratamento: Recorte em torno do ponto de luz do nó de bancada; associação entre poste e trecho por distância de até 25 m; placa duplicada contada como um poste (4.5 e 5.2)

### Apêndice I, catálogo, Conjunto 2 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Contadores automáticos operados pelo próprio Tiefbauamt da cidade, distribuídos pela área urbana; os pedestres são contados por sensor de radiação infravermelha passiva, por quarto de hora e por sentido, conforme o portal | Unidades de medida: Pedestres por intervalo de 15 min, em cada sentido, na hora local de Zurique; no modelo, nível adimensional, contagem dividida pelo percentil 99 do ponto | Critérios de seleção e tratamento: Janela de 2016 a 2019, anterior à pandemia; pontos com ao menos 730 dias de registro e cobertura de 95 % ou mais; carimbos repetidos combinados pela média; sensor travado descartado; percentil 99 e tercis só no treino (3.3 e Quadro 5)

### Apêndice I, catálogo, Conjunto 3 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Sensores de pedestres instalados pela cidade, que registram as passagens sob o sensor em cada hora; a cópia empregada traz o total dos dois sentidos; a página do conjunto não descreve a tecnologia dos sensores | Unidades de medida: Pedestres por hora, na hora local de Melbourne; no modelo, nível adimensional, contagem dividida pelo percentil 99 do ponto | Critérios de seleção e tratamento: Sensores com cobertura de ao menos 98 % e ao menos 17.000 horas de registro (49 de 103); hora sem passagem mantida como zero; partição cronológica entre treino e teste

### Apêndice I, catálogo, Conjunto 4 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Leitura do sensor de iluminância BH1750FVI pelo próprio nó, junto com o ciclo de trabalho aplicado; residual registrada com o módulo de luz desligado antes de cada sessão; varredura em 33 degraus, em três séries, com média de três leituras por ponto (3.5) | Unidades de medida: Iluminância em lux; ciclo de trabalho em passos de 12 bits, de 0 a 4.095; nível em fração do fluxo pleno, adimensional; tempo em segundos e milissegundos | Critérios de seleção e tratamento: Sessão descartada e repetida quando a residual passa de 5 % do valor da classe; residual subtraída das leituras; tabela da sessão de calibração adotada gravada no nó (3.5)

### Apêndice I, catálogo, Conjunto 5 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Perfis de volume construídos pelos autores e publicados pela interface emulada, em relógio virtual com passo de 5 s (3.2.3 e 3.6) | Unidades de medida: Volume em pessoas, como ocupação média de cada período; nível em fração do fluxo pleno, adimensional; tempo em segundos | Critérios de seleção e tratamento: Todos os cenários executados, sem exclusão; envelopes fixados antes da execução

### Apêndice I, catálogo, Conjunto 6 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Noites da série de Zurique publicadas pela interface emulada a cada 5 min, com o valor do bloco de 15 min; pares de falha de contagem e cenários de ruído construídos pelos autores (3.6) | Unidades de medida: Contagem do bloco de 15 min, publicada como volume de cada período de 5 min; nível em fração do fluxo pleno, adimensional; tempo em segundos | Critérios de seleção e tratamento: Pontos e noites sorteados conforme os protocolos fixados antes de cada execução, com as sementes registradas no repositório (3.6)

### Apêndice I, catálogo, Conjunto 7 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Sorteio por programa, com semente fixa, a cada execução do teste automatizado | Unidades de medida: Nível em fração do fluxo pleno, adimensional; intervalo entre decisões em segundos | Critérios de seleção e tratamento: Todas as combinações sorteadas são verificadas, sem exclusão; incluem intervalos nulos e longos

### Apêndice I, catálogo, Conjunto 8 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Gerados por programas do simulador no ambiente implantado: gerador de volumes, frota de pontos de luz simulados e alertas fixados para a demonstração | Unidades de medida: Volume em pessoas; iluminância simulada em lux; nível em fração do fluxo pleno, adimensional | Critérios de seleção e tratamento: Não se aplica: não há seleção, e nenhum resultado numérico se apoia nesses dados

### Apêndice I, catálogo, Conjunto 9 (D-48; três campos novos)

- **Antes:** (novo)
- **Depois:** Metodologia de coleta original: Documentos obtidos nos portais oficiais dos órgãos e junto à ABNT; não há coleta de dados | Unidades de medida: Iluminância em lux; potência em watts; fluxo luminoso em lúmens; eficiência luminosa em lúmens por watt; tensão de controle em volts | Critérios de seleção e tratamento: Documentos que estabelecem as obrigações da concessão e da plataforma, e a norma vigente de iluminação pública; deles se extraem só os valores e requisitos empregados

### Apêndice I, catálogo, Conjunto 4, licença (D-49)

- **Antes:** CC BY 4.0, no repositório público
- **Depois:** Produzido pelos autores; disponível no repositório público, para conferência

### Apêndice I, catálogo, Conjunto 5, licença (D-49)

- **Antes:** CC BY 4.0, no repositório público
- **Depois:** Produzido pelos autores; disponível no repositório público, para conferência

### Apêndice I, catálogo, Conjunto 6, licença (D-49)

- **Antes:** CC BY 4.0, no repositório público; a série de origem é CC0
- **Depois:** Produzido pelos autores; disponível no repositório público, para conferência; a série de origem é CC0

### Apêndice I, catálogo, Conjunto 7, licença (D-49)

- **Antes:** MIT, com o código do repositório
- **Depois:** Produzido pelos autores; disponível com o código do repositório, para conferência

### Apêndice I, catálogo, Conjunto 8, licença (D-49)

- **Antes:** CC BY 4.0, no repositório público
- **Depois:** Produzido pelos autores; disponível no repositório público, para conferência

### Apêndice I, abertura (D-49)

- **Antes:** Os conjuntos produzidos pelos autores estão no repositório do trabalho (Apêndice B): os programas, sob a licença MIT, e os dados e resultados, sob a licença CC BY 4.0; os arquivos derivados do GeoSampa seguem a licença deste.
- **Depois:** Os programas, os dados e os resultados produzidos pelos autores estão disponíveis no repositório público do trabalho (Apêndice B), para conferência; os dados de terceiros seguem as licenças das fontes, e os arquivos derivados do GeoSampa, a licença deste.

### 3.2.2 (D-48)

- **Antes:** variáveis utilizadas, finalidade de utilização no projeto
- **Depois:** variáveis utilizadas, metodologia de coleta original, unidades de medida, critérios de seleção e tratamento, finalidade de utilização no projeto

### 3.2.4 (D-48; subseção nova, parágrafo 1)

- **Antes:** (novo)
- **Depois:** Nenhum dos conjuntos que descrevem a movimentação de pedestres é do município de São Paulo: as séries de Zurique e de Melbourne são de outras cidades, e os cenários da suíte e da demonstração são construídos ou gerados pelos autores (3.2.1). A representatividade desses dados em relação ao município não pode, por isso, ser comprovada, e não é afirmada. A busca por dado oficial do município antecedeu a escolha: o portal de dados abertos não publica série de contagem de pedestres, e a contagem de pessoas exigida da plataforma municipal de videomonitoramento não é publicada (2.4 e 3.3). Avalia-se a seguir o que cada uso do dado exige do município e o que a série de outra cidade pode ou não suprir.

### 3.2.4 (D-48; subseção nova, parágrafo 2)

- **Antes:** (novo)
- **Depois:** Da série de outra cidade transfere-se a estrutura, e não o patamar: a forma do ciclo diário e semanal e a dependência temporal entre blocos de 15 min, que o modelo aprende sobre o nível normalizado pelo percentil 99 de cada ponto (3.3). Três procedimentos adaptam o dado ao contexto proposto. A normalização por ponto torna a grandeza adimensional e independente da contagem absoluta. O calendário de feriados, único atributo ligado à cidade, passa a ser o nacional brasileiro em operação. E a régua de cada trecho é recalculada em operação sobre os volumes do próprio trecho nos últimos 28 dias (4.6), de modo que o patamar de cada via é aprendido dela, e não da série de treino.

### 3.2.4 (D-48; subseção nova, parágrafo 3)

- **Antes:** (novo)
- **Depois:** Não se transferem, e não foram avaliados, o volume de pedestres de uma via paulistana em cada hora da noite e a forma do seu ciclo noturno. Nenhuma das duas grandezas foi medida no município, e o trabalho não supõe que coincidam com as de Zurique. Também não se transferem as fronteiras das faixas de movimentação: calculadas sobre a série de treino, elas mudam com a cidade de origem (5.3). E a grandeza difere: as duas séries vêm de contadores de passagem num ponto, e a interface especificada publica a ocupação média do trecho em 5 min (4.5).

### 3.2.4 (D-48; subseção nova, parágrafo 4)

- **Antes:** (novo)
- **Depois:** Em consequência, os resultados que dependem da série de outra cidade, isto é, o erro da previsão (5.3), a comparação entre o modelo e as referências (5.3 e 5.9) e as faixas de movimentação da inferência (4.7), valem para as condições experimentais avaliadas e não são apresentados como desempenho em São Paulo. Não dependem dessa representatividade os resultados de natureza normativa e de engenharia: o invariante de segurança (5.4), as medições de bancada (5.1 e 5.5) e a associação espacial com o cadastro do município (5.2). A validação no município exige série local no formato da interface especificada, com a qual se recalculem a régua, os tercis e o modelo; o piloto correspondente figura entre as recomendações de 7.1, e as limitações estão reunidas em 6.3.

### 5.10 (D-46; nova subseção)

- **Antes:** (novo)
- **Depois:** 5.10 Testes do mecanismo de inferência por condição. Além dos testes automatizados da inferência e da camada de verificação, executados a cada alteração do código (CT03 a CT05, Quadro 10), o mecanismo de inferência foi testado por condição, sobre a base vigente e a classe P3, em quinze casos que variam, um aspecto por vez, a movimentação observada, a demanda prevista, a faixa horária, a ocorrência reportada e a disponibilidade dos dados. Os valores representativos são 0,03, 0,18 e 0,50 do nível normalizado para movimentação baixa, média e alta, e 0,0693, o tercil inferior, para a fronteira. O nível esperado de cada caso é derivado da base de regras pela composição das regras ativas: uma regra plenamente ativa leva exatamente ao degrau dela, e duas, ao degrau médio entre elas. Os casos C10 e C15 foram incluídos depois de uma varredura exploratória das condições, para documentar o comportamento descrito adiante. O Quadro 30 reúne os casos, com o nível em fração do fluxo pleno antes da camada de verificação; o programa que os executa e o resultado gravado estão no repositório do trabalho (Apêndice B). Quadro 30: Movimentação | C01 — Observada e prevista altas, madrugada (observada 0,5; prevista 0,5; sem ocorrência; 1 h) — R2, R3 — 1,000 × 1,000 | C02 — Observada e prevista médias, madrugada (observada 0,18; prevista 0,18; sem ocorrência; 1 h) — R4 — 0,750 × 0,750 | C03 — Observada e prevista baixas, madrugada (observada 0,03; prevista 0,03; sem ocorrência; 1 h) — R5 — 0,500 × 0,500 | C04 — Observada no tercil inferior, prevista baixa, madrugada (observada 0,0693; prevista 0,03; sem ocorrência; 1 h) — R4, R5 — 0,625 × 0,625 | Horário | C05 — Observada e prevista baixas, início da noite (observada 0,03; prevista 0,03; sem ocorrência; 19 h) — R5, R7 — 0,625 × 0,625 | C06 — Observada e prevista baixas, transição para a madrugada (observada 0,03; prevista 0,03; sem ocorrência; 22 h) — R5, R7 — 0,500 a 0,625 × 0,605 | C07 — Observada e prevista baixas, pré-amanhecer (observada 0,03; prevista 0,03; sem ocorrência; 5 h) — R5 — 0,500 × 0,500 | Demanda prevista | C08 — Observada baixa, prevista média, madrugada (observada 0,03; prevista 0,18; sem ocorrência; 1 h) — R6 — 0,750 × 0,750 | C09 — Observada baixa, prevista alta, madrugada (observada 0,03; prevista 0,5; sem ocorrência; 1 h) — R3 — 1,000 × 1,000 | C10 — Observada média, prevista alta, madrugada (observada 0,18; prevista 0,5; sem ocorrência; 1 h) — R3, R4 — 0,875 × 0,875 | C15 — Observada baixa, prevista alta, início da noite (observada 0,03; prevista 0,5; sem ocorrência; 19 h) — R3, R7 — 0,875 × 0,875 | Ocorrência | C11 — Ocorrência reportada com observada e prevista baixas, madrugada (observada 0,03; prevista 0,03; com ocorrência; 1 h) — R1 — 1,000 × 1,000 | Indisponibilidade de dados | C12 — Sem volume observado, prevista baixa, madrugada (observada sem dado; prevista 0,03; sem ocorrência; 1 h) — nenhuma (pleno) — 1,000 × 1,000 | C13 — Sem previsão (modo reativo), observada baixa, madrugada (observada 0,03; sem previsão; sem ocorrência; 1 h) — R5 — 0,500 × 0,500 | C14 — Sem volume observado e sem previsão, madrugada (observada sem dado; sem previsão; sem ocorrência; 1 h) — nenhuma (pleno) — 1,000 × 1,000 Os quinze casos produziram o nível esperado, e os 53 testes automatizados — 40 da inferência e 13 da camada de verificação — foram aprovados. As decisões são coerentes com os critérios de 4.7: a ocorrência reportada leva à classe da via (C11); a falta do volume observado leva ao fluxo pleno, com ou sem previsão (C12 e C14), porque falta de informação nunca produz atenuação; sem previsão, o sistema opera no modo reativo, com a observada no lugar dela (C13); a classe mínima só é alcançada com observada e prevista baixas, fora do início da noite (C03 e C07); e, junto às fronteiras e na transição da faixa horária, o nível fica entre as classes adjacentes (C04 a C06), que é a resposta gradual pretendida em 2.7. Numa varredura complementar, com a movimentação observada fixa e a prevista de 0 a 1 em passos de 0,005, o nível nunca diminuiu com o aumento da previsão. Dois casos documentam um comportamento que a base não pretendia. Com previsão alta, a observada média resulta em 0,875 do fluxo pleno (C10), abaixo do pleno da observada baixa na madrugada (C09): a regra da observada média não depende da previsão e, ativa junto com a da previsão alta, leva a saída a meio caminho entre a classe da via e a classe imediatamente inferior. O mesmo ocorre no início da noite com a observada baixa e a previsão alta (C15), pela regra de apoio da faixa horária. Na varredura com a previsão alta fixa, o nível chegou a diminuir 0,125 do pleno com o aumento da observada. Em nenhum caso o nível ficou abaixo da classe imediatamente inferior à da via, e a camada de verificação não é afetada; o efeito é discutido em 6.3.

### 6.3, depois de [845] (D-46; novo)

- **Antes:** (novo)
- **Depois:** A base de regras não é monótona na movimentação observada quando a previsão é alta: com a observada média, o nível fica em 0,875 do fluxo pleno, e com a observada baixa, de madrugada, no pleno (5.10). A causa é a regra da observada média, e também a regra de apoio da faixa horária, não dependerem da previsão. O efeito permanece dentro da faixa admitida pela norma, não alcança a camada de verificação e enfraquece a antecipação quando a via já tem algum movimento. A correção, condicionar essas regras à previsão não alta, exige nova versão da base e nova execução da avaliação, e fica como trabalho futuro (7.1). A delimitação das faixas horárias é critério dos autores (4.7).

### 7.1, depois de [879] (D-46; novo)

- **Antes:** (novo)
- **Depois:** Condicionar, em nova versão da base de regras, a regra da movimentação observada média e a regra de apoio da faixa horária à previsão não alta, e repetir a avaliação, para eliminar a não monotonia descrita em 5.10 e 6.3.

### Apêndice B, Quadro 28 da v86, linha nova (D-46)

- **Antes:** Tabela 3 — mudanças perceptíveis em noites de 15 min
- **Depois:** 5.10 — testes do mecanismo de inferência por condição

### Apêndice B, Quadro 28 da v86, linha nova (D-46)

- **Antes:** cenarios/avaliacao_ia: PROTOCOLO_SUAVIDADE.md, gerar_suavidade.py e analisar_suavidade.py; série de Zurique
- **Depois:** cenarios/testes_inferencia_condicao.py, sobre a base decisao/regras/v6-zurique.toml

### Apêndice B, Quadro 28 da v86, linha nova (D-46)

- **Antes:** python -m cenarios.executar --pasta avaliacao_ia/suavidade --serie, repetido com --degraus e com --degraus --histerese 0.05; python -m cenarios.avaliacao_ia.analisar_suavidade. Protocolo 32debde; resultado e61c315; resultados vigentes em afb87b3
- **Depois:** python -m cenarios.testes_inferencia_condicao. Resultado em cenarios/resultados/inferencia_por_condicao.json. Versão 034f190

### Apêndice B, Quadro 28 da v86, linha nova (D-47)

- **Antes:** 5.3 — sensibilidade da régua ao percentil
- **Depois:** 5.3 — impacto da localidade de origem nas faixas de movimentação

### Apêndice B, Quadro 28 da v86, linha nova (D-47)

- **Antes:** modelo/PROTOCOLO_SENSIBILIDADE_P99.md e modelo/sensibilidade_percentil.py; série de Zurique
- **Depois:** modelo/impacto_localidade.py; série de Zurique

### Apêndice B, Quadro 28 da v86, linha nova (D-47)

- **Antes:** python -m modelo.sensibilidade_percentil. Resultado em modelo/resultados/sensibilidade_percentil.json. Protocolo 785b245; resultado 0d3928e
- **Depois:** python -m modelo.impacto_localidade. Resultado em modelo/resultados/impacto_localidade.json. Versão 034f190

### Apêndice B, Quadro 28 da v86, linha nova (D-47)

- **Antes:** 5.3 — impacto da localidade de origem nas faixas de movimentação
- **Depois:** 3.3 — conferência do teto de árvores do modelo de previsão

### Apêndice B, Quadro 28 da v86, linha nova (D-47)

- **Antes:** modelo/impacto_localidade.py; série de Zurique
- **Depois:** modelo/conferencia_teto_arvores.py; série de Zurique

### Apêndice B, Quadro 28 da v86, linha nova (D-47)

- **Antes:** python -m modelo.impacto_localidade. Resultado em modelo/resultados/impacto_localidade.json. Versão 034f190
- **Depois:** python -m modelo.conferencia_teto_arvores. Resultado em modelo/resultados/conferencia_teto_arvores.json. Versão 034f190

### Sumário

- **Antes:** (novo)
- **Depois:** entrada 3.2.4 Representatividade dos dados em relação ao município de São Paulo

### Sumário

- **Antes:** (novo)
- **Depois:** entrada 5.10 Testes do mecanismo de inferência por condição

### Lista de quadros

- **Antes:** 32 quadros
- **Depois:** 36 quadros: entradas novas e rótulos renumerados

## Remissões renumeradas

- …s luminárias, nem operação em via pública. O Quadro 17 (4.3) ind… → `Quadro 18`
- …especificações (2.4), cadeia de implantação (Quadro 19) e especi… → `Quadro 20`
- …ão (Quadro 19) e especificação da interface (Quadro 26)… → `Quadro 29`
- …segundo, por cálculo; cadeia de implantação (Quadro 19)… → `Quadro 20`
- …ela qual não se desenvolve aplicativo móvel (Quadro 13). O benef… → `Quadro 14`
- …O Quadro 32, no Apênd… → `Quadro 36`
- …orrespondente à atenuação máxima admitida. O Quadro 5 reproduz … → `Quadro 6`
- …pulsória de luminárias pelo Inmetro (4.3). O Quadro 6 indica co… → `Quadro 7`
- …Iluminância vertical mínima da classe (Quadro 5), associa… → `Quadro 6`
- …do fluxo e não a uma amostra da portadora. O Quadro 7 reúne o d… → `Quadro 8`
- …nor potência da faixa do Caderno, conforme o Quadro 8.… → `Quadro 9`
- …O Quadro 9 reúne, gr… → `Quadro 10`
- …Caderno de Encargos (Quadro 8)… → `Quadro 9`
- …O Quadro 10 especific… → `Quadro 11`
- …ramento e a norma —, e a coluna de origem do Quadro 11 registra,… → `Quadro 12`
- … cada requisito a ao menos um caso de teste (Quadro 10), executa… → `Quadro 11`
- …Os requisitos funcionais, relacionados no Quadro 11, descreve… → `Quadro 12`
- …s requisitos não funcionais, relacionados no Quadro 12, estão cl… → `Quadro 13`
- …e uso, derivado dos requisitos funcionais do Quadro 11. Quatro a… → `Quadro 12`
- …O Quadro 13 responde … → `Quadro 14`
- …relacional em contêiner, com as entidades do Quadro 23 e o model… → `Quadro 26`
- …O Quadro 14 discrimin… → `Quadro 15`
- …O Quadro 15 relaciona… → `Quadro 16`
- …O Quadro 16 especific… → `Quadro 17`
- …eta, para a luminária de referência de 40 W (Quadro 8), a potên… → `Quadro 9`
- …ão de cada elemento envolvido no trabalho. O Quadro 17 indica, p… → `Quadro 18`
- …volume e ocorrência por trecho no formato do Quadro 26, com base… → `Quadro 29`
- …Substituído pelo controlador da luminária (Quadro 18)… → `Quadro 19`
- … proposto para implantação em via pública. O Quadro 18 separa o … → `Quadro 19`
- …nstrado operasse sobre o parque municipal. O Quadro 19 percorre … → `Quadro 20`
- …racterizar o comportamento de componentes. O Quadro 20 lista seu… → `Quadro 21`
- …operações capaz de satisfazer o requisito. O Quadro 21 sintetiza… → `Quadro 22`
- … de luz não dispõe de sensor de iluminância (Quadro 18), e a gra… → `Quadro 19`
- …orta as grandezas elétricas do ponto de luz (Quadro 19). A compa… → `Quadro 20`
- …ão é exigida na especificação de integração (Quadro 26) e não fo… → `Quadro 29`
- … o método de agregação e de defuzificação. O Quadro 22 discrimin… → `Quadro 23`
- …l de cada degrau, lido da tabela de classes (Quadro 5)… → `Quadro 6`
- … do pleno, isto é, as classes P3, P4 e P5 do Quadro 5, e nenhum… → `Quadro 6`
- …l mínima destinada ao reconhecimento facial (Quadro 5), de modo… → `Quadro 6`
- …a, o que permite explicá-la regra a regra. O Quadro 31, no Apênd… → `Quadro 35`
- …ada como atributo de cada classe, conforme o Quadro 23.… → `Quadro 26`
- …Quadro 22… → `Quadro 23`
- …Quadro 31… → `Quadro 35`
- …4.7 e Quadro 5… → `Quadro 6`
- …O Quadro 23 explicita… → `Quadro 26`
- …O Quadro 23 discrimin… → `Quadro 26`
- …Luminárias do Quadro 8, lidas pe… → `Quadro 9`
- …ada entidade estão registradas em 4.9.1 e no Quadro 23; o que a … → `Quadro 26`
- …stico e luminária de referência) constam dos Quadros 23 e 24.… → `Quadros 26 e 27`
- …O Quadro 24 detalha a… → `Quadro 27`
- …são; carga inicial com as classes P3 a P6 do Quadro 5… → `Quadro 6`
- …Luminárias de 40 W e 440 W do Quadro 8, lidas pe… → `Quadro 9`
- …e valida cada item contra a especificação do Quadro 26. Os itens… → `Quadro 29`
- …O Quadro 25 documenta… → `Quadro 28`
- …os em 10 de outubro de 2026, na caixa atual (Quadro 20), com a a… → `Quadro 21`
- …O Quadro 26 consolida… → `Quadro 29`
- …ergia estimada na luminária de referência do Quadro 8, somada s… → `Quadro 9`
- …As grandezas do Quadro 9 assumem, … → `Quadro 10`
- …dos a cada alteração do código (CT03 a CT05, Quadro 10), o mecan… → `Quadro 11`
- …fica como ausente é a publicação descrita no Quadro 26 e uma cam… → `Quadro 29`
- …ligência Artificial Generativa, detalhada no Quadro 27.… → `Quadro 31`
- …Na última coluna do Quadro 27, o percen… → `Quadro 31`
- …s atesta essa ordem pelos identificadores do Quadro 28. Os sorte… → `Quadro 32`
- …Os comandos do Quadro 28 são execu… → `Quadro 32`
- …trole —, e não resultou de teste de carga. O Quadro 29 discrimin… → `Quadro 33`
- …estada. O trecho principal do script está no Quadro 30.… → `Quadro 34`
- …uma das noites reais da avaliação de 5.9. No Quadro 31, as movim… → `Quadro 35`
- …ração do pleno pelas classes lidas do banco (Quadro 5).… → `Quadro 6`
- …elevação, independentemente da movimentação (Quadro 22)… → `Quadro 23`
- …ínio: faixa horária como evidência de apoio (Quadro 22)… → `Quadro 23`
- … livre; associação sem conferência em campo (Quadro 25)… → `Quadro 28`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 28)… → `Quadro 32`
- …Protocolos fixados antes de cada execução (Quadro 28)… → `Quadro 32`
- …nco); parâmetros da luminária de referência (Quadro 8); capacid… → `Quadro 9`
- …e referência (3.8) e interface especificada (Quadro 26)… → `Quadro 29`
