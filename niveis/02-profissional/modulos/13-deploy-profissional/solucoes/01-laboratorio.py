"""Manifesto de release e contrato antes da promoção. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import hashlib,json
from engenharia_avancada import validar_pedido
fonte=Path(__file__).resolve().parents[1]/'bundle/notebooks/verificar.py'
fixture={'pedido_id':1,'cliente_id':1,'data_pedido':'2026-01-01T10:00:00Z','total':10.0,'canal':'SITE'}
assert validar_pedido(fixture)==[]
assert validar_pedido(dict(fixture,canal='INVALIDO'))==['canal_invalido']
manifesto={'notebook_sha256':hashlib.sha256(fonte.read_bytes()).hexdigest(),
           'targets':['dev','stage','prod'],'contrato_local':'aprovado',
           'deploy_databricks':'pendente','run_databricks':'pendente'}
print(json.dumps(manifesto,indent=2,ensure_ascii=False))
