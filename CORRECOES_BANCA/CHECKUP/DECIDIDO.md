# Decisões dos autores sobre o checkup (07/12/2026)

Registro de trabalho, decidido item a item. Itens numerados como no `CONSOLIDADO.md`. Aplicar tudo num bloco do `rev_v107.py` (item 66 de PENDENTES_v107) e registrar como D-76.

- **1 (H-02), "Sim, opção a":** declarar em 6.3, perto do [1022], o modo de teste da demonstração: "Para a demonstração ao vivo, o painel dispõe de um modo de teste, a ser desligado após a avaliação, em que o comando leva o nó ao alvo sem a rampa; o piso continua imposto, e nenhuma decisão desse modo compõe os resultados do Capítulo 5." O firmware não muda.
- **2 (H-03, D2-10, D2-11), "Sim, manter D-57":**
  - REBUTTAL, item 15: "As decisões gravadas foram reconstituídas exatamente" → "As 842 decisões do ambiente implantado e as 648 da suíte, gravadas com a entrada em precisão total, foram reconstituídas exatamente."
  - 6.3 [1033], ao fim: "Até 5 de dezembro de 2026, a entrada da decisão era gravada com quatro casas decimais, e a reexecução dessas decisões pode diferir da gravada em 0,001 no nível; a reconstituição exata vale para as decisões gravadas depois que a entrada passou a ter precisão total (5.6)."
- **3 (D2-17, D2-19, H-20), "Sim, aplicar":**
  - Rodar `bancada/incerteza.py` de novo (novo `incerteza_<data>.json`, que inclui a sessão 130) e trocar o nome do arquivo no Quadro 47.
  - Tabela 1: linha nova "130 (06/12/2026) | Atual | 1,90 | 53,5; 27,5 | 1,92 | 1 aprovada (0,996 a 1,009)"; linha 124 → "3 aprovadas (0,981 a 1,000); 2 reprovadas (0,95 a 0,96)".
  - [861]:
    - "refeita três vezes" → "quatro";
    - "cinco calibrações" → "seis";
    - "Das quinze, sete aprovadas e oito reprovadas, uma em 10/10, cinco em 22/11 e duas em 06/12";
    - "o arranjo não se deslocou nesse intervalo" → "na tarde do mesmo dia, antes do ensaio do diagnóstico (5.5), duas conferências foram reprovadas e a calibração foi refeita";
    - frase nova: "a conferência da sessão adotada para os casos CT15 a CT20 foi feita depois deles, na tarde de 10 de outubro".
  - [866]: "Nas seis calibrações … entre 1,9 % e 2,5 % no piso"; tirar "vigente".
  - Tabela 2, título: "…na calibração de 22 de novembro de 2026, usada na campanha de 5 de dezembro".
  - REBUTTAL, item 19: "as seis calibrações e as quinze conferências".
- **4 (H-19), "8cm":** a medida fica em 8 cm. 3.5.2 [506]: "os dois são centralizados na largura da parede e alinhados entre si, de modo que o conjunto…" → "os dois são centralizados na largura da parede, e o conjunto do segmento com o difusor cobre aproximadamente a altura do sensor". Quadro 9, "Posicionamento do sensor": "centralizado, alinhado com o segmento e voltado para ele" → "centralizado e voltado para o segmento". Corrigir na D-76 o registro da D-60 (segmento a 8 cm, sensor a 10 cm).
- **5 (D1-09, H-09), "Sim, aplicar":** [941], depois de "a seguinte, já com os três trechos nulos, é a rastreada.": "O serviço tratou as três publicações em sequência, cada uma com a decisão de todos os pontos de luz associados ao trecho, e a rastreada foi gravada 1,5 s depois da primeira publicação; por isso a telemetria chegou 2,6 s depois da gravação do evento, acima do intervalo de 5.5, medido com um evento por repetição." Resumo, 7.2, 7.6 e RI02 (Quadro 41): "latência de 1,03 s a 1,47 s" + "nas trinta repetições, com um evento por vez" (ajustar à frase de cada lugar). Origem: `falhas_fluxo_20261205_132840.json` (decisões às 16,07, 16,52, 17,10 e 17,59 s).
- **6 (O-14), "Não houve pedido… só colocar que não houve e ponto":** 3.2.4 [459], depois de "…não é publicada (2.4 e 3.3).": "Não se formalizou pedido de acesso a esses dados à Prefeitura." Sem justificativa.
- **7 (D2-13, H-28), "Sim, aplicar":** 4.7 [772] "56 % dos blocos do treino" → "56 % dos blocos noturnos do treino (de 18 h às 6 h)"; 5.3 [882], depois do 62,35 %: "no ano de teste, contra 56 % no treino (4.7)". Conferido: `treinar_zurique.preparar()` + `atributos()`, tercil 0,0693, noite 18–6 h no treino = 55,94 %.
- **8 (D1-24), "Sim, opção a":** 4.5 [761], depois de "a até 25 m de sua posição": ", critério dos autores, escolhido para que o poste de esquina se associe aos trechos que ilumina; a sensibilidade dos resultados ao raio não foi avaliada" (ajustar a pontuação ao resto da frase). Razão tirada do DIVERGENCIAS, item 54.
- **9 (O-21), "vamos preencher somente na entrega":** nada muda no texto; os autores preenchem os CPFs e assinam no arquivo da entrega.
- **10 (O-16):** não mexer (limitação já declarada).
- **Grupo 2, itens 11 a 29, "Sim, aprovar os 19":** como na tabela do CONSOLIDADO. Detalhes acertados na conversa:
  - 16: trechos medidos de novo, 25 a 178 m, mediana 67,5 m.
  - 17: "apurados depois, sobre os registros (Apêndice B)".
  - 23: junto com a frase do modo de teste (item 1).
  - 26: conferir `monotona: true` em todas as sessões antes de aplicar.
- **Grupo 3, itens 30 a 36, "Sim, aprovar":** redação do Resumo mostrada na conversa: "ligaria"; taxa enviada ao nó; "Sem integração com os sistemas do município e com dados urbanos emulados, o sistema foi avaliado numa suíte de cenários sintéticos, em oito noites reais de contagem de pedestres de Zurique e na bancada"; "violação do piso nem da taxa de redução"; "nas trinta repetições com um evento por vez"; "; ante a programação horária, foi 6,7 % maior na suíte e 21,4 % menor nas noites reais. O regime adaptativo nunca deixou… do nível pedido pelo critério dos autores"; hipóteses nomeadas. O Abstract recebe as mesmas mudanças em inglês.
- **Grupo 4, itens 37 a 58, "aprovo o grupo todo":** como na tabela do CONSOLIDADO e na conversa. 41: o Quadro 1 fica na Introdução, sem os números (D-06 mantida). 42: a H2 continua sustentada, com o limite dito (D-67 mantida). Conferir os números na Tabela 5 antes de aplicar.
- **Grupo 5, itens 59 a 70, "aprova o grupo todo":** como na tabela do CONSOLIDADO e na conversa. 67: conferir as datas nos arquivos de resultado antes de aplicar. 68: os números do teto de árvores vão de 3.3 para 5.3 (ajusta a D-47).
- **Grupo 6, itens 71 e 72, "aprovado":** 71 = trocas no REBUTTAL nos itens 4, 5, 8, 11 (e Quadro 45, H1), 12, 15, 19, 20, linha 24 e 25. 72 = depois do Word (páginas, "(parte)", item 30, ordem, listas).
- **Forma de aplicar (pedido dos autores):** juntar as decisões por parágrafo e escrever cada um uma vez; varrer o documento pelos termos trocados para não deixar colisão.

## Aplicação (07/12/2026)

Aplicado no bloco 66 do `rev_v107.py` (D-76, PENDENTES_v107 item 66, REVISAR C109). A varredura achou e corrigiu quatro colisões: Quadro 43 "Seis das doze conferências"; "múltiplas luminárias" em 4.4 [736] e 7.12 [1091]; "em todas as avaliações" em 7.6; papel da rampa do nó em 6.2.4 [990]. Resumo e Abstract depois compactados numa página cada, sem perder conteúdo (D-77).

Item 72 feito em 07/12/2026, depois de os autores salvarem a v107 no Word: páginas da matriz, "(parte)" fora, item 30 fechado, parágrafos de 1 a 30 (PENDENTES_v107, item 72). Depois do checkup, mais duas varreduras de afirmações fortes sobre os sistemas reais (D-78 e D-79).
