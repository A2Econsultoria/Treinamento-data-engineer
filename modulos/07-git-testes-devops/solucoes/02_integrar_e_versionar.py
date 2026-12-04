# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 02 — Contratos e promoção
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
# MAGIC %md
# MAGIC ## Configuração manual
# MAGIC Pipeline root_path: caminho absoluto de modulos/07-git-testes-devops/src.
# MAGIC Fonte: src/pipeline.py.
# MAGIC Configurações: catalogo=my_catalog; schema_bronze/prata/ouro=valores do setup;
# MAGIC entrada=volume_path + "/pedidos"; ambiente=dev; linhas_esperadas=100 ou 120.
# MAGIC
# MAGIC As expectations protegem chaves, timestamp, canais, faixas, unicidade e contagem de fixture.
# MAGIC O teste final compara total de linhas e receita entre prata e ouro.
# MAGIC
# MAGIC ## Job de integração
# MAGIC Task unitarios: notebook solucoes/01_modularizar_e_testar.py.
# MAGIC Task pipeline: depende de unitarios, atualiza o pipeline configurado.
# MAGIC Task verificar: src/verificar_resultado.py; depende de pipeline.
# MAGIC Parâmetros de verificar: catalogo, schema_prata e schema_ouro iguais aos usados no pipeline.
# MAGIC Para a execução Spark completa, habilite também a célula pytest na task de unitários.
# MAGIC
# MAGIC ## Git e CI
# MAGIC O PR contém alteração original, testes e comportamento nos limites. O revisor compara os dois helpers.
# MAGIC O workflow local valida somente Python sem Spark e estrutura YAML; checks de integração são evidências separadas.
# MAGIC
# MAGIC ## Bundle
# MAGIC Targets dev/stage/prod usam schemas de ambiente próprios e o mesmo fixture sintético.
# MAGIC Confirme catálogo e entrada; não use SEU_CATALOGO sem substituição.
# MAGIC Modo production não significa que a implantação foi aprovada nem que o ambiente real foi validado.
