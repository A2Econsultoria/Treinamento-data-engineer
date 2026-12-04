# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório02 — DML e histórico
# MAGIC Crie m02_funcionarios no schema_labs com4 linhas fictícias.
# MAGIC Insira IDs5/6, atualize o cargo do5 e exclua6. Capture as versões reais com
# MAGIC DESCRIBE HISTORY; compare a versão inicial com o estado atual.
# MAGIC Desafio: RESTORE para a versão inicial e depois para a versão após DML.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
tabela = f"{qi(my_catalog)}.{qi(schema_labs)}.m02_funcionarios"
# TODO: CREATE OR REPLACE TABLE com4 linhas, IDúnico e schema explícito.
# TODO: capture a versão atual antes de escrever e guarde em versao_inicial.
# TODO: INSERT,UPDATE,DELETE e verificação do conteúdo.
# TODO: consulta VERSION AS OF usando versao_inicial; explique4 vs5 linhas.
raise NotImplementedError("Complete as operações e verificações.")
