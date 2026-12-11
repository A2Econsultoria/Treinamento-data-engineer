"""Paginação e reconciliação de uma API de teste. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

import json
from engenharia_avancada import paginar, conciliar
origem = [json.loads(linha) for linha in (curso_root/'dados/lotes/pedidos/00.json').read_text().splitlines()]
chamadas=[]
def buscar(cursor):
    chamadas.append(cursor)
    if cursor is None:return {'itens':origem[:40], 'proximo_cursor':'depois-40'}
    if cursor=='depois-40':return {'itens':origem[40:], 'proximo_cursor':None}
    raise ValueError('Cursor desconhecido')
recebidos=[]
checkpoints=[]
for pagina,proximo in paginar(buscar):
    recebidos.extend(pagina)  # Em integração real: persistir página antes de avançar cursor.
    checkpoints.append(proximo)
assert conciliar(recebidos)==conciliar(origem)
assert chamadas==[None,'depois-40']
# Replay: destino por chave impede duplicar uma página persistida antes de um crash.
destino={p['pedido_id']:p for p in recebidos}
for p in origem[:40]:destino[p['pedido_id']]=p
assert conciliar(list(destino.values()))==conciliar(origem)
print(json.dumps({'conciliacao':conciliar(recebidos),'cursores':checkpoints,'transporte':'fixture local'},ensure_ascii=False,indent=2))
