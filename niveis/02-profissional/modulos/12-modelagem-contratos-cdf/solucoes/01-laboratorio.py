# Databricks notebook source
# MAGIC %md
# MAGIC # Contratos de pedido e intervalo CDF
# MAGIC Execute no Databricks. Recursos m12_* ficam no schema de laboratório.
# MAGIC Confira as aulas e registre resultados reais; este arquivo não foi executado na nuvem pela CI.

# COMMAND ----------
# MAGIC %run ../../../../../notebooks/00_configurar

# COMMAND ----------

import sys,json
sys.path.insert(0,str(curso_root/'niveis/comum'))
from engenharia_avancada import validar_pedido, conciliar
pedidos=[json.loads(linha) for linha in (curso_root/'dados/lotes/pedidos/00.json').read_text().splitlines()]
assert not validar_pedido(pedidos[0])
assert 'total_invalido' in validar_pedido(dict(pedidos[0],total=-1))
print(conciliar(pedidos))
tabela=f'{qi(my_catalog)}.{qi(schema_labs)}.m12_cdf'
spark.sql(f"""CREATE OR REPLACE TABLE {tabela} (cliente_id BIGINT, nome STRING)
TBLPROPERTIES ('delta.enableChangeDataFeed'='true')""")
spark.sql(f"INSERT INTO {tabela} VALUES (1,'Um'),(2,'Dois'),(3,'Tres'),(4,'Quatro')")
base=spark.sql(f'DESCRIBE HISTORY {tabela}').first()['version']
spark.sql(f"UPDATE {tabela} SET nome='Dois atualizado' WHERE cliente_id=2")
spark.sql(f'DELETE FROM {tabela} WHERE cliente_id=3')
spark.sql(f"INSERT INTO {tabela} VALUES (5,'Cinco')")
fim=spark.sql(f'DESCRIBE HISTORY {tabela}').first()['version']
mudancas=(spark.read.option('readChangeFeed','true').option('startingVersion',base+1)
          .option('endingVersion',fim).table(tabela))
display(mudancas.orderBy('_commit_version','cliente_id','_change_type'))
tipos={r['_change_type'] for r in mudancas.select('_change_type').distinct().collect()}
assert {'insert','delete','update_preimage','update_postimage'}.issubset(tipos)
# Reconstituição pequena para provar a semântica; no domínio real, aplicar distribuído.
estado={r['cliente_id']:r['nome'] for r in spark.sql(f'SELECT * FROM {tabela} VERSION AS OF {base}').collect()}
for r in mudancas.orderBy('_commit_version').collect():
    if r['_change_type']=='delete':estado.pop(r['cliente_id'],None)
    elif r['_change_type'] in {'insert','update_postimage'}:estado[r['cliente_id']]=r['nome']
assert estado=={r['cliente_id']:r['nome'] for r in spark.table(tabela).collect()}
assert estado=={1:'Um',2:'Dois atualizado',4:'Quatro',5:'Cinco'}
print({'versao_base':base,'versao_fim':fim,'estado_conciliado':estado})
