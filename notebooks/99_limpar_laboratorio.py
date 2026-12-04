# Databricks notebook source
# MAGIC %md
# MAGIC # Limpar os quatro schemas do curso
# MAGIC Esta ação remove tabelas e volumes dos schemas com o prefixo informado.
# MAGIC Antes, pare os Jobs e pipelines que gravam nesses schemas. Recursos de Jobs
# MAGIC e pipelines são removidos pela interface separadamente. Não execute em produção.

# COMMAND ----------
# MAGIC %run ./00_configurar

# COMMAND ----------
dbutils.widgets.text("confirmacao", "", "Digite APAGAR LABORATORIO para confirmar")
if dbutils.widgets.get("confirmacao") != "APAGAR LABORATORIO":
    raise ValueError("Revise catálogo/prefixo e preencha a confirmação antes de continuar.")
if not prefixo.startswith("de_"):
    raise ValueError("Por proteção, a limpeza automática só aceita prefixos que começam com de_.")
for schema in [schema_ouro, schema_prata, schema_labs, schema_bronze]:
    spark.sql(f"DROP SCHEMA IF EXISTS {qi(my_catalog)}.{qi(schema)} CASCADE")
print("Schemas do laboratório removidos. O catálogo foi preservado.")
