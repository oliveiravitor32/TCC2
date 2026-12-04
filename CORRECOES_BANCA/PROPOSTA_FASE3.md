# Fase 3 — análise e propostas (03/12/2026, para decisão dos autores)

Seções, parágrafos `[n]`, quadros e figuras pela **v83**. Nada disto está decidido: depois da decisão, vira D-24 em diante em `DECISOES.md` e entra no script (v83 regerada, se ainda não salva no Word, ou v84).
Todos os textos e quadros novos abaixo são propostas da IA → item no REVISAR ao aplicar.

Quadros novos propostos: até 4 (itens 3, 18, 20, 21) + 1 no item 14 → os quadros seguintes são renumerados de novo (o script já faz isso).

---

## Item 3 — delimitação e proposta de integração (3.1–3.9)

**Em linguagem simples:** a banca quer, num lugar só, o que é real, o que foi emulado, o que foi simulado, o que foi construído e o que é só proposta, e que o texto não sugira integração já feita.
**Problema verdadeiro?** Em parte. A informação existe, mas está espalhada (Quadros 13 e 14, 4.5, 4.10 e 6.3), e o Quadro 13 trata de componentes, não de dados nem de sistemas externos.
**Já existe:** Quadro 13 (proposta × instrumento), Quadro 14 (cadeia de implantação, com "situação hoje em São Paulo"), 1.4 (delimitação), 1.4.1 (PoC).

**Proposta**
1. **Quadro novo no início de 4.3** (antes do Quadro 13): "Sistemas, interfaces, dados e componentes: situação na prova de conceito". As linhas são os elementos e as colunas usam os termos da banca: *Elemento · Tipo (sistema externo, interface, dado, componente) · Situação (real, implementado, emulado, simulado, proposto) · O que está disponível ou foi feito · Condição para implantação real*. Linhas:
   - Smart Sampa (sistema externo) — real, sem acesso; analíticos exigidos no termo de referência; interface não publicada → condição: publicar no formato do Quadro 20, com base legal.
   - Telegestão da concessionária (sistema externo) — real, sem acesso; comando isolado/grupo e 0–10 V exigidos em contrato → condição: aceitar comando externo (ex.: TALQ) e ajuste contratual.
   - GeoSampa (dado) — **real**: trechos e postes do recorte (5.2).
   - Contratos, Caderno de Encargos e termo de referência (dado documental) — real.
   - Série de pedestres (Zurique; Melbourne antes) — **real, de outra cidade**; não representa São Paulo.
   - Volumes e ocorrências por trecho — **simulados** (cenários, gerador da demonstração).
   - Interface REST de eventos — **implementada**, **emula** a plataforma.
   - Serviço de decisão (previsão, inferência), verificação normativa, banco, painel — **implementados**.
   - Intermediário MQTT com TLS — **implementado**; na implantação, substituído pela central de telegestão.
   - Nó de bancada (ESP32, fita, sensor) — **implementado**, instrumento de ensaio.
   - Nós da frota do mapa do bairro — **simulados** (demonstração, não resultado).
   - Adaptador de telegestão, arquitetura de escala (4.10) — **propostos**, não implementados.
2. **1.1 [197]:** "O trabalho constrói e demonstra essa ligação." → "O trabalho constrói essa ligação e a demonstra como prova de conceito, sem integração efetiva com os sistemas do município."
3. **1.4 [217]:** acrescentar no fim: "O Quadro N (4.3) indica, para cada sistema, interface, dado e componente, o que é real, emulado, simulado, implementado ou proposto."

**Por que resolve:** cada pedido 3.1–3.9 vira uma coluna ou uma linha conferível, e a frase de 1.1 é a única que ainda lia como integração feita.
**Rebuttal (rascunho):** "Agradecemos a observação. Um quadro novo (4.3) responde aos pontos 3.1 a 3.9: para cada sistema externo, interface, conjunto de dados e componente, indica se é real, emulado, simulado, implementado ou apenas proposto, e a condição para implantação real. A ausência de integração efetiva com o Smart Sampa e com a telegestão é declarada na delimitação (1.4) e na caracterização da prova de conceito (1.4.1), e as frases que poderiam sugerir integração operacional foram revistas."

---

## Item 10 — justificativa e lacuna (10.1–10.8)

**Em linguagem simples:** a justificativa repete a contextualização e não cobre os 8 pontos com apoio na literatura; os benefícios precisam aparecer como esperados.
**Problema verdadeiro?** Sim. O 1º eixo de 1.7 [250] repete fatos de 1.1 [196] e 1.2 [201] (contrato, câmeras, telegestão); 10.2, 10.3, 10.5 e 10.6 não aparecem como tais; o eixo energético e o social falam de benefício sem dizer "esperado".
**Já existe (fontes já no texto, nenhuma nova):** Dizon e Pranggono (2022) e Dias e Seixas (2019) em 2.3 (telegestão instalada e subutilizada); ABNT NBR 5101:2024 6.10 e 6.3, Pasolini et al. (2024), Askola et al. (2022) (adaptativa); Belloni et al. (2024), Lana et al. (2018) (previsão); Lin et al. (2017) (IoT); Galič e Gellert (2021) (integração e dados pessoais); Buyukkinaci et al. (2019); lacuna em 2.11.

**Proposta:** reescrever **1.7** em oito parágrafos curtos, um por ponto 10.1–10.8, **reaproveitando as frases boas** dos cinco eixos atuais (o argumento normativo, a função de segurança da classe P e o eixo técnico continuam) e citando só fontes que já estão na Fundamentação:
- 10.1 convencionais: fluxo pleno ilumina de mais na baixa demanda; horário fixo atenua às cegas (1.2) → Dizon e Pranggono (2022).
- 10.2 telegestão: a capacidade de comando instalada opera por calendário, sem dado da via (2.3) → Dizon e Pranggono (2022); Dias e Seixas (2019).
- 10.3 integração de dados urbanos: dados produzidos para outra finalidade, sem interface e com risco de desvio de finalidade (2.3, 2.9) → Galič e Gellert (2021).
- 10.4 adaptativa: admitida pela NBR 5101:2024 (6.10 e 6.3), implantada em campo (Pasolini et al., 2024), sem perda relevante de vida útil (Askola et al., 2022).
- 10.5 previsão: antecipar a demanda é possibilidade estudada (Belloni et al., 2024; Lana et al., 2018), aqui **testada** (H3).
- 10.6 IoT: a telegestão já é IoT; o nó demonstra o laço comando → atuação → medição (Lin et al., 2017; 2.5).
- 10.7 lacuna: uma frase remetendo a 2.11 (o arranjo não localizado), sem repetir.
- 10.8 São Paulo: as duas infraestruturas existem (remete a 1.1, sem repetir números); **benefícios esperados**: consumo menor que o pleno, luz aderente à condição observada, diagnóstico do ponto — "estimados nesta prova de conceito, não demonstrados em campo".
- O R$ 6,9 bilhões e a descrição da plataforma saem de 1.7 (já estão em 1.1/2.4), ou ficam numa só frase com remissão.

**Alternativa mínima** (se preferirem não reescrever): manter os 5 eixos, cortar a repetição do 1º eixo, acrescentar três frases (10.2, 10.3, 10.5–10.6) e trocar o tom dos benefícios. Resolve menos: a IA avaliadora procura os 8 pontos.
**Rebuttal (rascunho):** "Agradecemos a orientação. A justificativa (1.7) foi reescrita sem repetir a contextualização e passou a tratar, cada um com apoio na literatura já revisada, das limitações dos regimes convencionais e da telegestão em uso, dos desafios da integração de dados urbanos, da relevância da iluminação adaptativa, do uso de modelos preditivos, da contribuição da Internet das Coisas, da lacuna (2.11) e da relevância para São Paulo. Os benefícios são apresentados como esperados, e o texto indica quais foram estimados na prova de conceito."

---

## Item 14 — arquitetura implementada × de referência (14.1–14.18)

**Em linguagem simples:** a banca quer ver, em diagrama, o que foi construído, o que é emulado e o que é só proposta, cobrindo os 16 elementos, com diagrama UML de componentes ou de implantação, e as duas arquiteturas separadas.
**Problema verdadeiro?** Em parte. A separação já existe em texto (4.2 × 4.10), mas a Figura 3 não marca o que é emulado ou futuro, não é UML e a 4.10 não tem figura.
**Já existe:** Figura 3 (`Codigo/figuras/figura1_arquitetura.py`, matplotlib), 4.2.2 (implantação em nuvem), 4.10 (referência, só texto), Quadros 11 e 12 (componentes e interfaces).

**Proposta**
1. **Refazer a Figura 3 como diagrama de implantação UML da PoC**, em matplotlib, como as demais (não há Graphviz na máquina): nós «device» (ESP32), «executionEnvironment» (VM Oracle → contêineres API, decisão, Mosquitto, PostgreSQL, Caddy), Vercel (painel), artefatos; cada elemento com estereótipo «implementado», «emulado» (interface de eventos no lugar do Smart Sampa) ou «simulado» (frota, gerador), e os sistemas externos (Smart Sampa, telegestão) tracejados como «externo — sem integração».
2. **Figura nova em 4.10:** diagrama de implantação da arquitetura de referência, com todos os elementos «proposto» (portal de entrada, Kafka, réplicas da decisão, previsão em lote, adaptador TALQ, banco gerenciado + série temporal, painel com identidade, Kubernetes).
3. **Quadro novo em 4.2.1:** os 16 elementos 14.1–14.16 × componente na PoC × situação (implementado, emulado, simulado, proposto) × seção.
4. Frase em 4.2: a figura da PoC e a de referência são apresentadas em separado (4.2.1 e 4.10).

**Alternativa mínima:** só o quadro e uma legenda na Figura 3 marcando o emulado, sem redesenhar. A banca "recomenda" UML; o mínimo deixa 14.17/14.18 só no texto.
**Rebuttal (rascunho):** "Agradecemos a recomendação. A arquitetura implementada na prova de conceito passou a ser apresentada em diagrama de implantação UML (Figura 3), com cada elemento marcado como implementado, emulado ou simulado e os sistemas externos indicados como não integrados; a arquitetura de referência para escala municipal ganhou diagrama próprio (4.10), com todos os elementos marcados como propostos. Um quadro relaciona os dezesseis elementos pedidos ao componente correspondente e à sua situação."

---

## Item 18 — conformidade normativa (18.1–18.8)

**Em linguagem simples:** dizer quais requisitos da norma o mecanismo considera e quais podem ser avaliados em bancada ou só em campo, sem apresentar a medição de bancada como conformidade.
**Problema verdadeiro?** Pouco. 2.6, 3.4 e a abertura de 3.5.1 [369] já dizem quase tudo, incluindo que a bancada não é verificação fotométrica; falta o quadro item a item.

**Proposta:** **quadro novo no fim de 3.4** (depois do Quadro 4): "Requisitos da ABNT NBR 5101 e forma de consideração na prova de conceito". Colunas: *Requisito · Como o trabalho o considera · Avaliado em bancada ou simulação? · Depende de instalação real?*
- 18.1 Classificação da via: procedimento da norma (Tabela 6) sobre cenário declarado; classes em tabela (RF09) · cálculo, não medição · sim: classificação de cada via real.
- 18.2 Tráfego de veículos: só como parâmetro de seleção da classe; não é entrada da decisão · não · sim (trabalho futuro de pista + calçada).
- 18.3 Pedestres: entrada da decisão (volume por trecho) · sim, com dados emulados e série de outra cidade · sim, com dado real.
- 18.4 Iluminância/luminância: alvo = iluminância média da classe; bancada mede um ponto, a correspondência nível comandado × entregue · parcialmente · média, mínima e vertical em malha: só em campo; luminância (classe M): não se aplica.
- 18.5 Uniformidade: não avaliável na PoC (exige malha de pontos) · não · sim.
- 18.6 Visibilidade: reconhecimento facial pela iluminância vertical da classe (Quadro 4); meteorologia não verificada (6.3) · não · sim.
- 18.7 Limites operacionais (piso, no máximo duas classes, taxa 0,1/min, classes não dimerizáveis): camada de verificação · **sim** (suíte e bancada, zero violações) · a taxa e o piso valem igual; o nível entregue depende da luminária.
- 18.8 Segurança: classe da via sob ocorrência ou volume alto; retorno ao pleno sem comando · sim (suíte; failsafe na bancada) · o efeito sobre a segurança real não é avaliável na PoC.
- Uma frase antes do quadro com as normas pertinentes já citadas: NBR 5101:2024 (edição adotada; o Caderno exige a de 2012 "ou outra que vier a substituí-la"), NBR 5123 e ANSI C136.41 (tomada), certificação do Inmetro (luminária) — sem referência nova. E uma frase depois: "A medição de bancada não comprova a conformidade de uma instalação (3.5.1)."

**Rebuttal (rascunho):** "Agradecemos a observação. Um quadro novo (3.4) relaciona cada requisito pedido — classificação da via, tráfego, pedestres, iluminância, uniformidade, visibilidade, limites operacionais e segurança — à forma como o trabalho o considera, e indica o que foi avaliado em bancada ou em simulação e o que só pode ser verificado em instalação real. O texto declara que a medição de bancada não comprova a conformidade de uma instalação de iluminação pública."

---

## Item 20 — energia (20.1–20.15)

**Em linguagem simples:** mostrar os regimes comparados, documentar potência, tempo, níveis, luminária, relação luz × potência, premissas e cálculo, separar medido de estimado e não supor que menos luz = menos energia na mesma proporção sem fundamentar.
**Problema verdadeiro?** Em parte. 3.8 e 5.8 já documentam quase tudo e já dizem "estimado, não medido". Faltam três coisas: (a) a relação luz × potência está como "hipótese", sem fundamento nem análise do efeito; (b) não há um lugar que diga, grandeza por grandeza, o que é medido e o que é estimado; (c) os regimes 20.3 ("adaptativa") e 20.4 ("pelo mecanismo proposto") não estão nomeados como tais.

**Proposta**
1. **Quadro novo em 3.8:** "Grandezas do cálculo de energia: valor, origem e natureza (medida, estimada ou adotada)" — potência (14,4 W/m × 6 cm = 0,86 W na bancada, pela especificação; 40 W e 440 W na referência, adotadas do Caderno) · tempo de funcionamento (suíte ≈ 18,7 h somadas; noites reais 8 × 12 h) · níveis (fração do pleno, registrados) · relação luz × potência · premissas · cálculo (fórmula de 3.8) · **consumo medido: nenhum** (sem instrumento elétrico).
2. **Relação luz × potência (20.10):** na bancada, a potência média é proporcional ao ciclo por construção (PWM sobre corrente plena), e a **calibração medida** mostra a luz quase proporcional ao ciclo (10 lux a 65,6 % e 5 lux a 34,0 %: 15,2 e 14,7 lux por unidade de ciclo, 3,5 % de diferença) — isso fundamenta a relação **na bancada**. Na luminária de referência continua hipótese, e o texto passa a dar o efeito de uma parcela fixa *f* não dimerizável: redução real = (1 − *f*) × redução estimada; exemplo ilustrativo com *f* = 10 %: 24,3 % → 21,9 % na suíte e 37,6 % → 33,8 % nas noites reais. (*f* não é medido; o exemplo é ilustração, a declarar assim.)
3. **Regimes (20.1–20.4)** nomeados em 3.8: convencional = fluxo pleno; programação horária = horário fixo; adaptativa por regras fixas = a tabela em degraus (análoga à comutação da UNI 11248 em Pasolini et al., 2024); mecanismo proposto = Mamdani com previsão. Todos já estão na Tabela 2; só falta dizer.
4. **20.14 projeção municipal:** manter a recusa atual (3.8 [425]), que já é "projeção condicionada": não há perfil anual de ocupação de São Paulo. O rebuttal explica.
5. **5.8:** uma frase com o tempo de funcionamento e a sensibilidade do item 2.

**Rebuttal (rascunho):** "Agradecemos a observação. Todo consumo do trabalho é estimado, e não medido, e um quadro novo (3.8) indica, grandeza por grandeza, a origem e a natureza de cada valor. A comparação abrange o fluxo pleno, a programação horária, a atenuação adaptativa por regras fixas e o mecanismo proposto (Tabela 2). A proporcionalidade entre luz e potência é fundamentada na bancada pela própria modulação e pela calibração medida; na luminária de referência, permanece hipótese, e o texto mostra quanto a redução estimada diminui se houver parcela fixa de consumo. Não se projeta economia municipal, porque não há perfil anual de ocupação do município que a sustente."

---

## Item 21 — GeoSampa (21.1–21.10)

**Em linguagem simples:** documentar a origem, o sistema de coordenadas, a data, os critérios e as contagens da associação, e dizer se ela é a infraestrutura real ou uma representação para a PoC.
**Problema verdadeiro?** Em parte. 4.5 e 5.2 têm origem, data da consulta, raio e as contagens 36 → 35 → 34; faltam o sistema de coordenadas pelo nome, a data de atualização do dado, o critério do recorte, o total de associações e a declaração de "representação".

**Recontagem feita agora** (`cadastro/associar.py` sobre o recorte salvo, o mesmo que gera `db/seed_cadastro.sql`): 16 trechos (todos com ao menos um poste), 36 registros → 35 postes (placa IP0412416 duplicada) → 34 associados, 1 não associado (IP0410156, a mais de 25 m); **81 pares trecho–poste**; 15 postes em 1 trecho, 14 em 3, 2 em 4, 2 em 5 e 1 em 6. Data de carga dos postes no GeoSampa: **14/07/2026**; extração: 27/09/2026; SRC: **SIRGAS 2000 / UTM 23S (EPSG:31983)**; recorte: retângulo de cerca de 210 m × 210 m (ruas locais residenciais, cenário P3).
⚠ **Divergência:** 5.2 [664] diz "17 dos 36 postes caem em três ou mais trechos"; a recontagem dá **19 dos 35**. Confirmar antes de corrigir (pode ter vindo de uma versão anterior do recorte ou do raio).

**Proposta:** **quadro novo em 5.2**: "Associação espacial com o GeoSampa: dados, critérios e contagens" com as dez linhas 21.1–21.10 (origem: WFS público do GeoSampa, camadas `segmento_logradouro` e `iluminacao_publica`; SRC; datas; critério do recorte e dos trechos; associação a 25 m da linha, N:N, maior volume/qualquer ocorrência; inconsistências: placa duplicada → um poste, poste a mais de 25 m → fora, trecho sem denominação → identificado pelo código do cadastro, endereço em texto livre → associação geométrica; contagens acima; limitações: raio dos autores, recorte de um quarteirão, segmentos curtos). E duas frases no fim de 5.2: (a) trechos e postes são registros reais do cadastro, mas a associação a 25 m é **representação construída para a PoC**, não o endereçamento usado pela telegestão; os 33 postes do mapa do bairro são simulados, só para demonstração; (b) os volumes publicados para esses trechos são emulados e a série de pedestres é de outra cidade: o dado geográfico real não torna real a movimentação.

**Rebuttal (rascunho):** "Agradecemos a observação. Um quadro novo (5.2) documenta a origem dos dados geográficos, o sistema de referência, as datas de extração e de atualização, os critérios do recorte e da associação, o tratamento das inconsistências encontradas e as contagens de registros processados, associados e não associados. O texto declara que os trechos e os postes são registros reais do cadastro municipal, mas que a associação entre eles é uma representação construída para a prova de conceito, e que a movimentação empregada não é a movimentação real desses trechos."

---

## Item 29 — trabalhos futuros (29.1–29.11)

**Em linguagem simples:** pôr os trabalhos futuros na ordem de prioridade da banca e não usar "trabalho futuro" para fugir de requisito obrigatório.
**Problema verdadeiro?** Sim. 7.1 tem 18 itens na ordem em que apareceram no texto; faltam 29.2, 29.5, 29.9, 29.10 e 29.11.

**Proposta:** 7.1 em dois grupos, com uma frase de abertura dizendo a ordem.
- **Grupo 1, da prova de conceito à operação (ordem da banca):** 29.1 dados reais de São Paulo ([782] retreino + [783] piloto de 30 dias); **29.2 novo** — acesso autorizado às plataformas (acordo de uso de dados, credencial, base legal); 29.3 integração com a telegestão e a plataforma ([788]) e termo aditivo ([789]); 29.4 ampliação da IoT ([774] múltiplas luminárias em rede); **29.5 novo** — validação em ambiente externo (nó ao ar livre, luz ambiente e enlace reais); 29.6 fotometria em campo ([781]); 29.7 energia em campo ([780]); 29.8 escalabilidade ([787] arquitetura de referência com teste de carga); **29.9 novo** — avaliação de segurança por terceiros (teste de intrusão da interface, do broker e do nó; relatório de impacto à proteção de dados); **29.10 novo** — viabilidade econômica (custo de integração e de operação × redução medida em campo); **29.11 novo** — implantação experimental em trechos autorizados, com grupo de controle.
- **Grupo 2, aprimoramentos técnicos:** os demais itens atuais ([772], [773], [775]–[779], [784]–[786]), sem mudar o texto.
- Itens que a banca exige agora **não** vão para o futuro: campanha de falhas (item 6), matriz IoT (5), casos de teste (24). Dizer isso no rebuttal.

**Rebuttal (rascunho):** "Agradecemos a recomendação. Os trabalhos futuros (7.1) foram reorganizados na ordem de prioridade indicada, dos dados reais e do acesso autorizado às plataformas até a implantação experimental em trechos autorizados, com cinco itens novos (acesso autorizado, validação em ambiente externo, avaliação de segurança, viabilidade econômica e implantação experimental), seguidos dos aprimoramentos técnicos. Nenhum requisito obrigatório desta revisão foi transferido para trabalho futuro: a campanha de falhas, a matriz de requisitos de Internet das Coisas e os casos de teste foram atendidos no próprio trabalho."
