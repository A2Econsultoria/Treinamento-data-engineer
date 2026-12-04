# Databricks notebook source
# MAGIC %md
# MAGIC # Verificação integrada após o pipeline
# MAGIC Este notebook é uma task de bundle e recebe parâmetros explícitos.
# COMMAND ----------
from math import isclose
from pyspark.sql import functions as F
catalogo = dbutils.widgets.get("catalogo")
schema_prata = dbutils.widgets.get("schema_prata")
schema_ouro = dbutils.widgets.get("schema_ouro")
prata = spark.table(f"{catalogo}.{schema_prata}.devops_pedidos_prata")
ouro = spark.table(f"{catalogo}.{schema_ouro}.devops_resumo_ouro")
base = prata.agg(F.count("*").alias("n"), F.sum("total").alias("receita")).first()
resumo = ouro.agg(F.sum("quantidade").alias("n"), F.sum("receita").alias("receita")).first()
assert base.n > 0, "O fixture de teste não deve estar vazio."
assert base.n == resumo.n, (base, resumo)
assert isclose(base.receita, resumo.receita, abs_tol=0.01, rel_tol=1e-9), (base, resumo)
print({"pedidos": base.n, "receita": base.receita, "conciliado": True})
