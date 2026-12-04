# Databricks notebook source
from pyspark.sql import functions as F
dados = [(1, "APP", 100.0), (2, "SITE", 50.0), (3, "APP", 500.0), (4, "SITE", None)]
df = spark.createDataFrame(dados, "pedido_id BIGINT, canal STRING, total DOUBLE")
classificado = df.withColumn("classe", F.when(F.col("total").isNull(), "SEM_VALOR").when(F.col("total") >= 500, "ALTO").otherwise("PADRAO"))
resumo = classificado.groupBy("canal").agg(F.count("*").alias("pedidos"), F.sum("total").alias("receita"))
display(classificado)
display(resumo)
esperado = {r["canal"]: (r["pedidos"], r["receita"]) for r in resumo.collect()}
assert esperado == {"APP": (2, 600.0), "SITE": (2, 50.0)}
assert classificado.filter("classe='SEM_VALOR'").count() == 1
print("Resultados conferidos; collect foi aplicado somente ao resumo de duas linhas.")
