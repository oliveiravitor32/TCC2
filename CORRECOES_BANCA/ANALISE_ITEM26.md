# Análise do item 26 — Avaliação individual do cumprimento dos objetivos específicos

> **Decidido (D-65, 06/12/2026):** os autores aprovaram as recomendações 1 a 6 (i) parcial; b), e) e f) integrais; 7.1 nova com o Quadro 44 na v103; seis colunas; troca no Quadro 27). Aplicado na v103 (`ferramentas_docx/rev_v103.py`). Na v103, a limitação de i) diz "numa única falha induzida", sem "uma vez": os registros da bancada têm alerta de falha total também na sessão de 04/10/2026, que o texto não reporta.
>
> **Atualização (D-66, v104):** ensaio novo do diagnóstico na bancada aprovado (falha total 5/5, perda de controle 3/3); i) passa a **integralmente atendido** na v104.

Versão de partida: **v102** (gerada, ainda não salva pelos autores). Numeração da v102.

## 1. O que a banca pede

No capítulo de Conclusões, uma avaliação **explícita e individual** de cada objetivo específico, com:

- 26.1 procedimentos realizados;
- 26.2 resultados obtidos;
- 26.3 evidências produzidas;
- 26.4 limitações identificadas;
- 26.5 situação de atendimento.

A situação usa uma de três classes: 26.6 integralmente atendido, 26.7 parcialmente atendido ou 26.8 não atendido. A classificação tem de estar fundamentada nos resultados experimentais.

Regra expressa da banca: objetivo ligado à integração com plataformas municipais **não** pode ser "integralmente atendido" se a integração foi só emulada, **salvo se o objetivo tiver sido explicitamente delimitado à construção e validação dessa emulação**.

## 2. O que existe na v102

- **1.5.2 [314]–[323]:** os dez objetivos a) a j) da D-13. Vários já trazem a delimitação no próprio enunciado: a) "por análise documental"; b) "implementá-la como interface REST que emula a plataforma municipal"; c) "séries públicas … de outras cidades, com a procedência declarada"; j) "estimar … sem extrapolação ao parque".
- **7 [1048]:** um parágrafo único diz "Os objetivos específicos foram atingidos" e lista oito deles, sem classificação, sem limitação e sem evidência por objetivo. É isso que o item 26 corrige; a reorganização do resto do parágrafo é o item 28.
- **5.13, Quadro 41:** a matriz de rastreabilidade classifica **requisitos**, e não objetivos. Ela dá 27 requisitos atendidos e 2 parcialmente atendidos:
  - RI01, ligado a g): limites da NBR 5101 que dependem da instalação;
  - RI03, ligado a f): telegestão e controle de 0 a 10 V não ensaiados.
- **D-15 (02/12/2026):** os autores aceitaram que f) seria "parcial" **se alguma falha não fosse ensaiada**, "idem para i), hoje apoiado em uma única falha induzida".
  - Situação hoje: a campanha de 05/12 (CT21 a CT26) ensaiou as três classes de falha que o enunciado de f) cita (comunicação, dados e dispositivo).
  - Para i), a falha total continua induzida **uma só vez** (5.5 [888]). A perda de controle, que é degradação parcial, só foi exercida no teste automatizado (CT12) e nunca provocada na bancada.

## 3. Critério de classificação (proposto pela IA → REVISAR)

O texto precisa dizer qual critério separa as três classes. Proposta, no mesmo espírito do critério dos requisitos em 5.13 [960]:

- **Integralmente atendido:** todas as ações do enunciado foram executadas, e os resultados respondem ao que ele pede, dentro da delimitação que o próprio enunciado estabelece.
- **Parcialmente atendido:** parte do enunciado não foi executada, ou foi executada com evidência menor do que a que o enunciado afirma.
- **Não atendido:** nenhuma parte foi executada, ou os resultados não permitem responder ao que o enunciado pede.

Um objetivo de **avaliação** é atendido quando a avaliação é feita, seja o resultado favorável ou não. É o caso de e), que pede "verificar se a antecipação … reduz o tempo em transição": a verificação foi feita e deu resultado negativo, que é o da H3.

## 4. Avaliação proposta, objetivo por objetivo

O quadro abaixo é o rascunho do quadro novo. As colunas seguem 26.1 a 26.5. A redação é curta, com remissões; o detalhe fica nas seções de origem.

| Objetivo | Procedimentos realizados | Resultados obtidos | Evidências | Limitações | Situação |
|---|---|---|---|---|---|
| a) Caracterizar a infraestrutura instalada no município | Análise documental de contratos, termos de referência, atos regulatórios e do cadastro municipal (2.1 e 2.4) | A capacidade de comandar (telegestão bidirecional, 0 a 10 V) e a de observar (contagem de pessoas, acesso por interface de programação) estão contratadas; falta a camada que liga uma à outra | Quadro 3; fontes primárias (São Paulo, 2015 a 2026; ANEEL, 2022) | Só documental: sem acesso aos sistemas, sem verificar a operação nem o estágio da telegestão (2.4; Quadro 1) | Integralmente atendido |
| b) Especificar a interface de integração e implementá-la como interface REST que emula a plataforma | Especificação da semântica (volume por trecho, ocorrência), do contrato e do pacote; implementação; publicações emuladas (4.5 e 5.7) | Interface especificada e implementada; itens fora do contrato recusados; 87.600 itens aceitos sem erro no teste de carga | Quadro 36; CT01, CT31 e CT32 (Apêndice I) | Integração só emulada; a plataforma do município não publica esses dados e a especificação não foi submetida aos órgãos; a taxa de 170 mensagens por segundo é cálculo | Integralmente atendido, no escopo delimitado pelo enunciado (especificar e emular); a integração efetiva não é objetivo e não foi realizada |
| c) Especificar as variáveis e suas faixas | Associação de trechos e postes no GeoSampa; normalização pela régua do trecho; tercis da série de Zurique (3.2, 4.7, 5.2 e 5.3) | Cinco variáveis com universos e partições; 16 trechos e 35 postes associados; tercis de 0,0693 e 0,2946 | Quadros 27, 28 e 34; 5.3 | Faixas de séries de outras cidades, sem contagem de pedestres de São Paulo; os tercis mudam com a série (10,9 % dos blocos mudam de faixa); critério dos tercis é dos autores (3.2.4, 5.3 e 6.3) | Integralmente atendido |
| d) Construir e testar a base de regras e as funções de pertinência, com as restrições da NBR 5101 como limites rígidos | Sete regras de origem normativa ou de literatura; funções trapezoidais; testes por condição; piso e taxa lidos da tabela de classes (4.7 e 5.10) | Nível igual ao esperado em todas as condições testadas | Quadros 28, 29, 37 e 47; CT03, CT04 e CT29 | Não monotonia em duas regras (5.10); a mesma base operada como tabela iguala a inferência nebulosa (5.9) | Integralmente atendido |
| e) Treinar e avaliar o modelo de previsão e verificar se a antecipação reduz o tempo em transição | Treino com partição cronológica; comparação com persistência, média sazonal, semana anterior, regressão linear e floresta aleatória; modos antecipado e reativo (3.3, 5.3 e 5.9) | Erro absoluto médio de 0,042, contra 0,069 da média sazonal e 0,076 da persistência; a antecipação não reduziu o tempo em transição (27,9 % contra 23,3 %) | 5.3; Tabela 6; 5.9; conferência posterior (Apêndice B) | Série de outra cidade; com a série horária, a média sazonal igualava o modelo; na base adotada, a previsão não pode iniciar a descida (6.2.3); o período de 5 min não foi avaliado | Integralmente atendido: as duas avaliações foram feitas, e o resultado negativo da segunda é o da H3 (6.1) |
| f) Implementar o nó e sua comunicação e validar o percurso completo e o comportamento sob falhas | Firmware, MQTT com TLS e credencial por nó, calibração, validade do comando e retorno ao pleno; sessões de 10/10 e 05/12/2026 (4.4, 5.5 e 5.11) | Fluxo completo da publicação ao painel; nas falhas de comunicação, de dados e do dispositivo, a luminária ficou no nível vigente ou foi ao pleno, exceto sem alimentação do controlador, quando apagou; conexão sem credencial e comando forjado recusados | Quadros 38 e 39; Figura 14; registros da porta serial (Apêndice B) | Um único nó físico; cada falha provocada uma vez; o retorno ao pleno não age sem alimentação do nó; telegestão e 0 a 10 V não ensaiados (RI03) | Integralmente atendido |
| g) Demonstrar que a verificação impede a violação do piso e da taxa e que a decisão é auditável | Verificação no caminho do comando; 100 mil casos aleatórios (CT05); suíte em quatro modos e avaliações; reexecução de decisões (5.4 e 5.6) | Zero violações em 667.200 passos; a rampa atuou em 10.203 passos e o piso nunca foi acionado; 842 e 648 decisões reexecutadas iguais às gravadas | 5.4; CT05, CT08, CT27 e CT33; Apêndice B | O piso só foi exercido nos casos aleatórios do CT05; a garantia vale para o ambiente avaliado; iluminância média e uniformidade dependem da instalação (RI01) | Integralmente atendido |
| h) Determinar a latência e confrontá-la com o RNF03 | Trinta repetições, com os dois instantes no relógio do serviço, do evento à telemetria com a iluminância já alterada (5.5) | De 1,03 s a 1,47 s (mediana de 1,25 s), contra 180 s | 5.5; CT17 e CT30 | Um nó, uma rede e nuvem com pouca carga; medida na elevação, porque a descida é em rampa por projeto; pressupõe relógios sincronizados | Integralmente atendido |
| i) Demonstrar que o diagnóstico detecta a falha e apura a divergência, com tolerância derivada do instrumento | Tolerância de 3,4 % pela resolução do sensor; falha total induzida; testes automatizados dos alertas; ensaios de ausência de confirmação e de comunicação (4.4.2, 5.5 e 5.11) | Falha total detectada após três leituras e encerrada na recuperação; razão entre medido e esperado apurada em cada telemetria | 5.5; Quadro 39; CT12, CT16, CT23 e CT25 | Uma única falha total, induzida uma vez; a perda de controle (degradação parcial) só foi exercida em teste automatizado, sem indução na bancada; com comandos espaçados, o alerta demora mais (6.3) | **Parcialmente atendido** (ver 5.3) |
| j) Avaliar a coerência pela aderência e estimar o consumo na bancada e na luminária de referência | Aderência ao envelope nos três regimes; energia por decisão a 40 W e a 440 W; integração sobre a trajetória de ciclo de trabalho na bancada (3.6, 3.8, 5.7 e 5.8) | Aderência de 98,2 %, contra 58,0 % do pleno e 72,2 % do horário fixo; consumo estimado 24,3 % menor que o pleno e 6,7 % maior que o horário fixo na suíte; 37,6 % e 21,4 % menor nas noites reais; na bancada, a descida consumiu 75,9 % do pleno | Tabela 4; 5.7; 5.8; Figura 17 | Envelopes definidos pelos autores; estimativa, sem medição elétrica; na bancada, uma trajetória; a proporcionalidade entre luz e potência é hipótese na luminária de referência; sem extrapolação | Integralmente atendido |

**Balanço:** nove objetivos integralmente atendidos, um parcialmente atendido (i) e nenhum não atendido.

## 5. Pontos que dependem da decisão dos autores

1. **Objetivo i): parcial ou integral?**
   - A favor de **parcial** (recomendação): segue a D-15, que vocês já aceitaram, e a evidência é uma falha total provocada uma vez. Mostra proporcionalidade, que é o que a banca cobra.
   - A favor de **integral**: o enunciado pede "detecta a falha" e "apura a divergência", e as duas coisas aconteceram; a perda de controle não está escrita no enunciado.
   - Risco do integral: contradiz a D-15 e deixa o quadro inteiro sem nenhuma classificação abaixo de "integral", o que a banca pode ler como falta de crítica.
2. **Objetivo b): integral pela exceção da banca, ou parcial?**
   - A favor de **integral** (recomendação): o enunciado já se limita a "especificar … e implementá-la como interface REST que emula a plataforma municipal", que é a exceção prevista pela banca. O texto diz isso com todas as letras e declara que a integração efetiva não foi feita.
   - A favor de **parcial**: mais conservador, mas classificaria como incompleto algo que o objetivo nunca prometeu.
3. **Objetivo f) com o RI03 parcial.** O Quadro 41 liga o RI03 (telegestão e 0 a 10 V) a f). Recomendação: manter f) integral e explicar numa frase que o enunciado de f) se limita ao nó de bancada com MQTT, e que o RI03 depende de instalação real (5.13 [964]). Alternativa: f) parcial.
4. **Objetivo e) integral com o resultado negativo.** Coerente com a nova narrativa da H3 ("avaliada como formulada e rejeitada", adendo à D-64). Alternativa: parcial, se vocês entenderem que o objetivo incluía testar a premissa de iniciar a descida.
5. **Onde e como entra no texto:**
   - **A (recomendação):** subseção nova **7.1 "Avaliação dos objetivos específicos"**, com três elementos:
     - um parágrafo com o critério de 3;
     - o quadro de 4, como Quadro 44 (os Quadros 44–52 dos apêndices passam a 45–53);
     - um parágrafo de balanço, que trata a exceção de b) e o motivo do parcial de i).

     No [1048], a frase "Os objetivos específicos foram atingidos: …" sai, e entra uma remissão ao quadro. "Trabalhos futuros" passa a 7.2. O item 28 depois monta as outras subseções em volta desta (28.4).
   - **B:** decidir agora e aplicar só junto com os itens 27 e 28, numa versão única. Gera menos versões, mas o commit fica grande e mistura três itens.
6. **Seis colunas no quadro.** Recomendação: manter as seis, uma para cada elemento que a banca pede, com as células curtas como acima. Alternativa: juntar "Resultados" e "Evidências" para caber melhor na página.

7. **Achado de passagem (ligado ao item 25): Quadro 27, em 4.7.** Na linha da variável prevista, a justificativa diz: "Antecipa a queda ou a elevação da demanda, permitindo iniciar a transição dentro do limite de taxa … sem consumir a janela que a motiva".
   - Isso descreve a intenção da formulação (2.8, H3), e não a base vigente. Na base vigente, a previsão retém ou eleva o nível e não inicia a descida: 4.7 [783] e 6.2.3.
   - Proposta de troca: "Antecipa a elevação da demanda e, na atenuação, opera como segunda evidência: a descida até a classe mínima só se completa quando observação e previsão concordam (4.7 e 6.2.3)."
   - 2.8 e a H3 (1.6) continuam como estão: são a premissa de partida, como diz a nova redação de 6.2.3.
   - Aplicar junto com o item 26? Recomendação: sim.

## 6. Rascunho dos parágrafos (proposta A)

> **7.1 Avaliação dos objetivos específicos**
>
> O Quadro 44 avalia cada objetivo específico de 1.5.2 pelos procedimentos realizados, pelos resultados obtidos, pelas evidências produzidas e pelas limitações identificadas. Um objetivo foi considerado integralmente atendido quando todas as ações de seu enunciado foram executadas e os resultados respondem ao que ele pede, dentro da delimitação que o próprio enunciado estabelece; parcialmente atendido, quando parte do enunciado não foi executada ou o foi com evidência menor do que a que ele afirma; e não atendido, quando nenhuma parte foi executada. Um objetivo de avaliação é atendido quando a avaliação é feita, qualquer que seja o resultado.
>
> [Quadro 44]
>
> Nove objetivos foram integralmente atendidos, um parcialmente e nenhum deixou de ser atendido. O objetivo b) é considerado integralmente atendido porque seu enunciado se restringe a especificar a interface e a implementá-la como emulação da plataforma municipal: a integração com a plataforma e com a telegestão não foi realizada, não integra os objetivos e figura entre os trabalhos futuros (7.2). Pela mesma razão, o atendimento parcial do RI03 (5.13) não altera a situação do objetivo f), cujo enunciado se limita ao nó de bancada. O objetivo e) é atendido com resultado negativo: a previsão superou as referências simples, e a antecipação não reduziu o tempo em transição (H3, 6.1). O objetivo i) é parcialmente atendido porque a detecção da falha total se apoia numa única falha induzida, provocada uma vez, e a perda de controle não foi provocada na bancada.

**Rascunho para o REBUTTAL (linha 26 e parágrafo):**

> **Item 26.** Agradecemos a indicação. A subseção 7.1 avalia cada objetivo específico pelos procedimentos realizados, pelos resultados, pelas evidências e pelas limitações, com a situação de atendimento classificada segundo critério explícito (Quadro 44). Nove objetivos foram integralmente atendidos e um parcialmente: o do diagnóstico, cuja detecção de falha total se apoia numa única falha induzida. O objetivo da interface de integração é considerado integralmente atendido porque seu enunciado se restringe à especificação e à emulação; o texto declara que a integração efetiva não foi realizada e a mantém entre os trabalhos futuros.

## 7. O que vai para o REVISAR (C97, ao aplicar)

São propostas da IA, a conferir pelos autores:

- o critério de classificação;
- as dez classificações, em especial b), e) e i);
- as limitações escritas no quadro;
- a frase que separa f) do RI03.

Também precisam de conferência a leitura de que a latência do CT17 inclui a iluminância já alterada (firmware: a leitura de antes da troca é descartada) e a afirmação de que a perda de controle nunca foi provocada na bancada.
