# Databricks notebook source
# MAGIC %md
# MAGIC # Backfill delimitado, repetição e preservação do restante
# MAGIC Execute no Databricks. Recursos m18_* ficam no schema de laboratório.
# MAGIC Confira as aulas e registre resultados reais; este arquivo não foi executado na nuvem pela CI.

# COMMAND ----------
# MAGIC %run ../../../../../notebooks/00_configurar

# COMMAND ----------

import sys
sys.path.insert(0,str(curso_root/'niveis/comum'))
from engenharia_avancada import plano_backfill
fonte=f'{qi(my_catalog)}.{qi(schema_labs)}.m18_fonte'
ouro=f'{qi(my_catalog)}.{qi(schema_labs)}.m18_ouro'
spark.sql(f"""CREATE OR REPLACE TABLE {fonte} AS SELECT * FROM VALUES
(1,TIMESTAMP'2026-01-01 10:00:00',CAST(10 AS DECIMAL(12,2))),
(2,TIMESTAMP'2026-01-02 10:00:00',CAST(20 AS DECIMAL(12,2))),
(3,TIMESTAMP'2026-01-02 11:00:00',CAST(30 AS DECIMAL(12,2))),
(4,TIMESTAMP'2026-01-03 10:00:00',CAST(40 AS DECIMAL(12,2)))
AS t(pedido_id,instante,total)""")
versao=spark.sql(f'DESCRIBE HISTORY {fonte}').first()['version']
spark.sql(f'CREATE OR REPLACE TABLE {ouro} AS SELECT date(instante) AS dia,sum(total) AS receita FROM {fonte} GROUP BY date(instante)')
spark.sql(f"UPDATE {ouro} SET receita=receita*100 WHERE dia=DATE'2026-01-02'")
plano=plano_backfill('2026-01-02T00:00:00Z','2026-01-03T00:00:00Z','dev',versao)
fora=spark.sql(f"SELECT * FROM {ouro} WHERE dia<>DATE'2026-01-02' ORDER BY dia").collect()
correcao=spark.sql(f"""SELECT date(instante) dia,sum(total) receita FROM {fonte} VERSION AS OF {versao}
WHERE instante>=TIMESTAMP'2026-01-02 00:00:00' AND instante<TIMESTAMP'2026-01-03 00:00:00'
GROUP BY date(instante)""")
correcao.createOrReplaceTempView('m18_correcao')
def aplicar():
    spark.sql(f"""MERGE INTO {ouro} t USING m18_correcao s ON t.dia=s.dia
    WHEN MATCHED THEN UPDATE SET t.receita=s.receita
    WHEN NOT MATCHED THEN INSERT(dia,receita) VALUES(s.dia,s.receita)""")
aplicar()
antes=spark.table(ouro).orderBy('dia').collect()
aplicar()
assert antes==spark.table(ouro).orderBy('dia').collect()
assert fora==spark.sql(f"SELECT * FROM {ouro} WHERE dia<>DATE'2026-01-02' ORDER BY dia").collect()
assert spark.sql(f"SELECT receita FROM {ouro} WHERE dia=DATE'2026-01-02'").first()[0]==50
print(plano)
print('Backfill de uma tabela validado; ensaio regional deDR continua pendente.')
