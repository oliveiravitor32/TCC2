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

