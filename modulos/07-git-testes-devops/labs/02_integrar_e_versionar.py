# Databricks notebook source
# MAGIC %md
# MAGIC # Lab 02 — Integração e versionamento
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
print({
    "catalogo": my_catalog,
    "schema_bronze": schema_bronze,
    "schema_prata": schema_prata,
    "schema_ouro": schema_ouro,
    "entrada": volume_path + "/pedidos",
    "ambiente": "dev",
    "linhas_esperadas": "100 ou 120, conforme arquivos presentes",
})
# COMMAND ----------
# MAGIC %md
# MAGIC 1. Adicione src/pipeline.py como fonte do pipeline e src como root_path.
# MAGIC 2. Preencha as configurações acima; escolha uma contagem inteira correspondente à entrada.
# MAGIC 3. Execute unitários, depois pipeline, depois verificação de quantidade/receita.
# MAGIC 4. Provoque erro de contagem apenas no ambiente de teste e observe a expectation falhar.
# MAGIC 5. Restaure a expectativa correta; execute novamente.
# MAGIC 6. Crie branch, commit e PR pelo procedimento da equipe; inclua evidências.
# MAGIC 7. Revise databricks.yml e planeje os destinos dev/stage/prod.
# MAGIC 8. Execute validar_bundle_local.py no seu ambiente local antes de qualquer implantação.
