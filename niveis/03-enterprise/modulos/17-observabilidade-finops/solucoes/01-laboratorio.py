"""SLO, orçamento de erro e custo por produto. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import json
from engenharia_avancada import avaliar_slo,custo_por_mil
slo=avaliar_slo(1000,980,0.99)
assert not slo['atende'] and abs(slo['burn_rate']-2)<1e-10
custo=custo_por_mil('120.00',6000)
assert str(custo)=='20.00'
print(json.dumps({'slo':slo,'custo_por_mil_registros_aceitos':str(custo),
 'unidade_monetaria':'ficticia','system_tables':'pendente','alerta_externo':'pendente'},ensure_ascii=False,indent=2))
