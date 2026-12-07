# Trocas da v107 (gerado por ferramentas_docx/rev_v107.py)

Leitura guiada do REVISAR, 06/12/2026 (itens 1 a 35 de PENDENTES_v107.md). Parágrafos `[n]` do 'antes' pela **v106**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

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

