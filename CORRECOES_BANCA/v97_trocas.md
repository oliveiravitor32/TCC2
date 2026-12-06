# Trocas da v97 (gerado por ferramentas_docx/rev_v97.py)

Fase 5, item 23 (D-59). Parágrafos `[n]` e quadros do 'antes' pela **v96**. Para conferir no Word, procure (Ctrl+F) um trecho do **depois**.

## Texto

### 2.9 (parágrafo novo, D-59)

- **Antes:** —
- **Depois:** Dois conceitos da lei delimitam a posição deste trabalho. Dado pessoal é a informação relacionada a pessoa natural identificada ou identificável, e dado anonimizado é o relativo a titular que não possa ser identificado, considerados os meios técnicos razoáveis e disponíveis; a anonimização é o processo pelo qual o dado perde a possibilidade de associação, direta ou indireta, a um indivíduo (Brasil, 2018, art. 5º, I, III e XI). O dado anonimizado não é considerado dado pessoal, salvo quando a anonimização for revertida com meios próprios ou puder sê-lo com esforços razoáveis (Brasil, 2018, art. 12). A contagem de pessoas a partir de imagens é, assim, tratamento de dado pessoal na plataforma que a realiza; a média de pessoas num trecho de via, que dela resulta, é dado anonimizado enquanto não permitir voltar ao indivíduo. Onde há tratamento, a lei impõe princípios — entre eles a finalidade, tratamento para propósitos legítimos, específicos, explícitos e informados ao titular, sem tratamento posterior incompatível; a necessidade, limitação ao mínimo necessário; a segurança; a prevenção; e a responsabilização e prestação de contas (Brasil, 2018, art. 6º) — e exige dos agentes medidas de segurança técnicas e administrativas desde a concepção do produto ou do serviço (Brasil, 2018, art. 46, caput e § 2º).

### Referências, LGPD (D-59)

- **Antes:** Acesso em: 13 set. 2026.
- **Depois:** Acesso em: 5 dez. 2026.

### 4.2.3 [597] (D-59)

- **Antes:** o log não contém chave de acesso nem dado pessoal (RNF08), e o seu tamanho
- **Depois:** o log não contém chave de acesso nem dado pessoal (RNF08) — do endereço de quem chama a interface, guarda só a rede, sem o endereço completo —, e o seu tamanho

### 3.9 [520] (D-59)

- **Antes:** verificam a reconstituição das decisões gravadas e a alteração de uma regra sem novo treinamento.
- **Depois:** verificam a reconstituição das decisões gravadas e a alteração de uma regra sem novo treinamento. A segurança e a privacidade são avaliadas pelos casos CT01, CT19 e CT26 e pela inspeção do modelo de dados e das cargas trafegadas prevista para o RNF08 (Quadro 13).

### 4.8, título (D-59)

- **Antes:** Tratamento de dados pessoais
- **Depois:** Segurança da informação e privacidade

### 4.8 (parágrafos e quadro novos, D-59)

- **Antes:** —
- **Depois:** A proposta opera só com informação agregada de movimentação. No ambiente implantado, de 4 de outubro a 5 de dezembro de 2026, às 23 h, a interface recebeu 251.945 publicações — médias de pessoas por trecho e ocorrências, 99,8 % delas sintéticas, do gerador de demonstração (4.2), e não de câmeras — e o serviço de decisão tomou 853.215 decisões, sem receber imagem, placa, identificador de pessoa ou dado biométrico: o contrato da interface não tem campo para eles, a publicação com campo fora do contrato é recusada sem ser gravada (CT01), e o banco não tem atributo onde guardá-los (Quadro 30). | A segurança da informação completa a proteção. O Quadro 29 relaciona cada aspecto de segurança e de privacidade ao mecanismo implementado, à evidência e ao limite. | Princípios da LGPD · O sistema de decisão não trata dado pessoal: recebe médias de pessoas por trecho e ocorrências, e nenhuma tabela tem atributo de pessoa (RNF08, RI05) · Quadro 30; CT01 · A contagem a partir de imagens é tratamento de dado pessoal na plataforma, fora do sistema (2.9) / Finalidade · Os dados recebidos servem só para decidir o nível de iluminação; o contrato da interface não tem campo para outro uso · Quadro 34 · O uso que a plataforma faz das próprias imagens independe do sistema / Necessidade e minimização · Contrato fechado: volume, com instante, média de pessoas, período, trecho, origem e vigência, ou ocorrência, por categoria; campo fora do contrato é recusado, e o item não é gravado · CT01 · — / Dados agregados · Média de pessoas presentes no trecho em 5 min; ocorrência por categoria · CT01; parágrafo anterior · Com movimento muito baixo, a média pode indicar a presença de alguém num lugar e horário, sem identificar quem / Anonimização · A plataforma publica contagem, e não imagem; no log da interface, o endereço de quem chama é reduzido à rede (4.2.3) · CT01 · A anonimização da contagem cabe à plataforma e não foi verificada, por não haver integração efetiva / Controle de acesso · Publicação só com chave; manutenção do nó só com a chave privada; consultas abertas, só com dado agregado; banco e serviço de decisão sem porta exposta · CT01, CT26 · A chave do painel de demonstração é pública (6.3) / Autenticação dos dispositivos · Credencial própria por nó no intermediário; certificado de autoridade certificadora própria gravado no firmware · CT19 · Os postes simulados compartilham uma credencial (5.12) / Segurança dos protocolos · MQTT sobre TLS entre o nó e o intermediário; HTTPS na interface, pelo proxy · CT19 (MQTT); 4.2.2 (HTTPS) · — / Integridade dos comandos · TLS no transporte; só a credencial do serviço publica em tópico de comando, e a credencial de cada nó só lê os tópicos dos pontos a ela atribuídos; piso verificado antes do envio; validade do comando e retorno ao pleno no nó · CT05, CT07, CT19, CT26 · Sem assinatura de ponta a ponta: com o intermediário comprometido, um comando forjado seria aceito pelo nó / Proteção contra acesso não autorizado · Na máquina virtual, abertas só as portas da interface e do intermediário, além do acesso administrativo; tentativa sem chave ou sem credencial recusada e registrada · CT19, CT26 · Sem limite de taxa de requisições na interface / Registro e auditoria · Log com identificador de requisição e de decisão, sem chave e com o endereço reduzido à rede; decisão, telemetria e alertas no banco, com visão de auditoria (4.9.2) · CT08, CT09 · Logs só nos contêineres, sem centralização e com tamanho limitado (4.2.3, 6.3); o intermediário registra o endereço de conexão de cada nó / Desvio de finalidade · O contrato não tem campo para imagem, placa ou identificador, e a decisão usa grandezas de via, e não atributos de pessoa (2.9) · CT01; Quadro 30 · O desvio na plataforma de origem está fora do alcance do sistema

### 5.6 [829] (D-59)

- **Antes:** os 300 testes automatizados foram aprovados
- **Depois:** os 304 testes automatizados foram aprovados

### Apêndice B, reexecução dos casos automatizados (D-59)

- **Antes:** casos_de_teste_20261205_215520.json e junit_20261205_215520.xml
- **Depois:** casos_de_teste_20261205_234042.json e junit_20261205_234042.xml

### Apêndice B, commit do relatório (D-59)

- **Antes:** relatório b2b6ef7
- **Depois:** relatório 21286c5

### Apêndice I, ambiente A1 (D-59)

- **Antes:** junit_20261205_215520.xml e casos_de_teste_20261205_215520.json; versão do código feb05d5
- **Depois:** junit_20261205_234042.xml e casos_de_teste_20261205_234042.json; versão do código 606b34c

### Apêndice I, ficha do CT01 (D-59)

- **Antes:** 40 de 40 testes aprovados
- **Depois:** 44 de 44 testes aprovados

### Sumário

- **Antes:** 4.8 Tratamento de dados pessoais
- **Depois:** 4.8 Segurança da informação e privacidade

### Lista de quadros

- **Antes:** 48
- **Depois:** 49: entrada nova (29), rótulos renumerados

### Lista de figuras

- **Antes:**  acompanhamento: a decisão rastreada no Quadro 36
- **Depois:** Quadro 37

## Remissões renumeradas

- …ão (Quadro 23) e especificação da interface (Quadro 34)… → `Quadro 35`
- …entada na matriz de rastreabilidade de 5.13 (Quadro 39).… → `Quadro 40`
- …O Quadro 44, no Apênd… → `Quadro 45`
- …RI07, detalhado nos dezesseis elementos do Quadro 38 (5.12); R… → `Quadro 39`
- … especificação da interface de integração no Quadro 34… → `Quadro 35`
- …relacional em contêiner, com as entidades do Quadro 29 e o model… → `Quadro 30`
- …volume e ocorrência por trecho no formato do Quadro 34, com base… → `Quadro 35`
- …ão é exigida na especificação de integração (Quadro 34) e não fo… → `Quadro 35`
- …a, o que permite explicá-la regra a regra. O Quadro 43, no Apênd… → `Quadro 44`
- …ada como atributo de cada classe, conforme o Quadro 29.… → `Quadro 30`
- …Quadro 43… → `Quadro 44`
- …O Quadro 29 explicita… → `Quadro 30`
- … e o banco não tem atributo onde guardá-los (Quadro 30).… → `Quadro 31`
- …Quadro 30; CT01… → `Quadro 31`
- …Quadro 34… → `Quadro 35`
- …CT01; Quadro 30… → `Quadro 31`
- …O Quadro 29 discrimin… → `Quadro 30`
- …ada entidade estão registradas em 4.9.1 e no Quadro 29; o que a … → `Quadro 30`
- …stico e luminária de referência) constam dos Quadros 29 e 30.… → `Quadros 30 e 31`
- …O Quadro 30, dicionár… → `Quadro 31`
- …s restrições de domínio e de consistência do Quadro 30, como a q… → `Quadro 31`
- …O Quadro 31 relaciona… → `Quadro 32`
- …e valida cada item contra a especificação do Quadro 34. Os itens… → `Quadro 35`
- …O Quadro 32 documenta… → `Quadro 33`
- …O Quadro 33 relaciona… → `Quadro 34`
- …O Quadro 34 consolida… → `Quadro 35`
- …cumentar o comportamento descrito adiante. O Quadro 35 reúne os … → `Quadro 36`
- …O Quadro 36 acompanha… → `Quadro 37`
- …el de acompanhamento: a decisão rastreada no Quadro 36… → `Quadro 37`
- …O Quadro 37 reúne o c… → `Quadro 38`
- …ante da gravação, o ensaio foi repetido, e o Quadro 37 reporta a… → `Quadro 38`
- …isponibilização de informações ao usuário. O Quadro 38 relaciona… → `Quadro 39`
- …Quadro 24; Figuras 11 e 15; Quadro 36… → `Quadro 37`
- …Quadros 8 e 24; Quadro 34; registro… → `Quadro 35`
- …Quadro 24; Quadro 36… → `Quadro 37`
- …4.4; Quadro 37; registro… → `Quadro 38`
- …Figura 4; Quadros 36 e 37… → `Quadros 37 e 38`
- …Quadro 32; Quadro 3… → `Quadro 33`
- …Quadro 32; Quadro 37… → `Quadro 38`
- …Quadro 36; latência… → `Quadro 37`
- …4.9; Quadros 29 e 30; Figura 1… → `Quadros 30 e 31`
- …Quadros 20 e 32… → `Quadros 20 e 33`
- …Quadro 37; Figura 9… → `Quadro 38`
- …Quadro 36; registro… → `Quadro 37`
- …4.8; Quadro 37… → `Quadro 38`
- …Os elementos do Quadro 38 são categ… → `Quadro 39`
- …A matriz de rastreabilidade do Quadro 39 liga cada… → `Quadro 40`
- …ual ao esperado em todas as condições (5.10; Quadro 35)… → `Quadro 36`
- …mado pela telemetria da mesma decisão (5.11; Quadro 36)… → `Quadro 37`
- …ertas encerrados na recuperação (5.5 e 5.11; Quadro 37)… → `Quadro 38`
- …te de sete regras em linguagem natural (4.7; Quadro 43); regra a… → `Quadro 44`
- …mando forjado recusados; canal cifrado (5.6; Quadro 37)… → `Quadro 38`
- …Interface especificada (Quadro 34) e exerci… → `Quadro 35`
- …Os dezesseis elementos do Quadro 38… → `Quadro 39`
- …Os do Quadro 38… → `Quadro 39`
- …uxo completo, da publicação ao painel (5.11; Quadro 36)… → `Quadro 37`
- …fica como ausente é a publicação descrita no Quadro 34 e uma cam… → `Quadro 35`
- …ligência Artificial Generativa, detalhada no Quadro 40.… → `Quadro 41`
- …Na última coluna do Quadro 40, o percen… → `Quadro 41`
- …s atesta essa ordem pelos identificadores do Quadro 41. Os sorte… → `Quadro 42`
- …Os comandos do Quadro 41 são execu… → `Quadro 42`
- …trole —, e não resultou de teste de carga. O Quadro 42 discrimin… → `Quadro 43`
- …uma das noites reais da avaliação de 5.9. No Quadro 43, as movim… → `Quadro 44`
- … livre; associação sem conferência em campo (Quadro 32)… → `Quadro 33`
- …ersão afb87b3 do repositório, de 08/10/2026 (Quadro 41)… → `Quadro 42`
- …Protocolos fixados antes de cada execução (Quadro 41)… → `Quadro 42`
- …e referência (3.8) e interface especificada (Quadro 34)… → `Quadro 35`
- …cedimento e o local das evidências — está no Quadro 45, e as fic… → `Quadro 46`
- …ada/resultados, com o registro de cada caso (Quadro 41)… → `Quadro 42`
- …cenarios/resultados (Quadro 41)… → `Quadro 42`
- …modelo/resultados e cenarios/resultados (Quadro 41)… → `Quadro 42`
- …Programas da pasta auditoria (Quadro 41)… → `Quadro 42`
- …auditoria/resultados (Quadro 41)… → `Quadro 42`
- …Nos casos automatizados (Quadro 46), o resul… → `Quadro 47`
- …Os casos executados com o nó físico estão no Quadro 47, com os c… → `Quadro 48`
- … experimento sobre dados e de desempenho, no Quadro 48.… → `Quadro 49`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A1 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …orrência levou ao pleno, telemetria a 1,9 s (Quadro 36)… → `Quadro 37`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A2 (Quadro 45)… → `Quadro 46`
- …A3 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A3 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A3 (Quadro 45)… → `Quadro 46`
- …A4 (Quadro 45)… → `Quadro 46`
- …A4 (Quadro 45)… → `Quadro 46`
- …Quinze de quinze casos com o nível esperado (Quadro 35)… → `Quadro 36`
- …A2 (Quadro 45)… → `Quadro 46`
- …A5 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A5 (Quadro 45)… → `Quadro 46`
- …Como no ambiente A5 (Quadro 45)… → `Quadro 46`
- …A6 (Quadro 45)… → `Quadro 46`
- …A6 (Quadro 45)… → `Quadro 46`
