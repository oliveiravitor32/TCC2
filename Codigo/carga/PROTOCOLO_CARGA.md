# Protocolo do teste de carga (CT31, item 24.23, D-53)

Fixado e versionado **antes** da execução. Não mudar critério, estágios nem métricas depois de ver os números;
se algo falhar na execução, registrar e reportar como veio.

## Pergunta

Até que taxa de publicações por segundo a interface aceita os volumes sem erro, e quanto tempo leva, sob essa
carga, para que uma decisão do ponto de luz reflita o dado publicado? A estimativa de 4.5 (cerca de 170 publicações
por segundo para 50 mil câmeras) é cálculo; este teste a confronta com uma medição, numa escala de 16 trechos.

## Ambiente

- Notebook dos autores: 20 processadores lógicos, 16 GB de memória, Windows 10, Docker Desktop.
- PostgreSQL 16 e Mosquitto 2 nos contêineres do `docker-compose.yml` (sem TLS, como no desenvolvimento).
- Banco **separado**, `iluminacao_carga`, cópia do banco local de desenvolvimento, acrescida dos 33 postes simulados
  (`db/seed_mapa.sql`) e dos grupos de controle (`python -m decisao.grupos`): 35 pontos de luz nos 16 trechos do
  recorte. A VM e o banco implantado **não** são usados.
- Interface (uvicorn, um processo, como na VM), serviço de decisão (`python -m decisao.servico`, base e modelo
  vigentes) e frota simulada (`python -m simulador.frota`) como processos Python no notebook.
- O notebook tem mais processadores e memória que a VM (2 processadores, 5 GB): os números são **teto otimista**
  para a VM, e não medição dela.

## Carga

- Só publicações de volume, nos 16 trechos em rodízio, `pessoas_media` sorteado de 0 a 10 (semente 24), período de
  300 s, `ocorrido_em` = instante do envio menos 1 s, origem `carga-<taxa>`.
- Uma requisição `POST /eventos` por segundo, em pacote com tantos itens quanto a taxa do estágio.
- Estágios, nesta ordem, 120 s cada, com 60 s de pausa entre eles: **10, 50, 170 e 500** itens por segundo
  (500 = o tamanho máximo do pacote).
- Depois do último estágio, espera-se até o serviço processar todos os eventos, com limite de 20 min.

## Métricas (por estágio)

1. Itens aceitos ÷ itens enviados; respostas HTTP diferentes de 200.
2. Tempo de resposta do `POST` (mediana, percentil 95, máximo).
3. **Atraso até a decisão refletir o dado**: para cada evento *e* do trecho *t*, o tempo entre o recebimento de *e*
   e a primeira decisão de um ponto de *t* que se apoiou num volume de *t* igual ou mais novo que *e* (o serviço
   decide pelo volume mais recente de cada trecho; um volume superado antes de ser lido conta pelo que o superou).
   Mediana, percentil 95 e máximo.
4. Decisões gravadas por segundo e tempo, após o fim do estágio, até o serviço esgotar a fila.
5. Atraso entre a publicação de cada comando a um poste da frota e a chegada da telemetria (mediana e percentil 95),
   excluídos os 7 postes presos em alerta pela demonstração (`DEMO_ALERTAS`).

## Critério de aceitação (CT31)

No estágio de **170 itens por segundo**: (a) todos os itens aceitos, sem resposta de erro; e (b) percentil 95 do
atraso até a decisão refletir o dado **≤ 180 s**, o prazo do RNF03. Os demais estágios caracterizam o comportamento
e não têm critério.

## Registro

`carga/resultados/carga_<data>.json` (parâmetros, ambiente, métricas por estágio) e o log do serviço de decisão.
Programa: `python -m carga.executar`.
