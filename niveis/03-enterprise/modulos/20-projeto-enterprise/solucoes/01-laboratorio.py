"""Ensaio integrado enterprise. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import json
from engenharia_avancada import autorizar, avaliar_slo, plano_backfill, custo_por_mil
assert autorizar(['analistas'],'ler','ouro')
assert not autorizar(['analistas'],'gravar','bronze')
slo=avaliar_slo(1000,980)
assert not slo['atende']
plano=plano_backfill('2026-01-02T00:00:00Z','2026-01-03T00:00:00Z','stage',4)
assert plano==plano_backfill('2026-01-02T00:00:00Z','2026-01-03T00:00:00Z','stage',4)
print(json.dumps({'contratos_locais':'aprovados','incidente_slo':slo,'manifesto_backfill':plano,
 'custo_por_mil':str(custo_por_mil('100.00',5000)),
 'pendencias':['duas identidades UC','OAuth e rede','system tables e alerta',
               'plano IaC e deploy','failover/failback e RPO/RTO medidos']},ensure_ascii=False,indent=2))
