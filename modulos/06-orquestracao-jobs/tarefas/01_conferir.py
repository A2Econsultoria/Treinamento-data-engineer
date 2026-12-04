# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
arquivos = [f.name for f in dbutils.fs.ls(volume_path + "/pedidos") if f.name.endswith(".json")]
if not arquivos:
    raise RuntimeError("Nenhum lote JSON de pedidos foi encontrado.")
dbutils.jobs.taskValues.set(key="arquivos", value=sorted(arquivos))
print({"arquivos": sorted(arquivos), "destino": f"{my_catalog}.{schema_prata}.jobs_pedidos"})
