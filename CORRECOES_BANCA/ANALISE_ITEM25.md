# Item 25 — Ampliação da discussão científica dos resultados: análise (v101)

Análise da IA, 06/12/2026, sobre a **v101**. Nada aqui foi aplicado: aguarda decisão dos autores (COMO_TRABALHAR, passo 3). Parágrafos `[n]` pela v101 (`tcc_v101/`). Nenhuma fonte nova é proposta: todos os trabalhos citados já estão nas Referências, e o que se diz deles é só o que a 2.10, a 2.9 e a 6.2 já dizem (conferido nas sessões anteriores).

## 1. O apontamento em linguagem simples

A banca quer que o Capítulo 6 discuta os resultados, e não só os relate: comparar cada resultado com os trabalhos correlatos, dizer onde concordam e onde divergem, explicar por que os resultados saíram como saíram, avaliar o que cada técnica acrescentou, e tratar de limitações, representatividade, generalização e aplicação real. E pede três cuidados: (a) separar **causa comprovada** (fator isolado no experimento) de **possível explicação**; (b) não afirmar causa de fator que não foi isolado; (c) afirmações sobre economia, eficiência, segurança urbana e implantação municipal só até onde as evidências vão.

## 2. É um problema verdadeiro?

Em parte. A 6.2 já compara com a literatura ([974]) e, desde o item 9, tem o parágrafo de limitações e aplicação real ([975]); a 6.3 tem 46 parágrafos de limitações. O que falta:

1. **Comparação trabalho a trabalho** (25.1, 25.2): hoje está num parágrafo só ([974]), sem dizer, para cada correlato, o que converge, o que diverge e o que impede a comparação direta.
2. **Causa comprovada × possível explicação**: o texto não faz essa distinção em lugar nenhum, e há **frases que atribuem causa a fator não isolado** (seção 4 abaixo).
3. **Contribuição das técnicas** (25.4): está espalhada (5.9, [971], [972]); falta o balanço por técnica, inclusive da camada de verificação e da comunicação.
4. **Generalização** (25.7): não aparece com esse nome; o que se transfere e o que não se transfere está espalhado em 6.3 ([984], [993], [994]).

E a conferência feita para esta análise achou **dois erros de fato** e **um resultado que muda a leitura da H3** (seção 4).

## 3. O que a banca pede × o que já existe

| Pedido | Já existe (v101) | Falta |
|---|---|---|
| 25.1 Comparar com correlatos | [974] (Pasolini, Buyukkinaci, Sheffield, Pickering/Rudin, Nogueira); [975] (Belloni, Askola, França Filho, Eindhoven, San Diego) | Organização por trabalho, com o resultado daqui ao lado |
| 25.2 Convergências e divergências | [974] diz "convergem" para Pasolini e Buyukkinaci | Divergências explícitas e o limite de cada comparação |
| 25.3 Possíveis explicações | [973] (anomalias), 6.3 [1016], [1019] | Explicação por resultado, com o grau de apoio |
| 25.4 Contribuição das técnicas | [971], [972] (fuzzy), 5.9 (Tabela 5) | Balanço da verificação, da previsão, da comunicação e do registro |
| 25.5 Limitações metodológicas | 6.3 inteira | Só remissão; **uma limitação nova** (H3, seção 4, A1) |
| 25.6 Representatividade dos dados | 3.2.4, 6.3 [977], [993], [994], [1017] | Só remissão na discussão |
| 25.7 Capacidade de generalização | 6.3 [984], [994] (espalhado) | Parágrafo de síntese |
| 25.8 Condições para aplicação real | [975], 6.4 [1024]–[1025], 6.3 | Nada novo (não repetir [975]) |
| Causa comprovada × possível explicação | — | Critério e aplicação aos resultados |
| Não atribuir causa não isolada | — | Corrigir as frases da seção 4 |
| Economia, eficiência, segurança, implantação | 6.3 [996], 6.4 [1026] | Corrigir 6.4 [1026] e "economia" em [970] |

## 4. Achados da conferência (feita pela IA sobre os registros existentes, sem nova execução)

Arquivos lidos: `Codigo/cenarios/resultados/` (base `v6-zurique`, os mesmos que dão os números do texto: conferido que 12.807/45.900 = 27,9 % e 10.699/45.900 = 23,3 % da H3; e que os 17 arquivos somam 667.200 passos).

**A1. A H3 não podia ser sustentada com a base de regras vigente (causa comprovada, por construção).** Na base `v6-zurique`, a previsão só entra em três regras: R3 (prevista alta → classe da via), R5 (observada baixa **e** prevista baixa → classe mínima) e R6 (observada baixa e prevista média → uma abaixo). **Nenhuma regra desce a partir da previsão**: ela só mantém ou eleva o nível em relação ao que a observação sozinha produziria. Conferido nos registros, passo a passo, com as mesmas entradas nos dois modos: o nível emitido do modo antecipado **nunca ficou abaixo** do reativo em nenhum dos 69.120 passos das noites reais de Zurique, dos 13.440 da suíte e dos 69.120 da tabela em degraus. Como a métrica da H3 conta como transição todo ciclo acima da classe mínima na janela baixa (3.6 [532], que já registra que isso "pesa contra o modo antecipado"), a fração do modo antecipado não tinha como ser menor. Consequência: a 2.8 justifica a previsão por **antecipar a queda**, mas a base deu a ela o papel de **contenção** (segunda evidência, 4.7 [781]); o teste da H3 mediu o custo da contenção, e **a antecipação da descida não foi testada**. Isso explica o resultado melhor do que a frase atual de [975] ("o ganho atribuído à previsão depende do que a decisão já observa"), que é possível explicação. **Afeta também o item 27** (classificação da H3; ver seção 7).

**A2. Camada de verificação (pendência da D-19).** Nos 667.200 passos, a correção pelo **piso nunca foi acionada** e a **rampa conteve a descida em 10.203 passos** (1,5 %). O piso nunca atuou porque a saída da inferência já é limitada às classes admitidas (degrau de 0 a 2); a camada só foi exercida abaixo do piso nos 100 mil casos aleatórios do CT05 (Apêndice I). Então: zero violações de taxa = efeito comprovado da rampa; zero violações de piso = efeito da saída limitada da inferência, com a camada como segunda barreira, testada em separado. A 5.4 [882] já diz isso para a suíte (541 passos, piso nunca); falta o total.

**A3. Anomalia das madrugadas mal explicada (5.7 [909] e 6.2 [973]).** O texto diz que o nível 0,556 vem do "volume de via vazia junto à rampa da faixa baixa". Nos registros, o volume observado é 0,02, inteiramente dentro da faixa baixa (fora da rampa); com o mesmo volume, o nível ficou em **0,5 no modo reativo e na tabela em degraus**, e em 0,556 só no modo antecipado com pertinência parcial (degrau 1,78). A causa isolada é a **previsão na faixa de transição entre baixa e média**, que ativa em parte a R6.

**A4. Erro de fato em 6.4 [1026].** "sem deixar a via abaixo do nível que a situação pede" contradiz a Tabela 5: o adaptativo ficou abaixo do nível pedido 97 min (suíte) e 195 min (noites), com déficit médio de 0,8 lux, mas **nunca 2 lux ou mais abaixo**. A [970] diz isso certo.

**A5. Erro de fato em 6.4 [1026].** "24,1 % na descida **medida** em bancada": a energia da bancada é integrada da trajetória do ciclo de trabalho (5.8 [916]), não medida eletricamente.

**A6. Causas não isoladas escritas como causa:**
- [970] "A economia sobre a programação horária, portanto, **depende do padrão de uso da via**": a suíte e as noites reais diferem em vários fatores (cenários feitos para exigir resposta, ocorrências, cidade, janela do horário fixo); o fator não foi isolado. E "economia" contraria a D-20 (é consumo estimado).
- [974] "O custo em luz da atenuação por horário fixo **é o que se esperaria** de parques telegeridos que operam por calendário, como o de Sheffield": Dizon e Pranggono não medem déficit de luz; a frase extrapola o resultado daqui para Sheffield.
- 6.3 [1016] "**Contribuem ainda** a leitura da previsão em três faixas, a elevação imediata da luz e a regularidade do movimento noturno": nenhum desses fatores foi isolado.
- 6.4 [1026] "A previsão **só se justifica** se a plataforma publicar séries de resolução fina, de 5 a 15 min": o experimento de 15 min mede a qualidade da previsão, não o efeito no sistema (6.3 [1017]); 5 min não foi avaliado; e o papel medido da previsão no sistema é a contenção (A1).

Sem problema (causa isolada por comparação controlada ou por construção): [969] invariante; [971] "o desempenho decorre das regras, e não da pertinência parcial" (mesma base como tabela); [971] resolução da série (mesmos dados e modelos, só a resolução muda), desde que lida como qualidade da previsão; 6.3 [1019] não monotonia (grade de 5.10); 5.1 [859] reprovações "atribuídas pelos autores" (já marcada como atribuição).

Varredura de "segurança urbana", "sensação de segurança", "criminal" e "eficiência operacional" nos Capítulos 6 e 7: nenhuma ocorrência.

## 5. Proposta

### Estrutura (decisão 1)

- **Opção A (recomendada):** a 6.2 ganha cinco subseções com os termos da banca, só movendo os parágrafos existentes e acrescentando os novos. A IA avaliadora acha cada pedido pelo título.
  - 6.2.1 Padrões observados nos resultados — [969], [970], [971]
  - 6.2.2 Comparação com trabalhos correlatos: convergências e divergências — P1 + **Quadro 42** + [974]
  - 6.2.3 Causas comprovadas e possíveis explicações — P2 + **Quadro 43** + P3 + [973]
  - 6.2.4 Contribuição das técnicas utilizadas — [972] (movido, sem mudança) + P4
  - 6.2.5 Limitações, representatividade, generalização e aplicação real — P5 + [975]
- **Opção B:** mesmo conteúdo, sem subtítulos, na ordem acima.
- **Opção C:** só os dois quadros e as correções de frase, sem P3–P5.

Na opção A ou B, os Quadros 42–50 passam a 44–52 (sumário, lista de quadros e remissões; os itens 26 e 27 acrescentam quadros depois). Sumário com cinco entradas novas.

### Parágrafo a parágrafo

**6.2.1 — [970], última frase** (A6 e D-20):
> antes: "A economia sobre a programação horária, portanto, depende do padrão de uso da via; a vantagem em luz adequada, não."
> depois: "A redução estimada sobre a programação horária, portanto, variou com o conjunto de cenários, e a vantagem em luz adequada apareceu nos dois; que a diferença venha do padrão de uso da via é explicação provável, cujo fator não foi isolado (Quadro 43)."

[969] e [971]: sem mudança.

**6.2.2 — P1 (novo, antes do quadro):**
> "O Quadro 42 confronta os resultados com os trabalhos correlatos que tratam do mesmo aspecto e indica, para cada um, onde há convergência, onde há divergência e o que impede a comparação direta. Nenhum dos correlatos decide a partir de dado de plataforma municipal existente nem verifica a decisão contra a norma antes da atuação (2.11); a comparação é, por isso, feita aspecto a aspecto, e não entre sistemas equivalentes, e a proximidade entre valores numéricos daqui e de lá não confirma nenhum deles."

**Quadro 42 – Comparação com trabalhos correlatos: convergências e divergências**

| Trabalho correlato | O que fez | Resultado deste trabalho confrontado | Convergência | Divergência e limite da comparação |
|---|---|---|---|---|
| Pasolini et al. (2024) | Comutação de classes por regras fixas de origem normativa, a partir de contagem de veículos por sensores instalados para esse fim, com consumo medido por até um ano em parques reais | A mesma base de regras, operada como tabela em degraus, iguala a inferência nebulosa em segurança, aderência e energia (5.9) | Regras simples, derivadas da norma, bastam para comutar classes | Lá, veículos, sensor próprio e consumo medido em campo; aqui, pedestres, dado emulado e consumo estimado; os valores de consumo não são comparáveis |
| Buyukkinaci et al. (2019) | Comutação entre as classes M3 a M5 por volume e velocidade do tráfego, com economia estimada de cerca de 40 % em via de Istambul | Redução estimada do consumo sobre o fluxo pleno de 24,3 % na suíte e de 37,6 % nas noites reais (5.8) | Ordem de grandeza da redução estimada | Vias veiculares, outra norma e outro perfil de tráfego; as duas reduções são estimativas, e a semelhança não valida nenhuma delas |
| Belloni et al. (2024) | Agendas de comutação e dimerização sobre dados de tráfego previstos, numa cidade italiana, com medições de campo, simulação luminotécnica e análise custo-benefício | A antecipação pela previsão não reduziu a fração da janela de baixa demanda em transição (H3, 6.1) | Não há medida comum | Divergência aparente: aqui a previsão entra numa decisão que já reage ao volume a cada 5 min, e a base só lhe permite reter o nível (Quadro 43); a pergunta testada é outra, e o resultado não contradiz aquele trabalho |
| Nogueira (2024) | Adaptação dinâmica por otimização distribuída de restrições, com sensoriamento local em cada poste, avaliada em simulação | Decisão central sobre dado emulado no formato da plataforma, executada por nó físico de bancada, com verificação normativa antes da atuação (5.4 e 5.11) | Finalidade, o nível adaptado ao uso da via, e ausência de ensaio em campo | Premissa da percepção: sensor a implantar, lá, e plataforma existente, aqui; não há métrica comum, e o desempenho dos dois não é comparado |
| Dizon e Pranggono (2022) | Parque telegerido de Sheffield operado por calendário solar | Programação por horário fixo abaixo do nível pedido em 349 dos 625 min com exigência na suíte e em 87 dos 1.935 min das noites reais (5.9) | Capacidade de controle instalada e não acionada por dado da via | Aquele estudo não mede o nível entregue diante da movimentação; o déficit daqui foi medido em cenários sintéticos e em noites de outra cidade, e não em Sheffield |
| Galič e Gellert (2021); Perry (2020) | Eindhoven: câmeras e sensores acústicos acionando cenários de luz, com finalidade comportamental. San Diego: imagens de câmeras instaladas em postes para a gestão da cidade passaram a ser acessadas pela polícia | Entrada restrita a grandezas agregadas da via; nenhum dado pessoal no contrato da interface (4.8 e 5.6) | O risco da integração é o desvio de finalidade | Aqui a finalidade é fotométrica e a decisão é confrontada com a classe; a governança da plataforma de origem não foi avaliada |
| Askola et al. (2022) | Redução de 10 % da vida útil sob comutação entre 100 % e 20 % a cada 30 s, e de 0 a 2 % para taxa realista de ciclos | 20 mudanças de nível de ao menos 6 % em oito noites reais (5.9) | Regime de poucas mudanças por noite, muito abaixo do ensaio acelerado daquele estudo | A vida útil não foi medida aqui, e o emissor da bancada é fita de LED, e não luminária viária |
| França Filho e Tavares (2025) | Disponibilidade, consumo e estratégias de manutenção avaliados por redes de Petri estocásticas antes da implantação | Diagnóstico detecta a falha total e a perda de controle em bancada (5.5 e 5.11) | O monitoramento do ativo como condição da operação | Lá, modelo antes da implantação; aqui, detecção ensaiada num nó, sem estratégia de manutenção avaliada |
| Hiroki (2021) | Joinville consome dados de mobilidade de plataforma privada no planejamento, com redução medida do tempo de percurso | Dado urbano de terceiros consumido em laço fechado sobre a iluminação, em bancada e emulado (5.11) | O município pode incorporar dado urbano externo à sua decisão | Lá, decisão humana e resultado medido em operação; aqui, decisão automática e sem integração efetiva |
| Rudin (2019); Pickering, Cohen e De Baets (2026) | A interpretabilidade decorre de restrições deliberadas, e não do formalismo; modelos interpretáveis alcançam desempenho comparável | A tabela em degraus iguala a inferência nebulosa (5.9) | A pertinência parcial não é condição do desempenho nem da legibilidade da base | Aqueles trabalhos tratam de modelos em geral, e não de iluminação; a convergência é de argumento, e não de medida |
| Alshiekh et al. (2017) | Escudo que corrige a ação de agente de aprendizado por reforço só quando ela violaria a especificação | A rampa conteve a descida em 10.203 dos 667.200 passos, e nenhum violou o piso ou a taxa (5.4 e Quadro 43) | Correção mínima interposta entre a decisão e a atuação | Analogia de arquitetura: lá, especificação formal e agente que aprende; aqui, norma técnica e regras fixas |

Fonte: Elaborado pelos autores (2026).

(Hiroki, França Filho e Alshiekh podem sair se o quadro ficar longo: são os de menor ligação com um resultado medido.)

**6.2.2 — [974], só a frase de Sheffield** (A6):
> antes: "O custo em luz da atenuação por horário fixo é o que se esperaria de parques telegeridos que operam por calendário, como o de Sheffield (Dizon; Pranggono, 2022)."
> depois: "Dizon e Pranggono (2022) descrevem, em Sheffield, um parque telegerido que opera por calendário; aquele estudo não mede o nível entregue diante da movimentação, e o déficit medido aqui para a programação horária indica o que esse modo de operação deixa de atender quando o uso da via foge do calendário, nos cenários avaliados."

**6.2.3 — P2 (novo, critério):**
> "Os resultados distinguem-se a seguir pelo apoio da explicação. Considera-se causa comprovada experimentalmente aquela cujo fator foi isolado, por comparação controlada, em que as mesmas entradas são processadas com um único componente trocado, ou por decorrer da construção do sistema e ter sido conferida em todos os passos registrados. Considera-se possível explicação aquela compatível com os dados, mas cujo fator não foi isolado; ela é apresentada como hipótese, e não como causa. O Quadro 43 aplica essa distinção aos principais resultados e indica o que isolaria cada fator ainda não isolado."

**Quadro 43 – Resultados, causas comprovadas e possíveis explicações**

| Resultado | Causa comprovada e como foi isolada | Possível explicação, não isolada | O que a isolaria |
|---|---|---|---|
| Nenhuma violação do piso nem da taxa em 667.200 passos (5.4) | Taxa: a rampa do nó conteve a descida em 10.203 passos, em que o alvo decidido, aplicado de imediato, excederia a taxa (construção, conferida em todos os passos). Piso: a saída da inferência limita-se às classes admitidas, e a correção pelo piso nunca foi acionada; a camada foi exercida abaixo do piso nos 100 mil casos aleatórios do CT05 | — | Operação em campo, com o controlador da telegestão |
| Aderência do regime adaptativo maior que a do fluxo pleno e a do horário fixo (5.7) | A decisão por regras: com a mesma base operada como tabela, a aderência é a mesma (Tabela 4) | Parte da diferença decorre de os envelopes serem definidos com as mesmas classes que as regras empregam (3.6 e 6.3) | Envelope ou critério de luz adequada definido por terceiros |
| Consumo estimado do adaptativo acima do horário fixo na suíte (106,7 %) e abaixo nas noites reais (78,6 %) (5.8) | — | Composição dos cenários: a suíte reúne situações concebidas para exigir a classe da via, como fluxo intenso de madrugada, ocorrência e silêncio da plataforma, nas quais o horário fixo atenua e o adaptativo não | Comparar os regimes por tipo de cenário nas mesmas noites |
| Fração da janela de baixa demanda em transição maior com a previsão (27,9 % contra 23,3 %) (5.9) | Desenho da base: nenhuma regra desce a partir da previsão (R3 e R6 retêm ou elevam; R5 exige a previsão também baixa). Com as mesmas entradas, o nível do modo antecipado nunca ficou abaixo do reativo nos 69.120 passos das noites reais nem nos 13.440 da suíte | — | Se uma regra de descida antecipada reduziria a fração, como supõe 2.8, exige nova versão da base, com protocolo próprio |
| Vantagem do modelo sobre a melhor referência simples com série de 15 min, e não com a mesma série somada por hora (Tabela 6) | Resolução da série: mesmos dados, modelos e critério, só a resolução muda (qualidade da previsão) | No sistema, com a série horária de Melbourne, a média sazonal igualava o modelo; contribuiriam a leitura em três faixas, a elevação imediata e a regularidade noturna (6.3) | Avaliar o sistema completo com as duas resoluções |
| Modelo treinado não substituível pela média sazonal no sistema, com série de 15 min (acerto da contenção de 70,7 % contra 62,4 %) (5.9) | Substituição controlada: mesmas noites e mesma base, só o previsor muda | — | — |
| Pertinência parcial substituível pela tabela; mais inversões de sentido (140 contra 86) (5.9) | Substituição controlada: mesma base e mesmos tercis, só a forma de execução muda | As inversões a mais viriam da resposta graduada a oscilações pequenas do volume junto às fronteiras | Oscilação controlada de amplitude variável |
| Nível 0,006 acima do envelope no início dos dois cenários de madrugada (5.7) | Previsão na faixa de transição entre baixa e média, que ativa em parte a regra de uma classe abaixo: com o mesmo volume observado, inteiramente na faixa baixa, o nível ficou em 0,5 no modo reativo e na tabela, e em 0,556 só no modo antecipado com pertinência parcial | — | — |
| Menos luz perdida com a previsão quando a contagem falha no início da noite (0,318 contra 0,343 do pleno) (5.9) | Pares sintéticos: mesmo cenário com e sem a falha, só o modo muda | — | Diferença pequena, em dois pares; repetir com mais pares |
| Seis das doze conferências de bancada reprovadas (5.1) | — | Deslocamento do sensor e do segmento, sem fixação mecânica, e ajustes no difusor (atribuição dos autores) | Fixação mecânica e repetição das conferências |

Fonte: Elaborado pelos autores (2026), com dados sintéticos, dados de outra localidade (Stadt Zürich, 2026) e dados coletados pelo protótipo.

**6.2.3 — P3 (novo, a H3):**
> "O resultado da H3 tem causa identificada na própria construção do sistema. A subseção 2.8 justificava a previsão pela possibilidade de antecipar a queda da movimentação e iniciar a descida antes de observá-la. A base de regras deu à previsão outro papel: ela mantém a classe da via quando prevista alta, segura o nível uma classe abaixo quando prevista média e é exigida, junto com a observação, para levar o nível à classe mínima; nenhuma regra desce a partir dela. Com as mesmas entradas, o nível do modo antecipado nunca ficou abaixo do reativo, e a fração em transição não poderia ser menor. O teste da H3 mediu, assim, o custo dessa contenção, que é a mesma que sustenta a função de segunda evidência (4.7 e 5.9), e não o ganho da antecipação da descida, que não foi testada."

**6.2.3 — [973], duas frases** (A3):
> 1ª anomalia, antes: "…por 5 min e por 15 min, efeito da rampa da faixa baixa com via vazia, e não de falha da decisão (5.7)."
> depois: "…por 5 min e por 15 min, efeito da previsão na faixa de transição entre baixa e média, que ativa em parte a regra de uma classe abaixo, e não de falha da decisão (5.7 e Quadro 43)."
> fim, antes: "E a hipótese H3 teve resultado contrário ao esperado, como discutido em 6.1."
> depois: "E a hipótese H3 teve resultado contrário ao esperado, pela causa exposta acima."

**5.7 [909], mesma correção** (para não ficar duas explicações):
> antes: "…na ocorrência na madrugada, com o volume de via vazia junto à rampa da faixa baixa."
> depois: "…na ocorrência na madrugada, com a previsão na faixa de transição entre baixa e média; com o mesmo volume, o nível ficou em 0,5 no modo reativo e na tabela em degraus."

**6.2.4 — [972]:** movido para cá, sem mudança.

**6.2.4 — P4 (novo, depois de [972]):**
> "Quanto às demais técnicas, a contribuição medida é desigual. A camada de verificação sustenta o resultado mais robusto: a rampa conteve a descida em 10.203 dos 667.200 passos verificados, cerca de 1,5 %, e em nenhum deles o decréscimo excedeu a taxa; a correção pelo piso não foi acionada nas execuções, porque a saída da inferência já se limita às classes admitidas, e foi exercida nos casos aleatórios do CT05 (5.4 e 5.6). O modelo de previsão contribuiu como segunda evidência, e não como antecipação: no sistema, com série de 15 min, não foi substituível pela média sazonal pelo critério fixado, por acertar mais a contenção, 70,7 % contra 62,4 %, mas não reduziu o tempo em transição (Quadro 43), e sua vantagem sobre as referências simples desaparece com a série horária (Tabela 6). A comunicação por MQTT com TLS e credencial por dispositivo recusou o comando forjado, as telemetrias falsas não entraram no registro (5.11), e o registro de cada decisão permitiu reexecutá-las com resultado idêntico (CT33, 5.6). A contribuição de cada técnica em operação real, que dependeria da integração e dos dados do município, não foi medida."

**6.2.5 — P5 (novo, antes de [975]):**
> "Quanto ao alcance, as limitações metodológicas estão discriminadas em 6.3: critérios dos autores no envelope, nos tercis e nas faixas horárias, bancada em escala reduzida, consumo estimado, e não medido, e ensaios de falha executados uma vez. Quanto à representatividade, nenhum resultado provém de movimentação medida em São Paulo; as séries de Zurique e de Melbourne contam passagens, e não ocupação, e o que se transfere delas ao município está em 3.2.4. A capacidade de generalização é, por isso, desigual. A separação entre decisão e verificação e a garantia que ela produz foram verificadas apenas na classe adotada, mas não dependem dos dados nem da técnica de decisão, por operarem sobre o nível emitido e os parâmetros lidos da tabela de classes (4.7); a extensão a outras classes não foi ensaiada. O procedimento — interface, régua por trecho, tercis, treino e avaliação — transfere-se como método. Os valores numéricos — tercis, erro da previsão, frações de energia, aderência e tempos da bancada — valem só para as condições avaliadas e teriam de ser recalculados com dados do município e medidos em equipamento de campo."

**6.2.5 — [975]** (o parágrafo do item 9): fica. **Decisão 3:** harmonizar uma oração com A1?
> antes: "…e a resposta foi negativa (H3, 6.1), o que não contradiz aquele trabalho, mas indica que o ganho atribuído à previsão depende do que a decisão já observa."
> depois: "…e a resposta foi negativa (H3, 6.1), o que não contradiz aquele trabalho: na base aqui empregada, a previsão só retém o nível, e a antecipação da descida não foi testada (Quadro 43)."

### Fora da 6.2 (mesmo princípio; o item 25 vale para o capítulo de análise)

- **6.3 [1016]** (A6): "Contribuem ainda a leitura da previsão em três faixas pelas regras, a elevação imediata da luz e a regularidade do movimento noturno." → "Outras explicações possíveis, cujos fatores não foram isolados, são a leitura da previsão em três faixas pelas regras, a elevação imediata da luz e a regularidade do movimento noturno."
- **6.3, parágrafo novo depois de [1019]** (limitação metodológica de A1; **decisão 4**): "A base de regras não contém regra que inicie a descida a partir da previsão: a previsão só mantém ou eleva o nível em relação ao modo reativo (Quadro 43). A avaliação da H3 mediu, por isso, o efeito da contenção, e não o da antecipação da descida suposta em 2.8, que exigiria nova versão da base e nova execução da avaliação." (+ remissão no trabalho futuro de 7.1 que já trata de condicionar a R4 à previsão: "e de acrescentar regra de descida antecipada, avaliada com protocolo próprio").
- **6.4 [1026]** (A4, A5, A6):
  - "24,1 % na descida medida em bancada" → "24,1 % na descida registrada em bancada";
  - "sem deixar a via abaixo do nível que a situação pede" → "sem deixar a via 2 lux ou mais abaixo do nível que a situação pede";
  - "A previsão só se justifica se a plataforma publicar séries de resolução fina, de 5 a 15 min." → "A vantagem do modelo de previsão sobre as referências simples só apareceu com série de 15 min, e a resolução de 5 min da interface não foi avaliada; no sistema, o papel medido da previsão foi o de segunda evidência, e não o de antecipação (6.2.3)."
- **6.1 e Capítulo 7:** não mexer agora; a H3 é reescrita no item 27 e as conclusões no item 28, já com A1 e A2.

### Código (decisão 2)

A conferência de A1 e A2 foi feita por comandos avulsos. Se os autores aprovarem os números no texto, a IA grava um script versionado (`Codigo/cenarios/conferencia_h3_e_verificacao.py`), que lê os resultados existentes e grava `resultados/conferencia_h3_e_verificacao.json`, mais uma linha no Apêndice B (Quadro 43 → 45 depois da renumeração), declarada como análise feita depois dos resultados, sem critério prévio.

## 6. Por que isso resolve o apontamento

- 25.1 e 25.2: título 6.2.2 com os termos da banca e um quadro com colunas "Convergência" e "Divergência e limite da comparação", um correlato por linha.
- 25.3 e a frase da causa comprovada: título 6.2.3 com os termos da banca, critério explícito (P2) e quadro com as duas colunas separadas; as frases que atribuíam causa a fator não isolado foram corrigidas ([970], [974], 6.3 [1016], 6.4 [1026]).
- 25.4: título 6.2.4 com o termo da banca e o balanço de cada técnica.
- 25.5 a 25.8: título 6.2.5 com remissões, sem repetir a 6.3 nem o [975].
- Última frase da banca (economia, eficiência, segurança, implantação): "economia" → "redução estimada"; 6.4 corrigida; nenhuma afirmação de segurança urbana no capítulo.

> **Nota (06/12/2026, adendo à D-64):** a redação desta análise sobre a H3 ("o teste mediu o custo da contenção", limitação nova em 6.3) foi substituída a pedido dos autores. Na v102: a H3 foi formulada antes da implementação; a exigência de concordância entre observação e previsão para atenuar foi decisão de projeto durante o desenvolvimento (proteção contra o erro de contagem, 4.7); a hipótese foi avaliada como formulada e rejeitada; sem parágrafo novo em 6.3. Ver DECISOES, adendo à D-64.

## 7. O que isto muda nos itens 26, 27 e 28 (para decidir lá, não agora)

- **H3 (item 27):** com A1, a hipótese, **na forma testada**, não se sustenta, mas a premissa que a motivou (antecipar a descida) não foi testada. As duas leituras possíveis no vocabulário da banca: "não sustentada" (27.3), com a justificativa de A1; ou "avaliada de maneira inconclusiva" (27.4), por o teste não poder dar resultado oposto. A IA tende à primeira, com a ressalva escrita: o resultado é claro para o sistema construído.
- **H2 (item 27):** A2 dá o número pedido na D-19 (10.203 atuações da rampa; piso nunca acionado).
- **Objetivo e) (item 26):** a parte "verificar se a antecipação reduz o tempo em transição" foi executada; o resultado foi negativo, e a antecipação da descida não foi testada.

## 8. Rascunho do parágrafo do rebuttal

> **Item 25.** Agradecemos a indicação. A seção 6.2 foi reorganizada em cinco subseções. Em 6.2.2, o Quadro 42 compara os resultados com cada trabalho correlato, com as convergências, as divergências e o que impede a comparação direta (25.1 e 25.2). Em 6.2.3, adotamos critério explícito para distinguir causa comprovada experimentalmente de possível explicação, e o Quadro 43 o aplica aos principais resultados (25.3); a revisão mostrou que o resultado da H3 decorre da própria base de regras, em que a previsão só retém o nível, o que foi conferido em todos os passos registrados e declarado como limitação em 6.3. Em 6.2.4, avaliamos a contribuição de cada técnica (25.4), e em 6.2.5, as limitações, a representatividade, a generalização e as condições de aplicação real, com remissão a 6.3, 3.2.4 e 6.4 (25.5 a 25.8). Corrigimos as frases que atribuíam causa a fator não isolado e as que excediam a evidência sobre consumo (6.2, 6.3 e 6.4).

## 9. Decisões pedidas aos autores

1. Estrutura: A (subseções), B (sem subtítulos) ou C (só quadros e correções)?
2. Números novos (10.203 atuações; nenhum passo antecipado abaixo do reativo) no texto, com script versionado e linha no Apêndice B?
3. Harmonizar a oração de Belloni em [975] com A1?
4. Limitação nova em 6.3 e acréscimo no trabalho futuro de 7.1?
5. Quadro 42 com 11 linhas ou sem Hiroki, França Filho e Alshiekh?
