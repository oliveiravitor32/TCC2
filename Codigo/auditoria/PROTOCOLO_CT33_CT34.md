# Protocolo dos casos CT33 (RNF04) e CT34 (RNF05) — item 15, D-56

Fixado e versionado **antes** da execução (05/12/2026). Não mudar população, procedimento nem critério depois de ver
os números; se algo falhar, registrar e reportar como veio.

Motivo: na montagem da matriz de rastreabilidade (5.13), a conferência mostrou que a forma de verificação do Quadro 13
para o RNF04 ("reexecução de decisão registrada e comparação com o valor gravado") e para o RNF05 ("alteração de uma
regra, com nova execução da suíte") nunca tinha sido executada como escrita.

## CT33 — Reexecução de decisões registradas (RNF04)

### Pergunta

Uma decisão gravada pode ser reconstituída a partir do banco — entrada gravada, versão da base de regras e critério
da classe — e a reexecução reproduz o nível pretendido, o nível emitido e a restrição aplicada?

### População

1. **Principal:** todas as decisões do banco do **ambiente implantado** (VM) gravadas com a base `v6-zurique`, de
   10/10/2026 até o instante da extração. Inclui as do nó físico (BANCADA-01), as do segundo ponto simulado e as dos
   postes simulados da frota; todas foram tomadas pelo serviço de decisão em operação. O código da inferência
   (`decisao/inferencia.py`) e da verificação (`decisao/verificacao.py`) não mudou desde 07/10/2026 (commit
   e6df6e8), antes da primeira decisão da população.
2. **Secundária, descritiva, sem critério:** as decisões da VM gravadas com a base `v4-volume` (04 a 10/10/2026),
   reexecutadas com o código atual. Mede se a reconstituição sobrevive à troca de código, que a decisão **não**
   registra.

A extração é só leitura (`COPY ... TO STDOUT` pela conexão SSH) e é feita uma vez; o arquivo extraído fica fora do
repositório e o resultado registra a contagem e o instante da extração.

### Procedimento

Para cada decisão:

1. Base: o arquivo `decisao/regras/<rotulo>.toml` da versão gravada na decisão; confere-se que o resumo SHA-256 do
   arquivo é igual ao `hash_regras` gravado em `versao_base_regras`. Arquivo com resumo diferente: a decisão conta
   como **não reconstituível**.
2. Entrada: `observada`, `prevista`, `ocorrencia`, `horas_desde_18h` e `niveis_classe` gravados em `decisao.entrada`
   (o instante é reconstruído a partir de `horas_desde_18h`). Com `sem_dado` verdadeiro, o nível esperado é o pleno,
   sem inferência, como no ciclo.
3. Reexecução: `inferir(base, entrada, niveis)` e `verificar(nivel_pretendido, criterio)`, com o critério da classe
   gravada (`classe_codigo`) lido de `classe_iluminacao` do mesmo banco.
4. Comparação com o gravado: nível pretendido, nível emitido, restrição aplicada; e, informativo, o degrau e as
   ativações das regras (estas gravadas com 4 casas).

### Critério de aceitação (CT33)

Na população principal: **nível emitido e restrição aplicada iguais aos gravados em todas as decisões**, e nível
pretendido igual em todas, admitida diferença de até 0,001 (uma unidade da última casa gravada) atribuível ao
arredondamento da entrada gravada, que guarda a observada e a prevista com 4 casas; as decisões com essa diferença
são contadas e reportadas à parte. Qualquer outra divergência reprova o caso e é reportada com as decisões
envolvidas.

### Registro

`auditoria/resultados/ct33_<data>.json`: instante da extração, contagens por população, divergências por campo
(com até 20 exemplos), tempo de execução. Programa: `python -m auditoria.reexecutar`.

## CT34 — Alteração de uma regra sem treinamento (RNF05)

### Pergunta

Uma regra da base pode ser alterada em linguagem natural, sem novo treinamento do modelo de previsão, e o sistema
passa a operar com a nova versão, registrada e auditável, sem violar o piso e a taxa?

### Alteração

Cópia de `v6-zurique.toml` como `v6-zurique-ct34.toml`, com rótulo `v6-zurique-ct34` e **uma** mudança: o consequente
da regra R7 (movimentação observada baixa no início da noite, sem ocorrência) passa de `uma_classe_abaixo` para
`classe_da_via` — política mais conservadora, que mantém a classe da via no início da noite. A alteração serve
para exercitar o mecanismo; não é proposta de base e não entra em resultado de energia ou aderência.

### Ambiente

Banco **separado**, `iluminacao_ct34`, cópia do banco local de desenvolvimento (`CREATE DATABASE ... TEMPLATE
iluminacao`). A VM não é usada.

### Procedimento

1. **Recusa sem nova versão:** arquivo alterado mantendo o rótulo `v6-zurique` → `registrar_versao_regras` deve
   recusar (resumo diferente do gravado). Feito em transação desfeita.
2. Resumo SHA-256 dos arquivos do modelo (`modelo/modelo_previsao_zurique.json` e `modelo/modelo_previsao.json`)
   antes de tudo.
3. Cadastro da versão nova: uma linha em `versao_base_regras` (rótulo `v6-zurique-ct34`, 7 regras), como nas
   migrações de base (008).
4. Suíte completa, modo antecipado, com a base vigente (`v6-zurique`), e depois com `REGRAS=v6-zurique-ct34.toml`,
   no mesmo banco (`python -m cenarios.executar`).
5. Resumo SHA-256 dos arquivos do modelo depois.

### Critério de aceitação (CT34)

Todos: (a) o passo 1 recusado; (b) a suíte com a base alterada executa até o fim; (c) todas as decisões dessa
execução gravadas com a versão `v6-zurique-ct34`; (d) a mesma versão de modelo de previsão nas duas execuções e
os resumos dos arquivos do modelo iguais antes e depois (nenhum treinamento); (e) zero violações de piso e de taxa
na execução com a base alterada.

Descritivo, sem critério: número de passos em que o nível alvo difere entre as duas execuções e quantas decisões
tiveram a R7 ativa.

### Registro

`auditoria/resultados/ct34_<data>.json` e os relatórios das duas execuções da suíte. Programa:
`python -m auditoria.regra_alterada`.

## Adendo (05/12/2026, depois da primeira execução do CT33 e antes da segunda)

Primeira execução (commit 8d84660): **reprovada** pelo critério acima. Na população principal, 8.437 das 668.096
decisões (1,26 %) tiveram o nível reexecutado diferente do gravado em 0,001; restrição igual em todas. O diagnóstico
(`auditoria/diagnostico_ct33.py`, feito depois) atribuiu as 8.437 ao arredondamento da observada e da prevista,
gravadas com 4 casas. Na população secundária (v4-volume), 126 decisões divergiram, todas com a restrição de taxa,
que na época era aplicada pela central. O resultado da primeira execução fica registrado como veio.

Decisão dos autores (opção A): corrigir a gravação e verificar de novo. Correção no commit d8baee5: a entrada passa
a ser gravada com precisão total, e um teste automatizado (CT08) confere a reconstituição exata.

### Segunda execução (CT33)

- **Implantação da correção:** só o arquivo `decisao/ciclo.py` do commit d8baee5 é levado à VM (o restante do código
  da VM é o do commit 4a16569c, que difere do d8baee5 só nesse arquivo, no serviço de decisão), com o serviço de
  decisão reconstruído e reiniciado. O instante do reinício é registrado.
- **População 1:** todas as decisões da VM com a base `v6-zurique` gravadas depois do reinício, até a extração, feita
  ao menos 1 h depois do reinício.
- **População 2:** todas as decisões das duas execuções da suíte do CT34 (base vigente e base alterada), gravadas
  no banco `iluminacao_ct34` com o código corrigido.
- **Procedimento:** o mesmo da primeira execução, com a base de cada decisão (`v6-zurique` ou `v6-zurique-ct34`).
- **Critério de aceitação, sem tolerância:** nas duas populações, nível pretendido, nível emitido e restrição
  aplicada iguais aos gravados em **todas** as decisões, e ativações iguais com as 4 casas gravadas. Qualquer
  divergência reprova e é reportada.
- **Registro:** `auditoria/resultados/ct33b_<data>.json`.

## Nota da execução do CT34 (06/12/2026)

O programa `auditoria/regra_alterada.py` apurou o caso como **reprovado** (registro `ct34_20261205_215350.json`,
commit aeb8454, guardado como saiu). A causa foi um erro na conta do critério (e): o relatório da suíte guarda as
violações como `{piso, taxa}` e o programa comparava esse conjunto com o número 0, o que é sempre falso. Os dois
valores gravados são 0. O critério do protocolo não mudou; a conta foi corrigida e reaplicada sobre o registro, sem
nova execução (`auditoria/apurar_ct34.py`, bloco `apuracao_corrigida` no mesmo arquivo): critérios (a) a (e)
atendidos. Descritivo: das 324 decisões pareadas por cenário e ordem, 30 tiveram nível diferente, todas com a R7
ativa e todas mais altas com a base alterada.
