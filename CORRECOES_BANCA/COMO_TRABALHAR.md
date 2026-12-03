# Como trabalhar nas correções (ler no início de toda sessão)

## Contexto em 5 linhas

TCC de iluminação pública adaptativa para pedestres em São Paulo (evento urbano → previsão XGBoost → inferência Mamdani → verificação normativa NBR 5101 → comando MQTT → nó ESP32 com fita LED e sensor de lux → telemetria → banco → painel). Apresentado à banca em 25/11/2026 (versão v81). A banca devolveu 30 itens de correção (`DEVOLUTIVA.md`), que serão conferidos por uma IA antes de voltar à banca. Entrega final em **09/12/2026**. Detalhes do sistema: `CLAUDE.md` na raiz.

## Arquivos desta pasta

| Arquivo | Para quê |
|---|---|
| `DEVOLUTIVA.md` | Texto integral da banca, numerado `N.k` |
| `PLANO.md` | Itens, fases, cronograma e estado de cada tarefa — **fonte do "onde paramos"** |
| `DECISOES.md` | O que os autores decidiram (não rediscutir) |
| `REBUTTAL.md` | Matriz de atendimento e parágrafos da carta, acumulados |
| `tcc_vNN/` | Texto da versão vigente por seção, só leitura (`[n]` = índice do parágrafo no .docx). Regerar a cada versão: `python -I ferramentas_docx/extrair_md.py <docx> CORRECOES_BANCA/tcc_vNN` |
| `referencia/` | Guia de normalização da UNIP (texto) |

## Roteiro de uma sessão (um item ou um grupo pequeno por sessão)

1. Abrir sessão nova e dizer: *"Leia `CORRECOES_BANCA/COMO_TRABALHAR.md`, `PLANO.md` e `DECISOES.md`. Vamos trabalhar o item N."*
2. A IA lê **só** o item em `DEVOLUTIVA.md` e as seções afetadas em `tcc_vNN/` (e o código, se for o caso), e responde:
   - o apontamento em linguagem simples;
   - se é um problema verdadeiro do TCC (crítica curta e honesta);
   - o que já existe no texto/código que atende, e o que falta;
   - o que incluir, excluir ou mudar, e **onde** (seção e parágrafo `[n]`);
   - por que isso resolve o apontamento (como a IA avaliadora vai reconhecer);
   - rascunho do parágrafo do rebuttal (cordial, curto).
3. Os autores decidem → a IA registra em `DECISOES.md`.
4. A IA aplica num script `ferramentas_docx/rev_vNN.py` gerando a versão nova (nunca sobrescreve a vigente) e atualiza `PLANO.md` e `REBUTTAL.md`.
5. Os autores revisam no Word e marcam `revisado` no `PLANO.md`.
6. Fim da sessão. Próximo item = sessão nova.

## Nível de raciocínio (avisar o autor na troca)

- **Alto:** análise de item (roteiro do passo 2), Fase 1 (enquadramento), itens 1, 6, 9, 24, e qualquer redação de conclusão, hipótese ou interpretação.
- **Médio:** aplicar no .docx o que já está em `DECISOES.md`, reestruturação mecânica (mover seções), F9, preencher páginas do rebuttal.
- **A IA deve avisar antes de cada troca**, com uma linha destacada no início da resposta, por exemplo: `⚙️ Próximo passo é aplicação mecânica — pode baixar para MÉDIO.` ou `⚙️ Próximo passo é análise — suba para ALTO antes de continuar.` Se a sessão começar num tipo de trabalho, avisar logo na primeira resposta qual nível ele pede.

## Regras que não mudam

- **A IA não corrige o texto sozinha** (D-04). Nada entra no .docx sem decisão dos autores.
- **Título de subseção com o termo da banca** quando ela pede uma seção (ex.: "Pergunta de pesquisa", "Síntese conclusiva da avaliação das hipóteses", "Matriz de atendimento aos requisitos de Internet das Coisas", "Catálogo de fontes de dados", "Matriz de rastreabilidade", "Avaliação individual dos objetivos específicos").
- **Responder a cada pedido `N.k`**, inclusive com "não se aplica à prova de conceito porque…" — nunca inventar conteúdo para preencher.
- **Correção pontual**: mudar o mínimo que resolve; não reescrever o que já está certo (evitar o "Frankenstein").
- **Referência nova só se aberta e conferida.** Dado inventado/de demonstração nunca é resultado.
- Proposta da IA de critério, interpretação, conclusão ou fonte → item em `REVISAR_ANTES_DE_SUBMETER.txt` (Apêndice A).
- Não commitar sem pedido; nunca CPF ou segredo; nunca `down -v` na VM.
- Sessão ficando longa (muitas idas e vindas, IA errando coisa já decidida) → parar, garantir que `PLANO.md`/`DECISOES.md` estão atualizados e abrir sessão nova.
