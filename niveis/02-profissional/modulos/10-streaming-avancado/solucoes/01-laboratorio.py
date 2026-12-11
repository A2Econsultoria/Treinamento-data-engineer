# Databricks notebook source
# MAGIC %md
# MAGIC # Estado temporal e MERGE idempotente
# MAGIC Execute no Databricks. Recursos m10_* ficam no schema de laboratório.
# MAGIC Confira as aulas e registre resultados reais; este arquivo não foi executado na nuvem pela CI.

# COMMAND ----------
# MAGIC %run ../../../../../notebooks/00_configurar

# COMMAND ----------

import json
from uuid import uuid4
from pyspark.sql import functions as F

execucao = uuid4().hex[:10]
pasta = f'{volume_path}/m10_{execucao}'
checkpoint = f'{volume_path}/m10_checkpoint_{execucao}'
tabela = f'{qi(my_catalog)}.{qi(schema_labs)}.m10_eventos_{execucao}'
spark.sql(f'CREATE TABLE {tabela} (evento_id BIGINT, instante TIMESTAMP, valor DECIMAL(12,2))')
dbutils.fs.mkdirs(pasta)

# Domínio deste exercício: um ID identifica um evento imutável.
def gravar(lote, numero):
    dbutils.fs.put(f'{pasta}/{numero:02d}.json', '\n'.join(json.dumps(r) for r in lote), overwrite=False)

def aplicar(batch, batch_id):
    sessao = batch.sparkSession
    view = 'm10_microbatch_' + execucao
    batch.dropDuplicates(['evento_id']).createOrReplaceTempView(view)
    sessao.sql(f"""MERGE INTO {tabela} t USING {view} s ON t.evento_id=s.evento_id
    WHEN NOT MATCHED THEN INSERT (evento_id,instante,valor) VALUES(s.evento_id,s.instante,s.valor)""")

fonte = (spark.readStream.schema('evento_id BIGINT, tempo STRING, valor DOUBLE').json(pasta)
 .select('evento_id', F.to_timestamp('tempo').alias('instante'),F.col('valor').cast('decimal(12,2)').alias('valor'))
 .withWatermark('instante','10 minutes').dropDuplicatesWithinWatermark(['evento_id']))
lotes = [
 [{'evento_id':1,'tempo':'2026-01-01T10:00:00Z','valor':10.0}, {'evento_id':2,'tempo':'2026-01-01T10:01:00Z','valor':20.0}],
 [{'evento_id':1,'tempo':'2026-01-01T10:00:00Z','valor':10.0}, {'evento_id':3,'tempo':'2026-01-01T10:30:00Z','valor':30.0}],
 [{'evento_id':4,'tempo':'2026-01-01T09:00:00Z','valor':40.0}]
]
for numero,lote in enumerate(lotes):
    gravar(lote,numero)
    query = (fonte.writeStream.foreachBatch(aplicar).option('checkpointLocation',checkpoint)
             .trigger(availableNow=True).start())
    query.awaitTermination()
    print({'lote':numero,'progresso':query.lastProgress})
    display(spark.table(tabela).orderBy('evento_id'))
assert spark.table(tabela).count() == spark.table(tabela).select('evento_id').distinct().count()
assert spark.table(tabela).where('evento_id IN (1,2,3)').count() == 3
print('Observe o evento4: além da tolerância, não há garantia de aceitação. Não fixe sua contagem como contrato.')
print({'tabela':tabela,'checkpoint':checkpoint,'origem':pasta})
