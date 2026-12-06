# Trocas da v96 (gerado por ferramentas_docx/rev_v96.py)

Fase 5, item 22 (D-58). Parágrafos `[n]` e quadros do 'antes' pela **v95**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 4.9.3, título (D-58)

- **Antes:** Modelo físico: tabelas, domínios e restrições
- **Depois:** Modelo físico e dicionário de dados

### 4.9.3, legenda do Quadro 30 (D-58)

- **Antes:** Tabelas do banco de dados: atributos, domínios, restrições e uso
- **Depois:** Dicionário de dados: tabelas, atributos, domínios, restrições e uso

### 4.9.3 [766] (D-58)

- **Antes:** O Quadro 30 detalha as tabelas do esquema implementado em PostgreSQL.
- **Depois:** O Quadro 30, dicionário de dados do banco, detalha as tabelas do esquema implementado em PostgreSQL.

### 4.9.4 (subseção nova, D-58)

- **Antes:** —
- **Depois:** 4.9.4 Integridade referencial, registros e rastreabilidade | A integridade referencial é garantida pelo próprio banco, e não pelo serviço. Toda referência entre tabelas é chave estrangeira — são 22 no esquema — e nenhuma exclusão se propaga, com uma exceção: a associação entre decisão e evento é excluída junto com a decisão. Um registro referido não pode, portanto, ser excluído enquanto houver quem o refira, e não há telemetria sem decisão, nem decisão sem ponto de luz, versão da base de regras, versão do modelo e classe. Completam a integridade as restrições de domínio e de consistência do Quadro 30, como a que exige que a restrição registrada seja nenhuma se e somente se o nível emitido for igual ao pretendido, e a unicidade da telemetria por decisão, que implementa a relação de um para no máximo um de 4.9.2. A classe vigente é copiada na decisão, de modo que a reclassificação posterior de uma via não altera o critério com que decisões passadas foram tomadas. | O Quadro 31 relaciona os registros mantidos pelo banco à estrutura que os implementa e à situação de cada um no protótipo. | Identificação dos dispositivos · Ponto de luz: código único, que identifica o nó nos tópicos de comando e de telemetria; placa do cadastro municipal, única; coordenadas geográficas e planas; indicador de nó simulado. A credencial de cada nó fica no intermediário de mensagens, e não no banco (RNF06) · Implementado; do estado de comunicação do nó guarda-se só o atual, sem histórico / Registro de eventos · Evento urbano: instantes de ocorrência e de recebimento, tipo, trecho, origem e vigência; publicação recusada pela interface não é gravada · Implementado / Armazenamento de medições · Telemetria: ciclo de trabalho aplicado, iluminância, nível aplicado e estado antes do comando, instantes de medição e de recebimento; sessão de medição, com a residual e o descarte; calibração, com a varredura de ciclo de trabalho e iluminância · Implementado; leituras do nó sem comando não são armazenadas / Registro das previsões · Decisão: previsão usada como entrada e versão do modelo que a produziu, com algoritmo, datas de extração e de treino e erros · Implementado; a previsão é gravada na decisão que a usou, sem tabela própria / Registro das decisões · Decisão: níveis pretendido e emitido, restrição aplicada, classe vigente, versões da base de regras e do modelo, entrada e ativações das regras; associação com os eventos em que se apoiou · Implementado / Registro dos comandos enviados · Decisão: nível emitido, instante de publicação e validade do comando; o comando é a decisão publicada, e a decisão que mantém o alvo não gera comando · Implementado, sem tabela própria; a falha ao publicar fica só no log do serviço / Confirmação das atuações · Telemetria ligada à decisão pelo identificador, no máximo uma por decisão; alerta de ausência de confirmação (RF11) · Implementado / Rastreabilidade temporal e espacial · Instantes com fuso horário nas tabelas de operação; evento ligado ao trecho e trecho ligado ao ponto de luz, com distância e critério; associação entre decisão e eventos; visão de auditoria (4.9.2) · Implementado; a versão do código que executou a decisão não é registrada (6.3) | O que o quadro registra como implementado está no esquema em operação no ambiente implantado, criado pelo arquivo de definição e pelas migrações. Ficam fora dele, entre os trabalhos futuros (7.1), o particionamento por tempo e a política de retenção das tabelas que crescem com a operação, e a gravação, com cada decisão, da versão do código que a executou.

### 4.9.1 [756] (D-58)

- **Antes:**  O Apêndice F apresenta o script de particionamento por data das duas entidades.
- **Depois:** 

### 7.1 [973] (D-58)

- **Antes:** e armazenamento orientado a série temporal (4.9.1 e Apêndice F).
- **Depois:** e armazenamento orientado a série temporal (4.9.1). Um script de particionamento mensal das duas tabelas está no repositório do trabalho (Codigo/db/escala/particionamento.sql), testado em banco descartável, mas não incorporado ao protótipo; sua incorporação muda o modelo em um ponto: a chave do evento e a unicidade da telemetria por decisão passam a incluir o instante, e a relação de um para no máximo um entre decisão e telemetria passa a ser garantida pelo serviço, e não pelo banco. Gravar com cada decisão a versão do código que a executou completaria a reconstituição das decisões (6.3).

### Apêndice F (retirado, D-58)

- **Antes:** APÊNDICE F – PARTICIONAMENTO POR DATA DO BANCO DE DADOS, com o Quadro 42
- **Depois:** — (essencial em 7.1)

### Sumário

- **Antes:** (novo)
- **Depois:** entrada 4.9.4; entrada do Apêndice F retirada; apêndices G–J como F–I

### Lista de quadros

- **Antes:** 48
- **Depois:** 48: entrada nova (31), Quadro 42 retirado, rótulos renumerados

### Lista de figuras

- **Antes:**  acompanhamento: a decisão rastreada no Quadro 35
- **Depois:** Quadro 36

## Remissões renumeradas

- …APÊNDICE G – BASE DE REGR… → `APÊNDICE F`
- …APÊNDICE H – CRONOGRAMA D… → `APÊNDICE G`
- …APÊNDICE I – CATÁLOGO DE … → `APÊNDICE H`
- …APÊNDICE J – ESPECIFICAÇÃ… → `APÊNDICE I`
- …3.3, 4.6, 4.7, 5.3, 5.8, 5.9 e Apêndice G… → `Apêndice F`
- …O Quadro 44, no Apêndice I, cataloga cada… → `Apêndice H`
- …3.2, 3.3 e Apêndice I… → `Apêndice H`
- …obtido, situação e evidências — está no Apêndice J. Os casos CT01… → `Apêndice I`
- …resultados, em 5.13; e o cronograma, no Apêndice H. A finalidade … → `Apêndice G`
- … efetiva das atividades, apresentada no Apêndice H; a validação d… → `Apêndice G`
- …o 13; critério de cada caso de teste no Apêndice J… → `Apêndice I`
- …plicá-la regra a regra. O Quadro 43, no Apêndice G, reúne as sete… → `Apêndice F`
- …zembro de 2026, com relatório por caso (Apêndice J): os 300 teste… → `Apêndice I`
- …78,6 % do horário fixo; a Figura 17, no Apêndice G, mostra uma de… → `Apêndice F`
- …tido em cada intervalo; a Figura 17, no Apêndice G, mostra esse p… → `Apêndice F`
- …ste executado e satisfeito (5.6, 5.11 e Apêndice J).… → `Apêndice I`
- …máximo uma telemetria por decisão (5.6; Apêndice J)… → `Apêndice I`
- …la, sem valor normativo no código (5.6; Apêndice J)… → `Apêndice I`
- …alterada sem nova versão recusada (5.6; Apêndice J)… → `Apêndice I`
- …nstração não compõem resultado (3.2.1 e Apêndice I).… → `Apêndice H`
- …Capítulo 4 (engenharia de software) e Apêndice H… → `Apêndice G`
- …Apêndice G (base de regra… → `Apêndice F`
- …Capítulos 1 a 7 e Apêndice I… → `Apêndice H`
- …com os demais conjuntos, no catálogo do Apêndice I.… → `Apêndice H`
- …5.6 e Apêndice J — reexecução d… → `Apêndice I`
- …APÊNDICE G – BASE DE REGR… → `APÊNDICE F`
- …APÊNDICE H – CRONOGRAMA D… → `APÊNDICE G`
- …APÊNDICE I – CATÁLOGO DE … → `APÊNDICE H`
- …o dos componentes (5.9) e trajetória do Apêndice G… → `Apêndice F`
- …APÊNDICE J – ESPECIFICAÇÃ… → `APÊNDICE I`
- …ão (Quadro 23) e especificação da interface (Quadro 33)… → `Quadro 34`
- …entada na matriz de rastreabilidade de 5.13 (Quadro 38).… → `Quadro 39`
- …RI07, detalhado nos dezesseis elementos do Quadro 37 (5.12); R… → `Quadro 38`
- … especificação da interface de integração no Quadro 33… → `Quadro 34`
- …volume e ocorrência por trecho no formato do Quadro 33, com base… → `Quadro 34`
- …ão é exigida na especificação de integração (Quadro 33) e não fo… → `Quadro 34`
- …e valida cada item contra a especificação do Quadro 33. Os itens… → `Quadro 34`
- …O Quadro 31 documenta… → `Quadro 32`
- …O Quadro 32 relaciona… → `Quadro 33`
- …O Quadro 33 consolida… → `Quadro 34`
- …cumentar o comportamento descrito adiante. O Quadro 34 reúne os … → `Quadro 35`
- …O Quadro 35 acompanha… → `Quadro 36`
- …el de acompanhamento: a decisão rastreada no Quadro 35… → `Quadro 36`
- …O Quadro 36 reúne o c… → `Quadro 37`
- …ante da gravação, o ensaio foi repetido, e o Quadro 36 reporta a… → `Quadro 37`
- …isponibilização de informações ao usuário. O Quadro 37 relaciona… → `Quadro 38`
- …Quadro 24; Figuras 11 e 15; Quadro 35… → `Quadro 36`
- …Quadros 8 e 24; Quadro 33; registro… → `Quadro 34`
- …Quadro 24; Quadro 35… → `Quadro 36`
- …4.4; Quadro 36; registro… → `Quadro 37`
- …Figura 4; Quadros 35 e 36… → `Quadros 36 e 37`
- …Quadro 31; Quadro 3… → `Quadro 32`
- …Quadro 31; Quadro 36… → `Quadro 37`
- …Quadro 35; latência… → `Quadro 36`
- …Quadros 20 e 31… → `Quadros 20 e 32`
- …Quadro 36; Figura 9… → `Quadro 37`
- …Quadro 35; registro… → `Quadro 36`
- …4.8; Quadro 36… → `Quadro 37`
- …Os elementos do Quadro 37 são categ… → `Quadro 38`
- …A matriz de rastreabilidade do Quadro 38 liga cada… → `Quadro 39`
- …ual ao esperado em todas as condições (5.10; Quadro 34)… → `Quadro 35`
- …mado pela telemetria da mesma decisão (5.11; Quadro 35)… → `Quadro 36`
- …ertas encerrados na recuperação (5.5 e 5.11; Quadro 36)… → `Quadro 37`
- …mando forjado recusados; canal cifrado (5.6; Quadro 36)… → `Quadro 37`
- …Interface especificada (Quadro 33) e exerci… → `Quadro 34`
- …Os dezesseis elementos do Quadro 37… → `Quadro 38`
- …Os do Quadro 37… → `Quadro 38`
- …uxo completo, da publicação ao painel (5.11; Quadro 35)… → `Quadro 36`
- …fica como ausente é a publicação descrita no Quadro 33 e uma cam… → `Quadro 34`
- …ligência Artificial Generativa, detalhada no Quadro 39.… → `Quadro 40`
- …Na última coluna do Quadro 39, o percen… → `Quadro 40`
- …s atesta essa ordem pelos identificadores do Quadro 40. Os sorte… → `Quadro 41`
- …Os comandos do Quadro 40 são execu… → `Quadro 41`
- …trole —, e não resultou de teste de carga. O Quadro 41 discrimin… → `Quadro 42`
- … livre; associação sem conferência em campo (Quadro 31)… → `Quadro 32`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 40)… → `Quadro 41`
- …Protocolos fixados antes de cada execução (Quadro 40)… → `Quadro 41`
- …e referência (3.8) e interface especificada (Quadro 33)… → `Quadro 34`
- …ada/resultados, com o registro de cada caso (Quadro 40)… → `Quadro 41`
- …cenarios/resultados (Quadro 40)… → `Quadro 41`
- …modelo/resultados e cenarios/resultados (Quadro 40)… → `Quadro 41`
- …Programas da pasta auditoria (Quadro 40)… → `Quadro 41`
- …auditoria/resultados (Quadro 40)… → `Quadro 41`
- …orrência levou ao pleno, telemetria a 1,9 s (Quadro 35)… → `Quadro 36`
- …Quinze de quinze casos com o nível esperado (Quadro 34)… → `Quadro 35`
