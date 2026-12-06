"""CT34: reapura o criterio a partir do registro gravado, sem nova execucao.

Na primeira apuracao (auditoria/regra_alterada.py, commit do registro ct34_20261205_215350.json), o criterio (e)
comparava o dicionario de violacoes {piso, taxa} com o numero 0 e saiu falso mesmo com zero violacoes. O criterio do
protocolo nao muda; so a conta. Acrescenta ao registro o bloco "apuracao_corrigida" e a comparacao descritiva das
duas execucoes (decisoes pareadas por cenario e ordem), lida do banco iluminacao_ct34.

    python -m auditoria.apurar_ct34 auditoria/resultados/ct34_20261205_215350.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import psycopg

from auditoria.regra_alterada import BANCO, url

PARES = """
with a as (select e.cenario, row_number() over (partition by d.execucao_id order by d.criado_em, d.id) n,
                  d.nivel_pretendido p, d.nivel_emitido m, (d.ativacoes->>'R7')::float r7
             from decisao d join execucao_cenario e on e.id = d.execucao_id where d.execucao_id between %s and %s),
     b as (select e.cenario, row_number() over (partition by d.execucao_id order by d.criado_em, d.id) n,
                  d.nivel_pretendido p, d.nivel_emitido m
             from decisao d join execucao_cenario e on e.id = d.execucao_id where d.execucao_id between %s and %s)
select count(*), count(*) filter (where a.p <> b.p), count(*) filter (where a.m <> b.m),
       count(*) filter (where a.p <> b.p and a.r7 > 0), count(*) filter (where a.p < b.p)
  from a join b using (cenario, n)
"""


def main() -> None:
    arq = Path(sys.argv[1])
    r = json.loads(arq.read_text(encoding="utf-8"))
    sb = r["suite_base_alterada"]
    crit = {k: v for k, v in r["criterio_ct34"].items() if k != "situacao"}
    crit["e_zero_violacoes"] = sb["ok"] and sum(sb["violacoes_totais"].values()) == 0
    (va0, va1), (vb0, vb1) = r["execucoes"]["base_vigente"], r["execucoes"]["base_alterada"]
    with psycopg.connect(url(BANCO)) as c:
        n, pret, emit, com_r7, mais_alto = c.execute(PARES, (va0, va1, vb0, vb1)).fetchone()
    r["apuracao_corrigida"] = {
        "motivo": "criterio (e) comparava o dicionario de violacoes com 0; criterio do protocolo inalterado",
        "criterio_ct34": {**crit, "situacao": "aprovado" if all(crit.values()) else "reprovado"},
        "descritivo": {"decisoes_pareadas": n, "nivel_pretendido_diferente": pret, "nivel_emitido_diferente": emit,
                       "diferentes_com_r7_ativa": com_r7, "mais_alto_com_a_base_alterada": mais_alto},
    }
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(r["apuracao_corrigida"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
