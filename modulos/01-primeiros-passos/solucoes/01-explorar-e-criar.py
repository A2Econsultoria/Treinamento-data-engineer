# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
print([f.name for f in listar_arquivos("csv")])
origem = (volume_path + "/csv/00.csv").replace("'", "''")
tabela = f"{qi(my_catalog)}.{qi(schema_labs)}.m01_pedidos"
spark.sql(f"""
CREATE OR REPLACE TABLE {tabela} AS
SELECT pedido_id, cliente_id, data_pedido, total, canal
FROM read_files('{origem}', format => 'csv', header => true, inferSchema => true)
""")
display(spark.table(tabela))
display(spark.sql(f"DESCRIBE TABLE {tabela}"))
assert spark.table(tabela).count() == 10
