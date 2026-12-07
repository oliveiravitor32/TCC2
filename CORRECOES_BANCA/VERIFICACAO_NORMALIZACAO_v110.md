# Verificação de normalização da v110 contra o guia da UNIP (07/12/2026)

Base: `Transicao_pre-projeto-para-TCC-Completo_TCC_Iluminacao_SP_v110.docx` (revisão 112), conferida no XML do .docx e no PDF exportado pelo Word (273 páginas físicas, numeração até 271).
Referências: *Guia de normalização para apresentação de trabalhos acadêmicos da UNIP: ABNT* (2025, 57 p., lido inteiro) e `template_trabalhos_academicos_unip.docx` (os dois são os arquivos publicados em https://www.unip.br/servicos/biblioteca/guia.aspx; a página não traz regra própria além deles e lista as normas NBR 6023:2025, 6024:2012, 6027:2012, 6028:2021, 10520:2023 e 14724:2024).
`[n]` = índice do parágrafo no .docx, como em `tcc_vNN/`.

## O que atende (conferido)

| Requisito do guia | Situação na v110 |
|---|---|
| A4; margens 3 cm (esq./sup.) e 2 cm (dir./inf.) | Atende (anverso) |
| Arial 12 no texto; 10 em legenda, fonte e paginação | Atende |
| Entrelinha 1,5; justificado; recuo de 1,25 cm | Atende em todos os 518 parágrafos de texto e alíneas |
| Paginação contada da folha de rosto, sem a ficha, numerada a partir da Introdução, no canto superior direito a 2 cm do topo e da borda | Atende: Introdução na 19ª folha física = p. 17; número medido no PDF a 2,0 cm × 2,0 cm; apêndices seguem a numeração |
| Ordem dos elementos (Quadro 1 do guia) | Atende: capa, folha de rosto, ficha, aprovação, agradecimentos, resumo, abstract, listas, sumário, 7 capítulos, referências, apêndices |
| Ficha catalográfica logo após a folha de rosto (formato eletrônico), gerada pelo sistema da UNIP | Atende |
| Títulos sem indicativo numérico centralizados (RESUMO, ABSTRACT, LISTAS, SUMÁRIO, REFERÊNCIAS) | Atende |
| Primária: maiúscula e negrito; secundária: negrito; terciária: sem negrito; alinhadas à esquerda | Atende (Heading1/2/3) |
| Cada capítulo em página nova | Atende (7 capítulos, referências, bibliografia e os 9 apêndices) |
| Resumo de 150 a 500 palavras, parágrafo único, com palavras-chave; abstract | Atende: 392 e 350 palavras; 5 palavras-chave / keywords |
| Listas de ilustrações, uma por tipo, com página | Atende (quadros, figuras, tabelas) |
| Siglas em ordem alfabética; símbolos na ordem em que aparecem | Atende (ver ponto 7) |
| Sumário na ordem e grafia do texto, sem os pré-textuais | Atende |
| Ilustração: tipo, número, travessão e título em cima; fonte embaixo, obrigatória, tamanho 10, espaço simples; chamada no texto | Atende nos 54 quadros, 17 figuras e 6 tabelas; todas têm chamada no texto e cabem nas margens |
| Tabelas no padrão do IBGE | Atende (só traços de topo, cabeçalho e fim) |
| Equações destacadas e numeradas à direita | Atende, (1) a (9) |
| Citação autor-data em maiúsculas e minúsculas; *et al.*; *apud* | Atende (a UIT, 2014, é *apud* Alves; Dias; Seixas, sem referência própria, como manda a NBR 10520) |
| Citação direta curta entre aspas com página | Atende; não há citação direta com mais de 3 linhas |
| Referências à esquerda, espaço simples, uma linha em branco entre elas, ordem alfabética, destaque uniforme | Atende; as 64 referências têm chamada no texto, e toda chamada tem referência |

Onde o template e o guia divergem, a v110 segue o guia, que deve prevalecer: recuo de 1,25 cm (template: 1,5 cm) e legenda/fonte das ilustrações em tamanho 10 (template: 12 e 11).

## Pontos a corrigir ou decidir

> Itens 1 a 5 aplicados na v111 (D-83, 07/12/2026). Itens 6 a 8 ficam a critério dos autores.

1. **Folha de rosto × folha de aprovação diferentes** (p. físicas 2 e 4).
   - Natureza do trabalho: na folha de rosto, "Trabalho de Conclusão de Curso apresentado ao curso de Bacharelado em Ciência da Computação da Universidade Paulista – UNIP, como requisito parcial para a obtenção do título de Bacharel em Ciência da Computação." [43]; na aprovação, o texto do template, "Trabalho de conclusão de curso para obtenção do título de graduação em Ciência da Computação apresentado à Universidade Paulista – UNIP." [71]. O guia (p. 19 e 21) e o template usam o mesmo texto nas duas folhas.
   - Negrito: nomes e título estão em negrito na folha de rosto [30]–[39] e sem negrito na aprovação [62]–[68]. Os modelos do guia mostram negrito nas duas.
   - Sugestão: usar na folha de rosto o texto do template e pôr negrito nos nomes e no título da folha de aprovação.
2. **Sete chamadas à NBR 5101 sem ano e fora do padrão autor-data**: "(ABNT NBR 5101, 6.10.2)" e variantes no Quadro 2 [328], em 4.7 [768], no Quadro 36 [902], em 6.3 [1021] e em três linhas do Quadro 49 [1254]. A referência entra por ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS (2024), e o resto do texto já cita "(Associação Brasileira de Normas Técnicas, 2024, 6.10)". Trocar por "(Associação Brasileira de Normas Técnicas, 2024, 6.10.2)" (ou deixar a remissão sem parênteses, no corpo da frase: "a ABNT NBR 5101:2024, em 6.10.2, …").
   - O mesmo vale para a fonte dos Quadros 6 [475] e 7 [479]: "Adaptado da ABNT NBR 5101 (2024)" → "Adaptado de Associação Brasileira de Normas Técnicas (2024)".
3. **Prenomes abreviados em duas referências** [1141] e [1155] (JONES, M.; BRADLEY, J.; SAKIMURA, N. …; DE MEDEIROS, B.; MORTIMORE, C.), enquanto as outras 62 trazem o prenome por extenso. O guia (4.2) pede um padrão só. Completar com os nomes que constam nos próprios documentos (RFC 7519 e OpenID Connect Core 1.0).
4. **Referência de Nogueira (2024)** [1145]: "Disponível na Biblioteca Digital Brasileira de Teses e Dissertações em:" → "Disponível em:" (forma do guia, 3.4.1.11 e 3.4.1.14).
5. **Bibliografia consultada** [1174]–[1185]: o guia distingue referências e bibliografia (3.4.1.1), mas ela não está entre os elementos da estrutura (Quadro 1 do guia). Pode ficar; o parágrafo explicativo que a abre [1175] não é usual e pode sair. Vale confirmar com o orientador.
6. **Alíneas com maiúscula e ponto final**: objetivos específicos [310]–[319] e as duas alíneas de 4.7 [781]. A NBR 6024 (que o guia cita) pede alínea com minúscula, terminada em ponto e vírgula e a última em ponto, como já está em 3.2.1 [439]–[444]. O guia não trata do assunto: é opcional.
7. **Lista de siglas incompleta para os códigos de requisito**: RF, RNF e CT estão na lista, mas RI (requisito institucional, RI01–RI03) e RT (restrição tecnológica, RT01…) não.
8. **Locais das referências**: alguns em português (Londres, Nova York, Viena, Basileia) e Zürich no original. A NBR 6023 pede o local como aparece no documento; uniformizar é opcional.

## Só informação (sem ação recomendada agora)

- **Espaço de 6 pt depois de cada parágrafo.** O template pede "não utilizar o espaçamento de parágrafo"; o guia não trata disso. Retirar muda a paginação toda (ficha com 271 f., sumário, listas, REBUTTAL); a recomendação é não mexer agora.
- **Sumário**: secundárias sem negrito no sumário e com negrito no texto. A NBR 6027 pede o mesmo destaque; o exemplo do próprio guia (p. 28) faz como a v110.
- **Frente e verso**: o guia recomenda texto em anverso e verso e seção primária em página ímpar. Isso só vale se o trabalho for impresso em frente e verso (aí seriam necessárias margens espelhadas e páginas em branco). Para entrega digital ou impressão só no anverso, a v110 está correta.
- **"Prof. Me."**: o guia (4.2) abrevia mestre como "M.e"; o template usa "Me.", como a v110.
- **Campos em branco a preencher pelos autores antes da entrega**: nomes da banca na folha de aprovação [83], [87], [91] (o template também traz espaço em branco) e CPF no Apêndice A [1190]–[1192].
