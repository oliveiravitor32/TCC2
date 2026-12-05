# Trocas da v90 (gerado por ferramentas_docx/rev_v90.py)

Fase 5, item 24 (D-53). Parágrafos `[n]` e quadros do 'antes' pela **v89**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 3.9 [510] (D-53)

- **Antes:** O Quadro 11 especifica os casos de teste. Os casos CT01 a CT14 são automatizados e executados a cada alteração do código; os demais exigem o nó físico ou o ambiente implantado e compõem as etapas de 3.6.
- **Depois:** O Quadro 11 resume os casos de teste, com o requisito associado, o objetivo e a área avaliada. A especificação completa de cada caso — precondições, ambiente de execução, dados de entrada, parâmetros, procedimento, resultado esperado, critério de aceitação, resultado obtido, situação e evidências — está no Apêndice J. Os casos CT01 a CT14 e CT32 são automatizados e executados a cada alteração do código; os casos CT15 a CT26 exigem o nó físico e o ambiente implantado e compõem as etapas de 3.6; os casos CT27 a CT29 avaliam a decisão em simulação e sobre dados; e os casos CT30 e CT31 medem o desempenho computacional, o último por um teste de carga com protocolo próprio, registrado antes da execução (Apêndice B).

### 3.9, Quadro 11 (D-53)

- **Antes:** 26 casos com entrada e resultado esperado
- **Depois:** 32 casos em resumo (requisito, objetivo e área avaliada), agrupados pela forma de execução

### 5.6 [791] (D-53)

- **Antes:** Os casos automatizados, CT01 a CT14, foram satisfeitos na execução de 18 de outubro de 2026, com os 281 testes automatizados aprovados.
- **Depois:** Os casos automatizados, CT01 a CT14 e CT32, foram reexecutados em 5 de dezembro de 2026, com relatório por caso (Apêndice J): os 295 testes automatizados foram aprovados, e com eles os quinze casos. A primeira reexecução do dia acusou quatro falhas em testes do ciclo de decisão, devidas ao isolamento dos testes, e não ao sistema: a régua aprendida no banco de desenvolvimento, alterada por execuções anteriores da suíte de cenários, substituía a régua inicial que esses testes pressupõem; corrigido o isolamento, a reexecução aprovou todos.

### 5.6, depois de [792] (D-53; novo)

- **Antes:** (novo)
- **Depois:** Os casos CT27 a CT29 reúnem resultados apresentados em outras seções: a suíte de cenários, sem violação de piso nem de taxa (5.4), o modelo de previsão contra as referências simples (5.3) e a inferência por condição (5.10). No CT30, o tempo entre o recebimento do evento e a gravação da decisão, nas trinta repetições do CT17, teve mediana de 0,003 s e máximo de 0,008 s: a decisão ocupa fração desprezível do percurso de 5.5, cuja mediana foi de 1,25 s.

### 5.6, depois de [792] (D-53; novo)

- **Antes:** (novo)
- **Depois:** No CT31, o teste de carga, executado em 5 de dezembro de 2026 pelo protocolo registrado antes da execução (Apêndice B), publicou volumes nos 16 trechos do recorte, associados a 35 pontos de luz, 33 deles simulados, em quatro estágios de 120 s, a 10, 50, 170 e 500 itens por segundo, num pacote por segundo. O ambiente foi o computador dos autores, com mais processadores e memória que a máquina virtual do ambiente implantado: os números são um teto otimista para ela, e não medição dela. A interface aceitou os 87.600 itens, sem nenhuma resposta de erro, e o tempo de resposta mediano do pacote cresceu de 0,023 s, a 10 itens por segundo, para 0,76 s, a 500. O atraso até que uma decisão de um ponto do trecho se apoiasse no volume publicado, ou em outro mais novo do mesmo trecho, teve percentil 95 de 0,94 s a 1,34 s nos quatro estágios, e máximo de 2,4 s. No estágio de 170 itens por segundo, a taxa estimada em 4.5 para 50 mil câmeras, os dois critérios do caso foram atendidos: todos os itens aceitos e percentil 95 de 1,11 s, contra o limite de 180 s.

### 5.6, depois de [792] (D-53; novo)

- **Antes:** (novo)
- **Depois:** O serviço de decisão, porém, não acompanhou o ritmo das publicações. Ele trata os avisos de evento um a um, e cada aviso gera uma decisão para cada ponto do trecho; decidiu de 36 a 47 vezes por segundo, e a fila de avisos não se esgotou em nenhuma das pausas entre os estágios, nem mesmo depois do de 10 itens por segundo, nem nos 20 min de espera ao fim. O dado chegou à decisão em pouco mais de 1 s mesmo assim porque cada decisão lê o volume mais recente de cada trecho, e não o do aviso que a disparou: com a fila crescendo, o serviço continua decidindo com o dado novo, e o que se acumula são avisos já superados. Sob carga sustentada acima dessa vazão, esse trabalho redundante cresce sem limite; agrupar os avisos de um mesmo trecho antes de decidir o eliminaria, e não foi implementado.

### 5.6, depois de [792] (D-53; novo)

- **Antes:** (novo)
- **Depois:** O Quadro 29 relaciona as áreas de avaliação aos casos que as cobrem; todas têm ao menos um caso executado.

### 6.3 [889] (D-53)

- **Antes:** Não houve teste de carga na escala do parque: a estimativa de cerca de 170 publicações por segundo para 50 mil câmeras é cálculo, e não medição.
- **Depois:** O teste de carga (CT31, 5.6) mediu a interface e o serviço de decisão no computador dos autores, com 16 trechos e 35 pontos de luz, e não o ambiente implantado nem a escala do parque. A interface atendeu à taxa estimada de cerca de 170 publicações por segundo para 50 mil câmeras, mas o serviço de decisão processou os avisos mais devagar do que chegaram, e o dado só chegou à decisão em pouco mais de 1 s porque cada decisão lê o volume mais recente do trecho. A vazão do serviço é o que limita a escala, e não foi medida no ambiente implantado.

### Apêndice B, Quadro 34 da v89, linha nova (D-53)

- **Antes:** 5.11 — fluxo completo e situações de falha, casos CT21 a CT26
- **Depois:** 5.6 e Apêndice J — reexecução dos casos automatizados

### Apêndice B, Quadro 34 da v89, linha nova (D-53)

- **Antes:** bancada/sessao_falhas.py, com os critérios no início do programa, e bancada/ROTEIRO_FALHAS.md; nó de bancada ligado ao ambiente implantado
- **Depois:** tests/casos_de_teste.toml, que associa cada teste a um caso, e tests/relatorio_casos.py

### Apêndice B, Quadro 34 da v89, linha nova (D-53)

- **Antes:** python -m bancada.conferir --vm; python -m bancada.sessao_falhas todas. Registros em bancada/resultados/falhas_*_20261205_* e captura em bancada/resultados/painel_decisao_601fa1c9_BANCADA-01.png. Critérios ca56361; correção do carimbo dos alertas 9f87305; registros 5a9360f
- **Depois:** python tests/relatorio_casos.py. Relatório em tests/resultados/casos_de_teste_20261205_150952.json e junit_20261205_150952.xml. Mapa 7a4083f; isolamento dos testes corrigido em ca70783; relatório 908bc8f

### Apêndice B, Quadro 34 da v89, linha nova (D-53)

- **Antes:** 5.11 — fluxo completo e situações de falha, casos CT21 a CT26
- **Depois:** 5.6 — teste de carga, caso CT31

### Apêndice B, Quadro 34 da v89, linha nova (D-53)

- **Antes:** bancada/sessao_falhas.py, com os critérios no início do programa, e bancada/ROTEIRO_FALHAS.md; nó de bancada ligado ao ambiente implantado
- **Depois:** carga/PROTOCOLO_CARGA.md e carga/executar.py; banco separado, cópia do de desenvolvimento com os postes simulados

### Apêndice B, Quadro 34 da v89, linha nova (D-53)

- **Antes:** python -m bancada.conferir --vm; python -m bancada.sessao_falhas todas. Registros em bancada/resultados/falhas_*_20261205_* e captura em bancada/resultados/painel_decisao_601fa1c9_BANCADA-01.png. Critérios ca56361; correção do carimbo dos alertas 9f87305; registros 5a9360f
- **Depois:** python -m carga.executar. Resultado em carga/resultados/carga_20261205_151558.json, com os registros dos processos. Protocolo b5f212c; programa ca70783, executado na versão 908bc8f; resultado e correção da medida da fila 3e20de0

### Apêndice J (D-53; novo)

- **Antes:** (novo)
- **Depois:** APÊNDICE J – ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE: quadro dos ambientes e três quadros de fichas, 32 casos

### Sumário

- **Antes:** (novo)
- **Depois:** entrada APÊNDICE J – ESPECIFICAÇÃO E EXECUÇÃO DOS CASOS DE TESTE

### Lista de quadros

- **Antes:** 38
- **Depois:** 43: entradas novas e rótulos renumerados

## Remissões renumeradas

- …ão (Quadro 20) e especificação da interface (Quadro 29)… → `Quadro 30`
- …O Quadro 38, no Apênd… → `Quadro 39`
- …volume e ocorrência por trecho no formato do Quadro 29, com base… → `Quadro 30`
- …ão é exigida na especificação de integração (Quadro 29) e não fo… → `Quadro 30`
- …a, o que permite explicá-la regra a regra. O Quadro 37, no Apênd… → `Quadro 38`
- …Quadro 37… → `Quadro 38`
- …e valida cada item contra a especificação do Quadro 29. Os itens… → `Quadro 30`
- …O Quadro 29 consolida… → `Quadro 30`
- …cumentar o comportamento descrito adiante. O Quadro 30 reúne os … → `Quadro 31`
- …O Quadro 31 acompanha… → `Quadro 32`
- …el de acompanhamento: a decisão rastreada no Quadro 31… → `Quadro 32`
- …O Quadro 32 reúne o c… → `Quadro 33`
- …ante da gravação, o ensaio foi repetido, e o Quadro 32 reporta a… → `Quadro 33`
- …fica como ausente é a publicação descrita no Quadro 29 e uma cam… → `Quadro 30`
- …ligência Artificial Generativa, detalhada no Quadro 33.… → `Quadro 34`
- …Na última coluna do Quadro 33, o percen… → `Quadro 34`
- …s atesta essa ordem pelos identificadores do Quadro 34. Os sorte… → `Quadro 35`
- …Os comandos do Quadro 34 são execu… → `Quadro 35`
- …trole —, e não resultou de teste de carga. O Quadro 35 discrimin… → `Quadro 36`
- …estada. O trecho principal do script está no Quadro 36.… → `Quadro 37`
- …uma das noites reais da avaliação de 5.9. No Quadro 37, as movim… → `Quadro 38`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 34)… → `Quadro 35`
- …Protocolos fixados antes de cada execução (Quadro 34)… → `Quadro 35`
- …e referência (3.8) e interface especificada (Quadro 29)… → `Quadro 30`
- …ada/resultados, com o registro de cada caso (Quadro 34)… → `Quadro 35`
- …cenarios/resultados (Quadro 34)… → `Quadro 35`
- …modelo/resultados e cenarios/resultados (Quadro 34)… → `Quadro 35`
- …orrência levou ao pleno, telemetria a 1,9 s (Quadro 31)… → `Quadro 32`
- …Quinze de quinze casos com o nível esperado (Quadro 30)… → `Quadro 31`
