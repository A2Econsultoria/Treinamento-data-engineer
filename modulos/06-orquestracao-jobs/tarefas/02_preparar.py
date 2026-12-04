# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
from pyspark.sql import functions as F
pedidos = (spark.read.schema(
    "pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING"
).json(volume_path + "/pedidos")
 .withColumn("data_pedido", F.to_timestamp("data_pedido"))
 .withColumn("canal", F.upper(F.trim("canal"))))
invalidos = pedidos.filter(
    F.col("pedido_id").isNull() | F.col("cliente_id").isNull()
    | F.col("data_pedido").isNull() | F.col("total").isNull()
    | F.isnan("total") | (F.col("total") < 0)
    | F.col("canal").isNull() | ~F.col("canal").isin("SITE", "APP", "LOJA")
).count()
if invalidos:
    raise ValueError(f"Entrada possui {invalidos} pedidos inválidos.")
quantidade = pedidos.count()
if pedidos.select("pedido_id").distinct().count() != quantidade:
    raise ValueError("Há pedido_id duplicado; interrompendo a publicação.")
pedidos.write.mode("overwrite").saveAsTable(f"{my_catalog}.{schema_prata}.jobs_pedidos")
canais = sorted(r.canal for r in pedidos.select("canal").distinct().collect())
dbutils.jobs.taskValues.set(key="quantidade", value=quantidade)
dbutils.jobs.taskValues.set(key="canais", value=canais)
print({"quantidade": quantidade, "canais": canais})
