# Checkup da v107 — leitura de revisor hostil (07/12/2026)

**Escopo:** o texto da v107 extraído em `CORRECOES_BANCA/tcc_v107/` (já com a D-73 a D-75), conferido contra os arquivos de resultado em `Codigo/` e contra as decisões em `DECISOES.md` e `PENDENTES_v107.md`. Nada foi editado além deste relatório.

**Não repetido aqui:** o que a verificação final (`VERIFICACAO_FINAL_v107.md`, nas notas da sessão) já apontou e a D-73 aplicou. Só reaparece o que ficou para trás (H-06, H-07 e H-11).

**Conferido e sem defeito:**
- números de 5.3, da Tabela 6 e de [931], contra `modelo/resultados/*.json`;
- as somas e porcentagens da Tabela 3 e da Tabela 4;
- os 69.120 e 13.440 passos;
- remissões a Quadro, Tabela, Figura, seção, CT, RF, RNF, RI e RT: nenhuma aponta para item inexistente;
- citações e referências: a única citação sem entrada é "International Telecommunication Union, 2014 apud Alves; Dias; Seixas, 2019", e o "apud" está correto;
- termos: "fuzzy" só no Abstract e no nome da biblioteca.

**Legenda.**
- Severidade: **A** = defeito real; **B** = ponto que um avaliador hostil exploraria; **C** = questão de gosto, ou ponto já declarado como limitação.
- Categorias: 1 número divergente · 2 afirmação mais forte que a evidência · 3 contradição entre capítulos · 4 remissão · 5 citação · 6 terminologia · 7 texto remendado · 8 o que um avaliador de IoT, de IA ou de iluminação cobraria.
- As redações propostas são sugestões de texto: a decisão é dos autores. Se forem aplicadas, cabe item no REVISAR (Apêndice A, item 2).

---

## A — defeitos reais

### H-01 · A · cat. 3 — Quem impõe a taxa: a camada de verificação (Resumo, H2) ou o nó (4.7, 6.1)?
- **Onde:**
  - Resumo [103];
  - 1.4 [301];
  - 2.7 [405];
  - objetivo g) [320];
  - Quadro 12 (RF04) e Quadro 41 (RF04: "Camada de verificação: piso e taxa");
  - Quadro 38 ("a camada de verificação, com piso de 0,5 e taxa de 0,1 por minuto, não corrigiu").
- **O que está escrito:**
  - Resumo: "submete cada decisão a uma camada de verificação que impõe o piso e a taxa máxima de redução da ABNT NBR 5101 antes de qualquer comando";
  - [405]: "a taxa de variação do fluxo é garantida pela camada de verificação".
- **Por que é problema:**
  - 4.7 [784] diz o contrário: "o piso, sobre a decisão antes de sua emissão, e a taxa, no nó, a cada passo da rampa". O [787] confirma ("A taxa é aplicada pelo nó"), e o 6.1 [968] também ("reparte-se entre a central, que verifica o piso, e o nó, que impõe a taxa").
  - O Resumo, que é a primeira coisa que a IA do orientador vai ler, descreve uma arquitetura que não é a implementada. E, pelo 7.11 [1082], no parque a taxa ficaria com o controlador da concessionária, ou seja, fora da camada.
  - Isso enfraquece a frase de [301], "não pode transgredir… porque a verificação normativa é interposta entre a decisão e a atuação": metade da garantia está no firmware.
- **Evidência:** 4.7 [784], [786] e [787]; 6.1 [968]; 7.2 [1054].
- **Proposta:**
  - Resumo: "…submete cada decisão a uma camada de verificação que impõe o piso da ABNT NBR 5101 antes de qualquer comando e envia ao nó a taxa máxima de redução, que ele aplica a cada passo da rampa."
  - Abstract: a mesma correção.
  - [405]: "…a taxa de variação do fluxo é garantida pela rampa que o nó executa com os parâmetros enviados pela camada de verificação, e não pela continuidade da inferência".
  - Na RF04 do Quadro 41, a funcionalidade passa a: "Camada de verificação: piso lido da tabela de classes; taxa enviada ao nó".

### H-02 · A · cat. 3 e 8 — O firmware publicado tem um caminho que desce sem rampa, e o texto não o menciona
- **Onde:**
  - 6.1 [968]: "A garantia é estrutural, por estar no caminho do comando";
  - 7.6 [1072]: "nenhuma violação… por construção";
  - 2.8 [411]: "uma previsão equivocada pode produzir uma decisão inadequada, jamais uma decisão inadmissível";
  - 4.4 [735]: o nó "desce até ele em rampa… sem ultrapassar a taxa".
- **O que o código faz:** `Codigo/firmware/no/no.ino`, linhas 90, 222–224 e 574:
  - o campo `"imediato": true` (comentário: "modo de teste do painel: sem rampa (piso vale)");
  - e `if (alvoEfetivo >= nivelAtual || c.imediato) aplicarNivel(alvoEfetivo);`.
  - Pelo `CLAUDE.md`, o serviço envia esse campo pelo `POST /teste/eventos` quando `MODO_TESTE=1`, que está ligado na VM.
- **Por que é problema:**
  - O Apêndice B aponta o repositório público.
  - Um avaliador que o abra encontra, no próprio nó do ambiente implantado, um comando que leva o nível ao alvo sem a rampa da norma.
  - Isso contradiz a garantia "por construção" e não aparece em 4.4, 4.8, 6.3 nem 7.10.
  - O piso continua valendo; a taxa, não.
- **Evidência:** o trecho do firmware acima; `Codigo/decisao/config.py`, `api_eventos/app.py` e `docker-compose.prod.yml` (variável `MODO_TESTE`); a seção 6d do `CLAUDE.md`.
- **Proposta (escolha dos autores):**
  - (a) Tirar o campo do firmware e da API antes da entrega, conferindo a regravação do nó.
  - (b) Ou declarar em 6.3, perto do [1022]: "Para a demonstração ao vivo, o painel dispõe de um modo de teste, desligado após a apresentação, em que o comando leva o nó ao alvo sem a rampa; o piso continua imposto. Nenhuma decisão desse modo compõe os resultados do Capítulo 5."
  - Em qualquer caso, desligar `MODO_TESTE` na VM logo após a banca, como já previsto.

### H-03 · A · cat. 2 e 3 — A primeira execução do CT33 foi reprovada pelo protocolo, e o texto só relata a segunda
- **Onde:**
  - 5.6 [897];
  - Apêndice I (CT33: "Resultado obtido: todas as 1.490 decisões iguais…; Situação: Aprovado");
  - Quadro 41 (RNF04: "Atendido");
  - 7.6 [1072] ("Quarto, a decisão reconstituível");
  - 6.3 [1033].
- **O que está escrito:**
  - em [897], "foram reexecutadas… as 842 decisões tomadas no ambiente implantado durante uma hora de operação… coincidiram… em todas";
  - em [1033], só as 126 divergências da base anterior (v4-volume).
- **O que os arquivos mostram:**
  - **Primeira execução** (`Codigo/auditoria/resultados/ct33_20261205_170544.json`, critério `"situacao": "reprovado"`), com a base **v6-zurique, a vigente**:
    - 668.096 decisões de 10/10 a 05/12;
    - 8.437 com o nível pretendido e o emitido diferentes do gravado (em 0,001);
    - 70.976 com ativações divergentes;
    - 48.611 com degrau divergente.
  - **O adendo do protocolo** (`auditoria/PROTOCOLO_CT33_CT34.md`, linhas 105–128):
    - registra a reprovação ("O resultado da primeira execução fica registrado como veio");
    - registra a correção da gravação (commit d8baee5);
    - e uma segunda execução sobre população nova: a hora seguinte ao reinício.
- **Por que é problema:**
  - É um caso de teste com protocolo prévio, reprovado, corrigido e repetido sobre outra população. O texto apresenta só o resultado aprovado.
  - O mesmo texto narra a reprovação do CT18 de outubro ([892]) e o erro de conta do CT34 ([898]). Por isso a omissão do CT33 parece seletiva.
  - Pelo critério do próprio Quadro 41 ("enunciado não vai além do que eles verificam"), o RNF04 ("**Toda** decisão deve ser reconstituível") não fica atendido para as decisões gravadas até 06/12. Elas são cerca de 849 mil: 668.096 da base vigente e 180.679 da anterior.
- **Proposta:**
  - **Em 5.6 [897], antes de "No CT33":** "Na primeira execução do CT33, sobre as 668.096 decisões da base vigente gravadas até 5 de dezembro, 8.437 (1,3 %) tiveram o nível reexecutado diferente do gravado em 0,001, por arredondamento das entradas gravadas com quatro casas, e o caso foi reprovado pelo critério fixado; a gravação passou a ter precisão total, e o caso foi repetido, como previa o adendo do protocolo, sobre as decisões tomadas depois da correção."
  - **No Quadro 41, RNF04:** "Atendido para as decisões gravadas depois da correção de 6 de dezembro; as anteriores reconstituem-se com diferença de até 0,001 (5.6 e 6.3)". Ou, se os autores preferirem, "Parcialmente atendido".
  - **Em 6.3 [1033]:** citar também as 8.437.

### H-04 · A · cat. 3 — 7.7 diz que a previsão se mostrou substituível; 5.3 e 5.9 dizem que não
- **Onde:** 7.7 [1074].
- **O que está escrito:** "com os dados avaliados, a previsão e a pertinência parcial mostraram-se substituíveis por alternativas mais simples".
- **Por que é problema:**
  - 5.3 [879] diz: "Pelo critério de 3.3, o modelo não é substituível pelas referências simples".
  - 5.9 [926] diz: "o modelo treinado não é substituível pela média sazonal no sistema".
  - O Quadro 43 e o [990] dizem o mesmo.
  - Só com a série horária (Tabela 6) e com Melbourne o modelo foi substituível.
  - É a contribuição científica do trabalho, e está trocada.
- **Proposta:** "com os dados avaliados, a pertinência parcial mostrou-se substituível por uma tabela com as mesmas regras, e a previsão só se distinguiu das referências simples com série de 15 min, perdendo a vantagem com a mesma série somada por hora; a antecipação da descida mostrou-se em conflito…"

### H-05 · A · cat. 2 e 8 — "O pior caso é luz a mais" não se sustenta com a chave pública
- **Onde:** 6.3 [1022].
- **O que está escrito:** "qualquer visitante pode publicar volumes e ocorrências. O pior caso é luz a mais, porque a verificação normativa independe da origem da publicação."
- **Por que é problema:** com a mesma chave, o visitante pode:
  - publicar volume nulo nos trechos de uma via movimentada, levando os pontos à classe mínima (dentro da norma, mas abaixo do que a via pede);
  - publicar `encerrada` para uma ocorrência aberta, tirando a via da classe plena;
  - e, com o modo de teste (H-02), fazer isso sem rampa.
  - O pior caso é luz a menos, limitada pelo piso.
  - O avaliador de segurança da informação vai ler essa frase como erro de modelagem de ameaça.
- **Proposta:** "O pior caso é a atenuação indevida até a classe mínima, ou o encerramento indevido de uma ocorrência, sempre limitados pelo piso, porque a verificação normativa independe da origem da publicação."

### H-06 · A · cat. 1 — Quadro 44, objetivo c): "35 postes associados"
- **Onde:** 7.4, Quadro 44, linha c), coluna "Resultados obtidos".
- **O que está escrito:** "16 trechos e 35 postes associados".
- **Por que é problema:**
  - 5.2 [871] diz: "35 postes; desses, 34 ficam a até 25 m de algum trecho e entram na associação".
  - O Quadro 34 diz: "34 postes associados, em 81 pares".
  - É o mesmo resíduo que a C5 da verificação final corrigiu em [895].
- **Proposta:** "16 trechos e 35 postes, 34 deles associados, em 81 pares".

### H-07 · A · cat. 1 e 3 — Quadro 44, objetivo f): "cada falha provocada uma vez"
- **Onde:** 7.4, Quadro 44, linha f), coluna "Limitações".
- **Por que é problema:**
  - 5.11 [952] diz que o ensaio de ausência de confirmação foi executado duas vezes.
  - É a colisão que a A5 corrigiu em 6.2.5, 6.3 e 7.8, e ficou aqui.
- **Proposta:** "cada falha com uma execução reportada".

---

## B — pontos que um avaliador hostil exploraria

### H-08 · B · cat. 3 e 8 — O RNF01 fala em iluminância, mas a evidência é o nível emitido
- **Onde:** Quadro 14, RNF01 ("Nenhum comando emitido pode resultar em iluminância inferior ao piso"); Quadro 41, RNF01 "Atendido" ("Zero violações de piso em 667.200 passos").
- **Por que é problema:**
  - Os 667.200 passos verificam a fração do pleno no nó virtual, e não a iluminância.
  - Na bancada, a incerteza absoluta é de cerca de 23 % (Tabela 2), e o próprio [866] diz que "nenhum [resultado] depende do valor absoluto em lux".
  - Pelo critério do [960], o enunciado vai além do que os casos verificam.
- **Proposta:** reformular o RNF01: "Nenhum comando emitido pode levar o nível do ponto de luz abaixo da fração do fluxo pleno correspondente ao piso da classe atribuída". Ou classificar como parcialmente atendido, ao lado do RI01.

### H-09 · B · cat. 1 — Latência "de 1,03 s a 1,47 s" no Resumo e no Cap. 7, mas outras execuções do próprio texto passam disso
- **Onde:** Resumo [103]; 7.2 [1056]; 7.6 [1072]; Quadro 41, RI02 ("Latência máxima de 1,47 s").
- **O que o texto e os registros mostram:**
  - **Quadro 38:** telemetria "recebida 2,6 s após a gravação do evento".
  - **[941]:** 1,9 s.
  - **CT31 [895]:** "máximo de 2,4 s" até a decisão se apoiar no dado.
  - **No registro da decisão rastreada** (`Codigo/bancada/resultados/falhas_fluxo_20261205_132840.json`):
    - o último evento foi gravado às 16:28:16,074 UTC e a decisão 601fa1c9 às 16:28:17,586: 1,5 s só no serviço;
    - o CT30 diz que a decisão leva no máximo 8 ms ([894]);
    - o texto não explica esse 1,5 s.
- **Por que é problema:** um leitor compara o Resumo com o Quadro 38 e vê o "máximo" ultrapassado no próprio exemplo escolhido.
- **Proposta:**
  - No Resumo, 7.2, 7.6 e Quadro 41: "…de 1,03 s a 1,47 s nas trinta repetições da medição (5.5)".
  - No Quadro 38, ou em [941], dizer de onde vêm os 1,5 s entre a gravação do último evento e a decisão rastreada. Os autores devem conferir a causa no log do serviço.

### H-10 · B · cat. 1 — F1 do modelo em base horária: 0,728 na Tabela 6 e 0,733 em [931]
- **Onde:** 5.9 [931]: "a primeira delas superou o modelo na medida F1, com 0,776 contra 0,733".
- **Evidência:**
  - `modelo/resultados/experimento_zurique.json` (1h/noite/xgboost/f1 = 0,728), que é o da Tabela 6.
  - `conferencia_zurique.json` (0,7326): a conferência retreinou o modelo, e o acerto de faixa também muda de 91,35 % para 91,37 %.
- **Por que é problema:** a mesma grandeza aparece com dois valores, a duas linhas de distância.
- **Proposta:** "…com 0,776 contra 0,733 do modelo retreinado na conferência (0,728 na Tabela 6)". Ou usar 0,728, se a comparação valer contra o modelo da tabela.

### H-11 · B · cat. 1 — "Aderência igual" à da tabela, contra a Tabela 4
- **Onde:**
  - Quadro 43, linha 2: "com a mesma base operada como tabela, a aderência é a mesma (Tabela 4)";
  - Quadro 42, linha Pasolini et al.: "iguala a inferência nebulosa em segurança, aderência e energia (5.9)".
- **Por que é problema:**
  - A Tabela 4 dá 98,2 % para a inferência com previsão e 100 % para a tabela com previsão.
  - O [989] já foi corrigido ("a tabela teve aderência ligeiramente maior"); os dois quadros ficaram (C7 da verificação final).
- **Proposta:** "a aderência é equivalente, 98,2 % contra 100 % (Tabela 4)" e "iguala-a em segurança e energia, com aderência equivalente".

### H-12 · B · cat. 2 — O "nível pedido" é definido pelas mesmas regras que o sistema aplica
- **Onde:** Resumo [103] ("sem nunca deixar a via 2 lux ou mais abaixo do nível pedido… o que a programação horária não assegurou"); 6.4 [1044]; 7.6 [1072].
- **Por que é problema:**
  - O [536] define o déficit contra "o que a situação pede — a classe da via, sob ocorrência ou volume alto, e uma classe abaixo, sob volume médio, pelo critério dos tercis de 4.7".
  - É a régua das próprias regras R1, R2 e R4. O resultado "o adaptativo nunca fica 2 lux abaixo" é quase circular: o horário fixo é julgado pelo critério do sistema adaptativo.
  - O [1038] diz só que o critério "é dos autores". O Quadro 43 admite a circularidade para o envelope (linha 2), mas não para o déficit.
  - Uma IA hostil põe esse resultado do Resumo no centro do ataque.
- **Proposta:**
  - Em 6.3 [1038], acrescentar: "Como o nível pedido é definido pelas mesmas classes que as regras empregam, o déficit mede a distância de cada regime ao critério do sistema adaptativo, e não a um padrão externo."
  - No Resumo, "nível pedido" → "nível que o critério dos autores pede".

### H-13 · B · cat. 2 — A vantagem de suavidade da inferência nebulosa é dita mais ampla do que foi medida
- **Onde:**
  - 6.3 [1036]: "O que se mediu a seu favor foi a forma da resposta junto às fronteiras, com menor variação total e menos saltos";
  - 6.2.4 [989]: "reduziu a variação total e os saltos bruscos".
- **Evidência (Tabela 5):**
  - nos cenários de ruído, saltos de 43 contra 44, ou seja, um salto de diferença;
  - nas noites reais, a inferência nebulosa teve **mais** variação total que a tabela (10,27 contra 8,63) e quase três vezes as inversões (58 contra 20);
  - nas noites de 15 min, mais mudanças perceptíveis (20 contra 13 e 9).
- **Por que é problema:**
  - A escolha do Mamdani é justificada em 2.7 pela resposta gradual.
  - O único dado a favor vem de cenário sintético construído para isso, e se inverte nos dados reais.
- **Proposta (em [1036]):** "…com menor variação total nos cenários sintéticos de ruído (17,4 contra 19,6) e saltos bruscos praticamente iguais (43 contra 44); nas noites reais, a variação total e as inversões foram maiores que as da tabela (5.9)."

### H-14 · B · cat. 3 e 8 — "Conformidade comprovada decisão a decisão", mas a trajetória da rampa não vai para o banco
- **Onde:** 4.9 [808]: "a conformidade normativa pode ser comprovada decisão a decisão".
- **Por que é problema:**
  - A taxa é aplicada no nó (H-01), e o banco guarda só o alvo e uma telemetria por decisão, lida na chegada do comando.
  - O [919] reconhece: "a rampa não é acompanhada de leituras". O [893] diz que o fim da rampa "antes só ficava na saída serial do nó".
  - A conformidade da taxa no nó físico não é auditável pelo banco.
- **Proposta (em [808]):** "…a conformidade com o piso pode ser comprovada decisão a decisão pelo registro; a da taxa, aplicada pelo nó, é comprovada pela regra de cálculo comum ao serviço e ao nó e, na bancada, pela saída da porta serial."

### H-15 · B · cat. 6 — "Grupo de controle" com dois sentidos
- **Onde:**
  - 4.10 [841], 4.2 [674], Quadro 30 e Quadro 41 (RI03): o conjunto de pontos de luz ligados aos mesmos trechos, unidade de decisão;
  - 7.11 [1082] e 7.12 [1098]: "implantação experimental em trechos autorizados, **com grupo de controle** operado no regime vigente", no sentido experimental de grupo de comparação.
- **Por que é problema:** o leitor de 7.12 entende que o "grupo de controle" de 4.10 ficaria no regime vigente.
- **Proposta:** em [1082] e [1098], "com trechos de comparação operados no regime vigente".

### H-16 · B · cat. 2, 6 e 8 — "Mais segurança" no problema, sem medida de segurança
- **Onde:**
  - 1.2 [286]: "obter mais segurança que a atenuação por horário fixo e menos consumo que o fluxo pleno";
  - 6.2.3 [986]: "o trabalho optou pela segurança";
  - 1.4 [301]: "A terceira é de segurança".
- **Por que é problema:**
  - No texto, "segurança" é a conformidade com a NBR 5101 e a luz não abaixo do critério dos autores.
  - O leitor entende segurança viária ou pública, que o trabalho não mede nem discute; não há menção a ocorrência real, acidente ou percepção, salvo a menção à percepção de segurança em 7.12 [1098].
  - O avaliador de iluminação pública cobra essa distinção.
- **Proposta:**
  - Em [286]: "obter luz mais aderente ao uso da via que a atenuação por horário fixo, sem transgredir a norma, e menos consumo que o fluxo pleno".
  - Ou definir uma vez, em 2.2, que "segurança" no trabalho é a operacional (*safety*) da norma, e não a segurança pública.

### H-17 · B · cat. 8 — Comparações das oito noites sem medida de incerteza
- **Onde:** 5.9 (Tabela 5), 6.1 [969], Quadros 43 e 45.
- **O que falta:** com oito noites e decisões dependentes entre si, nenhum desses números tem intervalo ou teste:
  - H3: 27,9 % contra 23,3 %;
  - acerto da contenção: 70,7 % contra 62,4 %;
  - energia: 78,6 % contra 79,9 %;
  - luz perdida: 0,318 contra 0,343, que o próprio Quadro 43 diz serem "dois pares".
- **Contraste:** só a Tabela 6 tem intervalo por reamostragem de dias ([931]). Um avaliador de IA cobra exatamente isso, e o texto não o declara como limitação.
- **Proposta:** em 6.3, perto do [1038]: "As comparações nas oito noites reais e nos pares de falha não têm intervalo de confiança nem teste de significância; as diferenças pequenas, como a da luz perdida, não permitem afirmar efeito." Não exige refazer nada.

### H-18 · B · cat. 8 — Ciclo de vida do dispositivo não tratado
- **Onde:** 4.4, 4.8 (Quadro com "certificado de autoridade certificadora própria gravado no firmware"), 5.12 e 7.10.
- **O que falta:** o texto não trata:
  - de atualização remota de firmware;
  - da troca ou revogação da credencial e do certificado do nó;
  - da expiração da AC própria;
  - do provisionamento de um nó novo.
  - A tabela de calibração e o firmware só mudam com acesso físico (porta serial).
- **Por que é problema:** o avaliador de IoT cobra isso nos elementos "Firmware", "Identificação dos dispositivos" e "Mecanismos de segurança" do Quadro 40, e não está entre as limitações.
- **Proposta:** uma frase em 7.10: "O firmware, a tabela de calibração e o certificado da autoridade certificadora são gravados no nó por acesso físico; atualização remota, troca e revogação de credenciais e provisionamento em escala não foram implementados nem avaliados."

### H-19 · B · cat. 1 — Altura do segmento na caixa: 8 cm no texto e 10 cm na D-60
- **Onde:** 3.5 [506]: "O segmento fica… a 8 cm do fundo… e o sensor… a 10 cm do fundo; os dois são… alinhados entre si".
- **Por que é problema:**
  - A D-60 registra a informação dos autores: "sensor e segmento a **10 cm do fundo** da caixa, centralizados e alinhados".
  - O texto diverge da decisão.
  - Com 2 cm de diferença, "alinhados entre si" contradiz a própria frase.
  - O "8 cm" entrou na v98 (`v98_trocas.md`), sem decisão que o registre.
- **Proposta:** os autores confirmam a medida. Se for 10 cm: "O segmento fica numa das paredes menores e o sensor na parede oposta, ambos a 10 cm do fundo…".

### H-20 · B · cat. 1 e 2 — Na Tabela 1, a calibração usada nos casos CT15 a CT20 aparece sem nenhuma conferência aprovada
- **Onde:** 5.1, Tabela 1, linha "113 (10/10/2026) … 1 reprovada (1,10 a 1,11)"; [860] ("sessão adotada para os casos CT15 a CT20"); [888].
- **O que está nos registros:** os casos CT15–CT20 rodaram à 0 h 26–0 h 43 de 10/10 (`bancada/resultados/ct15_ct17_latencia_20261010_002653.json`, `ct19_credencial_20261010_004339.json`). As conferências desse dia são das 16 h 21 e 16 h 27 (`conferencia_20261010_162137.json` e `_162707.json`), feitas depois e com a caixa já deslocada.
- **Por que é problema:**
  - Lida como está, a Tabela 1 mostra que a calibração dos casos "oficiais" de bancada nunca passou numa conferência.
  - Somam-se seis reprovações em doze, com razão de até 0,18.
- **Proposta:** na Tabela 1, linha 113: "1 reprovada (1,10 a 1,11), às 16 h, depois da sessão dos casos e com a caixa deslocada". Ou uma frase equivalente em [861]. Os autores confirmam a ordem.

---

## C — questões menores ou já declaradas

### H-21 · C · cat. 2 — "Desaparece com a série horária"
- **Onde:** 3.3 [465], 6.2.4 [990] e 6.3 [1034].
- **O que mostra a Tabela 6:** na base horária, o modelo ainda supera a melhor referência em 1,8 ponto percentual no acerto da faixa e em 0,007 no F1. A vantagem não desaparece: fica abaixo do critério dos autores.
- **Proposta:** "…e fica abaixo do critério fixado com os mesmos dados somados por hora".

### H-22 · C · cat. 2 e 8 — XGBoost "superior" à floresta aleatória
- **Onde:** 5.3 [879].
- **Os números:**
  - a superioridade vem do erro absoluto médio, 3,0 % menor;
  - nas grandezas que o próprio [470] diz decidirem o nível, os dois praticamente empatam: faixa 91,4 % contra 91,2 %; F1 0,638 contra 0,630 (`metricas_zurique.json`);
  - a floresta treina na metade do tempo.
- **Situação:** está dentro da regra registrada, mas a IA do orientador pode perguntar por que não a floresta.
- **Proposta:** em [879], depois do 91,2 %, acrescentar "equivalência no acerto da faixa, que é o que as regras leem".

### H-23 · C · cat. 2 e 7 — Critério da H1 fixado depois da execução
- **Onde:** 3.7 [541]: "o critério comparativo… foi explicitado depois da execução, na revisão do texto".
- **Situação:** está declarado (PENDENTES_v107, item 1), e por isso fica em C.
- **Por que é o alvo mais provável:** uma IA hostil vai ligar essa frase a "H1 parcialmente sustentada" e chamar de HARKing.
- **Proposta:** em 6.1 [967], deixar explícito que a classificação parcial já leva isso em conta: "…e com o critério comparativo explicitado depois da execução (3.7)".

### H-24 · C · cat. 7 — Narrações do processo de correção
- **[774]:** "Na versão que primeiro adotou os tercis de Zurique, a rampa ficou com valor fixo de 0,05… a regra foi restabelecida depois de observado esse efeito".
- **[897]:** "quando a conferência mostrou que a forma de verificação do RNF04 e do RNF05… nunca tinha sido executada como escrita".
- **[898]:** "depois de corrigido um erro na conta do critério".
- **[892]:** "Uma primeira reexecução no mesmo dia acusou quatro falhas".
  - O registro dessa execução não está em `tests/resultados/`.
  - Lá há três execuções aprovadas, com 295, 300 e 304 testes (`casos_de_teste_20261205_*.json`), e o texto só menciona a de 304.
- **Situação:** são honestas e, em parte, sustentam declarações. Ao leitor, soam como texto remendado.
- **Proposta:**
  - em [897], "foram acrescentados na montagem da matriz de rastreabilidade, para executar como escrita a forma de verificação do RNF04 e do RNF05";
  - em [892], indicar o arquivo da execução com falhas, ou retirar a frase.

### H-25 · C · cat. 3 — "Nó único" e "sem controle coordenado de múltiplas luminárias" contra a decisão por grupo e a frota
- **Onde:** 1.4 [303]: "Delimita-se o tema a um nó único… Não se contempla… controle coordenado de múltiplas luminárias".
- **Por que pode confundir:** o sistema decide por grupo de controle ([674], [841]); a frota de 33 postes simulados é comandada no CT31 e no painel. O [1016] dá o sentido certo ("controle coordenado entre grupos, em que o nível de um ponto considera o dos vizinhos").
- **Proposta:** em [303], "a um nó físico único… nem controle coordenado entre pontos de luz vizinhos".

### H-26 · C · cat. 1 — Tempo de aquecimento: "três minutos" em 5.1 e "catorze minutos" em 6.3
- **Onde:** 5.1 [859], "estabilizou em cerca de três minutos", na primeira caixa; 6.3 [1007], "aquecimento prévio… de cerca de catorze minutos", na caixa atual (818 s, [865]).
- **Proposta:** em [1007], "…de cerca de catorze minutos na caixa atual (5.1)".

### H-27 · C · cat. 2 — "24,1 % na descida registrada em bancada" contado como redução
- **Onde:** 6.4 [1044]: "A redução estimada do consumo ante o fluxo pleno constante apareceu em todas as avaliações — 24,3 %… 37,6 %… e 24,1 % na descida registrada em bancada".
- **Por que é problema:** é uma única rampa de 5 min, que por construção consome menos que o pleno. Pôr esse valor ao lado dos regimes infla a evidência.
- **Proposta:** tirar o terceiro valor da enumeração, ou trocar por "e, na bancada, a descida registrada confirmou a proporção prevista pela equação (5)".

### H-28 · C · cat. 1 — "56 %" em 4.7 e "62,35 %" em 5.3 para a faixa baixa noturna
- **Onde:** 4.7 [772] ("56 % dos blocos do treino") e 5.3 [882] ("62,35 %", ano de teste).
- **Situação:** são conjuntos diferentes (treino e teste) e estão corretos, mas sem o rótulo o leitor vê divergência.
- **Proposta:** em [882], "…de 62,35 % (no ano de teste; 56 % no treino, 4.7)…".

### H-29 · C · cat. 8 — A faixa horária satura fora da noite
- **Onde:** 5.6 [893] e 5.11 [941]: "o ensaio foi feito à tarde, quando o relógio do serviço trata o horário como início da noite".
- **O registro:** `horas_desde_18h = 0,0` às 13 h 28.
- **Por que pode ser cobrado:** é inócuo, porque de dia a luminária fica apagada. Mas a demonstração principal (Quadro 38) roda num horário em que a variável horária não tem significado físico, e o avaliador de iluminação pode perguntar.
- **Proposta:** acrescentar em [941] "(fora do período noturno, a faixa horária é tomada como início da noite; a luminária, em campo, estaria apagada)".

### H-30 · C · cat. 6 — "Broker" no Apêndice B
- **Onde:** Apêndice B [1231]: "o banco de dados e o broker iniciados pelo docker compose".
- **Por que é problema:** no resto do texto, o termo é "intermediário de mensagens" (11 ocorrências).
- **Proposta:** trocar.

---

## Contagem por severidade

| Severidade | Quantidade | Achados |
|---|---|---|
| A | 7 | H-01 a H-07 |
| B | 13 | H-08 a H-20 |
| C | 10 | H-21 a H-30 |
| **Total** | **30** | |

## Os 10 achados mais importantes

1. **H-02:** o firmware publicado tem o campo `imediato`, que desce sem rampa, e o texto afirma a garantia da taxa "por construção". É o achado que mais derruba, se a IA abrir o repositório.
2. **H-03:** o CT33 foi reprovado na primeira execução (668.096 decisões), e o texto só relata a segunda, aprovada; o RNF04 está como "Atendido".
3. **H-01:** o Resumo põe a taxa na camada de verificação, e 4.7 e 6.1 a põem no nó.
4. **H-04:** 7.7 diz que a previsão se mostrou substituível, ao contrário de 5.3 e 5.9.
5. **H-05:** "o pior caso é luz a mais" é falso com a chave pública: dá para forçar atenuação e encerrar ocorrência.
6. **H-12:** o déficit "nunca 2 lux abaixo do nível pedido", destacado no Resumo, mede contra o critério do próprio sistema.
7. **H-09:** a latência "de 1,03 s a 1,47 s" é ultrapassada no próprio exemplo do Quadro 38 (2,6 s), com 1,5 s não explicado dentro do serviço.
8. **H-08:** o RNF01 é enunciado em iluminância, mas foi verificado em fração do nível, com incerteza absoluta de 23 %.
9. **H-13:** a vantagem de suavidade do Mamdani vem só do ruído sintético e se inverte nas noites reais.
10. **H-06 e H-07:** resíduos numéricos no Quadro 44 (35 postes associados; "cada falha uma vez"), fáceis de achar por quem cruza os quadros.

**Para os autores decidirem primeiro:**
- H-02: tirar o modo de teste do firmware ou declará-lo;
- H-03: como relatar a primeira execução do CT33;
- H-19: confirmar a medida, 8 cm ou 10 cm.

As demais são trocas de redação pontuais.
