# Item 9 — Ampliação da fundamentação bibliográfica: análise (v99)

Análise da IA, 06/12/2026, sobre a **v99**. Nada aqui foi aplicado: aguarda decisão dos autores (COMO_TRABALHAR, passo 3). Parágrafos `[n]` pela v99 (`tcc_v99/`).

## 1. O apontamento em linguagem simples

A banca achou afirmações técnicas sem fonte fora do Capítulo 2 e pede: (a) fonte para cada afirmação científica ou técnica; (b) que as decisões tomadas pelos próprios autores apareçam como decisões, com a justificativa, e não como conhecimento consolidado; (c) na discussão, mais confronto com a literatura sobre limitações e aplicação real.

## 2. É um problema verdadeiro?

Sim, mas menor do que parece. A maior parte das escolhas já vem justificada, e várias já estão marcadas como dos autores ("critério dos autores" em 4.7 [770] e [773]; "decisão de projeto dos autores" em [786]; 4.10 inteira como "proposta dos autores"; envelope em 3.6 [536]). O que falta é: (1) a Introdução (1.1 e 1.2) não cita nada, só remete a 2.4; (2) propriedades atribuídas a tecnologias (MQTT, modelo relacional, Kafka, JWT etc.) sem a documentação de cada uma; (3) uma dúzia de limiares e escolhas dos autores escritos como se fossem fato; (4) a 6.2 compara pouco com a literatura quanto a limitações e aplicação real.

## 3. Correspondência das seções (a banca usou a numeração da v81)

| Banca | v81 | v99 |
|---|---|---|
| 9.1 | 1.1 Contextualização | 1.1 |
| 9.2 | 1.2 Termos-chave | 2.2 |
| 9.3 | 1.4 Problema de pesquisa | 1.2 |
| 9.4 | 1.6 Justificativa | 1.7 |
| 9.5 | 3.2 Arquitetura do sistema | 4.2 |
| 9.6 | 3.7 Mecanismo de decisão | 4.7 |
| 9.7 | 3.9 Procedimentos e avaliação | 3.6 |
| 9.8 | 3.12.6 Desenho da arquitetura | 4.2.1 a 4.2.4 |
| 9.9 | 3.12.6.4 Arquitetura de referência | 4.10 |
| 9.10 | 3.13.1 Modelo conceitual | 4.9.1 |
| 9.11 | 5.2 Discussão | 6.2 |
| 9.12 | 5.4 Implicações | 6.4 |

## 4. O que fazer, seção por seção

Legenda da coluna "Como": **F** = citar fonte que já está nas Referências; **N** = fonte nova (só entra depois de aberta e conferida pela IA, e com item no REVISAR); **A** = identificar como decisão ou critério dos autores, com a justificativa que o texto já dá; **R** = remissão interna.

### 9.1 — 1.1 Contextualização

| `[n]` | Afirmação | Como |
|---|---|---|
| [280] | "dezenas de milhares de câmeras e detecção automática de eventos" | F: São Paulo (2022; 2026b) |
| [280] | "mais de seiscentos mil pontos, quase integralmente convertido para tecnologia de estado sólido" | F: São Paulo (2015; 2021). **Ajuste:** 2.4 diz "cerca de 90 % convertido em 2021"; "quase integralmente" exagera → "em sua maior parte" |
| [280] | "concessão que obriga a instalação de telegestão em cada luminária, com controle remoto de intensidade" | F: São Paulo (2015) |
| [280] | "O que não existe é a ligação entre as duas coisas" | R: 2.4 (Quadro 3, "não há registro público de que ela opere") |

### 9.3 — 1.2 Problema de pesquisa

| `[n]` | Afirmação | Como |
|---|---|---|
| [283] | Fluxo pleno ilumina acima do necessário na baixa demanda | F: ABNT (2024, 6.10, recomenda reduzir em baixa movimentação); Pasolini et al. (2024) |
| [283] | Horário fixo pode deixar a via sem luz suficiente quando ocupada | F: Dizon e Pranggono (2022, operação por calendário) + R: resultado de 5.9 (déficit do horário fixo) |
| [285] | Smart Sampa e telegestão "documentadas em 2.4" | F: citar já aqui São Paulo (2015; 2022) além da remissão |

### 9.4 — 1.7 Justificativa

Já reescrita no item 10 com fontes em quase todo ponto. Só falta fonte no fim de [338] ("decidir sob informação imprecisa é problema legítimo de inteligência artificial") → F: Zadeh (1965); Mamdani e Assilian (1975). Nada mais.

### 9.2 — 2.2 Termos-chave

| `[n]` | Afirmação | Como |
|---|---|---|
| [355] | Definição de cidade inteligente, sem fonte | F: Alves, Dias e Seixas (2019) **se** o artigo trouxer definição (conferir no texto); senão N: uma definição normativa aberta (a conferir) |
| [356] | "a instrumentação da cidade deixou de ser proposta e passou a ser infraestrutura instalada e contratada" | F: São Paulo (2015; 2023) + R: 2.4 |
| [358] | IoT em camadas | já citada (Lin et al., 2017) |
| [362] | inferência nebulosa "técnica consolidada… adequada quando o conhecimento existe em forma linguística" | já citada (Zadeh; Mamdani e Assilian); acrescentar Pickering, Cohen e De Baets (2026), que trata disso |

### 9.7 — 3.6 Procedimentos e avaliação

| `[n]` | Afirmação ou escolha | Como |
|---|---|---|
| [527] | Partição cronológica; referências de persistência e média sazonal | F: Lana et al. (2018), **se** trouxer (conferir); senão N: Hyndman e Athanasopoulos, *Forecasting: principles and practice* (OTexts, acesso aberto), que define os dois métodos de referência e a avaliação cronológica |
| [532] | Janela de baixa demanda = abaixo do tercil inferior e sem ocorrência | A |
| [534] | Déficit = mais de 0,02 abaixo do pedido; subida "brusca" ≥ 0,1 num passo | A (os dois limiares são dos autores) |
| [535] | Limiar de 15 %, critério de 20 % e tolerância de 2 pontos percentuais | A (o de 6 % já tem fonte; o texto já diz "o protocolo fixou") |

### 9.6 — 4.7 Mecanismo de decisão

| `[n]` | Afirmação ou escolha | Como |
|---|---|---|
| [772] | Meia largura das rampas = um quarto da faixa mais estreita | A ("regra fixada na primeira versão da base" → "critério dos autores") |
| [777] | Saída triangular simétrica em cada degrau; interpolação **linear** entre as iluminâncias das classes | A (a norma fixa as classes, não o que há entre elas) |
| [779] | Sem regra ativada → pleno | A, remetendo a [786] |
| [781] | Previsão como "segunda evidência" contra erro de contagem | A (é desenho dos autores; a eficácia é medida em 5.9) |
| [784] | Elevação livre de limite | F: ABNT (2024, 6.10.2), **se** a norma limitar só o decréscimo (conferir o texto da norma); senão A |
| [784] | Passo de 5 s, queda de 0,008 por passo | A (confirmado pelos autores) |
| [787] | Volume vale 15 min (três períodos) | A |
| [788] | "É também o que tornaria a proposta admissível para uma concessionária regulada" | Sem fonte possível → reescrever como avaliação dos autores ("na avaliação dos autores, …") ou retirar |

### 9.5 e 9.8 — 4.2 Arquitetura do sistema (4.2.1 a 4.2.4)

| `[n]` | Afirmação ou escolha | Como |
|---|---|---|
| [616] | "o Smart Sampa não disponibiliza interface pública" | F: São Paulo (2022, termo trata o acesso por interface "caso a caso"); São Paulo (2026a) + R: 2.4 |
| [620] | Decisão fora do nó; "mesma topologia da telegestão contratada" | A (a decisão) + F: São Paulo (2015) (centro de controle comanda) |
| [620] | "condição prática para qualquer sistema em escala municipal" | A (avaliação dos autores) |
| [621]–[624] | Serviço de decisão fora da plataforma: três razões | A ("decisão de projeto dos autores") + F: Galič e Gellert (2021) na razão de proteção de dados [622]; [624] já cita Anthony Jnr (2024) |
| [645] | Desacoplamento produtor–consumidor permite novos nós sem mudar o serviço | F: OASIS (2019) (modelo publicar/assinar) |
| [648] | Canal cifrado, credencial e regra de acesso por nó | F: OASIS (2019, capítulo de segurança) |
| [657] | Máquina virtual e não plataforma como serviço; camada gratuita | A (já justificada; só marcar) |
| [663] | "Mensagens podem ser reordenadas ou reentregues" | F: OASIS (2019): reentrega na qualidade de serviço 1. **Conferir** a ordenação na especificação: se ela garante ordem por tópico, reescrever como "reentregues, e a ordem não é garantida entre tópicos distintos" |
| [664] | Sem retenção (comando retido seria aplicado na reconexão); última vontade marca o nó sem comunicação | F: OASIS (2019) (retenção e mensagem de última vontade) |

### 9.10 — 4.9.1 Modelo conceitual

| `[n]` | Afirmação ou escolha | Como |
|---|---|---|
| [807] | Modelo relacional; integridade referencial impede decisão sem ponto, classe e versão | A (a escolha) + N: Codd (1970), artigo que propôs o modelo relacional, e a documentação do PostgreSQL sobre chave estrangeira (hoje só na Bibliografia consultada; passaria às Referências) |
| [808] | Parâmetros normativos em tabela | A (decisão dos autores, ligada ao RF09) |
| [814] | Em escala, particionamento por tempo e armazenamento de série temporal | N: documentação do PostgreSQL (particionamento) + A (avaliação) |

### 9.9 — 4.10 Arquitetura de referência

Já declarada inteira como "proposta dos autores, sem implantação nem ensaio" ([837], [852]). O que falta é a fonte das **propriedades** atribuídas a cada tecnologia:

| `[n]` | Propriedade afirmada | Como |
|---|---|---|
| [844] | Kafka: partição preserva a ordem e retém os eventos | N: documentação do Apache Kafka |
| [847] | "as redes de campo de telegestão, de baixa taxa, têm capacidade limitada de mensagens" | F: Associação Brasileira das Concessionárias de Iluminação Pública (2024b), **se** o guia tratar disso (conferir); senão A |
| [847] | Agenda residente no controlador | já com R: 4.5 e São Paulo (2015) |
| [849] | OpenID Connect; token JWT de curta duração | N: especificação OpenID Connect Core 1.0 e RFC 7519 (JWT) |
| [850] | Kubernetes substitui contêineres com falha | N: documentação do Kubernetes |
| [844]–[850] | Kong, Redis, MLflow, TimescaleDB, Vault, OpenTelemetry, Prometheus, Grafana | Já ditos "exemplos, e não escolha definitiva" ([852]); citar só as propriedades das linhas acima. As demais ferramentas iriam à Bibliografia consultada, se os autores quiserem |

### 9.11 — 6.2 Discussão

[974] já confronta com Pasolini et al. (2024), Buyukkinaci et al. (2019), Dizon e Pranggono (2022), Pickering, Cohen e De Baets (2026), Rudin (2019) e Nogueira (2024). Falta o que a banca pediu: **limitações** e **aplicação real**. Proposta de um parágrafo novo depois de [974], só com fontes que já estão nas Referências:

- **Previsão × H3:** Belloni et al. (2024) usaram a previsão de tráfego para comandar a iluminação; aqui a antecipação não reduziu o tempo em transição (H3 não confirmada) — confronto direto, com a ressalva de que lá a via é veicular (conferir no artigo o que eles mediram).
- **Modelo de previsão:** o XGBoost superar as referências em dado tabular é coerente com Grinsztajn, Oyallon e Varoquaux (2022); a perda de vantagem na série horária, com a dependência da resolução discutida por Lana et al. (2018) (conferir).
- **Mudanças de nível × vida útil:** Askola et al. (2022) mediram o efeito do controle adaptativo na vida útil da luminária; o número de mudanças da 5.9 é o dado que permitiria transpor essa conclusão (conferir o que eles concluem).
- **Diagnóstico × manutenção:** França Filho e Tavares (2025) modelam manutenção de iluminação inteligente; o diagnóstico por razão medido/esperado é a entrada que esses modelos pressupõem (conferir).
- **Aplicação real e privacidade:** a integração com plataforma de videomonitoramento é o ponto em que os casos de Eindhoven (Galič; Gellert, 2021) e de San Diego (Perry, 2020) mostram risco de desvio de finalidade; a arquitetura limita a entrada a grandezas agregadas, mas não resolve a governança (remeter a 6.3 e 2.9).

Observação: o item 25 (discussão: correlatos, causa comprovada × possível explicação) mexe na mesma 6.2. Proposta: aqui entra só esse parágrafo; o item 25 trata o resto.

### 9.12 — 6.4 Implicações

| `[n]` | Afirmação | Como |
|---|---|---|
| [1023] | Capacidades já contratadas | F: São Paulo (2015; 2022) |
| [1024] | Redação de termo aditivo | já declarada como dos autores |
| [1026] | Padrão "a IA propõe, uma camada de regras verifica antes de atuar" | A (avaliação dos autores) + opcional N: literatura de "escudo de segurança" (*shielding*) para sistemas com aprendizado, por exemplo Alshiekh et al. (2018), acesso aberto no arXiv (conferir). Dá respaldo à frase sem mudar a conclusão |

## 5. Forma de identificar as decisões dos autores

Uma expressão só, em todo o texto, para a banca reconhecer: **"critério dos autores"** para limiar ou valor e **"decisão de projeto dos autores"** para escolha de arquitetura, seguida da justificativa que o texto já dá. Correção pontual: muda-se o mínimo.

## 6. Fontes novas (todas de acesso aberto; nenhuma entra sem ser aberta e conferida)

Mínimo indispensável: Codd (1970) ou a documentação do PostgreSQL (4.9.1); documentação do Apache Kafka, OpenID Connect Core 1.0, RFC 7519 e documentação do Kubernetes (4.10). Condicionais: Hyndman e Athanasopoulos (3.6, se Lana et al. não servir); definição de cidade inteligente (2.2, se Alves et al. não servir); Alshiekh et al. (2018) (6.4, opcional).

## 7. Por que isso resolve

Cada afirmação técnica das seções apontadas passa a ter fonte, remissão a resultado próprio ou marca de decisão dos autores — as três formas que a própria banca aceita ("referências bibliográficas, normas técnicas, documentação oficial ou evidências experimentais"). A matriz do rebuttal pode listar, por subitem 9.1–9.12, o que foi feito.

## 8. Rascunho do parágrafo do rebuttal

> Agradecemos a observação. Revisamos as seções indicadas (na numeração atual, 1.1, 1.2, 1.7, 2.2, 3.6, 4.2, 4.7, 4.9.1, 4.10, 6.2 e 6.4). As afirmações sobre a infraestrutura do município passaram a citar diretamente os documentos contratuais e oficiais; as propriedades atribuídas às tecnologias empregadas — o protocolo MQTT, o modelo relacional e os componentes da arquitetura de referência — passaram a citar a especificação ou a documentação oficial de cada uma; e os limiares e escolhas que são dos autores foram identificados como "critério dos autores" ou "decisão de projeto dos autores", com a justificativa correspondente. Na discussão (6.2), os resultados passaram a ser confrontados com a literatura também quanto às limitações da solução e às condições de aplicação real.
