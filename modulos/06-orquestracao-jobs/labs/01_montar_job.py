# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 01 — Montar o job de pedidos
# MAGIC Execute o setup, confira caminhos e implemente o DAG na UI. Não é necessário executar as tarefas abaixo manualmente em sequência.
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
print("Entrada:", volume_path + "/pedidos")
print("Tarefas:", str(curso_root / "modulos/06-orquestracao-jobs/tarefas"))
# COMMAND ----------
# MAGIC %md
# MAGIC ## Exercícios
# MAGIC 1. Crie um job com nome identificável por usuário e compute compatível.
# MAGIC 2. Adicione conferir (01_conferir.py), preparar (02_preparar.py) dependente de conferir.
# MAGIC 3. Adicione um If/Else com a quantidade registrada por preparar; decida se deve publicar.
# MAGIC 4. No ramo true, adicione For Each com os canais registrados por preparar.
# MAGIC 5. Na nested task use 03_resumo_canal.py e passe canal pela entrada da iteração.
# MAGIC 6. Adicione validar (04_validar.py) dependente do container inteiro.
# MAGIC 7. Execute e registre quantidade, canais, destinos e duração.
# MAGIC 8. Configure file arrival para o subdiretório pedidos. Só então copie o novo lote.
# COMMAND ----------
# Descomente após configurar o trigger:
# copiar_lote(1, grupos=["pedidos"])
# COMMAND ----------
# MAGIC %md
# MAGIC Confira 100 pedidos no estado inicial ou 120 com o lote 01. Pause o trigger ao terminar.
