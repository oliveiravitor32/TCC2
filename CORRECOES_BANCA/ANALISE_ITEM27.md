# Análise do item 27 — Síntese conclusiva da avaliação das hipóteses

> **Decidido (D-67, 06/12/2026):** os autores aprovaram as recomendações (H1 parcialmente sustentada, H2 sustentada, critério do item 3, opção A, vocabulário trocado já nesta versão). Aplicado na v105 (`ferramentas_docx/rev_v105.py`). Também trocado em 3.1 ("inclusive o da que foi rejeitada" → "não foi sustentada").

Versão de partida: **v104** (gerada, ainda não salva pelos autores). Numeração da v104.

## 1. O que a banca pede

Nas Conclusões, uma síntese da situação final de **cada** hipótese, dizendo quais foram:

- 27.1 sustentadas pelas evidências experimentais;
- 27.2 parcialmente sustentadas;
- 27.3 não sustentadas pelos resultados;
- 27.4 não testadas ou avaliadas de maneira inconclusiva.

Cada classificação com **justificativa breve, fundamentada nos resultados**. E uma regra: hipótese cuja avaliação dependa de **condições operacionais reais** não pode ser dada como comprovada só com bancada ou dados emulados.

## 2. Como está na v104

| Onde | O que diz | Problema diante do item 27 |
|---|---|---|
| 6.1 [969]–[971] | "H1 é aceita, com ressalva"; "H2 é aceita"; "H3 é rejeitada", cada uma com um parágrafo de justificativa | Vocabulário diferente do da banca (aceita/rejeitada). Fica no Cap. 6, e não nas Conclusões |
| 7 [1050] | "As hipóteses H1 e H2 foram aceitas e H3 foi rejeitada: …", numa frase do parágrafo único | Não há síntese hipótese por hipótese nas Conclusões, nem as quatro categorias, nem a regra das condições reais |
| Resumo e Abstract | "duas foram aceitas e a da antecipação pela previsão, rejeitada" | Mesmo vocabulário antigo (D-65 deixou o Resumo para o item 28) |
| 3.7 [544] | "A hipótese é sustentada se…" (H3) | Já usa o termo da banca; [542] e [543] não usam termo nenhum |

**Já decidido:** a H3 fica **"não sustentada"** (D-64), com a narrativa do adendo: formulada antes da implementação, avaliada como formulada, e o resultado se explica pela decisão de projeto de exigir que observação e previsão concordem para atenuar (6.2.3). A D-19 pedia o número de decisões em que a verificação atuou. Ele já está no texto desde a v102 (a rampa atuou em 10.203 dos 667.200 passos, e o piso nunca foi acionado) e entra na justificativa da H2.

## 3. Critério proposto para as quatro categorias (proposta da IA → REVISAR)

- **Sustentada:** o critério de aceitação do Quadro 2 foi atendido em todo o escopo da avaliação, e o que o enunciado afirma não depende de condição que esse escopo deixa de reproduzir.
- **Parcialmente sustentada:** o critério foi atendido, mas o enunciado depende de condições operacionais reais que o escopo (dados emulados, outra cidade, bancada) não reproduz, ou o critério foi atendido só em parte do escopo.
- **Não sustentada:** o critério não foi atendido no escopo avaliado.
- **Não testada ou inconclusiva:** o procedimento de 3.7 não foi executado, ou o resultado não permite decidir pelo critério.

Em todas as categorias, o texto diz **"sustentada"**, e **nunca "comprovada"**, e declara o que não foi verificado em condição real.

## 4. Classificação proposta

### H1 — parcialmente sustentada (recomendação)

- **O critério foi atendido.** Sem a previsão, o regime adaptativo ficou dentro do envelope em todos os passos da suíte (com a previsão, em 98,2 %), contra 58,0 % do fluxo pleno e 72,2 % do horário fixo (5.7).
- **A sustentação é parcial pelo escopo.** O enunciado fala de decisões "consistentes com as condições observadas" do ambiente urbano. A avaliação foi feita em cenários emulados, e o envelope reflete o julgamento dos autores onde não vem da norma. Isso é exatamente o caso da regra da banca: depende de condição real e foi avaliado só com dados emulados.
- **Ressalva já existente em 6.1, que continua:** a mesma base, operada como tabela em degraus, alcança concordância equivalente (5.9). Isso não derruba a H1, mas limita o que ela mostra: a decisão por regras funciona, e não que a pertinência parcial seja necessária.
- **Alternativa:** "sustentada no escopo avaliado". Não recomendo, porque contraria a regra da banca de forma frontal.

### H2 — sustentada, sem ser considerada comprovada para o parque (recomendação)

- **O critério foi atendido.** Nenhuma violação do piso ou da taxa em 667.200 passos verificados, nem nos casos aleatórios do CT05. A rampa conteve a descida em 10.203 passos, e o piso só foi exercido nos casos aleatórios. Na bancada, a descida respeitou a taxa (5.4, 5.5, 6.2.4).
- **Por que "sustentada", e não "parcial":** a métrica da H2 é o nível **emitido**, e a garantia é estrutural (a verificação está no caminho do comando). Por isso não depende da qualidade dos dados nem da técnica de decisão, e foi exercida com entradas adversariais.
- **O que fica declarado como não verificado em condição real:**
  - no parque, quem aplica a taxa é o controlador de telegestão, e não o nó de bancada (RI03, não ensaiado);
  - iluminância média e uniformidade dependem da instalação (RI01).
- **Alternativa:** "parcialmente sustentada", pelo argumento de que a taxa, no parque, depende do controlador. É defensável. Recomendo "sustentada" porque o enunciado trata da camada de verificação, e é ela o objeto avaliado; a dependência do controlador vai na coluna do que não foi verificado.

### H3 — não sustentada (já decidido, D-64)

- **O critério não foi atendido.** Nas oito noites reais de Zurique, a fração da janela de baixa demanda em transição foi de 27,9 % com a previsão e de 23,3 % no modo reativo (5.9).
- **A hipótese foi avaliada como formulada antes da implementação.** O resultado decorre da decisão de projeto de exigir que observação e previsão concordem para atenuar (6.2.3, Quadro 43).
- **Por que não é "inconclusiva" (27.4):** o procedimento de 3.7 foi executado e o critério deu resposta clara. Os autores já descartaram a opção B, "inconclusiva", na D-64.
- **O que não foi verificado em condição real:** movimentação medida em São Paulo; o resultado vale para a série de outra cidade e para a base de regras adotada.

### Categorias da banca

- 27.1: H2;
- 27.2: H1;
- 27.3: H3;
- 27.4: **nenhuma** (declarar explicitamente, já que a banca pede para identificar cada categoria).

## 5. Onde e como entra no texto

**Opção A (recomendada) — subseção nova "7.2 Síntese da avaliação das hipóteses", logo depois da 7.1 (objetivos), na ordem da devolutiva (28.4 → 28.5):**

1. Um parágrafo com o critério das quatro categorias e a regra das condições reais.
2. **Quadro 45**, com as colunas: Hipótese · Situação · Justificativa · Evidências · O que não foi verificado em condição real. Uma linha por hipótese, com os textos do item 4.
3. Um parágrafo de balanço. Ele diz uma frase por categoria, incluindo a 27.4 vazia, e diz que nenhuma hipótese é dada como comprovada para a operação no parque.

Consequências da opção A:

- "Trabalhos futuros" passa a 7.3, com as remissões trocadas.
- Quadros 45–53 passam a 46–54.
- O item 28 vai reorganizar o capítulo 7 e pode renumerar de novo. O script faz isso sem custo.

**Opção B** — a mesma subseção, só com parágrafos, sem quadro. É mais curta, mas fica fora do padrão da 7.1, que tem o Quadro 44.

**Opção C** — deixar o item 27 para aplicar junto com o item 28, numa versão só. Economiza uma renumeração, mas atrasa e mistura duas decisões. Não recomendo, pelo prazo.

**Harmonização do vocabulário** (recomendada junto com A ou B):

- **6.1:** "H1 é aceita, com ressalva" passa a "H1 é parcialmente sustentada". Acrescenta-se uma frase sobre o escopo emulado ao lado da ressalva que já existe. "H2 é aceita" passa a "H2 é sustentada", com a delimitação do parque numa frase. "H3 é rejeitada" passa a "H3 não é sustentada".
- **7 [1050]:** a frase das hipóteses passa a ser "Das três hipóteses, H2 foi sustentada, H1 parcialmente sustentada e H3 não sustentada (7.2, Quadro 45)". A causa da H3 fica na síntese.
- **Resumo e Abstract:**
  - Resumo: "duas foram aceitas e a da antecipação pela previsão, rejeitada" passa a "uma foi sustentada, uma parcialmente sustentada e a da antecipação pela previsão não foi sustentada";
  - Abstract: "one was supported, one partially supported, and the one on anticipation by forecasting was not supported".
  - Proponho fazer já, por ser só a troca de termo. A reescrita do Resumo segue no item 28.
- **Outras menções:** em 6.2 ("resultado contrário ao esperado"), 7.1 ("resultado negativo… (H3)") e 3.7 o texto continua como está, porque não classifica nada.
- **REBUTTAL:** linha e parágrafo do item 27.

## 6. Decisões para os autores

1. **H1:** parcialmente sustentada (recomendado) ou sustentada no escopo avaliado?
2. **H2:** sustentada, sem ser dada como comprovada para o parque (recomendado), ou parcialmente sustentada?
3. **Critério das quatro categorias** do item 3: concordam?
4. **Estrutura:** A (7.2 com o Quadro 45, recomendado), B (só parágrafos) ou C (junto com o item 28)?
5. **Vocabulário:** trocar "aceita/rejeitada" em 6.1, no [1050] e no Resumo/Abstract já nesta versão?

Tudo o que é critério, classificação e justificativa aqui é proposta da IA. Ao aplicar, entra como **C100** no REVISAR.
