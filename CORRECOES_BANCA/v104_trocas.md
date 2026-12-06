# Trocas da v104 (gerado por ferramentas_docx/rev_v104.py)

Fase 6, item 26 (D-66, ensaio do diagnóstico). Parágrafos e quadros do 'antes' pela **v103**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

### 5.5

- **Antes:**  A única falha induzida foi detectada.
- **Depois:** (trecho removido)

### 5.5 (parágrafo novo, depois do da falha induzida)

- **Antes:** —
- **Depois:** Em 6 de dezembro de 2026, um ensaio dedicado ao diagnóstico, com os critérios de aprovação registrados antes da execução (Apêndice B), induziu a falha total cinco vezes e provocou a perda de controle três vezes, no mesmo nó, com a tolerância de 3,4 % e comandos provocados a cada 10 s. Na falha total, induzida como na sessão anterior, as leituras foram nulas, e o alerta foi aberto na terceira leitura consecutiva em todas as repetições, entre 20 s e 38 s após a primeira. A perda de controle foi provocada por uma folha de papel entre a fita e o sensor, que mantém a fita acesa e reduz a luz que chega ao plano de medição: as leituras ficaram entre 0,14 e 0,16 da esperada, fora da tolerância e acima do limite da falha total, e o alerta de perda de controle foi aberto na décima segunda leitura divergente, cerca de 2 min após a primeira, sem alerta de falha total no período. Na primeira repetição, as tentativas em que o papel bloqueou toda a luz foram descartadas, como o procedimento previa, e ficaram registradas. Restabelecida a condição normal, a primeira leitura voltou à tolerância, com razão entre 0,996 e 1,019, e o alerta foi encerrado ao processá-la, nas oito repetições. Todas as repetições atenderam aos critérios.

### 7.1, Quadro 44, linha i)

- **Antes:** Tolerância de 3,4 % pela resolução do sensor sobre o piso; falha total induzida com o nó energizado; testes automatizados dos alertas; ensaios de ausência de confirmação e de perda de comunicação (4.4.2, 5.5 e 5.11)
- **Depois:** Tolerância de 3,4 % pela resolução do sensor sobre o piso; falha total induzida em duas sessões, cinco vezes na segunda, e perda de controle provocada três vezes, com critérios fixados antes da execução; testes automatizados dos alertas; ensaios de ausência de confirmação e de perda de comunicação (4.4.2, 5.5 e 5.11)

### 7.1, Quadro 44, linha i)

- **Antes:** Falha total detectada após três leituras consecutivas, com o alerta encerrado na recuperação; razão entre a iluminância medida e a esperada apurada em cada telemetria
- **Depois:** Alerta de falha total aberto na terceira leitura e de perda de controle na décima segunda, em todas as repetições, e encerrados na primeira leitura normal; razão entre a iluminância medida e a esperada apurada em cada telemetria

### 7.1, Quadro 44, linha i)

- **Antes:** 5.5; Quadro 39; CT12, CT16, CT23 e CT25
- **Depois:** 5.5; Quadro 39; CT12, CT16, CT23 e CT25; registros do ensaio do diagnóstico (Apêndice B)

### 7.1, Quadro 44, linha i)

- **Antes:** A detecção da falha total se apoia numa única falha induzida; a perda de controle, degradação parcial, foi verificada apenas em teste automatizado; com comandos espaçados, o alerta demora mais a abrir (6.3)
- **Depois:** Um único nó; perda de controle provocada por bloqueio da luz, com degradação intensa (razão de 0,14 a 0,16), sem degradação leve, próxima da tolerância; com comandos espaçados, os alertas demoram mais a abrir (6.3)

### 7.1, Quadro 44, linha i)

- **Antes:** Parcialmente atendido
- **Depois:** Integralmente atendido

### 7.1, parágrafo de balanço

- **Antes:** Nove objetivos foram integralmente atendidos, um parcialmente, e nenhum deixou de ser atendido.
- **Depois:** Os dez objetivos foram integralmente atendidos, cada um nos limites do próprio enunciado e com as limitações registradas no quadro e em 6.3.

### 7.1, parágrafo de balanço

- **Antes:**  O objetivo i) foi parcialmente atendido porque a detecção da falha total se apoia numa única falha induzida, e a perda de controle foi verificada apenas em teste automatizado, sem ser provocada na bancada.
- **Depois:** (trecho removido)

### 7 (abertura)

- **Antes:** Dos dez objetivos específicos, nove foram integralmente atendidos e um parcialmente, o do diagnóstico, que se apoia numa única falha total induzida (7.1, Quadro 44).
- **Depois:** Os dez objetivos específicos foram integralmente atendidos, nos limites de cada enunciado (7.1, Quadro 44).

### 6.2, Quadro 42 (França Filho e Tavares)

- **Antes:** Diagnóstico detectou a falha total induzida em bancada e a perda de controle em teste automatizado (5.5 e 5.6)
- **Depois:** Diagnóstico detectou em bancada a falha total induzida e a perda de controle provocada (5.5)

### 6.2.5

- **Antes:** detectou em bancada a falha total induzida, e a perda de controle foi verificada em teste automatizado (5.5 e 5.6), mas
- **Depois:** detectou em bancada a falha total induzida e a perda de controle provocada (5.5), mas

### 6.2.5

- **Antes:** e ensaios de falha executados uma vez.
- **Depois:** e ensaios de falha de 5.11 executados uma vez.

### 6.3

- **Antes:** Os ensaios de falha foram feitos uma vez cada, com um nó, e não caracterizam a variabilidade dos tempos de detecção e de recuperação.
- **Depois:** Os ensaios de falha de 5.11 foram feitos uma vez cada, e os do diagnóstico, cinco vezes para a falha total e três para a perda de controle (5.5), todos com um nó; a perda de controle foi provocada com degradação intensa, e não próxima da tolerância. Esses ensaios não caracterizam a variabilidade dos tempos de detecção e de recuperação.

### Apêndice B, Quadro 46 (linha nova, depois da dos casos CT15 a CT20)

- **Antes:** —
- **Depois:** 5.5 — ensaio do diagnóstico, falha total e perda de controle || bancada/sessao_diagnostico.py, com os critérios no início do programa, e bancada/ROTEIRO_DIAGNOSTICO.md; nó de bancada ligado ao ambiente implantado || python -m bancada.conferir --vm; python -m bancada.sessao_diagnostico todas. Registros em bancada/resultados/diagnostico_*_20261206_*. Critérios 081bbfe; registros 5be4c41

### Apêndice I, CT16 (evidências)

- **Antes:** bancada/resultados/ct16_alertas_20261010.json
- **Depois:** bancada/resultados/ct16_alertas_20261010.json; repetições do ensaio do diagnóstico em bancada/resultados/diagnostico_falha_20261206_144950.json (5.5)

