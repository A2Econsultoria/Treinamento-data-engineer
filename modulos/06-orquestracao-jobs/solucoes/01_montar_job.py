# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 01 — Configuração esperada
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
# MAGIC %md
# MAGIC | task_key | Tipo / arquivo | Dependências / parâmetros |
# MAGIC |---|---|---|
# MAGIC | conferir | Notebook tarefas/01_conferir.py | Nenhuma |
# MAGIC | preparar | Notebook tarefas/02_preparar.py | conferir / All succeeded |
# MAGIC | ha_pedidos | If/Else | preparar / {{tasks.preparar.values.quantidade}} > 0 |
# MAGIC | por_canal | For Each | ha_pedidos (true); Inputs={{tasks.preparar.values.canais}} |
# MAGIC | resumo_canal | Notebook interno tarefas/03_resumo_canal.py | canal={{input}}; concorrência 1 inicialmente |
# MAGIC | validar | Notebook tarefas/04_validar.py | por_canal / All succeeded |
# MAGIC
# MAGIC O ramo false termina sem publicar. Confirme os canais reais emitidos pelo lote; não invente destinos.
# MAGIC Cada task usa o mesmo catálogo e prefixo do setup. Não defina canal como parâmetro de job, pois prevaleceria sobre o parâmetro da iteração.
# MAGIC
# MAGIC Para file arrival, use o caminho impresso abaixo; configure e teste o trigger antes de copiar 01. O processo batch reconstitui tabelas próprias sem duplicar pedidos numa nova execução.
# COMMAND ----------
print(volume_path + "/pedidos/")
# COMMAND ----------
# Executar somente quando o trigger estiver configurado:
# copiar_lote(1, grupos=["pedidos"])
# COMMAND ----------
# MAGIC %md
# MAGIC Após o run, a soma de quantidade dos resumos deve coincidir com jobs_pedidos. Se o volume já tinha 01, a expectativa é 120 desde o começo. Pause o trigger depois do teste.
