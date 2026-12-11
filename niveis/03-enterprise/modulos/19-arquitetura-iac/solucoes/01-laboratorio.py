"""Inventário IaC com destinos distintos. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import json
ambientes={'dev':{'host':'workspace-exemplo','catalogo':'treinamento','schema':'de_iac_dev'},
           'stage':{'host':'workspace-exemplo','catalogo':'treinamento','schema':'de_iac_stage'},
           'prod':{'host':'workspace-exemplo','catalogo':'treinamento','schema':'de_iac_prod'}}
chaves=[(v['host'],v['catalogo'],v['schema']) for v in ambientes.values()]
assert len(chaves)==len(set(chaves)), 'Dois ambientes disputam o mesmo recurso.'
terraform=Path(__file__).resolve().parents[1]/'terraform'
for nome in ['main.tf','variables.tf','versions.tf']:
    assert (terraform/nome).is_file()
print(json.dumps({'destinos':ambientes,'owner_recurso':'Terraform',
 'terraform_validate':'pendente','plan_autenticado':'pendente','drift_real':'pendente'},ensure_ascii=False,indent=2))
