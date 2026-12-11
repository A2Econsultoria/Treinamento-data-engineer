"""Ensaio do projeto profissional. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import json
from engenharia_avancada import conciliar, aplicar_eventos, ativos
base=curso_root/'dados/lotes'
def ler(grupo,n):return [json.loads(s) for s in (base/grupo/f'{n:02d}.json').read_text().splitlines()]
pedidos=ler('pedidos',0)+ler('pedidos',1)
resultado=conciliar(pedidos)
estado=aplicar_eventos({},ler('clientes',0))
estado=aplicar_eventos(estado,ler('clientes',1))
assert aplicar_eventos(estado,ler('clientes',1))==estado
assert aplicar_eventos(estado,ler('clientes',0))==estado
assert len(ativos(estado))==10 and 8 not in ativos(estado) and 11 in ativos(estado)
assert resultado['pedidos']==120
print(json.dumps({'conciliacao':resultado,'clientes_ativos':len(ativos(estado)),
 'replay':'estavel','workspace':'pendente','broker_ou_conector_real':'pendente',
 'experimento_performance':'pendente','deploy_e_promocao':'pendente'},ensure_ascii=False,indent=2))
