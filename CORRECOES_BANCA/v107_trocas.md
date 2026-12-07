# Trocas da v107 (gerado por ferramentas_docx/rev_v107.py)

Leitura guiada do REVISAR, 06/12/2026 (itens 1 a 65 de PENDENTES_v107.md). Parágrafos `[n]` do 'antes' pela **v106**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

### 3.7 [542] (C69 b)

- **Antes:** é explicitado nesta revisão.
- **Depois:** foi explicitado depois da execução, na revisão do texto.

### 1.4.1 e 1.5.2 (C69 h)

- **Antes:** duas marcas amarelas em trechos vazios
- **Depois:** retiradas

### Lista de siglas (C74)

- **Antes:** UUID — Universally Unique Identifier
- **Depois:** retirada (não aparece no texto)

### Tabelas 1 a 6 (C74)

- **Antes:** traços verticais internos
- **Depois:** retirados (só topo, cabeçalho e fim)

### Apêndice H, Conjunto 4, data (C75)

- **Antes:** 24/09/2026 a 24/11/2026
- **Depois:** 24/09/2026 a 06/12/2026

### Apêndice H, Conjunto 4, período (C75)

- **Antes:** sessão de calibração adotada em 10/10/2026 e casos CT15 a CT20 em 04/10 e 10/10/2026
- **Depois:** sessão de calibração adotada em 10/10/2026, casos CT15 a CT20 em 04/10 e 10/10/2026, campanha de falhas em 05/12/2026 e ensaios de estabilização e do diagnóstico em 06/12/2026

### Apêndice H, Conjunto 4, registros (C75)

- **Antes:** 38 arquivos: 5 sessões de calibração, 11 conferências, 5 registros de aquecimento, 14 de casos de teste, 2 de energia e 1 do estado do nó antes do comando;
- **Depois:** 65 arquivos: 6 sessões de calibração, 15 conferências, 7 registros de aquecimento e estabilização, 14 dos casos CT15 a CT20, 15 da campanha de falhas, 4 do ensaio do diagnóstico, 1 de incerteza, 2 de energia e 1 do estado do nó antes do comando;

### Apêndice H, Conjunto 4, finalidade (C75)

- **Antes:** Calibração e conferência (3.5 e 5.1), latência e diagnóstico (5.5), casos CT15 a CT20 (5.6) e energia da bancada (5.8)
- **Depois:** Calibração, conferência, estabilização e incerteza das leituras (3.5 e 5.1), latência e diagnóstico (5.5), casos CT15 a CT20 (5.6), energia da bancada (5.8) e campanha de falhas, casos CT21 a CT26 (5.11)

### Apêndice A, matriz (C76)

- **Antes:** Capítulo 4 (arquitetura de referência) e Apêndices D, E e F
- **Depois:** Capítulo 4 (arquitetura de referência) e Apêndices D e E

### Apêndice A, matriz (C76)

- **Antes:** (Capítulos 3 e 4 e Apêndice C)
- **Depois:** (Capítulos 3, 4 e 5 e Apêndice C)

### Apêndice A, matriz (C76)

- **Antes:** H3 rejeitada, troca para Zurique
- **Depois:** H3 não sustentada, troca para Zurique

### Apêndice A, matriz (C76)

- **Antes:** inclusive a aceitação ou rejeição de cada hipótese
- **Depois:** inclusive a classificação de cada hipótese

### Apêndice A, matriz (C76)

- **Antes:** Capítulos 1 a 7 e Apêndice H
- **Depois:** Capítulos 1 a 7 e Apêndices H e I

### 4.7 [777] (C77)

- **Antes:** que se sobrepõem por uma a duas horas
- **Depois:** que se sobrepõem por uma hora

### 6.3 (C78)

- **Antes:** pela razão documentada em 4.6
- **Depois:** pela razão documentada em 3.3

### 3.3 [467] (C78/C102)

- **Antes:** Adota-se, em consequência, a contagem automática de pedestres da cidade de Zurique, em valores de 15 min e sob licença aberta (Stadt Zürich, 2026), que mede o mesmo fenômeno que a classe P da ABNT NBR 5101 disciplina: a circulação de pedestres em via urbana. Emprega-se a janela de 2016 a 2019, anterior à pandemia; o arquivo foi baixado em 30 de setembro de 2026, e o resumo SHA-256 da cópia empregada é registrado, uma vez que o portal o atualiza. Entre as séries públicas com histórico de anos localizadas pelos autores, a de 15 min é a mais próxima do período de 5 min em que a interface especificada publica o volume (4.5).
- **Depois:** Na falta de série municipal, as versões anteriores do trabalho treinaram a camada com a série horária de contagem de pedestres de Melbourne (City of Melbourne, 2026). Com ela, o modelo superava as referências no erro, mas, no sistema, a média sazonal do próprio ponto o igualava: quando o dado de movimento só existe por hora, o modelo treinado é substituível por uma média sazonal, e a solução entrega menos do que a sua arquitetura permite. Para verificar se a resolução da série explicava esse resultado, realizou-se um experimento, com protocolo fixado antes do treino, sobre a contagem automática de pedestres da cidade de Zurique, publicada em valores de 15 min e sob licença aberta (Stadt Zürich, 2026): a vantagem do modelo sobre a melhor referência simples aparece na resolução de 15 min e desaparece com os mesmos dados somados por hora (5.9, Tabela 6). Adota-se, por isso, a série de Zurique, e a troca é declarada por ter sido decidida depois de obtidos os primeiros resultados. A série mede o mesmo fenômeno que a classe P da ABNT NBR 5101 disciplina: a circulação de pedestres em via urbana. Emprega-se a janela de 2016 a 2019, anterior à pandemia; o arquivo foi baixado em 30 de setembro de 2026, e o resumo SHA-256 da cópia empregada é registrado, uma vez que o portal o atualiza. Entre as séries públicas com histórico de anos localizadas pelos autores, a de 15 min é a mais próxima do período de 5 min em que a interface especificada publica o volume (4.5).

### 3.3 [473] (C78/C102)

- **Antes:** A série de Zurique substituiu, depois de obtidos os primeiros resultados, a série horária de pedestres de Melbourne (City of Melbourne, 2026), adotada nas versões anteriores, e a troca é declarada por ter sido decidida à vista deles. Com a série horária, o modelo superava as referências no erro, mas, no sistema, a média sazonal do próprio ponto o igualava; um experimento com protocolo fixado antes do treino, sobre a série de Zurique, mostrou que a vantagem do modelo sobre a melhor referência simples aparece na resolução de 15 min e desaparece com os mesmos dados somados por hora (5.9, Tabela 6). O critério de leitura daquele experimento — superar a melhor referência simples, no período noturno, em ao menos 2 pontos percentuais no acerto da faixa e em ao menos 0,02 na medida F1 — foi mantido para o modelo em operação. Os limiares são critério dos autores, e não valor de norma ou de literatura; o que lhes dá validade é terem sido fixados antes do resultado. Fica, da série de Melbourne, um achado: quando o dado de movimento só existe por hora, o modelo treinado é substituível por uma média sazonal, e a solução entrega menos do que a sua arquitetura permite.
- **Depois:** O critério de leitura do experimento de Zurique — superar a melhor referência simples, no período noturno, em ao menos 2 pontos percentuais no acerto da faixa e em ao menos 0,02 na medida F1 — foi mantido para o modelo em operação. Os limiares são critério dos autores, e não valor de norma ou de literatura; o que lhes dá validade é terem sido fixados antes do resultado.

### Apêndice H, Conjunto 1, metodologia (C79)

- **Antes:** Não conhecida pelos autores: o serviço consultado publica os registros do cadastro municipal, cada poste com a data de carga, sem descrever o levantamento
- **Depois:** Conforme a descrição das camadas no serviço consultado: postes registrados a partir de levantamento cadastral do Departamento de Iluminação Pública (Ilume), da Secretaria de Serviços; logradouros compostos pela união de bases de órgãos e empresas públicas, com eixo e denominação; o método do levantamento em campo não é descrito

### Apêndice H, Conjunto 3, metodologia (C79)

- **Antes:** Sensores de pedestres instalados pela cidade
- **Depois:** Sensores de pedestres distribuídos pela cidade

### 5.11, último parágrafo (C82)

- **Antes:** E a primeira execução do ensaio de ausência de confirmação foi aprovada, mas registrou o encerramento do alerta 9,8 s antes da telemetria que o encerrou, porque o serviço carimbava a abertura e o encerramento com o início da varredura; corrigido o carimbo para o instante da gravação, o ensaio foi repetido, e o Quadro 39 reporta a repetição. Os dois registros estão no repositório.
- **Depois:** O ensaio de ausência de confirmação foi executado duas vezes, e o Quadro 39 reporta a segunda, feita depois da correção do horário de registro dos alertas; os dois registros estão no repositório.

### 5.11, último parágrafo (verificação da v107)

- **Antes:** Cada situação foi provocada uma vez, com um nó,
- **Depois:** As demais situações foram provocadas uma vez, com um nó,

### 5.6 [894] (C84)

- **Antes:** A primeira reexecução do dia acusou quatro falhas em testes do ciclo de decisão, devidas ao isolamento dos testes, e não ao sistema: a régua aprendida no banco de desenvolvimento, alterada por execuções anteriores da suíte de cenários, substituía a régua inicial que esses testes pressupõem; corrigido o isolamento, a reexecução aprovou todos.
- **Depois:** Uma primeira reexecução no mesmo dia acusou quatro falhas, devidas ao isolamento dos testes, e não ao sistema; corrigido o isolamento, todos foram aprovados.

### 7.12, aprimoramentos técnicos, item novo (C84)

- **Antes:** —
- **Depois:** Agrupar, antes da decisão, os avisos de um mesmo trecho acumulados na fila, para que o serviço de decisão acompanhe vazões acima da medida no teste de carga, e repetir o teste (5.6 e 6.3).

### 5.12 [956] (C86)

- **Antes:** Esta subseção demonstra o atendimento aos requisitos de Internet das Coisas. Na falta de documento institucional que fixe um modelo de níveis, adotam-se como requisitos os dezesseis elementos indicados na avaliação do trabalho, do dispositivo físico conectado à disponibilização de informações ao usuário.
- **Depois:** Esta subseção demonstra o atendimento aos requisitos de Internet das Coisas em dezesseis elementos, do dispositivo físico conectado à disponibilização de informações ao usuário.

### 4.1.6, RI07 (C88)

- **Antes:** Atender aos elementos de Internet das Coisas do modelo de níveis da instituição
- **Depois:** Atender aos dezesseis elementos de Internet das Coisas, do dispositivo físico conectado à disponibilização de informações ao usuário

### 5.12 [960] (C89 e verificação da v107)

- **Antes:** Os elementos do Quadro 40 são categorias, e por isso estão nomeados no plural — dispositivos, sensores, atuadores. A prova de conceito realiza cada categoria com um dispositivo físico, o nó de bancada; a operação com vários pontos de luz foi verificada com nós simulados que seguem o mesmo contrato de mensagens, no segundo ponto do CT20 e nos 35 pontos de luz do teste de carga (CT31).
- **Depois:** parágrafo retirado; o que ele dizia entra no parágrafo seguinte, que já tratava do dispositivo único e dos nós simulados

### 5.12 [961] (C89 e verificação da v107)

- **Antes:** Há um único dispositivo físico: os demais pontos de luz são simulados — o segundo ponto do CT20, com credencial própria, e os postes do recorte exibidos no painel,
- **Depois:** Há um único dispositivo físico, o nó de bancada, que realiza cada elemento: os demais pontos de luz são simulados — o segundo ponto do CT20, com credencial própria, os pontos simulados do teste de carga (CT31) e os postes do recorte exibidos no painel,

### 5.6 [900] (C89)

- **Antes:** A primeira apuração do caso o marcou como reprovado por erro na conta do critério de zero violações, que comparava o par de contagens, de piso e de taxa, com o número zero; os dois valores gravados eram zero, e a apuração foi refeita sobre o registro, sem nova execução e sem mudança do critério.
- **Depois:** A apuração foi refeita sobre o registro, depois de corrigido um erro na conta do critério de zero violações, sem nova execução e sem mudança do critério.

### 4.9.4 [839] (C90)

- **Antes:** O que o quadro registra como implementado está no esquema em operação no ambiente implantado, criado pelo arquivo de definição e pelas migrações.
- **Depois:** O que o quadro registra como implementado está no esquema em operação no ambiente implantado, criado pelo arquivo de definição e pelas migrações. A previsão e o comando não têm tabela própria porque não existem fora da decisão: a previsão usada fica gravada na entrada da decisão, com a versão do modelo que a produziu, e o comando é a própria decisão publicada, com o nível emitido, o instante de publicação e a validade.

### 4.9.4 [839] (verificação da v107)

- **Antes:** Ficam fora dele, entre os trabalhos futuros (7.12)
- **Depois:** Ficam fora do esquema, entre os trabalhos futuros (7.12)

### 2.9 [415] (C91)

- **Antes:** que constituem tratamento de dado pessoal sujeito à Lei Geral de Proteção de Dados Pessoais (Brasil, 2018).
- **Depois:** que constituem tratamento de dado pessoal, regido pela Lei Geral de Proteção de Dados Pessoais ou, quando realizado para fins exclusivos de segurança pública, por legislação específica, que deve observar os princípios gerais de proteção e os direitos do titular nela previstos (Brasil, 2018, art. 4º, III, "a", e § 1º).

### Equações (1) a (9) (C93)

- **Antes:** parágrafo com tabulação: equação em linha (frações reduzidas)
- **Depois:** tabela sem bordas: vazio | equação em modo de exibição | número à direita

### 3.8 (C93)

- **Antes:** O valor de f do equipamento
- **Depois:** o f em itálico

### 6.2.3 [989] (C96)

- **Antes:** A hipótese foi avaliada como formulada e rejeitada.
- **Depois:** A hipótese foi avaliada como formulada e não foi sustentada.

### 7.3 [1061] (C101)

- **Antes:** A coerência com o uso observado, parte do enunciado, está parcialmente sustentada, pelas razões de 7.5.
- **Depois:** A coerência com o uso observado, parte do enunciado, foi atendida nos cenários emulados a que o próprio enunciado se restringe; a H1 é dada como parcialmente sustentada (7.5) porque não se verificou se esses cenários representam a movimentação de São Paulo, condição que o objetivo não abrange, e porque o envelope contra o qual a coerência foi medida é definido pelos autores.

### 7.6 [1075] (C101)

- **Antes:** O ganho da proposta, nos resultados obtidos, está na luz adequada à situação com garantia normativa por construção, mais do que na redução de consumo ante a programação horária, que depende do padrão de uso da via.
- **Depois:** Ante a programação horária, a diferença medida foi mais de luz do que de energia: o horário fixo deixou a via 2 lux ou mais abaixo do nível pedido em 343 min da suíte e em 85 min das noites reais; o sistema adaptativo, em nenhum (5.9).

### 7.6 [1074] (verificação da v107)

- **Antes:** com redução estimada do consumo ante o fluxo pleno em todas as avaliações e sem deixar a via 2 lux ou mais abaixo do nível pedido (5.7 a 5.9).
- **Depois:** com redução estimada do consumo ante o fluxo pleno em todas as avaliações (5.7 a 5.9).

### 3.5, Quadro 8 (verificação do documento)

- **Antes:** Classe P3, Tabela 7
- **Depois:** Classe P3, Tabela 7 da ABNT NBR 5101

### 4.5 [759] (verificação do documento)

- **Antes:** ao piso da classe (6.10.2).
- **Depois:** ao piso da classe, na subseção 6.10.2.

### 4.7 [773] (verificação do documento)

- **Antes:** imediatamente inferiores (6.10.2) —
- **Depois:** imediatamente inferiores (ABNT NBR 5101, 6.10.2) —

### 5.7, quadro (verificação do documento)

- **Antes:** do pleno ao piso (6.10.2)
- **Depois:** do pleno ao piso (ABNT NBR 5101, 6.10.2)

### 6.3 [1026] (verificação do documento)

- **Antes:** que a norma admite para um ponto de luz (6.10.2).
- **Depois:** que a norma admite para um ponto de luz (ABNT NBR 5101, 6.10.2).

### 4.7, Quadro 29 (verificação do documento)

- **Antes:** Justificativa da escolha da lógica fuzzy
- **Depois:** Justificativa da escolha da lógica nebulosa

### Lista de siglas (verificação do documento)

- **Antes:** ABCIP — Associação Brasileira das Concessionárias de Iluminação Pública
- **Depois:** retirada (o texto usa o nome por extenso; a sigla só aparece nas referências)

### Numeração de páginas (A1, verificação final)

- **Antes:** começa em 14
- **Depois:** começa em 17 (a partir da folha de rosto, sem capa e ficha)

### Estilos de título 1 a 4 (A2, verificação final)

- **Antes:** sem 'Manter com o próximo'
- **Depois:** com 'Manter com o próximo'

### 2.4, quadro (A3, verificação final)

- **Antes:** Não publicam contagem de pedestres por via (4.6)
- **Depois:** Não publicam contagem de pedestres por via (3.3)

### 2.8 [410] (A3, verificação final)

- **Antes:** sobre os próprios dados do trabalho (4.6 e 5.3)
- **Depois:** sobre os próprios dados do trabalho (3.3 e 5.3)

### 3.2 [439] (A3, verificação final)

- **Antes:** por trecho de via no município (4.6)
- **Depois:** por trecho de via no município (3.3)

### 3.6 [535] (A3, verificação final)

- **Antes:** é empregar a média sazonal de 4.6
- **Depois:** é empregar a média sazonal de 3.3

### 3.6 [537] (A3, verificação final)

- **Antes:** da série de 15 min de Zurique (4.6)
- **Depois:** da série de 15 min de Zurique (3.3)

### 4.7 [781] (A3, verificação final)

- **Antes:** a troca da série de treino (4.6)
- **Depois:** a troca da série de treino (3.3)

### 4.10 [848] (A3, verificação final)

- **Antes:** contra as referências de 4.6
- **Depois:** contra as referências de 3.3

### 5.3 [879] (A3, verificação final)

- **Antes:** Pelo critério de 4.6
- **Depois:** Pelo critério de 3.3

### 5.9 [922] (A3, verificação final)

- **Antes:** do experimento complementar de 4.6
- **Depois:** do experimento complementar de 3.3

### 5.9 [927] (A3, verificação final)

- **Antes:** o experimento que motivou a troca da série (4.6)
- **Depois:** o experimento que motivou a troca da série (3.3)

### 6.3 [1034] (A3, verificação final)

- **Antes:** experimento de protocolo prévio (4.6)
- **Depois:** experimento de protocolo prévio (3.3)

### 7.12 [1086] (A3, verificação final)

- **Antes:** pela especificação de interface (4.6)
- **Depois:** pela especificação de interface (Quadro 36)

### 7.12 [1087] (A3, verificação final)

- **Antes:** com que incerteza (4.6 e 6.3)
- **Depois:** com que incerteza (3.3, 4.6 e 6.3)

### 5.4 [884] (A4, verificação final)

- **Antes:** o que eleva a 667.200 o total de passos verificados.
- **Depois:** o que eleva a 667.200 o total de passos verificados. Nesse total, a rampa do nó conteve a descida em 10.203 passos, cerca de 1,5 %, e a correção pelo piso não foi acionada; a contagem foi feita depois dos resultados, sobre os registros das execuções, sem nova execução.

### Apêndice B, Quadro 47 (A4, verificação final)

- **Antes:** 6.2.3 e 6.2.4 — conferência da H3 e das restrições
- **Depois:** 5.4, 6.2.3 e 6.2.4 — conferência da H3 e das restrições

### 6.2.5 [992] (A5, verificação final)

- **Antes:** e ensaios de falha de 5.11 executados uma vez.
- **Depois:** e ensaios de falha de 5.11 com uma execução reportada cada.

### 6.3 [1032] (A5, verificação final)

- **Antes:** Os ensaios de falha de 5.11 foram feitos uma vez cada,
- **Depois:** Os ensaios de falha de 5.11 têm uma execução reportada cada,

### 7.8 [1076] (A5, verificação final)

- **Antes:** Os ensaios de falha foram feitos uma vez cada, e os do diagnóstico, com poucas repetições.
- **Depois:** Os ensaios de falha têm uma execução reportada cada, e os do diagnóstico, poucas repetições.

### 6.3 [1031] (A6, verificação final)

- **Antes:** foi ensaiado em duas sessões de bancada (5.5, 5.6 e 5.11).
- **Depois:** foi ensaiado em três sessões de bancada, em 10 de outubro e em 5 e 6 de dezembro de 2026 (5.5, 5.6 e 5.11).

### 6.3 [999] (B1, verificação final)

- **Antes:**  A verificação do invariante de segurança não padece dessa limitação, por ter critério integralmente externo.
- **Depois:** 

### 6.3 [1030] (B2, verificação final)

- **Antes:** com perda de economia não quantificada.
- **Depois:** com menor redução estimada de consumo, não quantificada.

### 4.10 (B2, verificação final)

- **Antes:** suspende a adaptação e, com ela, a economia,
- **Depois:** suspende a adaptação e, com ela, a redução estimada de consumo,

### 4.10 (B2, verificação final)

- **Antes:** com perda de granularidade e de economia,
- **Depois:** com perda de granularidade e menor redução estimada de consumo,

### 4.2, Quadro 20 (B3, verificação final)

- **Antes:** Sistema de inferência fuzzy
- **Depois:** Sistema de inferência nebulosa

### 4.7, Quadro 29 (B3, verificação final)

- **Antes:** Conjuntos fuzzy
- **Depois:** Conjuntos nebulosos

### 7.2 [1052] (B4, verificação final)

- **Antes:** em cenários emulados, e está por isso parcialmente sustentada (7.5).
- **Depois:** em cenários emulados, e por isso a H1, que a afirma, é dada como parcialmente sustentada (7.5).

### 7.4 [1064] (B5, verificação final)

- **Antes:** O objetivo e) foi atendido com resultado negativo: a previsão superou as referências simples, e a antecipação
- **Depois:** O objetivo e) foi atendido com resultado negativo na segunda avaliação: a previsão superou as referências simples, mas a antecipação

### 6.3 [1035] (B6, verificação final)

- **Antes:** O experimento com a série de 15 min de Zurique mede
- **Depois:** O experimento que motivou a troca da série (Tabela 6) mede

### 6.3 [1035] (B6, verificação final)

- **Antes:** de 2016 a 2019, sem atributo de feriado, e os limiares
- **Depois:** de 2016 a 2019, sem atributo de feriado, ao contrário do modelo em operação (3.3), e os limiares

### 3.3 (B7, verificação final)

- **Antes:** duas referências ingênuas — a persistência, que projeta o valor corrente, e a média sazonal, que projeta a média histórica daquela hora naquele dia da semana
- **Depois:** três referências ingênuas — a persistência, que projeta o valor corrente, a média sazonal, que projeta a média histórica daquela hora naquele dia da semana, e o valor do mesmo horário na semana anterior

### 3.3 (B7, verificação final)

- **Antes:** menor na maioria dos sensores
- **Depois:** menor na maioria dos pontos

### 7.6 [1072] (B8, verificação final)

- **Antes:** recusando conexão sem credencial e comando forjado (5.5 e 5.11)
- **Depois:** recusando conexão sem credencial e comando forjado (5.5, 5.6 e 5.11)

### Títulos 3.2.1–3.2.4, 4.1.1–4.1.7 e 4.2.1 (B9, verificação final)

- **Antes:** 18 pt antes / 12 pt depois
- **Depois:** 16 pt antes / 10 pt depois, como os outros títulos de terceiro nível

### Título 5.11 (B10, verificação final)

- **Antes:** segunda linha na margem
- **Depois:** recuo deslocado: a segunda linha começa embaixo do F

### Quadro 44 (B11, verificação final)

- **Antes:** linhas presas (não dividem entre páginas)
- **Depois:** linhas podem dividir-se

### 3.3 [469] (C2a, verificação final)

- **Antes:** caiu 0,3 %, de 0,0416 para 0,0415
- **Depois:** caiu 0,3 %, de 0,04164 para 0,04151

### 5.3 [882] (C2b, verificação final)

- **Antes:** mudaram a faixa de 10,9 % dos blocos
- **Depois:** mudaram a faixa de 10,94 % dos blocos

### 5.3 [882] (C2b, verificação final)

- **Antes:** 6,0 % passaram de média para baixa, e 5,0 %, de alta para média
- **Depois:** 5,96 % passaram de média para baixa, e 4,98 %, de alta para média

### 5.3 [882] (C2b, verificação final)

- **Antes:** de 62,4 % para 68,3 % dos blocos
- **Depois:** de 62,35 % para 68,31 % dos blocos

### 5.3 [882] (C2b, verificação final)

- **Antes:** de 13,8 % para 8,8 %
- **Depois:** de 13,78 % para 8,80 %

### 5.9, Tabela 6 (C2c, verificação final)

- **Antes:** 91,4 % × 87,3 % (4,0 pontos
- **Depois:** 91,35 % × 87,34 % (4,0 pontos

### 5.9, Tabela 6 (C2c, verificação final)

- **Antes:** 89,6 % × 87,8 % (1,8 ponto
- **Depois:** 89,58 % × 87,82 % (1,8 ponto

### 5.8 [919] (C2d, verificação final)

- **Antes:** registrada pelo nó: 64 passos em 5,25 min
- **Depois:** registrada pelo nó: 64 níveis registrados, do pleno ao piso, em 5,25 min

### 6.2 [974] (C3, verificação final)

- **Antes:** com dado de resolução fina: com a série de 15 min, supera a melhor delas em 4,0 pontos percentuais no acerto da faixa; somada por hora, não (Tabela 6).
- **Depois:** com dado de resolução fina: no experimento da Tabela 6, com a série de 15 min, supera a melhor delas em 4,0 pontos percentuais no acerto da faixa; somada por hora, não.

### 5.11 [941] (C4, verificação final)

- **Antes:** a telemetria chegou 1,9 s depois da gravação do evento, com o estado
- **Depois:** a telemetria chegou 1,9 s depois da gravação do evento, em execução isolada, fora da série de repetições de 5.5, com o estado

### 5.6 [895] (C5, verificação final)

- **Antes:** nos 16 trechos do recorte, associados a 35 pontos de luz, 33 deles simulados, em
- **Depois:** nos 16 trechos do recorte, associados a 34 dos 35 pontos de luz cadastrados; responderam aos comandos os 33 postes simulados da frota, em

### 5.6 [893] (C6, verificação final)

- **Antes:** com o mesmo nó, depois de nova conferência e recalibração (sessão 115), exigidas porque a caixa havia sido deslocada.
- **Depois:** com o mesmo nó, com a calibração conferida.

### 6.2.4 [989] (C7, verificação final)

- **Antes:** Na suíte de cenários, as duas empatam em segurança, aderência ao envelope e energia.
- **Depois:** Na suíte de cenários, as duas se equivalem em segurança e energia, e a tabela teve aderência ao envelope ligeiramente maior (100 % contra 98,2 %, Tabela 4).

### Apêndice B, Quadro 47, cabeçalho (commits fora do texto)

- **Antes:** Comando e versão no repositório
- **Depois:** Comando e arquivo de resultado

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo 840800d; resultado 45d1e3c
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo f6d306c; resultado 7ad1b3c
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo 785b245; resultado 0d3928e
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão 034f190
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão 034f190
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo da arquitetura a96f3a8; resultado afb87b3
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo f9f3573; resultados 0dcdf09 e 1793bc7; resultados vigentes em afb87b3
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão 1793bc7; resultados vigentes em afb87b3
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo b69d78e; resultado 2360a2e; resultados vigentes em afb87b3
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo 25a1ef5; resultados c2a31de e e84046f
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo 32debde; resultado e61c315; resultados vigentes em afb87b3
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão 034f190
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão 2681dbf
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão a63a7ce
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo 3c6a66d; resultados 6c04d4d e 471d901
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versões 1d7b3f7 e 396076b
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Critérios 081bbfe; registros 5be4c41
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão 1d7b3f7
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Versão a03a21f
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Critérios ca56361; correção do carimbo dos alertas 9f87305; registros 5a9360f
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Mapa 7a4083f; isolamento dos testes corrigido em ca70783; relatório 21286c5
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo b5f212c; programa ca70783, executado na versão 908bc8f; resultado e correção da medida da fila 3e20de0
- **Depois:** .

### Apêndice B, Quadro 47 (commits fora do texto)

- **Antes:** . Protocolo 034de50 e adendo 1e6cbc7; resultado 39052ba
- **Depois:** .

### Apêndice B [1230] (commits fora do texto)

- **Antes:** e o histórico de versões atesta essa ordem pelos identificadores do Quadro 47.
- **Depois:** e o histórico de versões do repositório público atesta essa ordem.

### Apêndice H, Conjunto 4 (commits fora do texto)

- **Antes:** resultados vigentes na versão afb87b3 do repositório, de 08/10/2026 (Quadro 47)
- **Depois:** resultados no repositório público (Apêndice B)

### Apêndice H, Zurique (commits fora do texto)

- **Antes:** com resumo SHA-256 iniciado por 34a41dce, registrado no repositório
- **Depois:** com resumo SHA-256 registrado no repositório

### Apêndice H, Melbourne (commits fora do texto)

- **Antes:** com resumo SHA-256 iniciado por 2e8f9fc9, registrado no repositório
- **Depois:** com resumo SHA-256 registrado no repositório

### Apêndice I (commits fora do texto)

- **Antes:** casos_de_teste_20261205_234042.json; versão do código 606b34c
- **Depois:** casos_de_teste_20261205_234042.json

### 5.12 [958] (C104, credencial da frota)

- **Antes:** o segundo ponto do CT20, com credencial própria, os pontos simulados do teste de carga (CT31) e os postes do recorte exibidos no painel, que compartilham uma credencial de demonstração
- **Depois:** o segundo ponto do CT20, com credencial própria, e os 33 postes simulados do recorte, usados no teste de carga (CT31) e exibidos no painel, que compartilham uma credencial de demonstração

### Apêndice B [1230] (C107, como conferir a ordem)

- **Antes:** foi registrado no repositório antes da execução correspondente, e o histórico de versões do repositório público atesta essa ordem.
- **Depois:** foi registrado no repositório antes da execução correspondente: no histórico de versões do repositório público, a data de registro de cada protocolo do Quadro 47 pode ser comparada com a do arquivo de resultado.

### Apêndice B, título do Quadro 47 (C107)

- **Antes:** Programas, dados e versões que reproduzem
- **Depois:** Programas e dados que reproduzem

### Resumo (34)

- **Antes:** a camada que as liga,
- **Depois:** a camada que as ligaria,

### Resumo (18)

- **Antes:** uma camada de verificação que impõe o piso e a taxa máxima de redução da ABNT NBR 5101 antes de qualquer comando.
- **Depois:** uma camada de verificação que impõe o piso da ABNT NBR 5101 antes de qualquer comando e envia ao nó a taxa máxima de redução, que ele aplica a cada passo da rampa.

### Resumo (30)

- **Antes:** O sistema foi avaliado numa suíte de cenários, em noites reais de contagem de pedestres e na bancada,
- **Depois:** Sem integração com os sistemas do município e com dados urbanos emulados, o sistema foi avaliado numa suíte de cenários sintéticos, em oito noites reais de contagem de pedestres de Zurique e na bancada,

### Resumo (31, 35)

- **Antes:** não houve violação da norma, e a latência entre o evento e a medição foi de 1,03 s a 1,47 s.
- **Depois:** não houve violação do piso nem da taxa de redução, e a latência entre o evento e a medição foi de 1,03 s a 1,47 s nas trinta repetições com um evento por vez.

### Resumo (32, 36)

- **Antes:** 37,6 % menor nas noites reais, sem nunca deixar a via 2 lux ou mais abaixo do nível pedido (déficit médio de 0,8 lux)
- **Depois:** 37,6 % menor nas noites reais; ante a programação horária, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais. O regime adaptativo nunca deixou a via 2 lux ou mais abaixo do nível pedido pelo critério dos autores (déficit médio de 0,8 lux)

### Resumo (33)

- **Antes:** Das três hipóteses, uma foi sustentada, uma parcialmente sustentada e a da antecipação pela previsão não foi sustentada.
- **Depois:** Das três hipóteses, a da verificação normativa foi sustentada, a da coerência das decisões, parcialmente sustentada, e a da antecipação pela previsão não foi sustentada.

### Abstract (34)

- **Antes:** the layer that connects them,
- **Depois:** the layer that would connect them,

### Abstract (18)

- **Antes:** a verification layer that enforces the minimum level and the maximum dimming rate of the Brazilian standard ABNT NBR 5101 before any command is issued.
- **Depois:** a verification layer that enforces the minimum level of the Brazilian standard ABNT NBR 5101 before any command is issued and sends the maximum dimming rate to the node, which applies it at every step of the ramp.

### Abstract (30)

- **Antes:** The system was evaluated on a scenario suite, on real nights of pedestrian counts and on the bench,
- **Depois:** Without integration with the city's systems and with emulated urban data, the system was evaluated on a suite of synthetic scenarios, on eight real nights of pedestrian counts from Zurich and on the bench,

### Abstract (31, 35)

- **Antes:** there was no violation of the standard, and the latency from event to measurement ranged from 1.03 s to 1.47 s.
- **Depois:** there was no violation of the minimum level or of the dimming rate, and the latency from event to measurement ranged from 1.03 s to 1.47 s over thirty repetitions with one event at a time.

### Abstract (32, 36)

- **Antes:** 37.6% lower on real nights, without ever leaving the street 2 lux or more below the requested level (mean deficit of 0.8 lux)
- **Depois:** 37.6% lower on real nights; compared with the fixed schedule, it was 6.7% higher in the suite and 21.4% lower on real nights. The adaptive regime never left the street 2 lux or more below the level requested by the authors' criterion (mean deficit of 0.8 lux)

### Abstract (33)

- **Antes:** Of the three hypotheses, one was supported, one was partially supported, and the one on anticipation by forecasting was not supported.
- **Depois:** Of the three hypotheses, the one on normative verification was supported, the one on the coherence of decisions was partially supported, and the one on anticipation by forecasting was not supported.

### 1.1 [283] (38)

- **Antes:** O trabalho constrói essa ligação e a demonstra
- **Depois:** O trabalho constrói a camada que faria essa ligação e a demonstra

### 1.2 [286] (39)

- **Antes:** para obter mais segurança que a atenuação por horário fixo e menos consumo que o fluxo pleno.
- **Depois:** para obter luz mais aderente ao uso da via que a atenuação por horário fixo, sem transgredir a norma, e menos consumo que o fluxo pleno.

### 1.3 [292] (37)

- **Antes:** alimentada por dados urbanos emulados no formato que a plataforma municipal de monitoramento já é obrigada a produzir, consegue
- **Depois:** alimentada por dados urbanos emulados, derivados do descritor que a plataforma municipal de monitoramento já é obrigada a produzir, no formato especificado neste trabalho, consegue

### 1.4 [301] (40)

- **Antes:** é auditável decisão a decisão e não pode transgredir os limites da ABNT NBR 5101, porque
- **Depois:** é auditável decisão a decisão e não transgrediu os limites de dimerização da ABNT NBR 5101 em nenhuma decisão avaliada (5.4), porque

### 1.4 [302] (38)

- **Antes:** constrói a camada de decisão que a realiza
- **Depois:** constrói a camada de decisão que a realizaria

### 1.4 [303] (66)

- **Antes:** Delimita-se o tema a um nó único,
- **Depois:** Delimita-se o tema a um nó físico único,

### 1.4 [303] (66)

- **Antes:** controle coordenado de múltiplas luminárias,
- **Depois:** controle coordenado entre pontos de luz vizinhos,

### Quadro 1, técnica experimental (41)

- **Antes:** Fluxo completo em bancada; 667.200 passos verificados sem violação; latência de 1,03 s a 1,47 s; diagnóstico; retorno ao pleno na falta de comando; MQTT com TLS
- **Depois:** Fluxo completo em bancada; verificação normativa em todas as decisões (5.4); latência do percurso (5.5); diagnóstico; retorno ao pleno na falta de comando; MQTT com TLS (5.6 e 5.11)

### Quadro 1, escala municipal (41)

- **Antes:** Arquitetura de referência (4.10); cerca de 170 mensagens por segundo, por cálculo; cadeia de implantação (Quadro 24)
- **Depois:** Arquitetura de referência (4.10), dimensionada por cálculo; teste de carga em que o serviço de decisão não acompanhou o ritmo das publicações (5.6); cadeia de implantação (Quadro 24)

### 1.5.1 [312] (37)

- **Antes:** a partir de dados urbanos emulados no formato que a plataforma municipal de monitoramento já é obrigada a produzir, comanda
- **Depois:** a partir de dados urbanos emulados, derivados do descritor que a plataforma municipal de monitoramento já é obrigada a produzir, no formato especificado neste trabalho, comanda

### 2.7 [404] (62)

- **Antes:** cada regra terá origem declarada — prescrição normativa ou critério de projeto dos autores.
- **Depois:** cada regra terá origem declarada — prescrição normativa, literatura de previsão de demanda ou critério de projeto dos autores.

### 2.7 [405] (18)

- **Antes:** a taxa de variação do fluxo é garantida pela camada de verificação, e não pela continuidade da inferência
- **Depois:** a taxa de variação do fluxo é garantida pela rampa que o nó executa com os parâmetros enviados pela camada de verificação, e não pela continuidade da inferência

### 2.7 [405] (15)

- **Antes:** é confrontada com essa alternativa em 4.7 e em 5.9,
- **Depois:** é confrontada com essa alternativa em 5.9 e em 6.2.4,

### 3.2 [438] (14)

- **Antes:** adotada em 4.6 (3.6).
- **Depois:** adotada em 3.3 (3.6).

### 3.2.1 [446] (19)

- **Antes:** e empregado na demonstração do painel e, no caso de teste CT20, como segundo ponto de luz, sem compor nenhum resultado numérico;
- **Depois:** e empregado na demonstração do painel e nos casos de teste CT20, como segundo ponto de luz, CT31, como pontos de luz do teste de carga, e CT33, nas decisões reexecutadas, sem compor nenhum resultado de iluminação, de energia ou de previsão;

### Quadro 4 (19, 67)

- **Antes:** linha da demonstração sem o CT31 e o CT33; sem linha das publicações dos ensaios
- **Depois:** demonstração com CT20, CT31 e CT33; linha nova: Publicações dos ensaios e do teste de carga (CT17, CT21 a CT26 e CT31) | Sintético; de emulação | Latência, campanha de falhas e teste de carga | 5.5, 5.6 e 5.11

### 3.2.4 [459] (G1-6)

- **Antes:** não é publicada (2.4 e 3.3). Avalia-se
- **Depois:** não é publicada (2.4 e 3.3). Não se formalizou pedido de acesso a esses dados à Prefeitura. Avalia-se

### 3.2.4 [460] (59)

- **Antes:** Da série de outra cidade transfere-se a estrutura, e não o patamar: a forma do ciclo diário e semanal e a dependência temporal entre blocos de 15 min, que o modelo aprende sobre o nível normalizado pelo percentil 99 de cada ponto (3.3).
- **Depois:** Da série de outra cidade aproveita-se a estrutura temporal, e não o patamar: o modelo aprende, sobre o nível normalizado pelo percentil 99 de cada ponto (3.3), a forma do ciclo diário e semanal e a dependência temporal entre blocos de 15 min da cidade de origem; se essa forma vale para uma via paulistana não foi verificado, como se expõe a seguir.

### 3.2.4 [461] (59)

- **Antes:** e o trabalho não supõe que coincidam com as de Zurique.
- **Depois:** e o trabalho não supõe que coincidam com as de Zurique. Também não foram comparados o tipo de via e o uso do solo em torno dos pontos de contagem com as ruas do recorte, a duração da noite, que muda com a latitude e a estação, nem os hábitos noturnos das duas cidades.

### 3.3 [465] (53, 68)

- **Antes:** (Stadt Zürich, 2026): a vantagem do modelo sobre a melhor referência simples aparece na resolução de 15 min e desaparece com os mesmos dados somados por hora (5.9, Tabela 6).
- **Depois:** (Stadt Zürich, 2026); o resultado, apresentado em 5.9 (Tabela 6), foi que a vantagem do modelo sobre a melhor referência simples aparece na resolução de 15 min e fica abaixo do critério fixado com os mesmos dados somados por hora.

### 3.3 [465] (59)

- **Antes:** A série mede o mesmo fenômeno que a classe P da ABNT NBR 5101 disciplina: a circulação de pedestres em via urbana.
- **Depois:** A série registra a circulação de pedestres em via urbana, fenômeno que a classe P da ABNT NBR 5101 disciplina, medida por passagem num ponto (3.2.4).

### 3.3 [469] (68)

- **Antes:** Numa conferência feita depois dos resultados, com os mesmos dados e o teto elevado a 5.000 árvores, a parada atuou na iteração 2.542, e o erro absoluto médio no ano de teste caiu 0,3 %, de 0,04164 para 0,04151, e o acerto da faixa à noite passou de 91,42 % para 91,44 %; o modelo em operação foi mantido.
- **Depois:** Uma conferência com teto maior, feita depois dos resultados, é relatada em 5.3.

### Quadro 5, estratégia de treinamento (68)

- **Antes:** melhor iteração 1.999 de 2.000 (teto atingido); com teto de 5.000, parada na iteração 2.542 e erro 0,3 % menor
- **Depois:** melhor iteração 1.999 de 2.000 (teto atingido; conferência com teto de 5.000 em 5.3)

### 3.5.1 [489] (27)

- **Antes:** antes de expor os procedimentos das três subseções seguintes,
- **Depois:** antes de expor os procedimentos desta e das duas subseções seguintes,

### 3.5.2 [506] (G1-4)

- **Antes:** os dois são centralizados na largura da parede e alinhados entre si, de modo que o conjunto do segmento com o difusor cobre aproximadamente a altura do sensor.
- **Depois:** os dois são centralizados na largura da parede, e o conjunto do segmento com o difusor cobre aproximadamente a altura do sensor.

### Quadro 9, posicionamento do sensor (G1-4)

- **Antes:** centralizado, alinhado com o segmento e voltado para ele,
- **Depois:** centralizado e voltado para o segmento,

### 3.6 [536] (44)

- **Antes:** Os limiares de 0,02 no déficit e de 0,1 na subida são critérios dos autores.
- **Depois:** Os limiares de 0,02 no déficit e de 0,1 na subida são critérios dos autores; o déficit é reportado também na parcela de 2 lux ou mais, 0,2 do pleno na classe P3, limiar fixado em protocolo antes das execuções.

### 3.8 [548] (51)

- **Antes:** A projeção é legítima pela propriedade
- **Depois:** A transposição para a luminária de referência é legítima pela propriedade

### 3.8 [561] (51)

- **Antes:** os menores valores absolutos de economia
- **Depois:** os menores valores absolutos de redução estimada

### 3.8 [562] (56)

- **Antes:** e o mecanismo proposto, com a inferência nebulosa e a previsão (Tabela 4).
- **Depois:** e o mecanismo proposto, com a inferência nebulosa e a previsão (Tabela 4); a tabela usa a mesma base de regras e a mesma previsão do mecanismo proposto, e a comparação isola só a pertinência parcial.

### Quadro 11 (50)

- **Antes:** Fundamentada na bancada; adotada na referência
- **Depois:** Coerente com a calibração na bancada, sem medição da potência; adotada na referência

### Quadro 12, RF04 (18)

- **Antes:** Confrontar o nível pretendido com as restrições rígidas da ABNT NBR 5101 e corrigi-lo quando necessário
- **Depois:** Confrontar o nível pretendido com o piso da ABNT NBR 5101, corrigi-lo quando necessário e enviar ao nó a taxa máxima de decréscimo

### Quadro 14, RNF01 (48)

- **Antes:** Nenhum comando emitido pode resultar em iluminância inferior ao piso da classe atribuída ao ponto de luz
- **Depois:** Nenhum comando emitido pode levar o nível do ponto de luz abaixo da fração do fluxo pleno correspondente ao piso da classe atribuída

### 4.2.2 [645] (57)

- **Antes:** É o componente que emula a plataforma municipal e a única parte da arquitetura que não corresponde a sistema existente, condição registrada entre as limitações.
- **Depois:** É o componente que emula a plataforma municipal: ocupa o lugar de um sistema municipal existente, condição registrada entre as limitações.

### 4.2.2 [650] (28)

- **Antes:** distinta dela (4.2.2) —
- **Depois:** distinta dela —

### Quadro 22, volumes (20)

- **Antes:** Sintéticos, na suíte e na avaliação; simulados, na demonstração
- **Depois:** Sintéticos, na suíte; de outra localidade (Zurique) e sintéticos, na avaliação dos componentes; simulados, na demonstração

### Quadro 22, demais pontos (19)

- **Antes:** Nós em software, apenas para demonstração; não entram em resultado
- **Depois:** Nós em software, para a demonstração e para os casos CT20 e CT31; não entram em resultado de iluminação nem de energia

### 4.5 [761] (G1-8)

- **Antes:** a até 25 m de sua posição, distância medida no sistema de coordenadas plano da base cartográfica.
- **Depois:** a até 25 m de sua posição, distância medida no sistema de coordenadas plano da base cartográfica; o raio é critério dos autores, escolhido para que o poste de esquina se associe aos trechos que ilumina, e a sensibilidade dos resultados a ele não foi avaliada.

### 4.7 [772] (G1-7)

- **Antes:** no período noturno, em que o sistema decide, 56 % dos blocos do treino ficam na faixa baixa.
- **Depois:** no período noturno, das 18 h às 6 h, em que o sistema decide, 56 % dos blocos do treino ficam na faixa baixa.

### 4.7 [774] (69)

- **Antes:** Na versão que primeiro adotou os tercis de Zurique, a rampa ficou com valor fixo de 0,05, herdado da série anterior, e o volume de via vazia passou a cair dentro dela; a regra foi restabelecida depois de observado esse efeito, e a ordem é declarada.
- **Depois:** Com os tercis de Zurique, uma versão intermediária da base usou meia largura fixa de 0,05, herdada da série anterior, que punha o volume de via vazia dentro da rampa; a base vigente retoma a regra de um quarto da faixa mais estreita.

### 4.7 [775] (63)

- **Antes:** condicionada à movimentação observada baixa e à ausência de ocorrência.
- **Depois:** condicionada à movimentação observada baixa e à ausência de ocorrência; os conjuntos de madrugada e de pré-amanhecer são definidos, mas não figuram em regra da base vigente.

### 4.7 [780] (62)

- **Antes:** tem duas origens: as prescrições da ABNT NBR 5101 quanto aos casos em que a atenuação é vedada ou limitada, e critérios de projeto dos autores.
- **Depois:** tem três origens: as prescrições da ABNT NBR 5101 quanto aos casos em que a atenuação é vedada ou limitada, a literatura de previsão de demanda e critérios de projeto dos autores.

### 4.7 [781] (63)

- **Antes:**  A faixa horária é medida em horas desde as 18 h e dividida em início da noite, madrugada e pré-amanhecer.
- **Depois:** 

### Quadro 29 (62)

- **Antes:** na norma, na literatura ou no domínio
- **Depois:** na norma, na literatura ou em critério dos autores

### 4.8 [801] (21)

- **Antes:** 99,8 % delas sintéticas,
- **Depois:** 99,8 % delas simuladas,

### 4.9 [808] (49)

- **Antes:** e que a conformidade normativa pode ser comprovada decisão a decisão.
- **Depois:** e que a conformidade com o piso pode ser comprovada decisão a decisão pelo registro; a da taxa, aplicada pelo nó, é comprovada pela regra de cálculo comum ao serviço e ao nó e, na bancada, pela saída da porta serial.

### 4.9.1 [811] (70)

- **Antes:** O Quadro 31 discrimina as entidades do banco de dados e a função de cada uma no sistema.
- **Depois:** O Quadro 31 discrimina as entidades do banco de dados e a função de cada uma no sistema. As entidades são nomeadas pelo nome da tabela que as implementa, para rastreabilidade com o esquema.

### Quadro 31, ponto_de_luz (19)

- **Antes:** outros 33 postes do recorte, marcados como simulados, que não entram em resultado
- **Depois:** outros 33 postes do recorte, marcados como simulados, que não entram em resultado de iluminação nem de energia

### 5 [856] (19)

- **Antes:** Nenhum resultado se apoia nos dados simulados da demonstração.
- **Depois:** Nenhum resultado de iluminação, de energia ou de previsão se apoia nos dados simulados da demonstração; eles entram só nos casos CT20, CT31 e CT33, que verificam o funcionamento do sistema.

### 5.1 [860] (26)

- **Antes:** as três repetições do pleno deram a mesma leitura, e as do piso diferiram em 0,73 %.
- **Depois:** as três repetições do pleno deram a mesma leitura, e as do piso diferiram em 0,73 %. Em todas as calibrações, a iluminância cresceu monotonamente com o ciclo de trabalho nos 33 degraus das três séries.

### 5.1 [861] (G1-3)

- **Antes:** Depois da sessão adotada, a calibração da caixa atual foi refeita três vezes, e a Tabela 1 reúne as cinco calibrações e as conferências feitas com cada uma. Das doze conferências, seis foram aprovadas, com razão entre a iluminância medida e a esperada de 0,981 a 1,027, e seis reprovadas, com razões de 0,18 a 1,40, uma em 10 de outubro e cinco em 22 de novembro de 2026.
- **Depois:** Depois da sessão adotada, a calibração da caixa atual foi refeita quatro vezes, e a Tabela 1 reúne as seis calibrações e as conferências feitas com cada uma. Das quinze conferências, sete foram aprovadas, com razão entre a iluminância medida e a esperada de 0,981 a 1,027, e oito reprovadas, com razões de 0,18 a 1,40, uma em 10 de outubro, cinco em 22 de novembro e duas em 6 de dezembro de 2026. A conferência da sessão adotada para os casos CT15 a CT20 foi feita depois deles, na tarde de 10 de outubro.

### 5.1 [861] (G1-3)

- **Antes:** A calibração vigente desde 22 de novembro, usada
- **Depois:** A calibração de 22 de novembro, usada

### 5.1 [861] (G1-3)

- **Antes:** contra 19,85 lux na calibração: o arranjo não se deslocou nesse intervalo.
- **Depois:** contra 19,85 lux na calibração; na tarde do mesmo dia, antes do ensaio do diagnóstico (5.5), duas conferências foram reprovadas e a calibração foi refeita.

### Tabela 1 (G1-3)

- **Antes:** 124: 3 aprovadas (0,981 a 1,000); sem a calibração 130
- **Depois:** 124: 3 aprovadas (0,981 a 1,000); 2 reprovadas (0,95 a 0,96); linha nova: 130 (06/12/2026) | Atual | 1,90 | 53,5; 27,5 | 1,92 | 1 aprovada (0,996 a 1,009)

### Tabela 1, fonte (67)

- **Antes:** Fonte: Elaborado pelos autores (2026), com os registros das sessões de calibração e de conferência.
- **Depois:** Fonte: Elaborado pelos autores (2026), com dados coletados pelo protótipo (registros das sessões de calibração e de conferência).

### 5.1 [866] (G1-3)

- **Antes:** para a calibração vigente.
- **Depois:** para a calibração de 22 de novembro de 2026, usada na campanha de 5 de dezembro.

### 5.1 [866] (G1-3)

- **Antes:** Nas cinco calibrações,
- **Depois:** Nas seis calibrações,

### 5.1 [866] (G1-3)

- **Antes:** entre 1,9 % e 2,4 % no piso
- **Depois:** entre 1,9 % e 2,5 % no piso

### Tabela 2, título (G1-3)

- **Antes:** Incerteza das leituras de iluminância na calibração vigente
- **Depois:** Incerteza das leituras de iluminância na calibração de 22 de novembro de 2026, usada na campanha de 5 de dezembro

### Tabela 2, fonte (67)

- **Antes:** com os registros da calibração de 22 de novembro de 2026 e a ficha técnica do sensor
- **Depois:** com dados coletados pelo protótipo (registros da calibração de 22 de novembro de 2026) e a ficha técnica do sensor

### 5.2 [871] (70)

- **Antes:** Recortou-se do GeoSampa um quarteirão do Jardim Helena, na zona leste, com 16 trechos e 36 postes.
- **Depois:** Extraiu-se do GeoSampa um recorte de cerca de 210 m por 210 m do Jardim Helena, na zona leste, com 16 trechos e 36 registros de postes.

### 5.2 [871] (16)

- **Antes:** de 30 m a 100 m,
- **Depois:** de 25 m a 178 m, metade com menos de 70 m,

### Quadro 34, limitações (8, 16, 70)

- **Antes:** Raio definido pelos autores; recorte de um único quarteirão; segmentos curtos, de 30 m a 100 m,
- **Depois:** Raio definido pelos autores, sem avaliação da sensibilidade a ele; um único recorte, de cerca de 210 m por 210 m; segmentos curtos, de 25 m a 178 m, metade com menos de 70 m,

### Quadro 34, datas (67)

- **Antes:** carga dos postes no cadastro em 14/07/2026, conforme a data registrada no próprio cadastro
- **Depois:** carga dos postes no cadastro em 14/07/2026, conforme a data registrada no próprio cadastro; a camada de trechos não informa data de atualização

### 5.3 [878] (64)

- **Antes:** O modelo supera as três referências, com erro absoluto médio 40 % menor que o da média sazonal, e menor em todos os 12 pontos.
- **Depois:** O modelo supera as três referências, com erro absoluto médio 40 % menor que o da média sazonal, e menor em todos os 12 pontos. À noite, o erro absoluto médio do modelo foi de 0,023, contra 0,036 da semana anterior, 0,039 da média sazonal e 0,047 da persistência.

### 5.3 [879] (58)

- **Antes:** 87,2 % do mesmo horário na semana anterior e 84,3 % da média sazonal.
- **Depois:** 87,2 % do mesmo horário na semana anterior e 84,3 % da média sazonal: no acerto da faixa, que é o que as regras leem, o modelo e a floresta aleatória são equivalentes.

### 5.3 [879] (68)

- **Antes:** O treino levou 118 s, contra 63 s da floresta aleatória.
- **Depois:** O treino levou 118 s, contra 63 s da floresta aleatória. Como a melhor iteração ficou junto ao teto de 2.000 árvores (3.3), uma conferência feita depois dos resultados, com os mesmos dados e o teto elevado a 5.000, levou a parada a atuar na iteração 2.542: o erro absoluto médio no ano de teste caiu 0,3 %, de 0,04164 para 0,04151, e o acerto da faixa à noite passou de 91,42 % para 91,44 %; o modelo em operação foi mantido.

### 5.3 [882] (G1-7)

- **Antes:** A faixa baixa passou de 62,35 % para 68,31 % dos blocos,
- **Depois:** A faixa baixa passou de 62,35 % para 68,31 % dos blocos noturnos do ano de teste, contra 56 % no treino (4.7),

### 5.6 [892] (69)

- **Antes:** Uma primeira reexecução no mesmo dia acusou quatro falhas, devidas ao isolamento dos testes, e não ao sistema; corrigido o isolamento, todos foram aprovados.
- **Depois:** A execução reportada é a última do dia; nas anteriores, quatro testes falharam por falta de isolamento entre eles, e não por defeito do sistema.

### 5.6 [897] (69)

- **Antes:** quando a conferência mostrou que a forma de verificação do RNF04 e do RNF05 no Quadro 14 nunca tinha sido executada como escrita.
- **Depois:** para executar a forma de verificação do RNF04 e do RNF05 prevista no Quadro 14.

### 5.6 [898] (69)

- **Antes:** A apuração foi refeita sobre o registro, depois de corrigido um erro na conta do critério de zero violações, sem nova execução e sem mudança do critério.
- **Depois:** O critério de zero violações foi apurado sobre o registro da execução, com a conta corrigida depois de um erro, sem nova execução e sem mudança do critério.

### 5.8 [920] (50)

- **Antes:** A proporcionalidade entre luz e ciclo de trabalho adotada em 3.8 é sustentada na bancada pela calibração:
- **Depois:** A proporcionalidade entre luz e ciclo de trabalho adotada em 3.8 é coerente, na bancada, com a calibração:

### 5.8 [920] (50)

- **Antes:** correspondem a 15,2 e a 14,7 lux por unidade de ciclo, diferença de 3,5 %.
- **Depois:** correspondem a 15,2 e a 14,7 lux por unidade de ciclo, diferença de 3,5 %; a proporcionalidade entre ciclo e potência decorre da modulação e não foi medida.

### Tabela 4, linha da tabela em degraus (56)

- **Antes:** Adaptativo, com tabela em degraus e previsão
- **Depois:** Adaptativo, com a mesma base em tabela de degraus e a mesma previsão

### 5.9 [931] (25)

- **Antes:** com 0,776 contra 0,733.
- **Depois:** com 0,776 contra 0,733 do modelo retreinado na conferência (0,728 na Tabela 6).

### 5.11 [941] (G1-5)

- **Antes:** a seguinte, já com os três trechos nulos, é a rastreada.
- **Depois:** a seguinte, já com os três trechos nulos, é a rastreada. O serviço tratou as três publicações em sequência, cada uma com a decisão de todos os pontos de luz associados ao trecho, e a rastreada foi gravada 1,5 s depois da primeira publicação; por isso a telemetria chegou 2,6 s depois da gravação do evento, acima do intervalo de 5.5, medido com um evento por repetição.

### 5.11 [941] (61)

- **Antes:** O ensaio foi feito à tarde, quando o relógio do serviço trata o horário como início da noite, e
- **Depois:** O ensaio foi feito à tarde, quando o relógio do serviço trata o horário como início da noite — de dia, a faixa horária é levada ao extremo mais próximo do período noturno (4.7), e em campo a luminária estaria apagada —, e

### 5.11 [941] (61)

- **Antes:** e por isso é comparada ao nível então aplicado, o pleno;
- **Depois:** e por isso é comparada ao nível então aplicado, o pleno: na descida, ela confirma o recebimento do comando e o ponto de partida, e o ponto em que a rampa termina fica registrado na telemetria do comando seguinte, como estado anterior (5.6);

### Quadro 38, determinação do nível (18)

- **Antes:** a camada de verificação, com piso de 0,5 e taxa de 0,1 por minuto, não corrigiu;
- **Depois:** a camada de verificação, com piso de 0,5, não corrigiu, e a taxa de 0,1 por minuto seguiu com o comando;

### Quadro 38, medição (61)

- **Antes:** razão de 0,985 ao esperado, dentro da tolerância de 3,4 %
- **Depois:** razão de 0,985 ao esperado, dentro da tolerância de 3,4 %; o fim da rampa fica registrado, como estado anterior, na telemetria do comando seguinte (5.6)

### Quadro 38, fonte (67)

- **Antes:** Fonte: Elaborado pelos autores (2026), com os registros da campanha de 5 de dezembro de 2026.
- **Depois:** Fonte: Elaborado pelos autores (2026), com dados coletados pelo protótipo e dados de emulação (registros da campanha de 5 de dezembro de 2026).

### Quadro 39, fonte (67)

- **Antes:** Fonte: Elaborado pelos autores (2026), com os registros da campanha de 5 de dezembro de 2026 e da sessão de 10 de outubro de 2026.
- **Depois:** Fonte: Elaborado pelos autores (2026), com dados coletados pelo protótipo e dados de emulação (registros da campanha de 5 de dezembro de 2026 e da sessão de 10 de outubro de 2026).

### Quadro 41, RF04 (18)

- **Antes:** Camada de verificação: piso e taxa lidos da tabela de classes
- **Depois:** Camada de verificação: piso lido da tabela de classes; taxa enviada ao nó

### Quadro 41, RNF01 (48)

- **Antes:** Zero violações de piso em 667.200 passos (5.4)
- **Depois:** Nenhum nível emitido abaixo do piso, em fração do fluxo pleno, em 667.200 passos (5.4)

### Quadro 41, RNF03 (G1-5)

- **Antes:** Latência de 1,03 s a 1,47 s nas trinta repetições, contra 180 s (5.5)
- **Depois:** Latência de 1,03 s a 1,47 s nas trinta repetições, com um evento por vez, contra 180 s (5.5)

### Quadro 41, RI02 (G1-5)

- **Antes:** Latência máxima de 1,47 s, contra 180 s (5.5)
- **Depois:** Latência máxima de 1,47 s nas trinta repetições, com um evento por vez, contra 180 s (5.5)

### 6.1 [969] (17)

- **Antes:** de 27,9 % com a previsão e de 23,3 % no modo reativo (5.9):
- **Depois:** de 27,9 % com a previsão e de 23,3 % no modo reativo (5.9), e na suíte de cenários, de 47,2 % e 40,4 %, apurados depois, sobre os registros (Apêndice B):

### 6.1 [969] (46)

- **Antes:** e reduz a luz perdida quando a contagem falha no início da noite.
- **Depois:** e reduz ligeiramente a luz perdida quando a contagem falha no início da noite (0,318 contra 0,343 do pleno, em pares sintéticos).

### 6.2.1 [973] (43)

- **Antes:** o regime adaptativo consome 78,6 % do horário fixo.
- **Depois:** o regime adaptativo consome 78,6 % do horário fixo e fica mais tempo ligeiramente abaixo do nível pedido, 195 min contra 87 min, sempre a menos de 2 lux, enquanto 85 dos 87 min do horário fixo ficam 2 lux ou mais abaixo.

### Quadro 42, Pasolini (24)

- **Antes:** iguala a inferência nebulosa em segurança, aderência e energia (5.9)
- **Depois:** iguala a inferência nebulosa em segurança e energia, com aderência equivalente (5.9)

### 6.2.2 [980] (22)

- **Antes:** a decisão foi comandada por dado que o município já produz, e não por sensoriamento próprio a implantar.
- **Depois:** a decisão foi comandada por dado emulado, derivado do descritor que a plataforma municipal já é obrigada a produzir, e não por sensoriamento próprio a implantar.

### 6.2.3 [982] (46, 55)

- **Antes:** Considera-se causa comprovada experimentalmente aquela cujo fator foi isolado, por comparação controlada, em que as mesmas entradas são processadas com um único componente trocado, ou por decorrer da construção do sistema e ter sido conferida em todos os passos registrados.
- **Depois:** Considera-se causa comprovada aquela cujo fator foi isolado por comparação controlada, em que as mesmas entradas são processadas com um único componente trocado, ou, quando decorre da construção do sistema, conferida em todos os passos registrados.

### 6.2.3 [982] (46)

- **Antes:** indica o que isolaria cada fator ainda não isolado.
- **Depois:** indica o que falta verificar em cada um.

### Quadro 43, cabeçalho (46)

- **Antes:** O que a isolaria
- **Depois:** O que falta verificar

### Quadro 43, aderência (24)

- **Antes:** com a mesma base operada como tabela, a aderência é a mesma (Tabela 4)
- **Depois:** com a mesma base operada como tabela, a aderência é equivalente, 98,2 % com a inferência nebulosa e 100 % com a tabela (Tabela 4)

### 6.2.4 [989] (45)

- **Antes:** Não apresentou: reduziu a variação total e os saltos bruscos, e inverteu o sentido mais vezes (5.9).
- **Depois:** Não apresentou: reduziu a variação total, de 19,6 para 17,4, e os saltos bruscos só de 44 para 43, e inverteu o sentido mais vezes (5.9); nas noites reais, teve mais variação total e mais inversões que a tabela.

### 6.2.4 [989] (45)

- **Antes:** com efeito medido na suavidade da resposta,
- **Depois:** com efeito medido só na suavidade da resposta nos cenários de ruído,

### 6.2.4 [990] (53)

- **Antes:** e sua vantagem sobre as referências simples desaparece com a série horária (Tabela 6).
- **Depois:** e sua vantagem sobre as referências simples fica abaixo do critério fixado com a série horária (Tabela 6).

### 6.3 [1007] (29)

- **Antes:** que o ensaio de 5.1 indica ser de cerca de catorze minutos;
- **Depois:** que o ensaio de estabilização da caixa atual indica ser de cerca de catorze minutos (5.1);

### 6.3 [1014] (51)

- **Antes:** A projeção para o parque adota luminária de referência derivada dos parâmetros contratuais,
- **Depois:** A estimativa em luminária de referência emprega luminária derivada dos parâmetros contratuais,

### 6.3 [1022] (23)

- **Antes:** O pior caso é luz a mais, porque
- **Depois:** O pior caso é a atenuação indevida até a classe mínima, ou o encerramento indevido de uma ocorrência, sempre limitados pelo piso, porque

### 6.3 [1022] (G1-1)

- **Antes:** e é revogada após a apresentação do trabalho.
- **Depois:** e é revogada após a apresentação do trabalho. Para a demonstração ao vivo, o painel dispõe de um modo de teste, a ser desligado após a avaliação, em que o comando leva o nó ao alvo sem a rampa; o piso continua imposto, e nenhuma decisão desse modo compõe os resultados do Capítulo 5.

### 6.3 [1033] (G1-2)

- **Antes:** Gravar com a decisão o identificador da versão do código resolveria o caso e não foi implementado.
- **Depois:** Gravar com a decisão o identificador da versão do código resolveria o caso e não foi implementado. Até 5 de dezembro de 2026, a entrada da decisão era gravada com quatro casas decimais, e a reexecução dessas decisões pode diferir da gravada em 0,001 no nível; a reconstituição exata vale para as decisões gravadas depois que a entrada passou a ter precisão total (5.6).

### 6.3 [1034] (53)

- **Antes:** aparece em 15 min e desaparece quando a série é somada por hora (5.9, Tabela 6);
- **Depois:** aparece em 15 min e fica abaixo do critério fixado quando a série é somada por hora (5.9, Tabela 6);

### 6.3 [1036] (45)

- **Antes:** O que se mediu a seu favor foi a forma da resposta junto às fronteiras, com menor variação total e menos saltos, ao lado de mais inversões de pequena amplitude, cujo efeito sobre a percepção não foi avaliado.
- **Depois:** O que se mediu a seu favor, só nos cenários de ruído em torno das fronteiras, foi menor variação total, 17,4 contra 19,6, e um salto brusco a menos, 43 contra 44, ao lado de mais inversões de pequena amplitude, cujo efeito sobre a percepção não foi avaliado; nas noites reais, teve mais variação total e mais inversões que a tabela (Tabela 5).

### 6.3 [1038] (44, 47)

- **Antes:** e em pares sintéticos de falha de contagem. O déficit em relação ao nível pedido adota o critério dos tercis, que é dos autores.
- **Depois:** e em pares sintéticos de falha de contagem. As comparações nessas noites e nesses pares não têm intervalo de confiança nem teste de significância, e diferenças pequenas entre eles não permitem afirmar efeito. O déficit em relação ao nível pedido adota o critério dos tercis, que é dos autores; o nível pedido é definido pelas mesmas classes que as regras empregam, e o déficit mede, por isso, a distância ao critério do próprio sistema adaptativo, e não a um padrão externo.

### 6.4 [1044] (43, 52)

- **Antes:** apareceu em todas as avaliações — 24,3 % na suíte de cenários, 37,6 % nas noites reais e 24,1 % na descida registrada em bancada —, sem violação da norma e sem deixar a via 2 lux ou mais abaixo do nível que a situação pede.
- **Depois:** apareceu nas duas avaliações — 24,3 % na suíte de cenários e 37,6 % nas noites reais —, sem violação do piso nem da taxa e sem deixar a via 2 lux ou mais abaixo do nível que a situação pede; nas noites reais, o regime adaptativo ficou mais tempo ligeiramente abaixo desse nível que o horário fixo.

### 7.2 [1052] (54)

- **Antes:** A resposta é afirmativa nas condições a que a pergunta se restringe, com uma qualificação:
- **Depois:** A resposta é afirmativa quanto à norma e à latência, e em parte quanto à coerência com o uso observado, nas condições a que a pergunta se restringe:

### 7.2 [1056] (G1-5, 70)

- **Antes:** P4 — A latência do percurso completo variou de 1,03 s a 1,47 s, com mediana de 1,25 s, contra o prazo de 180 s (5.5).
- **Depois:** P4 — Nas trinta repetições, com um evento por vez, a latência do percurso completo variou de 1,03 s a 1,47 s, com mediana de 1,25 s, contra o prazo de 180 s do RNF03, tirado do Caderno de Encargos (4.1; 5.5).

### 7.3 [1058] (70)

- **Antes:** O objetivo geral (1.5.1) foi atingido na prova de conceito,
- **Depois:** O objetivo geral (1.5.1) foi integralmente atendido no escopo da prova de conceito,

### 7.3 [1058] (37)

- **Antes:** dados urbanos emulados no formato que a plataforma de monitoramento já é obrigada a produzir foram convertidos,
- **Depois:** dados urbanos emulados, derivados do descritor que a plataforma de monitoramento já é obrigada a produzir, no formato especificado neste trabalho, foram convertidos,

### Quadro 44 c) (12)

- **Antes:** 16 trechos e 35 postes associados;
- **Depois:** 16 trechos e 34 dos 35 postes associados;

### Quadro 44 f) (13)

- **Antes:** cada falha provocada uma vez;
- **Depois:** cada falha com uma execução reportada;

### Quadro 44 g) (18)

- **Antes:** piso e taxa lidos da tabela de classes pela camada de verificação (4.7 e 5.10)
- **Depois:** piso lido da tabela de classes pela camada de verificação e taxa enviada ao nó (4.7 e 5.10)

### Quadro 44 h) (G1-5)

- **Antes:** Latência de 1,03 s a 1,47 s, com mediana de 1,25 s, contra o prazo de 180 s
- **Depois:** Latência de 1,03 s a 1,47 s nas trinta repetições, com um evento por vez, e mediana de 1,25 s, contra o prazo de 180 s

### Quadro 44 i) (70)

- **Antes:** Tolerância de 3,4 % pela resolução do sensor sobre o piso
- **Depois:** Tolerância de 3,4 %, derivada do instrumento, que na sessão adotada é dada pela resolução do sensor sobre o piso (4.4.2)

### 7.4 [1064] (53)

- **Antes:** a previsão superou as referências simples, mas
- **Depois:** a previsão superou as referências simples com a série de 15 min, mas

### Quadro 45, H1 (71)

- **Antes:** contra 58,0 % do fluxo pleno e 72,2 % do horário fixo. A sustentação é parcial
- **Depois:** contra 58,0 % do fluxo pleno e 72,2 % do horário fixo; o critério comparativo foi explicitado depois da execução (3.7). A sustentação é parcial

### Quadro 45, H2 (42)

- **Antes:** e não depende dos dados nem da técnica de decisão
- **Depois:** e não depende dos dados nem da técnica de decisão. Os limites verificados são os de dimerização, piso e taxa; a iluminância média e a uniformidade dependem da instalação (RI01), e a aplicação da taxa pelo controlador de campo é condição de implantação

### Quadro 45, H3 (17)

- **Antes:** foi de 27,9 % com a previsão e de 23,3 % no modo reativo. A hipótese
- **Depois:** foi de 27,9 % com a previsão e de 23,3 % no modo reativo; na suíte de cenários, de 47,2 % e 40,4 %, apurados depois, sobre os registros (Apêndice B). A hipótese

### 7.5 [1070] (42)

- **Antes:** e sim da posição da verificação no caminho do comando; ainda assim,
- **Depois:** e sim da posição da verificação no caminho do comando; os limites que ela cobre são os de dimerização, piso e taxa, e não a iluminância média e a uniformidade, que dependem da instalação (RI01); ainda assim,

### 7.6 [1072] (18)

- **Antes:** nenhuma violação do piso ou da taxa em 667.200 passos verificados, por construção, com a verificação no caminho do comando (5.4).
- **Depois:** nenhuma violação do piso ou da taxa em 667.200 passos verificados, por construção, com a verificação do piso no caminho do comando e a taxa aplicada pelo nó a cada passo da rampa (5.4).

### 7.6 [1072] (G1-5)

- **Antes:** com latência de 1,03 s a 1,47 s, com o nó
- **Depois:** com latência de 1,03 s a 1,47 s nas trinta repetições, com um evento por vez, com o nó

### 7.6 [1072] (43)

- **Antes:** em 343 min da suíte e em 85 min das noites reais; o sistema adaptativo, em nenhum (5.9).
- **Depois:** em 343 min da suíte e em 85 min das noites reais; o sistema adaptativo, em nenhum, embora nas noites reais tenha ficado ligeiramente abaixo dele por mais tempo, 195 min contra 87 min, sempre a menos de 2 lux (5.9).

### 7.7 [1074] (22)

- **Antes:** a camada de decisão que consome o dado de uma plataforma urbana concebida para outra finalidade,
- **Depois:** a camada de decisão que consome dado no formato especificado para uma plataforma urbana concebida para outra finalidade, aqui emulada,

### 7.7 [1074] (11)

- **Antes:** a previsão e a pertinência parcial mostraram-se substituíveis por alternativas mais simples,
- **Depois:** a pertinência parcial mostrou-se substituível por tabela, a previsão só se distinguiu das referências simples com série de 15 min,

### 7.10 [1080] (60)

- **Antes:** O diagnóstico usa sensor de iluminância, que o ponto de luz de campo não tem.
- **Depois:** O diagnóstico usa sensor de iluminância, que o ponto de luz de campo não tem. O firmware, a tabela de calibração e o certificado da autoridade certificadora são gravados no nó por acesso físico; atualização remota, troca e revogação de credenciais e provisionamento em escala não foram implementados nem avaliados.

### 7.11 [1082] (65)

- **Antes:** em trechos autorizados, com grupo de controle (7.12).
- **Depois:** em trechos autorizados, com trechos de comparação operados no regime vigente (7.12).

### 7.12 [1084] (70)

- **Antes:** acesso autorizado às plataformas, integração, ampliação
- **Depois:** acesso autorizado às plataformas, integração e ajuste contratual, ampliação

### 7.12 [1098] (65)

- **Antes:** com grupo de controle operado no regime vigente,
- **Depois:** com trechos de comparação operados no regime vigente,

### Apêndice B [1231] (70)

- **Antes:** o banco de dados e o broker iniciados
- **Depois:** o banco de dados e o intermediário de mensagens iniciados

### Quadro 47, incerteza (G1-3)

- **Antes:** aquecimento_20261206_010823.csv e incerteza_20261206_013834.json.
- **Depois:** aquecimento_20261206_010823.csv e incerteza_20261207_191617.json.

### Quadro 47, conferência da H3 (17)

- **Antes:** 5.4, 6.2.3 e 6.2.4 — conferência da H3
- **Depois:** 5.4, 6.1, 6.2.3, 6.2.4 e 7.5 — conferência da H3

### Quadro 49, R1 (62)

- **Antes:** Domínio: a ocorrência reportada
- **Depois:** Critério dos autores: a ocorrência reportada

### Quadro 49, R7 (62)

- **Antes:** Domínio: faixa horária como evidência
- **Depois:** Critério dos autores: faixa horária como evidência

### Apêndice H, Conjunto 4 (67)

- **Antes:** Repositório do trabalho, pasta Codigo/bancada/resultados (Apêndice B)
- **Depois:** Repositório público do trabalho (endereço no Apêndice B), pasta Codigo/bancada/resultados

### Apêndice H, Conjunto 5 (67)

- **Antes:** Cenários e envelopes fixados antes da execução; resultados no repositório público (Apêndice B)
- **Depois:** Executada em 09/10/2026, com cenários e envelopes fixados antes da execução; resultados no repositório público (Apêndice B)

### Apêndice H, Conjunto 6 (67)

- **Antes:** Protocolos fixados antes de cada execução (Quadro 47)
- **Depois:** Executados em 09/10/2026, com protocolos fixados antes de cada execução (Quadro 47)

### Apêndice H, Conjunto 7 (67)

- **Antes:** Geradas a cada execução, com semente fixa; execução de 18/10/2026
- **Depois:** Geradas a cada execução, com semente fixa; reexecução de 05/12/2026

### Apêndice H, Conjunto 8, critérios (19)

- **Antes:** Não se aplica: não há seleção, e nenhum resultado numérico se apoia nesses dados
- **Depois:** Não se aplica: não há seleção; nenhum resultado de iluminação, de energia ou de previsão se apoia nesses dados

### Apêndice H, Conjunto 8, finalidade (19)

- **Antes:** segundo ponto de luz do caso CT20 (5.6)
- **Depois:** segundo ponto de luz do caso CT20, pontos de luz do teste de carga (CT31) e decisões reexecutadas no CT33 (5.6)

### Apêndice H, Conjunto 8, limitações (19)

- **Antes:** Dados inventados: nenhum resultado numérico se apoia neles, e a iluminância
- **Depois:** Dados inventados: entram só nos casos CT20, CT31 e CT33, que verificam o funcionamento do sistema, e a iluminância

### Apêndice H, Quadro 50 (67)

- **Antes:** sem conjunto das publicações dos ensaios e do teste de carga
- **Depois:** Conjunto 10 – Publicações dos ensaios e do teste de carga (CT17, CT21 a CT26 e CT31), sintético e de emulação

### Quadro 43, conferências (G1-3)

- **Antes:** Seis das doze conferências de bancada reprovadas (5.1)
- **Depois:** Oito das quinze conferências de bancada reprovadas (5.1)

### 4.4 [736] (66)

- **Antes:** O controle coordenado de múltiplas luminárias é registrado
- **Depois:** O controle coordenado entre pontos de luz vizinhos é registrado

### 7.12 [1091] (66)

- **Antes:** Estender a avaliação ao controle coordenado de múltiplas luminárias em rede (4.4 e 6.3).
- **Depois:** Estender a avaliação ao controle coordenado entre pontos de luz vizinhos, em rede (4.4 e 6.3).

### 7.6 [1072] (52)

- **Antes:** com redução estimada do consumo ante o fluxo pleno em todas as avaliações (5.7 a 5.9).
- **Depois:** com redução estimada do consumo ante o fluxo pleno na suíte e nas noites reais (5.7 a 5.9).

### 6.2.4 [990] (18)

- **Antes:** A camada de verificação sustenta o resultado mais robusto:
- **Depois:** A camada de verificação, com a rampa executada pelo nó, sustenta o resultado mais robusto:

### Resumo (uma página)

- **Antes:** São Paulo já dispõe de câmeras que observam o uso das vias e de luminárias cuja intensidade pode ser regulada remotamente, mas as duas infraestruturas não se comunicam. Este trabalho propõe e demonstra, como prova de conceito (PoC), para a iluminação de vias de pedestres, a camada que as ligaria, da plataforma de monitoramento à telegestão, com verificação normativa, arranjo não localizado na revisão bibliográfica: um serviço em nuvem recebe, por interface REST, o volume de pessoas e as ocorrências de cada trecho de via, estima a demanda da próxima hora com um modelo de reforço de gradiente (XGBoost), decide o nível de iluminação por inferência nebulosa do tipo Mamdani e submete cada decisão a uma camada de verificação que impõe o piso da ABNT NBR 5101 antes de qualquer comando e envia ao nó a taxa máxima de redução, que ele aplica a cada passo da rampa. O comando chega por MQTT a um nó de bancada com ESP32, que ajusta uma fita de LED e devolve a iluminância medida. Sem integração com os sistemas do município e com dados urbanos emulados, o sistema foi avaliado numa suíte de cenários sintéticos, em oito noites reais de contagem de pedestres de Zurique e na bancada, contra o fluxo pleno constante e a atenuação por horário fixo. Em 667.200 passos verificados não houve violação do piso nem da taxa de redução, e a latência entre o evento e a medição foi de 1,03 s a 1,47 s nas trinta repetições com um evento por vez. O consumo estimado do regime adaptativo foi 24,3 % menor que o do fluxo pleno na suíte e 37,6 % menor nas noites reais; ante a programação horária, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais. O regime adaptativo nunca deixou a via 2 lux ou mais abaixo do nível pedido pelo critério dos autores (déficit médio de 0,8 lux), o que a programação horária não assegurou. A previsão só superou referências simples com dados de 15 min, e a pertinência parcial mostrou-se substituível por tabela. Das três hipóteses, a da verificação normativa foi sustentada, a da coerência das decisões, parcialmente sustentada, e a da antecipação pela previsão não foi sustentada. Conclui-se, por análise documental, que a integração é compatível com o que os contratos vigentes já exigem; a viabilidade em campo depende de a plataforma publicar os dados na interface especificada e de a telegestão aceitar os comandos, e os resultados de bancada não se extrapolam ao parque.
- **Depois:** São Paulo já dispõe de câmeras que observam o uso das vias e de luminárias de intensidade regulável a distância, mas os dois sistemas não se comunicam. Este trabalho propõe e demonstra, em prova de conceito (PoC) para a iluminação de vias de pedestres, a camada que os ligaria, da plataforma de monitoramento à telegestão, com verificação normativa, arranjo não localizado na revisão bibliográfica: um serviço em nuvem recebe, por interface REST, o volume de pessoas e as ocorrências de cada trecho de via, prevê a demanda da próxima hora por reforço de gradiente (XGBoost), decide o nível por inferência nebulosa do tipo Mamdani e submete cada decisão a uma camada de verificação que impõe o piso da ABNT NBR 5101 antes de qualquer comando e envia ao nó a taxa máxima de redução, aplicada a cada passo da rampa. Por MQTT, um nó de bancada com ESP32 recebe o comando, ajusta uma fita de LED e devolve a iluminância medida. Sem integração com os sistemas do município e com dados urbanos emulados, o sistema foi avaliado numa suíte de cenários sintéticos, em oito noites reais de contagem de pedestres de Zurique e na bancada, contra o fluxo pleno constante e a atenuação por horário fixo. Em 667.200 passos verificados não houve violação do piso nem da taxa, e a latência entre o evento e a medição foi de 1,03 s a 1,47 s nas trinta repetições com um evento por vez. Ante o fluxo pleno, o consumo estimado do regime adaptativo foi 24,3 % menor na suíte e 37,6 % menor nas noites reais; ante a programação horária, 6,7 % maior e 21,4 % menor. Ele nunca deixou a via 2 lux ou mais abaixo do nível pedido pelo critério dos autores (déficit médio de 0,8 lux), o que a programação horária não assegurou. A previsão só superou referências simples com dados de 15 min, e a pertinência parcial mostrou-se substituível por tabela. Das hipóteses, a da verificação normativa foi sustentada; a da coerência das decisões, parcialmente; e a da antecipação pela previsão, não. Conclui-se, por análise documental, que a integração é compatível com as exigências dos contratos vigentes; a viabilidade em campo depende de a plataforma publicar os dados na interface especificada e de a telegestão aceitar os comandos, e os resultados de bancada não se extrapolam ao parque.

### Abstract (uma página)

- **Antes:** São Paulo already has cameras that observe how streets are used and streetlights whose intensity can be adjusted remotely, but the two infrastructures do not communicate. This work proposes and demonstrates, as a proof of concept (PoC), for pedestrian street lighting, the layer that would connect them, from the monitoring platform to the remote management system, with normative verification, an arrangement not found in the literature review: a cloud service receives, through a REST interface, the number of people and the incidents reported for each street segment, forecasts the demand for the next hour with a gradient boosting model (XGBoost), decides the lighting level through Mamdani fuzzy inference, and submits every decision to a verification layer that enforces the minimum level of the Brazilian standard ABNT NBR 5101 before any command is issued and sends the maximum dimming rate to the node, which applies it at every step of the ramp. The command reaches an ESP32 bench node over MQTT, which drives an LED strip and reports the measured illuminance. Without integration with the city's systems and with emulated urban data, the system was evaluated on a suite of synthetic scenarios, on eight real nights of pedestrian counts from Zurich and on the bench, against constant full output and fixed-schedule dimming. Across 667,200 verified steps there was no violation of the minimum level or of the dimming rate, and the latency from event to measurement ranged from 1.03 s to 1.47 s over thirty repetitions with one event at a time. The adaptive regime had an estimated consumption 24.3% lower than full output in the suite and 37.6% lower on real nights; compared with the fixed schedule, it was 6.7% higher in the suite and 21.4% lower on real nights. The adaptive regime never left the street 2 lux or more below the level requested by the authors' criterion (mean deficit of 0.8 lux), which the fixed schedule did not ensure. Forecasting outperformed simple baselines only with 15-minute data, and fuzzy membership proved replaceable by a lookup table. Of the three hypotheses, the one on normative verification was supported, the one on the coherence of decisions was partially supported, and the one on anticipation by forecasting was not supported. Documentary analysis indicates that the integration is compatible with what the current contracts already require; its feasibility in the field depends on the monitoring platform publishing its data through the specified interface and on the remote management system accepting the commands, and the bench results do not extrapolate to the city's lighting stock.
- **Depois:** São Paulo already has cameras that observe street use and remotely dimmable streetlights, but the two infrastructures do not communicate. This work proposes and demonstrates, as a proof of concept (PoC) for pedestrian street lighting, the layer that would connect them, from the monitoring platform to remote management, with normative verification, an arrangement not found in the literature review: a cloud service receives, through a REST interface, the people count and the incidents of each street segment, forecasts next-hour demand with gradient boosting (XGBoost), decides the level by Mamdani fuzzy inference, and submits every decision to a verification layer that enforces the minimum level of the Brazilian standard ABNT NBR 5101 before any command and sends the node the maximum dimming rate, applied at every ramp step. Over MQTT, an ESP32 bench node receives the command, drives an LED strip and reports the measured illuminance. Without integration with the city's systems and with emulated urban data, the system was evaluated on a synthetic scenario suite, on eight real nights of Zurich pedestrian counts and on the bench, against constant full output and fixed-schedule dimming. Across 667,200 verified steps there was no violation of the minimum level or of the dimming rate, and event-to-measurement latency ranged from 1.03 s to 1.47 s in thirty one-event repetitions. Against full output, the adaptive regime's estimated consumption was 24.3% lower in the suite and 37.6% lower on real nights; against the fixed schedule, 6.7% higher and 21.4% lower. It never left the street 2 lux or more below the level requested by the authors' criterion (mean deficit of 0.8 lux), which the fixed schedule did not ensure. Forecasting beat simple baselines only with 15-minute data, and fuzzy membership proved replaceable by a lookup table. Of the hypotheses, normative verification was supported, decision coherence partially, and anticipation by forecasting was not. Documentary analysis indicates that the integration is compatible with current contractual requirements; field feasibility depends on the platform publishing its data through the specified interface and on remote management accepting the commands, and bench results do not extrapolate to the city's lighting stock.

### Pré-textuais (layout)

- **Antes:** parágrafo vazio antes de ABSTRACT
- **Depois:** retirado; ABSTRACT com quebra de página antes

### Pré-textuais (layout)

- **Antes:** parágrafo vazio antes de LISTA DE QUADROS
- **Depois:** retirado; LISTA DE QUADROS com quebra de página antes

### 2.10 [419] (D-78)

- **Antes:** Aqui, a percepção é uma infraestrutura já contratada e em operação, produzida
- **Depois:** Aqui, a percepção é uma infraestrutura já contratada — seus analíticos são exigidos em contrato —, produzida

### 2.11 [430] (D-78)

- **Antes:** consome a saída já existente e já custeada de uma plataforma municipal
- **Depois:** consome a saída exigida em contrato e já custeada de uma plataforma municipal

### 4.3 [715] (D-78)

- **Antes:** A controladora alojada na tomada normalizada reúne os quatro atributos
- **Depois:** A controladora alojada na tomada normalizada, tal como exigida pelo Caderno de Encargos, reúne os quatro atributos

### 4.3 [715] (D-78)

- **Antes:** — e opera no mesmo laço fechado, recebendo comando e reportando resultado.
- **Depois:** — e operaria no mesmo laço fechado, recebendo comando e reportando resultado.

### 4.3 [716] (D-78)

- **Antes:** o sistema de telegestão contratado pelo município de São Paulo a satisfaz para cada luminária.
- **Depois:** o sistema de telegestão contratado pelo município de São Paulo a satisfaz para cada luminária, pelo que exige o Caderno de Encargos (2.4), o que não foi verificado em operação.

### 4.3 [716] (D-78)

- **Antes:** com perda de granularidade e sem alteração alguma na camada de decisão —
- **Depois:** com perda de granularidade e sem alteração prevista na camada de decisão, o que não foi ensaiado —

### 4.4 [741] (D-78)

- **Antes:** Registrar isso é o que permite afirmar que o mecanismo demonstrado é transponível ao equipamento efetivamente instalado.
- **Depois:** Registrar isso é o que permite afirmar que o mecanismo é transponível, em princípio, ao acionamento exigido em contrato; a conversão não foi montada nem ensaiada, e o equipamento instalado não foi verificado.

### 4.4 [745] (D-78)

- **Antes:** Os três diagnósticos transpõem-se:
- **Depois:** Os três diagnósticos transpor-se-iam:

### Resumo (D-79)

- **Antes:** São Paulo já dispõe de câmeras que observam o uso das vias e de luminárias de intensidade regulável a distância,
- **Depois:** São Paulo já dispõe de câmeras que observam o uso das vias e já contratou luminárias de intensidade regulável a distância,

### Abstract (D-79)

- **Antes:** São Paulo already has cameras that observe street use and remotely dimmable streetlights,
- **Depois:** São Paulo already has cameras that observe street use and has contracted remotely dimmable streetlights,

### Abstract (D-79, página)

- **Antes:** but the two infrastructures do not communicate
- **Depois:** but the two systems do not communicate

### Abstract (D-79, página)

- **Antes:** through a REST interface
- **Depois:** via a REST interface

### Abstract (D-79, página)

- **Antes:** Documentary analysis indicates that the integration
- **Depois:** Documentary analysis indicates the integration

### 1.1 [279] (D-79)

- **Antes:** a partir de dados urbanos que o município de São Paulo já produz.
- **Depois:** a partir de dados urbanos cuja produção o município de São Paulo já contratou.

### 1.1 [280] (D-79)

- **Antes:** São Paulo dispõe hoje das duas pontas
- **Depois:** São Paulo já contratou as duas pontas

### 1.2 [284] (D-79)

- **Antes:** A cidade já dispõe de câmeras que observam o uso das vias e de luminárias cuja intensidade pode ser regulada,
- **Depois:** A cidade já dispõe de câmeras que observam o uso das vias e já contratou luminárias cuja intensidade pode ser regulada,

### 1.2 [284] (D-79)

- **Antes:** aproveitar essa infraestrutura já instalada
- **Depois:** aproveitar essa infraestrutura já contratada

### 1.2 [285] (D-79)

- **Antes:** Em São Paulo, ambas já existem e estão documentadas
- **Depois:** Em São Paulo, ambas estão contratadas e documentadas

### 1.2 [285] (D-79)

- **Antes:** e a capacidade de agir sobre a luz existe em outro, e nada, em operação, liga os dois.
- **Depois:** e a capacidade de agir sobre a luz está contratada em outro, e não há registro público de que algo, em operação, ligue os dois.

### 1.2 [287] (D-79)

- **Antes:** a partir dos dados urbanos já produzidos no município
- **Depois:** a partir dos dados urbanos cuja produção o município já contratou

### 7.1 [1048] (D-79)

- **Antes:** a partir dos dados urbanos já produzidos no município
- **Depois:** a partir dos dados urbanos cuja produção o município já contratou

### 1.4 [298] (D-79)

- **Antes:** situada na infraestrutura efetivamente instalada no município de São Paulo
- **Depois:** referida à infraestrutura contratada pelo município de São Paulo

### 2.2 [356] (D-79)

- **Antes:** passou a ser infraestrutura instalada e contratada
- **Depois:** passou a ser infraestrutura contratada, em implantação

### 2.2 [356] (D-79)

- **Antes:** Trata-se de propor um uso para o que já existe.
- **Depois:** Trata-se de propor um uso para o que já está contratado.

### 2.4 [379] (D-79)

- **Antes:** mas produz, por obrigação contratual, o descritor
- **Depois:** mas deve produzir, por obrigação contratual, o descritor

### 2.4 [382] (D-79)

- **Antes:** A medição fina que este trabalho pressupõe não é hipótese técnica: é pressuposto de um ato regulatório vigente.
- **Depois:** A medição no ponto de luz que a telegestão pressupõe está prevista em ato regulatório vigente.

### 2.4 [384] (D-79)

- **Antes:** Isso não enfraquece o argumento: reforça-o.
- **Depois:** Isso não invalida o argumento, mas o limita ao que está contratado.

### 2.6 (D-79, varredura)

- **Antes:** que a plataforma municipal de monitoramento produz, por obrigação contratual,
- **Depois:** que a plataforma municipal de monitoramento deve produzir, por obrigação contratual,

### 2.10 [421] (D-79)

- **Antes:** a fonte do dado, que vem de plataforma municipal já existente,
- **Depois:** a fonte do dado, que viria de plataforma municipal já existente, aqui emulada,

### 4.3 [722] (D-79)

- **Antes:** A leitura do quadro responde à objeção mais provável a um trabalho desta natureza, a de que a demonstração em bancada não estabeleceria a aplicabilidade em campo.
- **Depois:** A leitura do quadro delimita, sem afastar, a objeção mais provável a um trabalho desta natureza: a de que a demonstração em bancada não estabelece a aplicabilidade em campo.

### 4.3 [723] (D-79)

- **Antes:** essas divergências figuram entre as limitações e nenhuma delas incide sobre a camada avaliada
- **Depois:** essas divergências figuram entre as limitações (6.3 e 7.10), e seu efeito sobre a camada avaliada não foi verificado

### 4.7, quadro das variáveis (D-79)

- **Antes:** Corresponde ao alerta automático que a plataforma municipal já produz
- **Depois:** Corresponderia ao alerta automático previsto para a plataforma municipal (2.4)

