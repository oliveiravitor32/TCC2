# Trocas da v103 (gerado por ferramentas_docx/rev_v103.py)

Fase 6, item 26 (D-65). Parágrafos `[n]` e quadros do 'antes' pela **v102**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 4.7, Quadro 27 (D-65)

- **Antes:** Antecipa a queda ou a elevação da demanda, permitindo iniciar a transição dentro do limite de taxa fixado pela subseção 6.10.2 da norma sem consumir a janela que a motiva
- **Depois:** Antecipa a elevação da demanda e, na atenuação, opera como segunda evidência: a descida até a classe mínima só se completa quando observação e previsão concordam (6.2.3)

### 6.1 [969] (D-65)

- **Antes:** a antecipação não reduziu o tempo em transição, e o aumentou.
- **Depois:** a antecipação não reduziu o tempo em transição, e o aumentou, pela decisão de projeto discutida em 6.2.3, que não deixa a previsão iniciar a descida.

### 6.2.2, Quadro 42 (D-65)

- **Antes:** Diagnóstico detecta a falha total e a perda de controle em bancada (5.5 e 5.11)
- **Depois:** Diagnóstico detectou a falha total induzida em bancada e a perda de controle em teste automatizado (5.5 e 5.6)

### 6.2.5 [993] (D-65)

- **Antes:** O diagnóstico implementado detecta a falha total e a perda de controle (5.5), mas
- **Depois:** O diagnóstico implementado detectou em bancada a falha total induzida, e a perda de controle foi verificada em teste automatizado (5.5 e 5.6), mas

### 7 [1048] (D-65)

- **Antes:** Os objetivos específicos foram atingidos: a infraestrutura municipal foi caracterizada, as variáveis e suas faixas foram especificadas, a base de regras foi construída com origem declarada, a interface de integração foi especificada, a previsão superou as referências de persistência e de média sazonal, o diagnóstico detectou a falha induzida, o nó voltou ao pleno sem comando e o consumo foi estimado sem medição elétrica.
- **Depois:** Dos dez objetivos específicos, nove foram integralmente atendidos e um parcialmente, o do diagnóstico, que se apoia numa única falha total induzida (7.1, Quadro 44).

### 7 [1048] (D-65)

- **Antes:** As hipóteses H1 e H2 foram aceitas e H3 foi rejeitada, pois a antecipação pela previsão aumentou o tempo em transição em vez de reduzi-lo.
- **Depois:** As hipóteses H1 e H2 foram aceitas e H3 foi rejeitada: a antecipação pela previsão aumentou o tempo em transição em vez de reduzi-lo, porque a base de regras, por decisão de projeto, exige que observação e previsão concordem para atenuar (6.2.3).

### 7.1 nova (D-65)

- **Antes:** —
- **Depois:** 7.1 Avaliação dos objetivos específicos: parágrafo do critério, Quadro 44 e parágrafo de balanço; 7.1 Trabalhos futuros → 7.2

### 7.1, parágrafo novo (critério) (D-65)

- **Antes:** —
- **Depois:** O Quadro 44 avalia cada objetivo específico de 1.5.2 pelos procedimentos realizados, pelos resultados obtidos, pelas evidências produzidas e pelas limitações identificadas, e classifica sua situação de atendimento. Um objetivo foi considerado integralmente atendido quando todas as ações de seu enunciado foram executadas e os resultados respondem ao que ele pede, dentro da delimitação que o próprio enunciado estabelece; parcialmente atendido, quando parte do enunciado não foi executada ou o foi com evidência menor do que a que ele afirma; e não atendido, quando nenhuma parte foi executada ou os resultados não permitem responder ao que ele pede. Um objetivo de avaliação é atendido quando a avaliação é feita, qualquer que seja o resultado.

### 7.1, Quadro ⟦Q:obj⟧ (D-65)

- **Antes:** —
- **Depois:** a) Caracterizar a infraestrutura de monitoramento e de telegestão instalada no município · Análise documental de contratos, termos de referência, atos regulatórios e do cadastro municipal (2.1 e 2.4) · A capacidade de comandar, pela telegestão bidirecional com dimerização de 0 a 10 V, e a de observar, pela contagem de pessoas com acesso por interface de programação, estão contratadas; falta a camada que liga uma à outra · Quadro 3 e fontes primárias citadas em 2.4 · Análise apenas documental, sem acesso aos sistemas nem verificação da operação e do estágio de implantação da telegestão (2.4; Quadro 1) · Integralmente atendido / b) Especificar a interface de integração e implementá-la como interface REST que emula a plataforma · Especificação da semântica das publicações, por volume e por ocorrência em cada trecho, do contrato e do pacote; implementação e exercício com publicações emuladas (4.5 e 5.7) · Interface especificada e implementada; publicações fora do contrato recusadas; 87.600 itens aceitos sem erro no teste de carga (5.6) · Quadro 36; CT01, CT31 e CT32 (Apêndice I) · Integração apenas emulada: a plataforma do município não publica esses dados, e a especificação não foi submetida aos órgãos responsáveis; a taxa de cerca de 170 mensagens por segundo é estimada por cálculo · Integralmente atendido, no escopo delimitado pelo enunciado; a integração efetiva não foi realizada / c) Especificar as variáveis do ambiente urbano e as faixas em que operam · Associação entre trechos de logradouro e postes do GeoSampa; normalização do volume pela régua do trecho; partições pelos tercis da série de Zurique (3.2, 4.7, 5.2 e 5.3) · Cinco variáveis de entrada, com universos e funções de pertinência; 16 trechos e 35 postes associados; tercis de 0,0693 e 0,2946 · Quadros 27, 28 e 34; 5.3 · Faixas obtidas de séries de outras cidades, sem contagem de pedestres de São Paulo; com os tercis de Melbourne, 10,9 % dos blocos noturnos mudariam de faixa; o critério dos tercis é dos autores, e não da norma (3.2.4, 5.3 e 6.3) · Integralmente atendido / d) Construir e testar a base de regras e as funções de pertinência, com as restrições da ABNT NBR 5101 como limites rígidos · Base de sete regras com origem declarada; funções trapezoidais; quinze casos de teste por condição; piso e taxa lidos da tabela de classes pela camada de verificação (4.7 e 5.10) · Nível igual ao esperado nos quinze casos; 53 testes automatizados da inferência e da verificação aprovados · Quadros 28, 29, 37 e 47; CT03, CT04 e CT29 · Não monotonia na movimentação observada quando a previsão é alta (6.3); a mesma base operada como tabela em degraus iguala a inferência nebulosa (5.9) · Integralmente atendido / e) Treinar e avaliar o modelo de previsão e verificar se a antecipação da demanda reduz o tempo em transição · Treino com partição cronológica; comparação com persistência, média sazonal, semana anterior, regressão linear e floresta aleatória; execução nos modos antecipado e reativo (3.3, 5.3 e 5.9) · Erro absoluto médio de 0,042, contra 0,069 da média sazonal e 0,076 da persistência; fração da janela de baixa demanda em transição de 27,9 % com a previsão e de 23,3 % sem ela · 5.3; Tabela 6; 5.9; conferência posterior (Apêndice B) · Série de outra cidade; com a série somada por hora, o modelo não superou a melhor referência simples (Tabela 6); na base adotada, a previsão não inicia a descida (6.2.3); a resolução de 5 min da interface não foi avaliada · Integralmente atendido, com resultado negativo na segunda avaliação (H3) / f) Implementar o nó de bancada e sua comunicação e validar o percurso completo e o comportamento sob falhas · Firmware com MQTT, TLS e credencial por dispositivo, aplicação calibrada do nível, validade do comando e retorno ao pleno; sessões de bancada de 10 de outubro e de 5 de dezembro de 2026 (4.4, 5.5 e 5.11) · Fluxo completo da publicação ao painel; sob falha de comunicação, de dados e do dispositivo, a luminária ficou no nível vigente ou foi ao pleno, exceto com o controlador sem alimentação, quando apagou; conexão sem credencial e comando forjado recusados · Quadros 38 e 39; Figura 14; registros da porta serial (Apêndice B) · Um único nó físico; cada falha provocada uma vez; o retorno ao pleno não age sem alimentação do nó; telegestão e controle de 0 a 10 V não ensaiados (RI03) · Integralmente atendido / g) Demonstrar que a camada de verificação impede a violação do piso e da taxa e que cada decisão fica registrada de forma auditável · Verificação no caminho do comando; casos aleatórios do CT05; suíte de cenários em quatro modos e avaliação dos componentes; reexecução de decisões gravadas (5.4 e 5.6) · Nenhuma violação em 667.200 passos verificados; a rampa atuou em 10.203 passos, e o piso nunca foi acionado; decisões reexecutadas iguais às gravadas, 842 do ambiente implantado e 648 da suíte · 5.4; 6.2.4; CT05, CT08, CT27 e CT33; Apêndice B · O piso só foi exercido nos casos aleatórios do CT05; a garantia vale para o ambiente avaliado; iluminância média e uniformidade dependem da instalação (RI01) · Integralmente atendido / h) Determinar a latência do percurso completo e confrontá-la com o RNF03 · Trinta repetições, com os dois instantes no relógio do serviço, da gravação do evento à chegada da telemetria, que inclui a leitura do sensor no nó (5.5) · Latência de 1,03 s a 1,47 s, com mediana de 1,25 s, contra o prazo de 180 s · 5.5; CT17 e CT30 · Um nó, uma rede e serviço com pouca carga; medida na elevação do nível, porque a descida é em rampa por projeto; pressupõe relógios sincronizados entre a plataforma e o serviço · Integralmente atendido / i) Demonstrar que o diagnóstico detecta a falha do ponto de luz e apura a divergência, com tolerância derivada do instrumento · Tolerância de 3,4 % pela resolução do sensor sobre o piso; falha total induzida com o nó energizado; testes automatizados dos alertas; ensaios de ausência de confirmação e de perda de comunicação (4.4.2, 5.5 e 5.11) · Falha total detectada após três leituras consecutivas, com o alerta encerrado na recuperação; razão entre a iluminância medida e a esperada apurada em cada telemetria · 5.5; Quadro 39; CT12, CT16, CT23 e CT25 · A detecção da falha total se apoia numa única falha induzida; a perda de controle, degradação parcial, foi verificada apenas em teste automatizado; com comandos espaçados, o alerta demora mais a abrir (6.3) · Parcialmente atendido / j) Avaliar a coerência das decisões pela aderência ao envelope e estimar o consumo na bancada e na luminária de referência · Aderência ao envelope esperado nos três regimes; energia por decisão a 40 W e a 440 W; integração sobre a trajetória de ciclo de trabalho na bancada; linhas de base do fluxo pleno e do horário fixo (3.6, 3.8, 5.7 e 5.8) · Aderência de 98,2 %, contra 58,0 % do fluxo pleno e 72,2 % do horário fixo; consumo estimado 24,3 % menor que o do fluxo pleno e 6,7 % maior que o do horário fixo na suíte, e 37,6 % e 21,4 % menor nas noites reais; na bancada, a descida ao piso consumiu 75,9 % do pleno · Tabela 4; 5.7; 5.8; Figura 17 · Envelopes definidos pelos autores; estimativa, sem medição elétrica; na bancada, uma única trajetória; a proporcionalidade entre luz e potência é hipótese na luminária de referência; sem extrapolação ao parque · Integralmente atendido

### 7.1, parágrafo novo (balanço) (D-65)

- **Antes:** —
- **Depois:** Nove objetivos foram integralmente atendidos, um parcialmente, e nenhum deixou de ser atendido. O objetivo b) é considerado integralmente atendido porque seu enunciado se restringe a especificar a interface e a implementá-la como emulação da plataforma municipal: a integração com a plataforma e com a telegestão não foi realizada, não integra os objetivos e figura entre os trabalhos futuros (7.2). Pela mesma razão, o atendimento parcial do requisito de comando pela telegestão (RI03, 5.13) não altera a situação do objetivo f), cujo enunciado se limita ao nó de bancada. O objetivo e) foi atendido com resultado negativo: a previsão superou as referências simples, e a antecipação não reduziu o tempo em transição (H3, 6.1 e 6.2.3). O objetivo i) foi parcialmente atendido porque a detecção da falha total se apoia numa única falha induzida, e a perda de controle foi verificada apenas em teste automatizado, sem ser provocada na bancada.

### Sumário

- **Antes:** 7.1 Trabalhos futuros
- **Depois:** 7.1 Avaliação dos objetivos específicos · 7.2 Trabalhos futuros

### Lista de quadros

- **Antes:** 52
- **Depois:** 53: entrada nova (44), rótulos renumerados

## Remissões renumeradas

- …o correspondente figura entre as recomendações de 7.1, e a… → `7.2`
- …dos do município figura entre as recomendações de 7.1.… → `7.2`
- …s com pista e calçada ficam para trabalho futuro (7.1)… → `7.2`
- …tetura distinta, figura entre as recomendações de 7.1. A d… → `7.2`
- …rica rastreável, figura entre as recomendações de 7.1.… → `7.2`
- …o entre as limitações e entre as recomendações de 7.1.… → `7.2`
- …eração. Fica registrada entre as recomendações de 7.1.… → `7.2`
- …escala de parque figura entre as recomendações de 7.1.… → `7.2`
- …ões. Ficam fora dele, entre os trabalhos futuros (7.1), o … → `7.2`
- … tempo e com política de retenção, como recomenda 7.1. Da … → `7.2`
- …tre as limitações (6.3) e entre as recomendações (7.1).… → `7.2`
- …integração efetiva e de implantação experimental (7.1).… → `7.2`
- …desse precedência à antecipação não foi avaliada (7.1).… → `7.2`
- …amente instalado figura entre as recomendações de 7.1.… → `7.2`
- …ecusada em 2.7 e figura entre as recomendações de 7.1.… → `7.2`
- …trica rastreável figura entre as recomendações de 7.1.… → `7.2`
- …os de 4.4.2, que figura entre as recomendações de 7.1.… → `7.2`
- …ecução da avaliação, e fica como trabalho futuro (7.1). A … → `7.2`
- …demais trabalhos em sequência são relacionados em 7.1.… → `7.2`
- …7.1 Trab… → `7.2`
- …erceira restrição da camada de verificação (6.3 e 7.1). A … → `7.2`
- …O Quadro 48, no Apênd… → `Quadro 49`
- …a, o que permite explicá-la regra a regra. O Quadro 47, no Apênd… → `Quadro 48`
- …Quadro 47… → `Quadro 48`
- …te de sete regras em linguagem natural (4.7; Quadro 47); regra a… → `Quadro 48`
- …Quadros 28, 29, 37 e 47; CT03, CT… → `Quadros 28, 29, 37 e 48`
- …ligência Artificial Generativa, detalhada no Quadro 44.… → `Quadro 45`
- …Na última coluna do Quadro 44, o percen… → `Quadro 45`
- …s atesta essa ordem pelos identificadores do Quadro 45. Os sorte… → `Quadro 46`
- …Os comandos do Quadro 45 são execu… → `Quadro 46`
- …trole —, e não resultou de teste de carga. O Quadro 46 discrimin… → `Quadro 47`
- …uma das noites reais da avaliação de 5.9. No Quadro 47, as movim… → `Quadro 48`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 45)… → `Quadro 46`
- …Protocolos fixados antes de cada execução (Quadro 45)… → `Quadro 46`
- …cedimento e o local das evidências — está no Quadro 49, e as fic… → `Quadro 50`
- …ada/resultados, com o registro de cada caso (Quadro 45)… → `Quadro 46`
- …cenarios/resultados (Quadro 45)… → `Quadro 46`
- …modelo/resultados e cenarios/resultados (Quadro 45)… → `Quadro 46`
- …Programas da pasta auditoria (Quadro 45)… → `Quadro 46`
- …auditoria/resultados (Quadro 45)… → `Quadro 46`
- …Nos casos automatizados (Quadro 50), o resul… → `Quadro 51`
- …Os casos executados com o nó físico estão no Quadro 51, com os c… → `Quadro 52`
- … experimento sobre dados e de desempenho, no Quadro 52.… → `Quadro 53`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A1 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A3 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A3 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A3 (Quadro 49)… → `Quadro 50`
- …A4 (Quadro 49)… → `Quadro 50`
- …A4 (Quadro 49)… → `Quadro 50`
- …A2 (Quadro 49)… → `Quadro 50`
- …A5 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A5 (Quadro 49)… → `Quadro 50`
- …Como no ambiente A5 (Quadro 49)… → `Quadro 50`
- …A6 (Quadro 49)… → `Quadro 50`
- …A6 (Quadro 49)… → `Quadro 50`
