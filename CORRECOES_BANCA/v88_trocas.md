# Trocas da v88 (gerado por ferramentas_docx/rev_v88.py)

Fase 5, item 6 (D-50). Parágrafos `[n]` e quadros do 'antes' pela **v87**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 3.6, Etapa 5 [475] (D-50)

- **Antes:** e a validação do percurso completo pedida no objetivo específico f).
- **Depois:** e a validação do percurso completo pedida no objetivo específico f). Na mesma etapa, uma campanha de ensaios com o nó físico ligado ao ambiente implantado acompanha uma decisão por todo o fluxo de informações, da publicação do evento à disponibilização no painel, e provoca, uma vez cada, as situações de falha consideradas: a indisponibilidade dos dados urbanos, pela suspensão das publicações até o vencimento do último volume; a perda de comunicação, pelo desligamento da rede sem fio do nó; a falha do dispositivo, pela retirada da alimentação do controlador; a ausência de confirmação da atuação, pelo desligamento do sensor do barramento; e o recebimento de dados inconsistentes, pelo envio de publicações e mensagens fora do contrato à interface e ao intermediário. A indisponibilidade do mecanismo de decisão corresponde ao ensaio do failsafe (CT18). Os casos são o CT21 a CT26 (Quadro 11), e os critérios de aprovação de cada um foram fixados no programa da campanha antes da execução (Apêndice B).

### 3.9, Quadro 11, linha nova (D-50)

- **Antes:** (novo)
- **Depois:** CT21 — RF01 a RF08 — Volume nulo publicado nos trechos do ponto e, em seguida, ocorrência de segurança, com o nó físico ligado ao ambiente implantado — Decisão com previsão, regras ativadas e níveis pretendido e emitido; comando recebido e aplicado pelo nó; telemetria da mesma decisão, com o estado anterior e a iluminância dentro da tolerância do diagnóstico; explicação da decisão disponível ao painel

### 3.9, Quadro 11, linha nova (D-50)

- **Antes:** (novo)
- **Depois:** CT22 — RF02, RF03, RNF07 — Publicações suspensas, com o nó em nível reduzido, até o vencimento do último volume — Comando de nível pleno, sem volume vigente, em até 16 min após o último volume; telemetria confirma o pleno dentro da tolerância

### 3.9, Quadro 11, linha nova (D-50)

- **Antes:** (novo)
- **Depois:** CT23 — RF11, RNF07 — Rede sem fio do nó desligada, com comando de nível reduzido em vigor, e religada depois — Ponto sem comunicação em até 60 s; comando do período sem confirmação, com alerta de ausência de confirmação em até 270 s; nó no pleno em até 5 s após o fim da validade; religada a rede, ponto operante em até 120 s e alerta encerrado com a confirmação do comando seguinte, em até 90 s

### 3.9, Quadro 11, linha nova (D-50)

- **Antes:** (novo)
- **Depois:** CT24 — RNF07 — Alimentação do controlador do nó retirada, com a fonte da luminária ligada, e restabelecida — Ponto sem comunicação em até 60 s; comportamento da luminária registrado; religado, nó no pleno, ponto operante em até 120 s e comando seguinte confirmado com estado anterior pleno

### 3.9, Quadro 11, linha nova (D-50)

- **Antes:** (novo)
- **Depois:** CT25 — RF11 — Sensor desligado do barramento com o nó em operação, e religado depois — Comando recebido pelo nó, sem telemetria; alerta de ausência de confirmação em até 270 s da publicação; religado o sensor, comando seguinte confirmado e alerta encerrado em até 90 s

### 3.9, Quadro 11, linha nova (D-50)

- **Antes:** (novo)
- **Depois:** CT26 — RF01, RF07, RNF06 — Publicações fora do contrato ou sem chave de acesso; telemetrias malformadas, de decisão inexistente ou de outro ponto, duplicadas ou fora do domínio; comando forjado com a credencial do nó — Recusa na interface, com erro de validação ou de autenticação, e só o item errado do pacote recusado; telemetrias descartadas sem alteração do banco; comando forjado recusado pelo intermediário

### 4.4.2, depois de [668] (D-50; novo)

- **Antes:** (novo)
- **Depois:** Um terceiro alerta não depende da comparação: o de ausência de confirmação, aberto quando o último comando publicado a um ponto de luz fica sem telemetria por mais de 180 s, o prazo de troca de dados entre a central e a luminária adotado no RNF03, e encerrado quando a confirmação chega. Ele cobre as situações em que não há leitura a comparar — o nó sem comunicação ou sem energia e o sensor inoperante — e, como os outros dois, é registro, sem efeito sobre o nível.

### 4.9.1, Quadro 26, linha alerta_diagnostico (D-50)

- **Antes:** Registra os alertas de falha total e de perda de controle (RF11)
- **Depois:** Registra os alertas de falha total, de perda de controle e de ausência de confirmação (RF11)

### 4.9.2, Quadro 27, linha alerta_diagnostico (D-50)

- **Antes:** tipo em {falha total, perda de controle}
- **Depois:** tipo em {falha total, perda de controle, ausência de confirmação}

### 5.6 [787] (D-50)

- **Antes:** Os casos CT15 a CT20 foram executados em 10 de outubro de 2026
- **Depois:** Os casos CT21 a CT26, da campanha de falhas, foram executados em 5 de dezembro de 2026 e satisfeitos, e seus resultados estão em 5.11. Os casos CT15 a CT20 foram executados em 10 de outubro de 2026

### 5.11 (D-50; nova subseção)

- **Antes:** (novo)
- **Depois:** 5.11 Funcionamento do fluxo completo e comportamento em situações de falha. A campanha da Etapa 5 de 3.6 foi executada em 5 de dezembro de 2026, com o nó de bancada ligado ao ambiente implantado, depois de uma conferência que confirmou a calibração vigente: iluminância residual nula e desvios de −1,5 %, −1,9 % e −0,4 % nos níveis 1,0, 0,75 e 0,5, dentro da tolerância de 3,4 % do diagnóstico. Os seis casos, CT21 a CT26, foram satisfeitos pelos critérios fixados antes da execução. Os registros, com a saída da porta serial do nó, estão no repositório (Apêndice B). O Quadro 31 acompanha uma decisão do início ao fim, na ordem dos elementos do fluxo de informações. Foi publicado volume nulo nos três trechos do ponto, em três publicações recebidas com milissegundos de diferença. A decisão disparada pela primeira manteve o pleno, porque os outros dois trechos ainda tinham o volume anterior, e por isso não gerou comando (4.5); a seguinte, já com os três trechos nulos, é a rastreada. O ensaio foi feito à tarde, quando o relógio do serviço trata o horário como início da noite, e a regra desse horário ativou junto com a de movimentação baixa, como em 5.6. A telemetria é lida quando o comando chega, antes de a rampa começar, e por isso é comparada ao nível então aplicado, o pleno; a Figura 14 mostra a decisão como o painel a apresenta. Em seguida, uma ocorrência de segurança levou o nível ao pleno, pela regra R1, e a telemetria chegou 1,9 s depois da gravação do evento, com o estado em que o comando encontrou o nó, 0,976 e 9,73 lux, ponto já percorrido da rampa de descida. Quadro 31: Recebimento dos dados urbanos, emulados (6.1) — Três publicações de volume, com média de 0 pessoas em 5 min, uma por trecho do ponto BANCADA-01, recebidas pela interface às 13 h 28 min 16 s — Eventos 250421 a 250423 na tabela de eventos urbanos | Processamento e preparação (6.2) — Volume de cada trecho normalizado pela régua do trecho e o maior entre eles adotado: movimentação observada 0,0; faixa horária: início da noite — Entrada gravada na decisão 601fa1c9 | Execução do modelo preditivo (6.3) — Previsão da próxima hora pelo modelo xgboost-zurique-15min-v1: 0,0 — Previsão e versão do modelo na decisão | Aplicação do mecanismo de decisão (6.4) — Base v6-zurique: R5 e R7 com grau 1, degrau 1,5 — Ativações das regras na decisão | Determinação do nível de iluminação (6.5) — Nível pretendido 0,625 do fluxo pleno; a camada de verificação, com piso de 0,5 e taxa de 0,1 por minuto, não corrigiu; nível emitido 0,625 — Níveis pretendido e emitido e restrição aplicada | Transmissão do comando ao dispositivo (6.6) — Comando publicado às 13 h 28 min 18 s no tópico do ponto, com o identificador da decisão, a validade de 894 s, o piso e a taxa — Instante de publicação na decisão; recebimento na porta serial do nó | Atuação sobre a luminária (6.7) — Descida em rampa a partir do pleno, em passos a cada 5 s, a 0,1 do fluxo pleno por minuto — Porta serial do nó | Medição da condição resultante (6.8) — 9,85 lux no nível aplicado na chegada do comando, o pleno: razão de 0,985 ao esperado, dentro da tolerância de 3,4 % — Telemetria da decisão | Registro do estado do dispositivo (6.9) — Telemetria gravada com o identificador da decisão, o ciclo de trabalho aplicado, o nível aplicado e o estado anterior; ponto operante — Tabelas de telemetria e de pontos de luz | Disponibilização na interface de monitoramento (6.10) — Cadeia da decisão consultada pela interface que o painel usa e exibida na visão de decisões explicadas — Figura 14 | Realimentação: confirmação da execução — Telemetria com o mesmo identificador da decisão, recebida 2,6 s após a gravação do evento; sem ela, abre-se o alerta de ausência de confirmação (CT23 e CT25) — Telemetria e alertas Figura 14 (captura do painel). O Quadro 32 reúne o comportamento observado em cada situação de falha. Em todas elas, exceto a do controlador sem energia, a luminária ficou no nível vigente ou subiu ao pleno até a condição se resolver, e nenhuma a levou abaixo do nível decidido. Quadro 32: Indisponibilidade dos dados urbanos (6.11) — Publicações suspensas com o nó em nível reduzido — O último comando trazia validade até o fim da vigência do volume, e o nó assumiu o pleno no vencimento, por conta própria; 40 s depois, na varredura seguinte, o serviço emitiu o pleno por falta de volume vigente, 15,7 min após o último volume, confirmado pela telemetria (9,73 lux, razão de 0,973) — CT22 | Perda de comunicação (6.12) — Rede sem fio do nó desligada no ponto de acesso — Ponto sem comunicação em 31 s, pela mensagem de última vontade do nó; o comando publicado no período não foi confirmado, e o alerta de ausência de confirmação abriu 184 s após a publicação; o nó assumiu o pleno 2,3 s após o fim da validade do último comando recebido; religada a rede, ponto operante em 9 s, comando seguinte confirmado (9,73 lux) e alerta encerrado na chegada da telemetria — CT23 | Falha do dispositivo (6.13) — Alimentação do controlador retirada, com a fonte da luminária ligada — Ponto sem comunicação em 33 s; a luminária apagou de imediato, sem o sinal de acionamento; religado, o nó partiu do pleno, ficou operante em 9 s e o comando seguinte foi confirmado com o estado anterior pleno — CT24 | Ausência de confirmação da atuação (6.14) — Sensor desligado do barramento — Comando recebido pelo nó, registrado na porta serial, sem telemetria; alerta aberto 225 s após a publicação, no prazo de 180 s mais a varredura de 60 s; religado o sensor, comando seguinte confirmado e alerta encerrado na chegada da telemetria — CT25 | Recebimento de dados inconsistentes (6.15) — Seis publicações fora do contrato, uma sem chave e um pacote com um item errado; cinco telemetrias inválidas; comando forjado com a credencial do nó — Erro de validação nos seis casos, de autenticação sem chave e, no pacote, só o item errado recusado; as telemetrias foram aceitas pelo intermediário e descartadas pelo serviço, sem alteração do banco; o comando forjado foi recusado pelo intermediário, pela lista de controle de acesso, e não chegou ao nó — CT26 | Indisponibilidade do mecanismo de decisão (6.16) — Serviço de decisão interrompido com o nó no piso, na sessão de 10 de outubro de 2026 — Nó no pleno no vencimento da validade do último comando, medido pelo sensor (5.5) — CT18 Três registros merecem nota. Na indisponibilidade dos dados, quem restabeleceu o pleno foi o nó, 40 s antes do comando do serviço, porque a validade do comando acompanha a vigência do volume em que ele se apoia: a proteção não depende de o serviço estar operando. Na falha do dispositivo, a luminária apagou: o acionamento depende do sinal do nó, e o failsafe, que reside nele, não age sem alimentação, limitação discutida em 6.3. E a primeira execução do ensaio de ausência de confirmação foi aprovada, mas registrou o encerramento do alerta 9,8 s antes da telemetria que o encerrou, porque o serviço carimbava a abertura e o encerramento com o início da varredura; corrigido o carimbo para o instante da gravação, o ensaio foi repetido, e o Quadro 32 reporta a repetição. Os dois registros estão no repositório. Cada situação foi provocada uma vez, com um nó, e os tempos reportados são de uma execução, e não uma distribuição.

### 6.3 [874] (D-50)

- **Antes:** O firmware correspondente foi ensaiado em uma única sessão de bancada (5.6 e 5.5).
- **Depois:** O firmware correspondente foi ensaiado em duas sessões de bancada (5.5, 5.6 e 5.11).

### 6.3, depois de [874] (D-50; novo)

- **Antes:** (novo)
- **Depois:** Sem alimentação no controlador, a luminária de bancada apaga (5.11): o acionamento depende do sinal do nó, e o failsafe, que reside nele, não age. No parque, o comportamento com o controlador inoperante depende do controlador de telegestão e do driver da luminária, e não foi verificado. Os ensaios de falha foram feitos uma vez cada, com um nó, e não caracterizam a variabilidade dos tempos de detecção e de recuperação.

### Apêndice B, Quadro 32 da v87, linha nova (D-50)

- **Antes:** 5.6 — estado do nó antes do comando
- **Depois:** 5.11 — fluxo completo e situações de falha, casos CT21 a CT26

### Apêndice B, Quadro 32 da v87, linha nova (D-50)

- **Antes:** bancada/teste_estado_antes.py; nó de bancada ligado ao ambiente implantado
- **Depois:** bancada/sessao_falhas.py, com os critérios no início do programa, e bancada/ROTEIRO_FALHAS.md; nó de bancada ligado ao ambiente implantado

### Apêndice B, Quadro 32 da v87, linha nova (D-50)

- **Antes:** python -m bancada.teste_estado_antes. Registro em bancada/resultados/estado_antes_20261010.json. Versão a03a21f
- **Depois:** python -m bancada.conferir --vm; python -m bancada.sessao_falhas todas. Registros em bancada/resultados/falhas_*_20261205_* e captura em bancada/resultados/painel_decisao_601fa1c9_BANCADA-01.png. Critérios ca56361; correção do carimbo dos alertas 9f87305; registros 5a9360f

### Sumário

- **Antes:** (novo)
- **Depois:** entrada 5.11 Funcionamento do fluxo completo e comportamento em situações de falha

### Lista de quadros

- **Antes:** 36
- **Depois:** 38: entradas novas e rótulos renumerados

### Lista de figuras

- **Antes:** 16
- **Depois:** 17: entradas novas e rótulos renumerados

## Remissões renumeradas

- …O Quadro 36, no Apênd… → `Quadro 38`
- …a, o que permite explicá-la regra a regra. O Quadro 35, no Apênd… → `Quadro 37`
- …Quadro 35… → `Quadro 37`
- …ligência Artificial Generativa, detalhada no Quadro 31.… → `Quadro 33`
- …Na última coluna do Quadro 31, o percen… → `Quadro 33`
- …s atesta essa ordem pelos identificadores do Quadro 32. Os sorte… → `Quadro 34`
- …Os comandos do Quadro 32 são execu… → `Quadro 34`
- …trole —, e não resultou de teste de carga. O Quadro 33 discrimin… → `Quadro 35`
- …estada. O trecho principal do script está no Quadro 34.… → `Quadro 36`
- …uma das noites reais da avaliação de 5.9. No Quadro 35, as movim… → `Quadro 37`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 32)… → `Quadro 34`
- …Protocolos fixados antes de cada execução (Quadro 32)… → `Quadro 34`
- …% do fluxo pleno e 78,6 % do horário fixo; a Figura 16, no Apênd… → `Figura 17`
- …ompanha o nível emitido em cada intervalo; a Figura 16, no Apênd… → `Figura 17`
- …conforme o desenho conceitual do Apêndice E (Figura 15).… → `Figura 16`
- …A Figura 14 complemen… → `Figura 15`
- …ição da camada de verificação (6.3 e 7.1). A Figura 15 apresenta… → `Figura 16`
- …A Figura 16 mostra a … → `Figura 17`
