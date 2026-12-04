# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
from pyspark.sql import functions as F
if "canal" not in dbutils.widgets.getAll():
    dbutils.widgets.text("canal", "SITE")
canal = dbutils.widgets.get("canal").strip().upper()
if canal not in {"SITE", "APP", "LOJA"}:
    raise ValueError("canal deve ser SITE, APP ou LOJA.")
resumo = (spark.table(f"{my_catalog}.{schema_prata}.jobs_pedidos")
          .filter(F.col("canal") == canal)
          .groupBy("canal")
          .agg(F.count("*").alias("quantidade"), F.sum("total").alias("receita")))
destino = f"{my_catalog}.{schema_ouro}.jobs_resumo_{canal.lower()}"
resumo.write.mode("overwrite").saveAsTable(destino)
print(destino)
