# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
if "falhar" not in dbutils.widgets.getAll():
    dbutils.widgets.text("falhar", "false")
valor = dbutils.widgets.get("falhar").strip().lower()
if valor not in {"true", "false"}:
    raise ValueError("falhar aceita somente true ou false.")
if valor == "true":
    raise RuntimeError("Falha didática: repare este run com falhar=false.")
print("Etapa liberada para validação final.")
