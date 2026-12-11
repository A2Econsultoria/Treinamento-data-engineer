"""Matriz de autorização com testes de negação. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import json
from engenharia_avancada import autorizar
casos=[(['analistas'],'ler','ouro',True),(['analistas'],'gravar','bronze',False),
       (['engenheiros'],'gravar','bronze',True),([], 'ler','ouro',False),
       (['desconhecido'],'ler','bronze',False)]
for grupos,acao,camada,esperado in casos:
    assert autorizar(grupos,acao,camada)==esperado
print(json.dumps({'casos_locais':len(casos),'negacoes':sum(not c[3] for c in casos),
 'avaliacao_uc_real':'pendente','oauth_e_rotacao':'pendente','conectividade':'pendente'},ensure_ascii=False,indent=2))
