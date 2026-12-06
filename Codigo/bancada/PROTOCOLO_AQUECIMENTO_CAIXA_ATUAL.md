# Protocolo: estabilização da bancada na caixa atual (item 19.8 da banca)

Fixado em 06/12/2026, **antes** da execução. Proposto pela IA; execução autorizada pelos autores ("a bancada esta ligada, pode fazer o ensaio").

## Por quê

A 3.5.2 diz que, antes de cada sessão, a bancada é mantida a ciclo de trabalho pleno até estabilizar (média de um minuto diferindo menos de 0,1 % da do minuto anterior). O único ensaio de aquecimento registrado é de 24/09/2026, na **primeira caixa** (`resultados/aquecimento_20260924_*.csv`). Na caixa atual (desde 10/10/2026, calibração 124 vigente no nó desde 22/11/2026) não há registro.

## Procedimento

Programa `bancada/ensaio_aquecimento.py`, numa única conexão serial com o nó (firmware `no.ino`, em manutenção: comandos do serviço ignorados, estado "manutencao" publicado):

1. **Fase A, resfriamento e residual:** ciclo de trabalho 0 por 20 min, registrando a leitura do sensor (`aquecimento_<data>.csv`, primeira das duas gravações). Serve para partir da bancada fria e para registrar a residual ao longo do tempo.
2. **Fase B, aquecimento:** ciclo de trabalho pleno (4095) por 15 min, registrando a leitura (segunda gravação).
3. Ao fim, fita apagada e saída da manutenção (o nó volta ao pleno e ao serviço).

Critério de estabilidade: o já fixado em 3.5.2 e em `calibrar.py` (`JANELA_ESTAVEL_S = 60`, `LIMIAR_ESTAVEL = 0,001`).

## O que se reporta (fixado antes)

- Fase A: máximo e média da leitura com a fita apagada.
- Fase B: primeira leitura, última leitura, deriva relativa total, instante em que o critério foi satisfeito pela primeira vez (e se permaneceu satisfeito até o fim), desvio-padrão relativo dos últimos 5 min.
- Se o critério não for satisfeito em 15 min, reporta-se assim, com a deriva medida; o procedimento não é alterado depois de ver o resultado.

## Condições

Caixa atual fechada, no quarto dos autores, temperatura **não registrada**; sensor e segmento centralizados e alinhados, a 10 cm do fundo, em paredes opostas a 0,437 m; difusor de papel diante do segmento.
