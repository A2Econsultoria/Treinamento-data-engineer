# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
from functools import reduce
from math import isclose
from pyspark.sql import functions as F
base = spark.table(f"{my_catalog}.{schema_prata}.jobs_pedidos")
canais = sorted(r.canal for r in base.select("canal").distinct().collect())
if not canais:
    raise ValueError("Sem canais para validar.")
tabelas = [spark.table(f"{my_catalog}.{schema_ouro}.jobs_resumo_{c.lower()}") for c in canais]
resumo = reduce(lambda a, b: a.unionByName(b), tabelas)
atual = resumo.agg(F.sum("quantidade").alias("n"), F.sum("receita").alias("receita")).first()
esperado = base.agg(F.count("*").alias("n"), F.sum("total").alias("receita")).first()
assert atual.n == esperado.n, (atual, esperado)
assert isclose(atual.receita, esperado.receita, rel_tol=1e-9, abs_tol=0.01), (atual, esperado)
print({"validado": True, "pedidos": esperado.n, "receita": esperado.receita})
