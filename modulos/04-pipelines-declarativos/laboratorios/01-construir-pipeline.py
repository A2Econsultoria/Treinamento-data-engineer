# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 04 — Uma pipeline que acompanha novos pedidos
# MAGIC Você vai criar a pipeline pelo editor e verificar os resultados neste notebook.
# MAGIC Execute o setup, leia as tarefas e escreva suas consultas nos espaços indicados.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
import json

configuracao_pipeline = {
    "catalogo": my_catalog,
    "schema_bronze": schema_bronze,
    "schema_prata": schema_prata,
    "schema_ouro": schema_ouro,
    "entrada": volume_path,
}
print(json.dumps(configuracao_pipeline, ensure_ascii=False, indent=2))
display(dbutils.fs.ls(f"{volume_path}/pedidos"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Criar a versão SQL
# MAGIC Em Jobs & Pipelines, crie uma pipeline ETL com Serverless e modo Triggered.
# MAGIC Use o catálogo e o schema bronze acima como padrão. Adicione os cinco valores no campo Configuration / Configuração.
# MAGIC Inclua somente `modulos/04-pipelines-declarativos/pipelines/sql/**` como fonte.
# MAGIC Antes de executar, leia os três arquivos e encontre: STREAM, MV, temporary view e LEFT JOIN.
# MAGIC Execute um dry run e depois uma atualização normal.
# MAGIC A variante Python usa somente `pipelines/python/**` e tabelas `m04_py_*`.

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Comprovar o primeiro resultado
# MAGIC Escreva SELECTs que contem bronze e prata, mostrem arquivos de origem e somem
# MAGIC `quantidade` na ouro. Com apenas `00.json`, espere 100 pedidos e 190 status.
# MAGIC Confira cada pasta separadamente: com `pedidos/01.json`, espere 120 pedidos;
# MAGIC com `status/01.json`, espere 227 status. Uma prática anterior pode ter publicado
# MAGIC apenas o lote de pedidos, deixando a combinação 120 pedidos e 190 status.

# COMMAND ----------
consulta_bronze = ""  # TODO: escreva a consulta com my_catalog e schema_bronze.
if consulta_bronze.strip():
    display(spark.sql(consulta_bronze))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Publicar o próximo lote
# MAGIC Reexecute a pipeline antes de publicar e confirme que a contagem não muda.
# MAGIC Em seguida execute a célula abaixo, atualize a pipeline no editor e consulte novamente.
# MAGIC A função copia arquivos; a atualização da pipeline é uma etapa separada.

# COMMAND ----------
copiar_lote(1, grupos=["pedidos", "status"])

# COMMAND ----------
# MAGIC %md
# MAGIC ## 4. Investigar o resultado
# MAGIC - Bronze e prata devem ter 120 pedidos.
# MAGIC - A ouro diária deve somar 120 na coluna `quantidade`.
# MAGIC - O join de status tem 227 eventos, não 120 pedidos distintos.
# MAGIC - O LEFT JOIN deve preservar todos os pedidos, inclusive um eventual cliente sem referência.
# MAGIC Escreva as consultas e explique o motivo de cada contagem.
# MAGIC Compare com `solucoes/01-construir-pipeline.py` somente após tentar.

# COMMAND ----------
consulta_ouro = ""  # TODO: soma das quantidades na tabela m04_vendas_dia.
if consulta_ouro.strip():
    display(spark.sql(consulta_ouro))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 5. Preparar uma ficha de operação
# MAGIC Registre identidade Run as, modo, destino e como monitorar falhas.
# MAGIC Opcional: publique o log em `<catalogo>.<schema_bronze>.m04_eventos`.
# MAGIC Não é necessário criar agenda recorrente para concluir o laboratório.
