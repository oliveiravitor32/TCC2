# Checkup da v107 — itens 21 a 30 e Considerações finais da devolutiva

Data: 07/12/2026. Base: `CORRECOES_BANCA/tcc_v107/` (parágrafos `[n]`), `DEVOLUTIVA.md`, `REBUTTAL.md`, `DECISOES.md` (até D-75) e `PENDENTES_v107.md`.
Conferências feitas no código e nos resultados (só leitura):
- `cadastro/associar.py` sobre `cadastro/dados/recorte_jardim_helena.json`: contagens do Quadro 34 e comprimento dos trechos;
- `db/schema.sql`: chaves estrangeiras, cascata e unicidade da telemetria;
- `tests/resultados/junit_20261205_234042.xml` e `casos_de_teste_*.json`: 304 testes;
- `cenarios/resultados/suite_antecipado.json`, `suite_reativo.json` e `avaliacao_ia_deficit.json`;
- `bancada/resultados/diagnostico_*_20261206_*.json`.

Legenda da situação: **atendido**, **parcial**, **não atendido**. Severidade dos achados: **A** defeito real, **B** ponto que um avaliador hostil exploraria, **C** questão de gosto.

---

## 1. Tabelas por item

### Item 21 — Associação espacial e GeoSampa

| Subitem | Pedido (resumo) | Onde está na v107 | Situação | Observação |
|---|---|---|---|---|
| 21.1 | Origem das informações geográficas | 5.2, Quadro 34, linha "Origem" | atendido | "Serviço WFS público do GeoSampa… camadas de segmentos de logradouro… e de pontos de iluminação pública". |
| 21.2 | Sistema de referência | Quadro 34, "Sistema de referência" | atendido | "SIRGAS 2000, projeção UTM, fuso 23 Sul (EPSG:31983)"; confere com `associar.py`. |
| 21.3 | Data de atualização | Quadro 34, "Datas" | parcial | Só os postes têm data de carga ("14/07/2026"). A camada de trechos não tem campo de data no serviço, e o texto não diz isso (D3-17). |
| 21.4 | Critérios de identificação dos trechos | Quadro 34, "Critério dos trechos"; 4.5 [761] | atendido | "identificado pelo código do cadastro, e não pelo nome". |
| 21.5 | Critérios de associação | Quadro 34, "Critério de associação"; 4.5 [761] | atendido | Até 25 m, N:N, maior volume e qualquer ocorrência. |
| 21.6 | Tratamento de inconsistências | Quadro 34, "Inconsistências"; [871] | atendido | Placa duplicada, poste a mais de 25 m e endereço em texto livre. |
| 21.7 | Registros processados | Quadro 34 | atendido | "16 trechos; 36 registros de postes, correspondentes a 35 postes"; confere com o código (16 trechos, 35 placas). |
| 21.8 | Associações realizadas | Quadro 34 | atendido | "34 postes associados, em 81 pares": confere (15×1 + 14×3 + 2×4 + 2×5 + 1×6 = 81; 19 em três ou mais trechos). **Mas o Quadro 44 c) diz "35 postes associados"** (D3-03). |
| 21.9 | Registros não associados | Quadro 34 | atendido | "1 poste… nenhum trecho ficou sem poste". |
| 21.10 | Limitações | Quadro 34, "Limitações"; 7.9 | atendido, com erro | O texto diz "segmentos curtos, de 30 m a 100 m", mas os 16 trechos do recorte medem de 25 m a 178 m (D3-04). |
| 21 (final) | Associação real × representação experimental; dado geográfico real não torna real a movimentação | 5.2 [876] | atendido | "a associação entre eles é uma representação construída para a prova de conceito… o dado geográfico real não torna real a movimentação". |
| REBUTTAL | Matriz e parágrafo | — | correto | Quadro 34, 5.2 e "19 dos 35" batem. O parágrafo promete "as datas de extração **e de atualização**": a de atualização só existe para os postes. |

### Item 22 — Banco de dados

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| (geral) | Documentação no Desenvolvimento, na Engenharia de Software | 4.9 | atendido | 4.9 está no Cap. 4. |
| 22.1 | Modelo conceitual | 4.9.1, Quadro 31 | atendido, frágil | O "modelo conceitual" é o Quadro 31, com nomes de tabela (`ponto_de_luz`, `trecho_ponto`) e atributos: na prática, lógico. Um avaliador de Engenharia de Software pode notar (D3-16). |
| 22.2 | Modelo lógico | 4.9.2, Figura 12 | atendido | "Modelo lógico: diagrama entidade-relacionamento". |
| 22.3 | Modelo físico | 4.9.3, Quadro 32, [830] | atendido | PostgreSQL, domínios, índices, gatilho e migrações. |
| 22.4 | Diagrama Entidade-Relacionamento | Figura 12 | atendido | — |
| 22.5 | Dicionário de dados | Quadro 32 | atendido | "Dicionário de dados: tabelas, atributos, domínios, restrições e uso". |
| 22.6 | Integridade referencial | 4.9.4 [832] | atendido | "são 22 no esquema… com uma exceção": confere (`schema.sql`: 22 `REFERENCES`, uma `ON DELETE CASCADE`, em `decisao_evento`). |
| 22.7–22.14 | Identificação dos dispositivos, eventos, medições, previsões, decisões, comandos, confirmação, rastreabilidade | Quadro 33 | atendido | Oito linhas, uma por subitem, com estrutura e situação. As faltas são declaradas: previsão e comando sem tabela própria, falha de publicação só no log e versão do código não gravada. |
| (final) | Implementado × previsto | [837] | atendido | "Ficam fora do esquema, entre os trabalhos futuros (7.12)…". |
| (final) | Propostas não implementadas → Trabalhos Futuros | 7.12 [1100] | atendido | Particionamento e versão do código. |
| REBUTTAL | Matriz e parágrafo | — | correto | Quadros 31–33, Figura 12, 4.9 e 7.12 batem. |

### Item 23 — Segurança e privacidade

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 23.1 | Princípios da LGPD | 2.9 [414]; Quadro 30 | atendido | Princípios e conceitos na Fundamentação; linha própria no Quadro 30. |
| 23.2 | Finalidade | Quadro 30 | atendido | — |
| 23.3 | Necessidade e minimização | Quadro 30 | atendido | "Contrato fechado… campo fora do contrato é recusado". |
| 23.4 | Dados agregados | Quadro 30; 4.8 [801] | atendido | Inclui o limite honesto do movimento muito baixo. |
| 23.5 | Anonimização | Quadro 30 | atendido (declarado como não verificado) | "A anonimização da contagem cabe à plataforma e não foi verificada". |
| 23.6 | Controle de acesso | Quadro 30 | atendido | Chave pública do painel declarada como limite. |
| 23.7 | Autenticação dos dispositivos | Quadro 30; CT19 | atendido | — |
| 23.8 | Segurança dos protocolos | Quadro 30 | atendido | — |
| 23.9 | Integridade dos comandos | Quadro 30 | atendido | Declara a falta de assinatura de ponta a ponta. |
| 23.10 | Proteção contra acesso não autorizado | Quadro 30 | atendido | — |
| 23.11 | Registro e auditoria | Quadro 30 | atendido | Evidência "CT08, CT09"; o teste do endereço reduzido à rede está no CT01 (D-59), que não é citado nessa linha (detalhe). |
| 23.12 | Desvio de finalidade | Quadro 30; 2.9 [415] | atendido | — |
| (final) | Fundamentação na Fundamentação Teórica | 2.9 | atendido | — |
| (final) | Mecanismos no Desenvolvimento | 4.8 | atendido | — |
| (final) | Procedimentos de avaliação na Metodologia | 3.9 [573], última frase | atendido (mínimo) | Uma frase: "A segurança e a privacidade são avaliadas pelos casos CT01, CT19 e CT26 e pela inspeção…". |
| (final) | Demonstrar operação só com dado agregado | 4.8 [801] | atendido | 251.945 publicações e 853.215 decisões. Mas as publicações são chamadas "sintéticas, do gerador de demonstração", termo que contradiz a classificação de 3.2.1 (D3-12). |
| REBUTTAL | Matriz e parágrafo | — | correto | A matriz ainda diz "(parte)" no início da providência, o que sugere atendimento incompleto (D3-15). |

### Item 24 — Casos de teste

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 24.1–24.13 | Treze campos por caso | Apêndice I, Quadros 52–54 (ambientes no 51) | atendido | Conferido: 34 fichas (CT01–CT34), cada uma com os 12 campos além do identificador. "Procedimento" e "Evidências" aparecem 40 vezes porque também estão no Quadro 51. |
| 24.14–24.24 | Onze áreas de teste | Quadro 35 (5.6) | atendido | Cada área tem ao menos um caso executado. |
| (recomendação) | Experimentos com movimentação, demanda, regimes e indisponibilidade | CT27 (suíte, 3 adversariais), CT22 | atendido | — |
| (final) | Registros, logs e evidências verificáveis | Quadro 47; Apêndice I; `tests/resultados` | atendido | JUnit com 304 testes, 0 falhas e 0 erros, confere. |
| (observação) | Rigor do critério | CT30 | — | "critério fixado depois da medição, que já existia": declarado, mas um avaliador hostil notará. Os 34 casos estão todos "Aprovado". |
| REBUTTAL | Matriz | "Quadros 12, 35 e 51–53" | **errado** | As fichas vão até o Quadro 54 (simulação, dados e desempenho) (D3-14). |

### Item 25 — Discussão científica

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 25.1 | Comparar com correlatos | 6.2.2, Quadro 42 | atendido | 11 linhas. |
| 25.2 | Convergências e divergências | Quadro 42 | atendido | — |
| 25.3 | Possíveis explicações | 6.2.3, Quadro 43 | atendido, com ressalvas | O critério de "causa comprovada" inclui "decorrer da construção do sistema" (D3-11). Três linhas dadas como causa comprovada ainda trazem "o que a isolaria", e uma delas se apoia em dois pares (D3-10). |
| 25.4 | Contribuição das técnicas | 6.2.4 | atendido | — |
| 25.5–25.8 | Limitações, representatividade, generalização, aplicação real | 6.2.5 | atendido | — |
| (final) | Causa comprovada × possível explicação | [982], Quadro 43 | atendido | Ver 25.3. |
| (final) | Sem causalidade a fator não isolado | [973], Quadro 43 linha 3 | atendido | "explicação provável, cujo fator não foi isolado". |
| (final) | Economia, eficiência, segurança e viabilidade dentro da evidência | 6.2.1 [973], 6.2.2 [980], 6.4 [1044] | **parcial** | [980]: "a decisão foi comandada por dado que o município já produz" (falso: o dado é emulado; D3-02). [973] e [1044]: "a vantagem em luz adequada apareceu nos dois" / "o ganho consistente é a luz adequada", mas nas noites reais o adaptativo fica mais tempo abaixo do nível pedido que o horário fixo (D3-06). |
| REBUTTAL | Parágrafo | "inclusive da camada de verificação, que atuou em 10.203 dos 667.200 passos" | impreciso | Pelo próprio texto (4.7 [786]; Quadro 43), quem conteve a descida foi a **rampa do nó**, e não a camada de verificação do serviço (D3-22). |

### Item 26 — Avaliação dos objetivos específicos

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 26.1–26.5 | Procedimentos, resultados, evidências, limitações e situação por objetivo | 7.4, Quadro 44 | atendido | Seis colunas, dez linhas. |
| 26.6–26.8 | Três categorias | 7.4 [1060] | atendido | Critério explícito; os dez "Integralmente atendido". |
| (final) | Classificação fundamentada em resultados experimentais | Quadro 44 | atendido | O objetivo a) é documental por enunciado. |
| (final) | Integração emulada não pode ser integral, salvo delimitação explícita | Quadro 44 b); [1064] | atendido | Enunciado de b) em 1.5.2 [315]: "implementá-la como interface REST que emula a plataforma municipal". |
| (coerência) | — | Quadro 44 c) | **erro** | "16 trechos e 35 postes associados" × Quadro 34: 34 associados (D3-03). |
| (coerência) | — | [1064] | impreciso | "a previsão superou as referências simples", sem dizer "com série de 15 min"; com a série por hora não superou (Tabela 6) (D3-13). |
| REBUTTAL | Matriz e parágrafo | — | correto | Bate com 5.5 (falha total 5/5 e perda de controle 3/3, conferidas nos JSON de 06/12, `aprovado: true`). |

### Item 27 — Síntese das hipóteses

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 27.1–27.4 | Quatro categorias | 7.5 [1066], Quadro 45 | atendido | Critério explícito; 27.4 vazia e declarada. |
| (final) | Justificativa breve por hipótese | Quadro 45 | atendido | — |
| (final) | Não dar por comprovada com base só em bancada ou emulação | [1066], Quadro 45, última coluna | atendido para H1 e H3; **tenso para H2** | H2 "Sustentada" com evidência só de simulação e bancada. O próprio texto diz que, no parque, a taxa depende do controlador de telegestão, não ensaiado. Pelo critério de [1066] ("não depende de condição que esse escopo deixa de reproduzir"), um avaliador hostil a classificaria como parcial (D3-08, D-67). |
| (escopo) | — | Quadro 2 e 3.7 [543]: escopo da H3 = "Noites reais de outra cidade e suíte de cenários" | **parcial** | A justificativa da H3 (6.1, Quadro 45 e 7.2 P3) só traz as noites reais. O resultado da suíte (47,2 % × 40,4 %, mesmo sentido) não aparece em nenhum lugar do texto (D3-07). |
| Coerência | 6.1 × 7.2 × 7.5 × Quadro 45 × Resumo × Abstract | — | coerente | H1 parcial, H2 sustentada, H3 não sustentada em todos. Resumo e Abstract falam em "uma… uma… e a da antecipação", sem dizer qual é H1 e qual é H2, o que é aceitável. |
| REBUTTAL | Matriz e parágrafo | — | correto | — |

### Item 28 — Conclusões

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| (geral) | Desfazer o parágrafo único | Cap. 7 | atendido | — |
| 28.1 | Retomada do problema | 7.1 | atendido | — |
| 28.2 | Resposta à pergunta | 7.2 | atendido, com tensão | Pergunta principal "afirmativa", P1 "Em parte", H1 parcial. A coerência com o uso observado faz parte da pergunta (D3-09, D-68). |
| 28.3 | Objetivo geral | 7.3 | atendido | Usa "atingido", fora do vocabulário da devolutiva (D3-20). |
| 28.4 | Objetivos específicos | 7.4 | atendido | — |
| 28.5 | Hipóteses | 7.5 | atendido | — |
| 28.6 | Principais resultados | 7.6 | atendido | O "ante a programação horária… diferença… mais de luz" depende da métrica (D3-06). |
| 28.7 | Contribuições | 7.7 | atendido, com **erro** | "a previsão e a pertinência parcial mostraram-se substituíveis por alternativas mais simples" contradiz 5.9 e 6.2.4 (D3-01). "consome o dado de uma plataforma urbana" sem "emulado" (D3-02). |
| 28.8 | Limitações da PoC | 7.8 | atendido | — |
| 28.9 | Limitações dos dados | 7.9 | atendido | Reconhecimento explícito pedido no fim do item 28: "A ausência de integração… e o uso de dados emulados limitam o alcance de todas as conclusões". |
| 28.10 | Limitações da IoT | 7.10 | atendido | — |
| 28.11 | Condições para implantação real | 7.11 | atendido | — |
| 28.12 | Trabalhos futuros | 7.12 | atendido | — |
| (final) | Contribuição proporcional às evidências | 7.7 | parcial | Ver D3-01 e D3-02. |
| REBUTTAL | Matriz e parágrafo | — | correto | — |

### Item 29 — Trabalhos futuros

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 29.1 | Dados urbanos reais | [1086], [1087] | atendido | — |
| 29.2 | Acesso autorizado | [1088] | atendido | — |
| 29.3 | Integração com telegestão | [1089] | atendido | — |
| 29.4 | Ampliação da IoT | [1091] | atendido | Entre 29.3 e 29.4 entra o termo aditivo [1090], fora da lista da banca e da enumeração de [1084] (D3-19). |
| 29.5 | Validação em ambiente externo | [1092] | atendido | — |
| 29.6 | Fotometria real | [1093] | atendido | — |
| 29.7 | Energia em campo | [1094] | atendido | — |
| 29.8 | Escalabilidade | [1095] | atendido | — |
| 29.9 | Segurança | [1096] | atendido | — |
| 29.10 | Viabilidade econômica | [1097] | atendido | — |
| 29.11 | Implantação experimental | [1098] | atendido | — |
| (final) | Não substituir requisito obrigatório | [1064], 5.13 | atendido | RI01 e RI03 ficam parciais por dependerem de instalação real, e isso é declarado. |
| REBUTTAL | Matriz e parágrafo | — | correto | — |

### Item 30 — ABNT e revisão documental (só 30.9, 30.11 e 30.12 a fundo)

| Subitem | Pedido | Onde | Situação | Observação |
|---|---|---|---|---|
| 30.1–30.8, 30.10 | Sumário, numeração, listas, ilustrações, citações, referências, apêndices, anexos, siglas | Pré-textuais; D-72, D-73 | fora do foco desta sessão | Cobertos pelas verificações automática e final. |
| 30.9 | Referências cruzadas | amostra dos itens 21–30 | **atendido no texto** | Conferidas cerca de 40 remissões nas seções dos itens 21–30, todas corretas, exceto 3.2 [438], "série… adotada em 4.6", quando a adoção está em 3.3 (D3-21). O erro de remissão relevante está no REBUTTAL (D3-14). |
| 30.11 | Coerência terminológica | — | **parcial** | (a) 4.8 [801] chama "sintéticas" as publicações do gerador, que 3.2.1 classifica como "simulado" (D3-12). (b) 5.2 [871]: "um quarteirão" para um recorte de 210 m × 210 m com 16 trechos; "36 postes" e, na frase seguinte, "35 postes" (D3-18). (c) "rampa" × "camada de verificação" no papel da contenção da taxa (D3-22). |
| 30.12 | Alinhamento Resumo × objetivos × resultados × conclusões | Resumo/Abstract × 1.5 × 7.2–7.7 | **parcial** | Números e classificações das hipóteses alinhados. **Desalinhado:** o Resumo não diz que os dados urbanos são emulados nem que as "noites reais" são de Zurique, o que as Conclusões dizem (7.2, 7.9) (D3-05). Dentro das Conclusões, 7.7 contradiz 5.9 e 6.2.4 sobre a previsão (D3-01). |
| REBUTTAL | "(parte)" e comentários `<!-- pendente -->` | Matriz e parágrafo do item 30 | pendente | 30.9 pode passar a "feito", pela verificação automática da D-72. 30.11 e 30.12 só depois de D3-05, D3-12 e D3-01. O F9, a ficha e as páginas continuam pendentes (D3-15). |

### Considerações finais da devolutiva

| Pedido | Onde | Situação | Observação |
|---|---|---|---|
| Representatividade dos dados | 3.2.4; 6.2.5; 7.9 | atendido no corpo | No Resumo, a origem das noites e o caráter emulado não aparecem (D3-05). |
| Requisitos e níveis de IoT | 5.12, Quadro 40 | fora do foco (itens 5 e 6) | — |
| Integração efetiva entre os componentes | 5.11 | fora do foco | — |
| Validação experimental | 5.5, 5.6, 5.11, Apêndice I | atendido | — |
| Delimitação como prova de conceito | 1.4.1, Quadro 1, 7.3 | atendido | — |
| "Dados de outras localidades… comprometem conclusões específicas sobre SP" | 7.2, 7.9, 6.2.5 | atendido no corpo | Mesma ressalva do Resumo. |
| Não se restringir a reescrever: complementar a solução | campanhas de 05 e 06/12, CT21–CT34, alerta novo, IP truncado | atendido | Há evidência nova verificável (JSON, JUnit, registros seriais). |
| Matriz com apontamento, providência, evidência e **páginas** | REBUTTAL | **não atendido ainda** | A coluna "Seção / página" está com "/ p." em todas as 30 linhas; prazo de 09/12 (D3-15). |
| Avaliação pela implementação, e não só pela documentação | repositório público; Apêndice B | atendido | — |

---

## 2. Achados

**D3-01 — A**
- **Onde:** 7.7 [1074].
- **O que está escrito:** "com os dados avaliados, a previsão e a pertinência parcial mostraram-se substituíveis por alternativas mais simples".
- **Por que é problema:** contradiz o Cap. 5 e a 6.2. Em 5.9 [926]: "Pelo critério, o modelo treinado não é substituível pela média sazonal no sistema". Em 6.2.4 [990]: "não foi substituível pela média sazonal pelo critério fixado". A previsão só foi substituível com a série horária de Melbourne, que não é a do sistema vigente. É a frase da contribuição científica, a que um avaliador lê com mais atenção. Fere 28 ("contribuição proporcional às evidências") e 30.12.
- **Evidência:** Tabela 5 e [926]; 6.2.4; 7.6 [1072] diz o certo ("só se distinguiu… com série de 15 min").
- **Proposta:** "com os dados avaliados, a pertinência parcial mostrou-se substituível por tabela, e a previsão só se distinguiu das referências simples com série de 15 min, no papel de segunda evidência, e não de antecipação; a antecipação da descida mostrou-se em conflito com a contenção…".

**D3-02 — A**
- **Onde:** 6.2.2 [980]; também 7.7 [1074].
- **O que está escrito:** [980] "a diferença confirmada é de premissa: a decisão foi comandada por dado que o município já produz, e não por sensoriamento próprio a implantar". [1074] "a camada de decisão que consome o dado de uma plataforma urbana concebida para outra finalidade".
- **Por que é problema:** o dado é emulado, e a plataforma não publica esse dado. O próprio Quadro 44 b) diz: "a plataforma do município não publica esses dados". É exatamente a forma corrigida em outra parte do texto (DECISOES, item 6 [745]: "a partir de dados que o município já produz" → dados emulados no formato que a plataforma já é obrigada a produzir) e escapou aqui. Fere 25 (afirmação além da evidência) e as Considerações finais.
- **Evidência:** Quadro 44 b); 1.5.1 [312]; 7.9 [1078].
- **Proposta:** [980] "a decisão foi comandada por dado emulado no formato que a plataforma municipal já é obrigada a produzir, e não por sensoriamento próprio a implantar". [1074] "que consome dado no formato de uma plataforma urbana concebida para outra finalidade, aqui emulada".

**D3-03 — A**
- **Onde:** 7.4, Quadro 44, linha c), coluna "Resultados obtidos".
- **O que está escrito:** "16 trechos e 35 postes associados".
- **Por que é problema:** o Quadro 34 e 5.2 dizem 34 postes associados e 1 não associado. Número divergente, justamente no item que a banca pediu para contar (21.8 e 21.9).
- **Evidência:** recontagem com `cadastro/associar.py`: 35 placas, 34 associadas, 81 pares.
- **Proposta:** "16 trechos e 34 dos 35 postes associados".

**D3-04 — A**
- **Onde:** 5.2 [871] e Quadro 34, linha "Limitações".
- **O que está escrito:** "os segmentos do cadastro são curtos, de 30 m a 100 m".
- **Por que é problema:** os 16 trechos do recorte medem de 25 m a 178 m (mediana de cerca de 68 m); seis passam de 100 m (106, 108, 108, 111, 123 e 178 m), e três ficam abaixo de 30 m (25, 29 e 29 m). É número factual no quadro que responde ao item 21.
- **Evidência:** comprimento das linhas devolvidas pelo WFS em `recorte_jardim_helena.json`, em EPSG:31983, com as funções de `associar.py`. O WFS devolve a feição inteira, sem cortar pelo retângulo do recorte.
- **Proposta:** "de 25 m a 178 m, metade com menos de 70 m". Conferir antes se o "30 a 100 m" veio de outra amostra (DIVERGENCIAS 54).

**D3-05 — A**
- **Onde:** Resumo [103] e Abstract [108].
- **O que está escrito:** "recebe, por interface REST, o volume de pessoas e as ocorrências de cada trecho de via" e "O sistema foi avaliado… em noites reais de contagem de pedestres".
- **Por que é problema:** o Resumo começa por São Paulo e não diz que os dados urbanos são **emulados** nem que as "noites reais" são de **Zurique**. Um leitor do Resumo entende noites reais de São Paulo. As Conclusões dizem o contrário com todas as letras (7.2 [1052]: "com dados emulados e de outras cidades"; 7.9). A devolutiva põe a representatividade em primeiro lugar nas Considerações finais e pede esse reconhecimento explícito no item 28. Fere 30.12.
- **Evidência:** comparação direta entre [103] e [1052]/[1078].
- **Proposta:** "recebe, por interface REST que emula a plataforma municipal, o volume…" e "em noites reais de contagem de pedestres de Zurique". No Abstract: "through a REST interface that emulates the municipal platform" e "on real nights of pedestrian counts from Zurich".

**D3-06 — B**
- **Onde:** 6.2.1 [973], 6.4 [1044] e 7.6 [1072].
- **O que está escrito:** "a vantagem em luz adequada apareceu nos dois"; "o ganho consistente é a luz adequada à situação, que a programação horária não assegura"; "a diferença medida foi mais de luz do que de energia".
- **Por que é problema:** nas noites reais, o sistema adaptativo ficou **mais** tempo abaixo do nível pedido que o horário fixo, 195 min contra 87 min. A vantagem só aparece na métrica "2 lux ou mais abaixo" (0 contra 85 min) e no déficit médio (0,8 contra 2,5 lux). Um avaliador hostil lê a Tabela 5 e acusa seleção de métrica. Fere 25 (afirmação além da evidência).
- **Evidência:** `avaliacao_ia_deficit.json`, noites: `adaptativo_min_abaixo` 194,7 e `fixo_min_abaixo` 87,3; Tabela 5, linha 1.
- **Proposta:** em [973], "…e a vantagem apareceu nos dois no déficit de 2 lux ou mais, que o adaptativo nunca teve; nas noites reais, o adaptativo ficou mais tempo ligeiramente abaixo do pedido, 195 min contra 87 min, sempre a menos de 2 lux". Qualificar do mesmo modo [1044] e [1072].

**D3-07 — B**
- **Onde:** 6.1 [969], Quadro 45 (H3) e 7.2 P3 [1055], frente ao Quadro 2 e a 3.7 [543].
- **O que está escrito:** o escopo da H3 é "Noites reais de outra cidade e suíte de cenários", e 3.7 diz que a H3 "é avaliada pela primeira das execuções complementares de 3.6, que repete a suíte com a camada de previsão desligada, e pelas noites reais". Os resultados só citam as noites (27,9 % × 23,3 %).
- **Por que é problema:** metade do escopo declarado não tem resultado no texto. O avaliador que compara procedimento e resultado acha a lacuna. O resultado existe e vai no mesmo sentido, de modo que reportá-lo só fortalece a conclusão.
- **Evidência:** `suite_antecipado.json` e `suite_reativo.json` (base v6-zurique, 13.440 passos cada), somando os campos `h3`: 2.576 de 5.460 ciclos em transição (47,2 %) no antecipado e 2.208 de 5.460 (40,4 %) no reativo. Nenhuma ocorrência de 47,2 ou 40,4 no texto.
- **Proposta:** uma frase em 5.9 ou 6.1: "Na suíte de cenários, a fração foi de 47,2 % com a previsão e de 40,4 % no modo reativo, no mesmo sentido". Acrescentar o par ao Quadro 45.

**D3-08 — B**
- **Onde:** 7.5 [1066] × Quadro 45 (H2) × [1070]; decisão D-67.
- **O que está escrito:** critério de "sustentada": "o que ela afirma não depende de condição que esse escopo deixa de reproduzir". H2: "Sustentada". Em 6.1 [968]: "No parque, a taxa dependeria do controlador de telegestão, que não foi ensaiado".
- **Por que é problema:** a evidência de H2 é só de simulação e bancada. O enunciado fala em "limites da ABNT NBR 5101", e a uniformidade (RI01) e a taxa no controlador real (RI03) não foram verificadas. O item 27 diz que hipóteses que dependem de condição real não devem ser dadas como comprovadas com base só em bancada ou emulação. Um avaliador hostil aplica o critério dos próprios autores e conclui "parcialmente". A D-67 escolheu "sustentada"; não proponho reabri-la, mas o texto não fecha a brecha.
- **Evidência:** [968], [1066], [1070]; Quadro 2 (métrica limitada a piso e taxa).
- **Proposta:** uma frase em [1070]: "O que a H2 afirma é a propriedade do arranjo — a verificação no caminho do comando —, medida pelo piso e pela taxa (Quadro 2); a aplicação da taxa pelo controlador de campo é condição de implantação (7.11), e não parte do enunciado".

**D3-09 — B**
- **Onde:** 7.2 [1052]–[1053] × 7.3 [1058] × Quadro 44 j); decisão D-68.
- **O que está escrito:** pergunta principal "afirmativa nas condições a que a pergunta se restringe"; P1 "Em parte"; H1 parcialmente sustentada; objetivo geral "atingido"; j) "Integralmente atendido".
- **Por que é problema:** a coerência com o uso observado está dentro da pergunta. A razão "cenários emulados" já está dentro da restrição da pergunta; resta "envelope dos autores", que vale também para a pergunta principal. O avaliador hostil dirá que a mesma evidência recebe "sim" num lugar e "em parte" no outro. O texto explica, mas a explicação está em 7.3, e não em 7.2.
- **Evidência:** [1052], [1053], [1058].
- **Proposta:** em [1052], "A resposta é afirmativa quanto à norma e à latência, e afirmativa em parte quanto à coerência com o uso observado, medida contra envelope dos autores…".

**D3-10 — B**
- **Onde:** 6.2.3, Quadro 43; 6.1 [969]; 6.2.4 [990].
- **O que está escrito:** três linhas com causa "comprovada" e a coluna "O que a isolaria" preenchida: violação ("Operação em campo"), H3 ("Base em que a previsão possa iniciar a descida…") e luz perdida ("Diferença pequena, em dois pares; repetir com mais pares"). 6.1 diz sem ressalva que a previsão "reduz a luz perdida quando a contagem falha no início da noite".
- **Por que é problema:** se a causa está comprovada, a coluna "o que a isolaria" não faz sentido. O resultado da luz perdida (0,318 × 0,343) vem de dois pares sintéticos, e o próprio quadro pede repetição. Dar como comprovado, e depois repetir sem ressalva em 6.1, é afirmação mais forte que a evidência (item 25).
- **Evidência:** Quadro 43, linhas 1, 4 e 9; Tabela 5.
- **Proposta:** renomear a coluna para "O que falta verificar". Em 6.1, "…reduz a luz perdida quando a contagem falha no início da noite, nos dois pares avaliados".

**D3-11 — C**
- **Onde:** 6.2.3 [982].
- **O que está escrito:** "Considera-se causa comprovada experimentalmente aquela cujo fator foi isolado… ou por decorrer da construção do sistema e ter sido conferida em todos os passos registrados".
- **Por que é problema:** "construção" não é experimento. O termo da devolutiva é "comprovadas experimentalmente", e um leitor literal pode objetar.
- **Proposta:** "causa comprovada — por comparação controlada ou, quando decorre da construção do sistema, por conferência em todos os passos registrados".

**D3-12 — B**
- **Onde:** 4.8 [801].
- **O que está escrito:** "99,8 % delas sintéticas, do gerador de demonstração".
- **Por que é problema:** 3.2.1 [446]–[447] e o Quadro 4 classificam os volumes do gerador como **simulado**, e não sintético; "sintético" é o dado da suíte. É incoerência terminológica (30.11) exatamente na classificação que a banca pediu no item 2.
- **Evidência:** Quadro 4, linha "Dados da demonstração… || Simulado"; Apêndice H, Conjunto 8.
- **Proposta:** "99,8 % delas simuladas, do gerador de demonstração".

**D3-13 — B**
- **Onde:** 7.4 [1064].
- **O que está escrito:** "a previsão superou as referências simples, mas a antecipação não reduziu o tempo em transição".
- **Por que é problema:** a frase não tem a qualificação de 7.6 e do Resumo. Com a série por hora, o modelo não superou a melhor referência simples (Tabela 6; 5.3 [880]).
- **Proposta:** "a previsão superou as referências simples com a série de 15 min, mas…".

**D3-14 — B**
- **Onde:** REBUTTAL, matriz, linha 24, coluna "Evidência".
- **O que está escrito:** "Quadros 12, 35 e 51–53".
- **Por que é problema:** as fichas estão nos Quadros 52, 53 e 54; o 51 é o dos ambientes. O Quadro 54 (simulação, experimento sobre dados e desempenho, inclusive o teste de carga do CT31, citado no parágrafo) fica de fora. A banca vai conferir a matriz contra o documento.
- **Proposta:** "Quadros 12, 35 e 51–54".

**D3-15 — B**
- **Onde:** REBUTTAL, matriz (coluna "Seção / página") e itens 23 e 30.
- **O que está escrito:** "/ p." nas 30 linhas; "(parte)" nas linhas 23 e 30; comentário `<!-- pendente (08/12)… -->`.
- **Por que é problema:** as Considerações finais pedem a matriz "com as respectivas páginas". Sem elas, o pedido explícito da banca não é cumprido. "(parte)" na linha 23 sugere atendimento incompleto, quando o item 23 está atendido.
- **Proposta:** depois do F9, preencher as páginas, tirar "(parte)" da linha 23 e, na linha 30, trocar o comentário pelas frases de 30.9, 30.11 e 30.12, depois de corrigidos D3-01, D3-05 e D3-12.

**D3-16 — C**
- **Onde:** 4.9.1, Quadro 31.
- **O que está escrito:** o modelo conceitual é apresentado com nomes de tabela (`ponto_de_luz`, `trecho_ponto`…) e atributos.
- **Por que é problema:** em Engenharia de Software, o modelo conceitual costuma ser independente da implementação. Um avaliador da área pode dizer que conceitual e lógico se confundem (22.1).
- **Proposta:** uma frase em [811]: "As entidades são nomeadas pelo nome da tabela que as implementa, para rastreabilidade com o esquema".

**D3-17 — C**
- **Onde:** Quadro 34, linha "Datas".
- **O que está escrito:** "Extração em 27/09/2026; carga dos postes no cadastro em 14/07/2026".
- **Por que é problema:** 21.3 pede a data de atualização. A camada de trechos não tem esse campo no serviço (conferido no JSON), e o quadro não diz isso.
- **Proposta:** acrescentar "a camada de trechos não informa data de atualização".

**D3-18 — C**
- **Onde:** 5.2 [871].
- **O que está escrito:** "Recortou-se do GeoSampa um quarteirão do Jardim Helena… com 16 trechos e 36 postes. Os 36 registros correspondem a 35 postes".
- **Por que é problema:** o recorte é um retângulo de cerca de 210 m × 210 m, com várias quadras, como diz o próprio Quadro 34. "36 postes" e, logo depois, "35 postes" obriga a releitura.
- **Proposta:** "um recorte de cerca de 210 m por 210 m do Jardim Helena, na zona leste, com 16 trechos e 36 registros de postes".

**D3-19 — C**
- **Onde:** 7.12 [1084] e [1090].
- **O que está escrito:** o termo aditivo (SP Regula) entra entre a integração (29.3) e a ampliação da IoT (29.4), mas não consta da enumeração de prioridades de [1084].
- **Proposta:** mencioná-lo em [1084] ("…integração e ajuste contratual, ampliação…") ou movê-lo para logo depois de [1098].

**D3-20 — C**
- **Onde:** 7.3 [1058].
- **O que está escrito:** "O objetivo geral… foi atingido na prova de conceito".
- **Proposta:** usar o vocabulário da banca: "foi integralmente atendido no escopo da prova de conceito".

**D3-21 — C**
- **Onde:** 3.2 [438].
- **O que está escrito:** "noites reais da série de contagem de pedestres adotada em 4.6".
- **Por que é problema:** a adoção da série está em 3.3, e 4.6 trata da construção da série em operação. A D-73 trocou 13 remissões desse tipo, e esta escapou (30.9).
- **Proposta:** "adotada em 3.3".

**D3-22 — C**
- **Onde:** 6.2.4 [990] e REBUTTAL, item 25.
- **O que está escrito:** "A camada de verificação sustenta o resultado mais robusto: a rampa conteve a descida em 10.203…"; no REBUTTAL, "da camada de verificação, que atuou em 10.203 dos 667.200 passos".
- **Por que é problema:** pela 4.7 [786], a rampa é executada pelo nó, e o serviço verifica o piso. O Quadro 43 diz "a rampa do nó conteve a descida". Atribuir os 10.203 passos à camada de verificação do serviço é impreciso.
- **Proposta:** no REBUTTAL, "inclusive do par camada de verificação e rampa do nó, que conteve a descida em 10.203 dos 667.200 passos".

---

## 3. Contagem e os cinco mais importantes

**Contagem:** A = 5 (D3-01 a D3-05) · B = 9 (D3-06 a D3-10 e D3-12 a D3-15) · C = 8 (D3-11 e D3-16 a D3-22). Total: 22.

**Os 5 mais importantes:**
1. **D3-01 (A)** — 7.7 diz que a previsão se mostrou substituível, contra 5.9 e 6.2.4, que dizem que não é. Está na contribuição científica.
2. **D3-05 (A)** — Resumo e Abstract não dizem que os dados são emulados nem que as noites são de Zurique, embora as Conclusões digam. Fere 30.12 e a primeira preocupação das Considerações finais.
3. **D3-02 (A)** — 6.2.2 afirma que a decisão "foi comandada por dado que o município já produz", contra o Quadro 44 b). Uma frase do tipo já foi corrigida em outra parte do texto.
4. **D3-03 e D3-04 (A)** — números errados no item que a banca pediu para quantificar (21): "35 postes associados" (são 34) e trechos "de 30 m a 100 m" (são de 25 m a 178 m).
5. **D3-06 e D3-07 (B)** — "vantagem em luz adequada nos dois" omite que, nas noites reais, o adaptativo fica mais tempo abaixo do pedido (195 × 87 min), e o resultado da H3 na suíte (47,2 % × 40,4 %), previsto no escopo, não é reportado.

Pendência formal que não é do texto: páginas da matriz do REBUTTAL e comentários "pendente" do item 30 (D3-15), a fechar antes de 09/12.
