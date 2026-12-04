# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório00 — Primeiras transformações
# MAGIC Crie um DataFrame de quatro pedidos, classifique os valores e agregue por canal.
# MAGIC A versão com solução está na pasta `solucoes`. Tente antes de consultá-la.

# COMMAND ----------
from pyspark.sql import functions as F
dados = [(1, "APP", 100.0), (2, "SITE", 50.0), (3, "APP", 500.0), (4, "SITE", None)]
df = spark.createDataFrame(dados, "pedido_id BIGINT, canal STRING, total DOUBLE")
display(df)

# COMMAND ----------
# TODO01: crie uma coluna classe: SEM_VALOR para nulo; ALTO se total>=500; PADRAO nos demais.
# TODO02: agregue por canal com quantidade de pedidos e receita. Não converta nulos em zero sem justificar.
# TODO03: confira APP: 2 pedidos, receita600; SITE: 2 pedidos, receita50.
raise NotImplementedError("Complete as três atividades e remova esta linha.")
