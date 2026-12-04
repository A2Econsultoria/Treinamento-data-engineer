# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 01 — Refatorar e testar
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
# Implemente sem gravar dados:
def classificar_total_lab(total):
    raise NotImplementedError("Trate nulos, inválidos, negativos e faixas 100/500.")
# COMMAND ----------
# MAGIC %md
# MAGIC Escreva casos de teste: 0, 99.99, 100, 499.99, 500, None, -1, NaN e infinito.
# MAGIC Depois implemente a versão PySpark sem UDF e compare DataFrame/schema.
# MAGIC Não edite o pacote resolvido de src antes de tentar seu exercício.
# COMMAND ----------
# Remova o comentário depois de implementar:
# assert classificar_total_lab(100) == "MEDIO"
# assert classificar_total_lab(500) == "ALTO"
