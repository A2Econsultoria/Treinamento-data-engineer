# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório01 — Encontrar um arquivo e criar uma tabela
# MAGIC Execute a configuração, liste os arquivos CSV e crie m01_pedidos no schema_labs.
# MAGIC Use somente csv/00.csv; selecione as cinco colunas de negócio.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
print(f"Origem: {volume_path}/csv/00.csv")
print(f"Destino: {my_catalog}.{schema_labs}.m01_pedidos")
# TODO: liste arquivos com listar_arquivos('csv').
# TODO: consulte read_files(... format=>'csv', header=>true, inferSchema=>true).
# TODO: CREATE OR REPLACE TABLE ... AS SELECT com nomes de colunas explícitos.
# TODO: confirme dez linhas e localize a tabela no Catalog Explorer.
raise NotImplementedError("Implemente as quatro tarefas antes de continuar.")
