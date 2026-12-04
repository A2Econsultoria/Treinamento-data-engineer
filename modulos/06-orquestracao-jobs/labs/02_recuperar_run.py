# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 02 — Falha e reparação
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
# MAGIC %md
# MAGIC 1. Clone o job do lab 01 e mantenha o clone sem trigger.
# MAGIC 2. Entre For Each e validar, adicione 05_falha_controlada.py com parâmetro falhar=true.
# MAGIC 3. Diminua retries para observar o erro sem tentativas desnecessárias.
# MAGIC 4. Execute, identifique a causa e repare com falhar=false.
# MAGIC 5. Quais tarefas precisam repetir? Justifique antes de abrir a solução.
# MAGIC 6. Corrija o default do job para os runs futuros.
# MAGIC 7. Extraia 04_validar.py para um job filho, substitua a task no pai por Run Job e execute.
# MAGIC 8. Compare UI, logs, parâmetros e histórico. Não configure destinatários reais neste exercício.
