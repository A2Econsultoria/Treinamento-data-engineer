# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 02 — Recuperação e job filho
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
# MAGIC %md
# MAGIC 1. Use task_key falha_controlada e arquivo tarefas/05_falha_controlada.py.
# MAGIC 2. Depends on=por_canal; validar passa a depender de falha_controlada.
# MAGIC 3. Parâmetro de task falhar=true provoca RuntimeError antes de alterar dados.
# MAGIC 4. Abra o run e selecione Repair run. Sobrescreva falhar=false no parâmetro apropriado.
# MAGIC 5. Confira falha_controlada e validar selecionadas. Conferir, preparar e o loop já bem-sucedidos não precisam repetir.
# MAGIC 6. Após sucesso, edite o job e mude o default para false. O override do repair não faz essa edição.
# MAGIC 7. Crie um job filho com apenas tarefas/04_validar.py, usando mesmo catálogo e prefixo.
# MAGIC 8. No pai substitua validar por Run Job apontando para esse filho e mantendo a dependência de falha_controlada.
# MAGIC
# MAGIC Registre o ID de execução do filho para permitir rastreamento. A validação usa dados duráveis; não precisa compartilhar estado Python do pai. Em produção, ambos executam sob identidade com acesso controlado.
