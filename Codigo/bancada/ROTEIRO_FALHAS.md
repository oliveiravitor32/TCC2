# Roteiro da campanha de falhas (item 6 da devolutiva, D-50)

Ensaios do fluxo completo (6.1–6.10) e das situações de falha (6.11–6.15) com o
nó real ligado à VM. A 6.16 (decisão indisponível) já foi ensaiada no CT18 de
10/10/2026. Os critérios estão no início de `bancada/sessao_falhas.py`
(`CRITERIOS`) e foram fixados **antes** da execução: não mude o critério depois
de ver o número. Se algo reprovar, anote e me mande o arquivo. A explicação
entra no texto.

Tempo total: cerca de **1 h 15 min**, a maior parte esperando validade e rampa.

## A. Na VM, uma vez, antes da sessão (~5 min)

Leva o alerta novo `sem_confirmacao` (comando sem telemetria em 180 s). Pasta
`~/TCC2/Codigo` na VM:

```bash
docker compose -f docker-compose.prod.yml exec -T db pg_dump -U iluminacao iluminacao > ~/backup_antes_012_2026-12-05.sql
ls -lh ~/backup_antes_012_2026-12-05.sql
git pull
docker compose -f docker-compose.prod.yml exec -T db psql -U iluminacao -d iluminacao < db/migracoes/012_alerta_sem_confirmacao.sql
docker compose -f docker-compose.prod.yml --profile bairro up -d --build api decisao
docker compose -f docker-compose.prod.yml logs --tail 20 decisao
```

O backup deve ter dezenas de MB. A migração imprime `BEGIN / ALTER TABLE /
ALTER TABLE / COMMIT`. **Nunca** `down -v`.

Conferência: com o nó ainda desligado, em uns 4 minutos o
`GET /alertas` (ou a aba "alertas" do painel) mostra `sem_confirmacao` no
BANCADA-01. Os pontos da frota que não respondem (os "sem comunicação" da
demonstração) também ganham o alerta, e isso é o comportamento certo.

## B. Antes de começar a bancada

1. ESP32 no USB, com o `no.ino` atual, a fonte de 12 V ligada e a caixa fechada.
2. `Codigo/bancada/chave_vm.txt` com a `CHAVE_API` da VM.
3. **Monitor Serial da Arduino IDE fechado.** O script grava a serial sozinho e
   precisa da COM3.
4. PowerShell na pasta `Codigo`.
5. Ter à mão: o acesso ao roteador ou hotspot que o nó usa (F2) e o fio do SDA
   (GPIO21) do sensor na protoboard (F4).

## 0. Conferência (abre a sessão de medição na VM) · ~2 min

```powershell
.venv\Scripts\python -m bancada.conferir --vm
```

Tem de sair **APROVADA**. Se reprovar, aceite recalibrar.

## 1. Tudo de uma vez (recomendado)

```powershell
.venv\Scripts\python -m bancada.sessao_falhas todas
```

Roda, nesta ordem, os testes abaixo e para quando precisa de você (linhas `>>>`).
Para repetir um teste só, troque `todas` pelo nome (`fluxo`, `f5`, `f4`, `f3`,
`f1`, `f2`).

| Teste | Pedido da banca | O que você faz | Tempo |
|---|---|---|---|
| `fluxo` | 6.1–6.10 | Nada. No fim, abra o painel, aba "decisões explicadas", no evento indicado, e capture a tela | ~3 min |
| `f5` | 6.15 dados inconsistentes | Nada: o script manda entradas erradas à API e ao broker | ~1 min |
| `f4` | 6.14 sem confirmação | Soltar o fio do **SDA** do sensor quando pedir; recolocar quando pedir | ~6 min |
| `f3` | 6.13 nó sem energia | Tirar o **USB** do ESP32 quando pedir; olhar a fita e descrever; recolocar | ~4 min |
| `f1` | 6.11 dados indisponíveis | Nada: o script para de publicar e espera o volume vencer | ~22 min |
| `f2` | 6.12 perda de comunicação | **Desligar o Wi-Fi** do nó quando pedir; religar quando pedir | ~20 min |

Observações:

- **F4:** se depois de recolocar o SDA a telemetria não voltar (o barramento
  I²C pode travar), aperte o botão **EN** do ESP32 e rode `f4` de novo.
- **F3:** com o USB fora, a fonte de 12 V continua ligada. Descreva o que a
  fita fez (apagou, ficou acesa, mudou de brilho). Não há critério para isso:
  é o registro de que, sem o controlador, o failsafe não age.
- **F2:** desligue o Wi-Fi do **roteador ou hotspot**, não o cabo do nó. Espere
  o script pedir para religar: ele aguarda o failsafe do nó, que só acontece
  quando vence a validade do último comando (até ~12 min).
- Tudo grava em `bancada/resultados/falhas_*.json` e a serial em
  `bancada/resultados/falhas_serial_*.log`.

## Depois da sessão

Me avise. Com os arquivos eu monto a subseção 5.11, os casos CT21–CT26 e o
procedimento em 3.6 (v88).
