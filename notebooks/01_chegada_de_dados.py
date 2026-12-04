# Databricks notebook source
# MAGIC %md
# MAGIC # Simular a chegada do segundo lote
# MAGIC Execute depois de observar o lote inicial. O lote01 contém 20 pedidos novos,
# MAGIC quatro eventos de clientes, 37 status e três CSVs/linhas de teste de qualidade.
# MAGIC A repetição não altera nem recopia o arquivo que já existe.

# COMMAND ----------
# MAGIC %run ./00_configurar

# COMMAND ----------
copiar_lote(1)
for grupo in ["pedidos", "clientes", "status", "csv"]:
    print(grupo, [f.name for f in listar_arquivos(grupo)])
