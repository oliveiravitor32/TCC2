# Roteiro do ensaio do diagnóstico (item 26 da devolutiva, objetivo i); D-66)

Hoje o objetivo i) está **parcialmente atendido** (Quadro 44 da v103). Na
bancada, a falha total foi provocada uma única vez (5.5), e a perda de controle
só foi testada em teste automatizado (CT12). Este ensaio provoca as duas na
bancada:

- **falha total, 5 repetições:** a fonte de 12 V da fita sai da tomada; o nó
  continua ligado no USB;
- **perda de controle, 3 repetições:** um papel bloqueia parte da luz da fita;
  a fita continua acesa, mas entrega menos luz do que a pedida.

Os critérios estão no início de `bancada/sessao_diagnostico.py` (`CRITERIOS`)
e foram fixados **antes** da execução: não mude o critério depois de ver o
número. Se algo reprovar, o resultado vai para o texto do mesmo jeito, e o
objetivo i) continua parcial.

Tempo total: cerca de **25 min**, mais a conferência.

## Critérios (os mesmos do script)

São parâmetros do serviço de decisão (`decisao/config.py` e
`decisao/diagnostico.py`, os mesmos da VM), e não números escolhidos para o
ensaio:

- falha total = leitura de até 10 % da iluminância esperada;
- o alerta de falha total abre na 3ª leitura seguida de falha;
- divergência = leitura fora da tolerância do diagnóstico (3,4 % na última
  calibração), mas acima de 10 % da esperada;
- o alerta de perda de controle abre na 12ª leitura divergente seguida;
- os dois alertas fecham na primeira leitura normal.

**Falha total (cada repetição):**
1. Com a fonte de 12 V fora da tomada, as leituras ficam em até 10 % da
   esperada.
2. O alerta `falha_total` abre na 3ª leitura seguida (ciclos = 3), e não antes.
3. Religada a fonte, a primeira leitura volta à tolerância, e o alerta é
   encerrado ao processá-la, em até 15 s depois da chegada da telemetria.

**Perda de controle (cada repetição):**
1. Com o papel, as leituras ficam fora da tolerância, mas acima de 10 % da
   esperada.
2. O alerta `perda_controle` abre na 12ª leitura divergente seguida
   (ciclos = 12), e não antes, sem nenhum alerta `falha_total` no período.
3. Retirado o papel, a primeira leitura volta à tolerância, e o alerta é
   encerrado ao processá-la, em até 15 s.

O ensaio é aprovado se **todas** as repetições forem aprovadas.

## Antes de começar

1. ESP32 no USB, com o `no.ino` atual, a fonte de 12 V ligada e a caixa
   fechada.
2. **Monitor Serial da Arduino IDE fechado.** O script grava a serial sozinho
   e precisa da COM3.
3. VM no ar. Não precisa mudar nada na VM: o diagnóstico é o mesmo da campanha
   de 05/12.
4. Ter à mão: a tomada da fonte de 12 V da fita, ao alcance, e **uma folha de
   papel comum** (sulfite). Se precisar ajustar, dobre a folha ou use um pedaço
   menor.
5. PowerShell na pasta `Codigo`.

## 0. Conferência (abre a sessão de medição na VM) · ~2 min

```powershell
.venv\Scripts\python -m bancada.conferir --vm
```

Tem de sair **APROVADA**. Se reprovar, aceite recalibrar.

## 1. Ensaio

```powershell
.venv\Scripts\python -m bancada.sessao_diagnostico todas
```

Roda a falha total e depois a perda de controle. O script para quando precisa
de você, nas linhas `>>>`, e **espera o tempo que for**: enquanto espera o
Enter, não provoca comando nenhum. Entre um `>>>` e outro, ele manda um comando
a cada 10 s (é quando o nó mede) e mostra cada leitura numa linha `ciclo`.

### Falha total (5 vezes)

1. `>>> TIRE da tomada a fonte de 12 V da fita`: tire e tecle Enter. Em uns
   30 s aparece `alerta falha_total ABERTO`.
2. `>>> RECOLOQUE a fonte de 12 V na tomada`: recoloque e tecle Enter. Em uns
   10 s aparece `alerta falha_total ENCERRADO`.

### Perda de controle (3 vezes)

1. `>>> COLOQUE o papel bloqueando parte da luz da fita`: ponha a folha entre a
   fita e o sensor, cobrindo **parte** da fita. Feche a caixa e tecle Enter.
2. O script mostra a razão de cada leitura. O certo é ficar entre 0,10 e 0,96:
   - se aparecer `o papel bloqueou DEMAIS` (abaixo de 0,10) ou `bloqueou POUCO`
     (dentro da tolerância), ele descarta a tentativa e pede para tirar o
     papel. Ajuste (cubra menos ou mais) e recomece quando ele pedir;
   - a tentativa descartada fica registrada, mas não conta.
3. Depois de 12 leituras (~2,5 min), aparece `alerta perda_controle ABERTO`.
4. `>>> TIRE o papel`: tire, feche a caixa e tecle Enter. Aparece
   `alerta perda_controle ENCERRADO`.
5. Ele pergunta como o papel foi colocado (sobre a fita ou sobre o sensor; uma
   ou mais folhas). Responda numa linha.

No fim de cada parte aparece `APROVADO` ou `REPROVADO`, com o nome do arquivo.

## Resultados

- `bancada/resultados/diagnostico_falha_<data>.json`
- `bancada/resultados/diagnostico_perda_<data>.json`
- `bancada/resultados/diagnostico_serial_<data>.log`

Depois do ensaio, ficam para a IA: atualizar 5.5, o Quadro 39 e o Quadro 44
(objetivo i)) e gerar a versão nova.
