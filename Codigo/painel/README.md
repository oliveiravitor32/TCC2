# Painel de acompanhamento

Interface de apresentação do sistema (TCC 4.2, Figuras 6 a 10 e 14; RF08). Mostra, para cada ponto de luz,
**o dado recebido**, **o nível pretendido pela inferência**, **a restrição aplicada pela camada de
verificação** e **a iluminância medida no nó**: a cadeia que torna a conformidade normativa
observável durante a execução.

O painel **não decide nem comanda nada**. Toda decisão é do serviço de decisão e passa pela
verificação normativa. O que o painel faz:
- **lê** a interface REST a cada 2 s;
- **publica eventos** como a plataforma de monitoramento publicaria (`POST /eventos`), pela janela
  "simular leitura", para demonstração.

Stack: Vite + React + Tailwind CSS 4 + lucide-react + Leaflet (react-leaflet).

## Abas

| Aba | O que mostra | Componente |
|---|---|---|
| **mapa do bairro** | Os postes do recorte do Jardim Helena, coloridos pelo nível decidido e pela situação, e os trechos de via pelo volume vigente ou pela ocorrência aberta. Só o BANCADA-01 é um nó real; os demais são **simulados** (Figura 10). | `Mapa.jsx` |
| **monitoramento** | Para o ponto escolhido no topo: estado da via, inferência, verificação e o que foi entregue (cartões), trajetória do nível (pretendido × emitido × medido × piso), consumo estimado e o registro de decisões, publicações e alertas (Figuras 6, 8 e 9). | `Cartoes.jsx`, `Trajetoria.jsx`, `Energia.jsx`, `Listas.jsx` |
| **decisões explicadas** | Para cada publicação recebida, a cadeia inteira: luminárias do trecho, entradas da inferência, regras ativadas, nível pretendido, restrição da verificação, nível emitido e luz medida. Filtra por publicação, luminária ou trecho, e abre direto com `?evento=ID` na URL (Figuras 7 e 14). | `Explicacoes.jsx`, `ExplicacaoLuminaria.jsx`, `FaixasMovimento.jsx` |
| **alertas** | Um cartão por situação: alertas de diagnóstico abertos (falha total, perda de controle e sem confirmação, RF11) e estado do nó (sem comunicação, em falha, em manutenção). | `PainelAlertas.jsx` |

**Consumo estimado.** O cartão projeta a potência da **luminária de referência** (40 W, Quadro 10 do
TCC) e a compara com o fluxo pleno constante e com a atenuação por horário fixo. A conta vem pronta
do servidor (`GET /energia`), feita pelo mesmo módulo que produz os resultados do Capítulo 5: o
painel não recalcula nada. É **estimativa**, não medição elétrica.

**Dados de demonstração.** Os postes simulados e os volumes do gerador de demonstração servem só
para mostrar o painel. Eles **nunca** entram nos resultados do TCC.

## Publicar eventos pela janela "simular leitura"

O botão do topo, ou a seleção de trechos no mapa, abre a janela de publicação (`SimularLeitura.jsx`).
Ela envia o **volume** dos últimos 5 min (com atalhos vazia / pouco / médio / alto, calculados pela
régua do trecho e pelos tercis) ou uma **ocorrência** (segurança, trânsito ou encerrada). Depois de
publicar, o painel abre a aba "decisões explicadas" no que foi publicado.

- A publicação leva o cabeçalho `X-Chave-Api` com a **chave de demonstração** (`VITE_CHAVE_DEMO`,
  que a API aceita como `CHAVE_DEMO`). Como o painel é estático, essa chave fica **pública** no
  site. O pior caso é uma atenuação indevida até a classe mínima, sempre limitada pelo piso (TCC
  6.3). **Revogar a `CHAVE_DEMO` depois da apresentação.**
- O painel carimba a publicação com a **hora da API** (cabeçalho `Date` de cada resposta), para que
  um relógio adiantado no computador de quem abriu o painel não deixe o evento "no futuro".

### Modo de teste (fora do TCC)

Só para demonstração ao vivo, e só se a API tiver `MODO_TESTE=1`:
- **"forçar evento imediato (teste)"**, na janela de publicação, usa `POST /teste/eventos`. O
  serviço decide normalmente (regras e piso), mas o nó vai direto ao alvo, **sem a rampa** de
  descida. O piso continua valendo.
- O **botão do gerador** no topo liga e desliga o gerador de volumes de demonstração
  (`GET`/`POST /teste/gerador`).

Nenhuma decisão desse modo entra nos resultados. **Desligar `MODO_TESTE` depois da apresentação.**

## Endpoints usados

| Chamada | Uso |
|---|---|
| `GET /pontos` | pontos de luz, classe, situação e trechos de cada um |
| `GET /trechos` | trechos de via, geometria, pontos associados, régua e volume vigente |
| `GET /decisoes` | nível pretendido, nível emitido, restrição aplicada, entrada e ativações |
| `GET /telemetria` | ciclo de trabalho aplicado, iluminância medida e estado antes do comando |
| `GET /eventos` | publicações recebidas |
| `GET /eventos/{id}/explicacao` | cadeia completa de uma decisão |
| `GET /alertas` | alertas de diagnóstico |
| `GET /energia` | consumo estimado na luminária de referência |
| `POST /eventos` | publicação de volume ou ocorrência (com `X-Chave-Api`) |
| `POST /teste/eventos`, `GET`/`POST /teste/gerador` | modo de teste (só com `MODO_TESTE=1`) |

## Rodar localmente

Com o banco, a API, o serviço de decisão e o nó (real ou simulado) no ar. O jeito mais simples é o
`./subir.sh` da pasta `Codigo`, que sobe tudo, inclusive o painel. Para subir um por um:

```bash
cd Codigo && docker compose up -d
```

```bash
cd Codigo && .venv/Scripts/python -m uvicorn api_eventos.app:app --port 8000
```

```bash
cd Codigo && .venv/Scripts/python -m decisao.servico
```

```bash
cd Codigo && .venv/Scripts/python -m simulador.no_simulado
```

E então o painel:

```bash
cd Codigo/painel && npm install && npm run dev
```

Variáveis (veja `.env.example`):
- `VITE_API_URL`: endereço da API. Em desenvolvimento, `.env.local` aponta para `http://localhost:8000`.
- `VITE_CHAVE_DEMO`: chave usada nas publicações. Sem ela, o painel desativa os botões de publicação
  do mapa, esconde o botão do gerador e avisa na janela de publicação. A API local sem `CHAVE_API`
  aceita publicação sem chave; a da máquina virtual recusa (401).

### Painel local lendo a API da máquina virtual

A API só libera o CORS para a origem da Vercel. Para abrir o painel no computador lendo os dados
da máquina virtual, use a configuração `vite.vm.config.js`: o Vite repassa `/vm` para a API da
máquina virtual, e o navegador vê tudo na mesma origem. Em `.env.vm.local`, defina
`VITE_API_URL=http://localhost:5180/vm`.

## Publicar na Vercel

O painel é o único componente que **não** sobe na máquina virtual: ele é estático e vai para a
Vercel. O resto (API, decisão, broker e banco) roda em Docker na máquina virtual da Oracle.

1. Importe o repositório na Vercel.
2. Em **Root Directory**, selecione `Codigo/painel`. Sem isso, o build falha, porque a raiz do
   repositório não é um projeto Node.
3. Framework: **Vite** (detectado sozinho). Build: `npm run build`. Saída: `dist`.
4. Em **Environment Variables**, defina `VITE_API_URL` com a URL pública da API e `VITE_CHAVE_DEMO`
   com a chave de demonstração. As variáveis são lidas **na hora do build**: ao trocá-las, refaça
   o deploy.

### Dois cuidados do lado da máquina virtual

- **CORS:** a API precisa autorizar a origem da Vercel. Defina `ORIGENS_PAINEL` com a URL do
  painel. O padrão é `*`, que serve para testar, mas deve ser restringido em produção.
- **HTTPS:** a Vercel serve o painel por HTTPS, e o navegador **bloqueia** chamadas a uma API em
  HTTP puro (conteúdo misto). A API fica atrás do Caddy, com HTTPS (veja `Codigo/deploy/ROTEIRO.md`).

## Estrutura

```
src/api.js                          cliente REST, relógio da API, chave de demonstração e rótulos
src/App.jsx                         cabeçalho, abas, ciclo de atualização (2 s) e cálculo da latência
src/componentes/Mapa.jsx            aba "mapa do bairro" (Leaflet)
src/componentes/Cartoes.jsx         a cadeia da decisão em quatro cartões
src/componentes/Trajetoria.jsx      gráfico SVG: pretendido × emitido × medido × piso
src/componentes/Energia.jsx         consumo estimado na luminária de referência
src/componentes/Listas.jsx          registro de decisões, publicações e alertas
src/componentes/Explicacoes.jsx     aba "decisões explicadas"
src/componentes/ExplicacaoLuminaria.jsx  decisões explicadas filtradas por luminária
src/componentes/FaixasMovimento.jsx janela "de onde vem baixa/média/alta" (tercis e rampas)
src/componentes/PainelAlertas.jsx   aba "alertas"
src/componentes/SimularLeitura.jsx  janela de publicação de volume ou ocorrência (e modo de teste)
src/componentes/Dica.jsx            dicas de contexto (tooltips)
```
