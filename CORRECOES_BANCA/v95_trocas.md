# Trocas da v95 (gerado por ferramentas_docx/rev_v95.py)

Fase 5, item 15, complemento (D-57). Parágrafos `[n]` e quadros do 'antes' pela **v94**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

### 4.1.3, Quadro 12, RF02 (D-57)

- **Antes:** erro comparado às referências simples pela regra registrada antes do treino (CT28)
- **Depois:** erro menor que o das referências simples, pela regra registrada antes do treino (CT28)

### 4.1.3, Quadro 12, RF08 (D-57)

- **Antes:** Consultas do painel devolvem a cadeia da decisão (CT14), exibida durante a execução (CT21)
- **Depois:** Consultas do painel devolvem a cadeia da decisão (CT14); explicação da decisão disponível ao painel durante a execução (CT21)

### 4.1.3, Quadro 12, RF10 (D-57)

- **Antes:** Mesma sequência de eventos em execuções repetidas
- **Depois:** Resultados idênticos em execuções repetidas

### 4.1.3, Quadro 12, RF11 (D-57)

- **Antes:** Alerta aberto em cada falha induzida e encerrado na recuperação (CT12, CT16, CT23, CT25)
- **Depois:** Alertas disparados nos limiares e na ausência de confirmação, em teste automatizado (CT12); alerta aberto em cada falha induzida e encerrado na recuperação (CT16, CT23, CT25)

### 4.1.3, Quadro 12, RF12 (D-57)

- **Antes:** Energia por decisão e dos regimes de comparação igual ao cálculo de referência (CT13)
- **Depois:** Energia por decisão igual ao cálculo de referência, com 2,50 Wh a 40 W na descida de cinco minutos, e razão entre regimes independente da potência (CT13)

### 4.1.6, Quadro 14, RI01 (D-57)

- **Antes:** Observar os limites da ABNT NBR 5101 para a classe da via: piso
- **Depois:** Atender aos parâmetros da ABNT NBR 5101 para a classe da via, entre eles os limites de dimerização: piso

### 4.1.6, Quadro 14, RI03 (D-57)

- **Antes:** Comandar o nível pelo sistema de telegestão contratado, em comandos isolados ou em grupo, com o driver dimerizado por controle de 0 a 10 V
- **Depois:** Comandar o nível pelo sistema de telegestão contratado, que leva do centro de controle aos ativos comandos isolados ou em grupo, com o driver dimerizado por controle de 0 a 10 V

### 4.1.4 [543] (D-57)

- **Antes:** A consequência é que a falha do sistema degrada a operação para o regime convencional, e não para a escuridão.
- **Depois:** A consequência é que a falha do serviço de decisão ou da comunicação degrada a operação para o regime convencional, e não para a escuridão; a falta de alimentação no próprio controlador do nó escapa a essa regra (6.3).

### 3.9 [520] (D-57)

- **Antes:** o último por um teste de carga com protocolo próprio, registrado antes da execução (Apêndice B).
- **Depois:** o último por um teste de carga com protocolo próprio, registrado antes da execução (Apêndice B). Os casos CT33 e CT34, também com protocolo registrado antes da execução, verificam a reconstituição das decisões gravadas e a alteração de uma regra sem novo treinamento.

### 3.9, Quadro 11, CT08

- **Antes:** Verificar que cada decisão grava a cadeia completa e que o serviço recusa
- **Depois:** Verificar que cada decisão grava a cadeia completa, reconstituível pela reexecução, e que o serviço recusa

### 3.9, Quadro 11 (linhas novas)

- **Antes:** —
- **Depois:** Auditoria da decisão (resultado em 5.6) | CT33 RNF04 | CT34 RNF05

### 5.6 [815]

- **Antes:** foram reexecutados em 5 de dezembro de 2026, com relatório por caso (Apêndice J): os 295 testes
- **Depois:** foram reexecutados em 5 de dezembro de 2026, com relatório por caso (Apêndice J): os 300 testes

### 5.6 (parágrafo novo, D-57)

- **Antes:** —
- **Depois:** Os casos CT33 e CT34 foram acrescentados na montagem da matriz de rastreabilidade (5.13), quando a conferência mostrou que a forma de verificação do RNF04 e do RNF05 no Quadro 13 nunca tinha sido executada como escrita. O protocolo dos dois foi registrado antes da execução (Apêndice B). No CT33, as 668.096 decisões do ambiente implantado tomadas com a base vigente, de 10 de outubro a 5 de dezembro de 2026, foram reexecutadas a partir do banco: entrada gravada, versão da base de regras, conferida pelo resumo do arquivo, e critério da classe. A restrição aplicada coincidiu em todas, e o nível emitido, em 659.659; nas outras 8.437 (1,26 %), o nível diferiu do gravado em 0,001. A movimentação observada e a prevista eram gravadas com quatro casas, e a reexecução com o valor arredondado, junto a uma fronteira, caía no milésimo vizinho; a análise das decisões divergentes, feita depois, atribuiu todas a esse arredondamento. Pelo critério do protocolo, que tolerava essa diferença no nível pretendido, mas exigia o nível emitido igual em todas as decisões, o caso foi reprovado, e assim fica registrado.

### 5.6 (parágrafo novo, D-57)

- **Antes:** —
- **Depois:** A gravação passou a guardar a entrada com precisão total, e um teste automatizado do CT08 confere que a decisão gravada se reconstitui exatamente. Implantada a correção na noite de 5 de dezembro de 2026, a segunda execução, sem tolerância, reexecutou as 842 decisões tomadas no ambiente implantado depois da correção e as 648 das duas execuções da suíte do CT34: nível pretendido, nível emitido, restrição aplicada e ativações das regras coincidiram com os gravados em todas. A primeira execução mostrou também o que a decisão não guarda: a versão do código. As 180.679 decisões tomadas com a base anterior, de 4 a 10 de outubro, reexecutadas com o código atual, divergiram em 126, todas com a restrição de taxa, que na época a central aplicava e hoje cabe ao nó (6.3).

### 5.6 (parágrafo novo, D-57)

- **Antes:** —
- **Depois:** No CT34, num banco separado, o consequente da regra de movimentação observada baixa no início da noite (R7) passou de uma classe abaixo para a classe da via. O arquivo alterado com o rótulo antigo foi recusado pelo serviço; registrada a versão nova, a suíte de cenários rodou até o fim com ela, sem violação de piso nem de taxa, com o mesmo modelo de previsão, cujos arquivos não mudaram. Das 324 decisões da suíte, 30 mudaram de nível, todas com a R7 ativa e todas para um nível mais alto. A primeira apuração do caso o marcou como reprovado por erro na conta do critério de zero violações, que comparava o par de contagens, de piso e de taxa, com o número zero; os dois valores gravados eram zero, e a apuração foi refeita sobre o registro, sem nova execução e sem mudança do critério.

### 5.6, Quadro 32

- **Antes:** CT11, CT14
- **Depois:** CT11, CT14, CT33

### 5.6, Quadro 32

- **Antes:** CT27, CT29
- **Depois:** CT27, CT29, CT34

### 5.12 (parágrafo novo, D-57)

- **Antes:** —
- **Depois:** Os elementos do Quadro 37 são categorias, e por isso estão nomeados no plural — dispositivos, sensores, atuadores. A prova de conceito realiza cada categoria com um dispositivo físico, o nó de bancada; a operação com vários pontos de luz foi verificada com nós simulados que seguem o mesmo contrato de mensagens, no segundo ponto do CT20 e nos 35 pontos de luz do teste de carga (CT31).

### 5.13, Quadro 38, RF06 (D-57)

- **Antes:** Iluminância medida dentro da tolerância para o nível comandado
- **Depois:** Iluminância 0,7 % acima da esperada, dentro da tolerância

### 5.13, Quadro 38, RNF04

- **Antes:** CT08
- **Depois:** CT08, CT33

### 5.13, Quadro 38, RNF04

- **Antes:** Decisão reexecutada igual à gravada; base alterada sem nova versão recusada (5.6; Apêndice J)
- **Depois:** Primeira reexecução reprovada (8.437 de 668.096 decisões a 0,001, pelo arredondamento da entrada gravada); corrigida a gravação, todas as decisões reexecutadas iguais às gravadas; base alterada sem nova versão recusada (5.6; Apêndice J)

### 5.13, Quadro 38, RNF05

- **Antes:** CT03
- **Depois:** CT03, CT34

### 5.13, Quadro 38, RNF05

- **Antes:** Base vigente de sete regras em linguagem natural (4.7; Quadro 43)
- **Depois:** Base vigente de sete regras em linguagem natural (4.7; Quadro 43); regra alterada sem novo treinamento, com nova versão registrada e sem violação (5.6)

### 5.13 [885]

- **Antes:** integram os trabalhos futuros de integração efetiva e de implantação experimental (7.1).
- **Depois:** integram os trabalhos futuros de integração efetiva e de implantação experimental (7.1). O RNF04 só foi considerado atendido depois da correção da gravação da entrada, verificada na segunda execução do CT33 (5.6).

### 6.3 (parágrafo novo, D-57)

- **Antes:** —
- **Depois:** A decisão registra a versão da base de regras e a do modelo de previsão, mas não a do código que as executa. Uma mudança de código pode alterar a reconstituição de decisões antigas sem que o banco o indique: foi o que ocorreu com as decisões da base anterior, quando a restrição de taxa passou da central para o nó (5.6). Gravar com a decisão o identificador da versão do código resolveria o caso e não foi implementado.

### Apêndice B, Quadro 40

- **Antes:** casos_de_teste_20261205_150952.json e junit_20261205_150952.xml
- **Depois:** casos_de_teste_20261205_215520.json e junit_20261205_215520.xml

### Apêndice B, Quadro 40

- **Antes:** relatório 908bc8f
- **Depois:** relatório b2b6ef7

### Apêndice B, Quadro 40 (linha nova)

- **Antes:** —
- **Depois:** 5.6 — reconstituição das decisões e alteração de uma regra

### Apêndice J, Quadro 45, A1

- **Antes:** junit_20261205_150952.xml e casos_de_teste_20261205_150952.json; versão do código ca70783
- **Depois:** junit_20261205_215520.xml e casos_de_teste_20261205_215520.json; versão do código feb05d5

### Apêndice J, Quadro 45 (ambiente novo)

- **Antes:** —
- **Depois:** A6 — auditoria da decisão | Computador dos autores; decisões extraídas, só para leitura, do banco do ambiente implantado; banco separado (iluminacao_ct34), cópia do de desenvolvimento, para a alteração da regra; os programas do caso rodam fora da máquina virtual | Protocolo auditoria/PROTOCOLO_CT33_CT34.md, gravado antes da execução, com o adendo da segunda execução do CT33 | Programas da pasta auditoria (Quadro 40) | auditoria/resultados (Quadro 40)

### Apêndice J, Quadro 46, CT08

- **Antes:** Verificar que cada decisão grava a cadeia completa e que o serviço recusa
- **Depois:** Verificar que cada decisão grava a cadeia completa, reconstituível pela reexecução, e que o serviço recusa

### Apêndice J, Quadro 46, CT08

- **Antes:** decisão visível a outra conexão
- **Depois:** decisão visível a outra conexão; decisão reexecutada a partir da entrada gravada igual à gravada

### Apêndice J, Quadro 46, CT08

- **Antes:** 5 de 5 testes aprovados
- **Depois:** 10 de 10 testes aprovados

### Apêndice J, Quadro 48 (ficha nova)

- **Antes:** —
- **Depois:** CT33 – Reexecução das decisões registradas | Requisito: RNF04 | Objetivo: Verificar que as decisões gravadas se reconstituem pela reexecução a partir do banco | Precondições: Protocolo gravado antes da execução; extração só para leitura do banco do ambiente implantado | Ambiente de execução: A6 (Quadro 45) | Dados de entrada: Primeira execução: 668.096 decisões do ambiente implantado com a base vigente, de 10 de outubro a 5 de dezembro de 2026, e, sem critério, 180.679 com a base anterior; segunda: 842 decisões do ambiente implantado depois da correção e 648 das execuções do CT34 | Parâmetros utilizados: Base de cada decisão, conferida pelo resumo SHA-256 do arquivo; critério da classe lido do mesmo banco | Procedimento de execução: python -m auditoria.reexecutar; depois da correção, python -m auditoria.reexecutar_b | Resultado esperado: Nível pretendido, nível emitido e restrição aplicada iguais aos gravados | Critério de aceitação: Primeira execução: nível emitido e restrição iguais em todas, nível pretendido com diferença de até 0,001; segunda: nível pretendido, nível emitido, restrição e ativações iguais em todas, sem tolerância | Resultado obtido: Primeira: restrição igual em todas e nível emitido diferente em 8.437, por 0,001, atribuído ao arredondamento da entrada gravada; base anterior com 126 divergências, todas da restrição de taxa; segunda: todas as decisões iguais às gravadas | Situação: Reprovado na primeira execução; aprovado na segunda, depois da correção da gravação da entrada | Evidências da execução: auditoria/resultados/ct33_20261205_170544.json e ct33b_20261205_225224.json

### Apêndice J, Quadro 48 (ficha nova)

- **Antes:** —
- **Depois:** CT34 – Alteração de uma regra sem treinamento | Requisito: RNF05 | Objetivo: Verificar que uma regra pode ser alterada sem novo treinamento e que o sistema passa a operar com a nova versão, registrada, sem violação | Precondições: Protocolo gravado antes da execução; banco separado, cópia do de desenvolvimento | Ambiente de execução: A6 (Quadro 45) | Dados de entrada: Base vigente com o consequente da R7 trocado de uma classe abaixo para a classe da via; suíte de cenários de 3.2 | Parâmetros utilizados: Rótulo da versão nova v6-zurique-ct34; resumos SHA-256 dos arquivos do modelo antes e depois | Procedimento de execução: python -m auditoria.regra_alterada; apuração refeita por python -m auditoria.apurar_ct34 | Resultado esperado: Arquivo alterado sem nova versão recusado; suíte executada com a versão nova, com o mesmo modelo e sem violação | Critério de aceitação: Recusa sem nova versão; suíte até o fim; todas as decisões com a versão nova; mesmo modelo, com arquivos inalterados; zero violações de piso e de taxa | Resultado obtido: Os cinco critérios atendidos; 30 das 324 decisões com nível mais alto, todas com a R7 ativa; primeira apuração marcada como reprovada por erro na conta do critério de zero violações, refeita sobre o registro | Situação: Aprovado | Evidências da execução: auditoria/resultados/ct34_20261205_215350.json, com os relatórios das duas execuções da suíte

