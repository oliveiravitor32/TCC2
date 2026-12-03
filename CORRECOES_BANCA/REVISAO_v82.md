# Roteiro de revisão da v82 no Word

Como usar: abra a v82 no Word, faça **Ctrl+A → F9** (atualizar índice inteiro) e siga a lista. Para cada item, copie o texto da coluna **Procurar (Ctrl+F)** e cole na busca do Word. Marque `[x]` aqui quando conferir. Onde há **Sugestão**, é um ajuste que eu faria na v83; se concordar, basta marcar.

Tempo estimado: 30 a 40 min.

---

## A. Sumário e legendas (5 min)

- [ ] Sumário mostra os 7 capítulos e o Apêndice H (1 Introdução … 7 Conclusões e trabalhos futuros).
- [ ] Lista de quadros: Quadro 1 a 22, sem número repetido ("Quadro 1111").
- [ ] Lista de figuras: Figura 1 a 14, sem número repetido.
- [ ] Uma legenda qualquer de figura e de quadro no corpo (ex.: procure `Nó de demonstração montado` → deve ser **Figura 10**).

## B. As 28 remissões a conferir (15 min)

### B1. Prováveis certas — só olhar se faz sentido

| ✓ | Seção v82 | Procurar (Ctrl+F) | Por que mudou |
|---|---|---|---|
| [ ] | 2.1 | `registro do caso descrito em 2.9` | Caso de San Diego agora está na Fundamentação |
| [ ] | 3.5.1 | `34,0 % do ciclo (5.1)` | O parágrafo (o critério de 1,5 a 2 vezes) ficou em 3.5.1, mas cita entre parênteses os valores da sessão, que agora são apresentados em 5.1; a remissão aponta para lá. Ver nota abaixo da tabela |
| [ ] | 3.5.3 → nota | `repetibilidade de 3.5.3` | Procedimento em 3.5.3 (o número da dispersão está em 5.1) |
| [ ] | 4.1.3, Quadro 6, RF02 | `estimativa da demanda para o horizonte` | Remete à camada de previsão (4.6) |
| [ ] | 4.2 | `camada de previsão (4.6)` | Operação da previsão = Desenvolvimento |
| [ ] | 4.2.2 | `régua dos trechos (4.5 e 4.6)` | idem |
| [ ] | 4.2.4 | `nível da próxima hora (4.6)` | idem |
| [ ] | 4.5 | `habitual daquele trecho (4.6)` | Régua do trecho está em 4.6 |
| [ ] | 4.7 | `previsão descrita em 4.6` | idem |
| [ ] | 4.7, Quadro 15 | `habitual do trecho (4.6)` | idem |
| [ ] | 4.7, Quadro 15 | `histórico de volumes do trecho (4.6)` | idem |
| [ ] | 4.7 | `normalização declarada em 4.6` | idem |
| [ ] | 4.9, Quadro 16 | `como no treino (4.6)` | idem |
| [ ] | 5.6 | `início da sessão (3.5.3)` | Procedimento de calibração |
| [ ] | 6.3 | `outro percentil alto (5.3)` | Teste de sensibilidade foi para Resultados |
| [ ] | 6.4 | `reconhecimento facial (2.9)` | Fundamentação de privacidade |
| [ ] | 7.1 | `luminárias em rede (4.4 e 6.3)` | A escolha de um nó só foi para 4.4 |
| [ ] | 7.1 | `essa integração exige (2.9 e 6.3)` | Tratamento jurídico = Fundamentação |
| [ ] | Apêndice A, Quadro 19 | `Protótipo (repositório de código), 4.1 e 4.9` | Engenharia de software e banco = Desenvolvimento |
| [ ] | Apêndice B, Quadro 20 | `5.3 — sensibilidade` | Sensibilidade = Resultados |
| [ ] | 4.1.3, Quadro 6, RF10 | `3.2 e 3.6` | Cenários (3.2) e procedimentos (3.6) |
| [ ] | 6.3 | `consequência exposta em 3.6` | Envelope definido em 3.6 (sem ⚠ real; só confirmar) |

> **Nota sobre o 3.5.1:** o número 65,6 % / 34,0 % continua em texto de Metodologia (nessa frase e no Quadro 3). A Fase 2 só moveu parágrafos inteiros, e este é de critério. Tirar o resultado dali é mudança de texto: fica como proposta para a v83.

### B2. Já corrigidos na v82 (só conferir) (6)

| ✓ | Seção v82 | Procurar (Ctrl+F) | O que estava errado |
|---|---|---|---|
| [ ] | 4.1.3, Quadro 6, RF01 | `4.2 e 4.5` | Apontava para os cenários (3.2) em vez da interface por trecho |
| [ ] | 5 (abertura) | `integrado descrito no Capítulo 4` | Dizia "em 4.1"; o protótipo ocupa o Capítulo 4 inteiro |
| [ ] | Apêndice A, Quadro 19 | `Figuras 1, 5, 6, 7, 8, 9, 10 e 12` | Números fora de ordem |
| [ ] | Apêndice B | `Capítulos 3 a 5` | Dizia "Capítulos 3 e 5"; há números vindos dos arquivos nos três capítulos |
| [ ] | Apêndice B, Quadro 20 | `3.5.3, 5.1 e 5.5` | Os resultados da calibração estão em 5.1 |
| [ ] | Apêndice C | `Figuras 1 e 10` | Números fora de ordem |

## C. Os 5 parágrafos divididos (5 min) — formatação igual nas duas metades

| ✓ | Primeira metade (procurar) | Segunda metade (procurar) |
|---|---|---|
| [ ] | 1.7: `nos termos metodológicos de 3.8.` | 3.8: `A estimativa é derivada, e não medida` |
| [ ] | 3.5.1: `que se ajusta.` | 5.1: `Foi o que ocorreu na bancada` |
| [ ] | 3.5.2: `Após cada troca de ciclo de trabalho` (deve vir logo depois de "…do minuto anterior.") | 5.1: `No ensaio realizado na primeira caixa` |
| [ ] | 3.5.3: `o nó interpola linearmente.` | 5.1: `Na sessão adotada, feita na caixa atual` |
| [ ] | 4.6: `O valor 99 é critério dos autores.` | 5.3: `Num teste de sensibilidade` |

## D. Títulos novos e formatação (5 min)

- [ ] `4 DESENVOLVIMENTO` começa em página nova, igual aos outros capítulos.
- [ ] `APÊNDICE H — CRONOGRAMA DE ATIVIDADES` com a mesma cara do Apêndice G; a lista de datas logo abaixo.
- [ ] Títulos que mudaram de nível parecem com os vizinhos: 4.2.2 `Implantação em nuvem`, 4.2.3, 4.2.4, 4.5 `Publicação por trecho`, 4.10 `Arquitetura de referência`, 3.9 `Especificação dos casos de teste`, 5.6 `Resultado da execução dos casos de teste`.
- [ ] Seções vazias de propósito (texto na v83): 1.3 `Pergunta de pesquisa`, 1.4.1 `Caracterização como prova de conceito`, 3.7 `Procedimentos de avaliação das hipóteses`.

## E. Só para saber (não precisa marcar) — já anotado para a v83

Frases que a mudança deixou estranhas: "Foi o que ocorreu na bancada" abrindo 5.1; "Encerrada a revisão" em 1.6; "Esta subseção" em 4.1; o fim de 1.8, a abertura de 3.6 e a de 5 descrevem a estrutura antiga; repetições 4.7 × 6.2, 3.3 × 5.3, 4.2 × 4.2.1; dois parágrafos comuns no meio da lista de limitações de 6.3 (procure `Com a base vigente, os envelopes`).

---

Quando terminar: me diga se achou algo fora desta lista. Depois marque `revisado` na Fase 2 do PLANO.
