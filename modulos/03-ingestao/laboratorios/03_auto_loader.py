# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 03 — Estado incremental com Auto Loader
# MAGIC **Tempo:** 40–50 min. **Pré-requisito:** aula 03.
# MAGIC Implemente um fluxo Python finito e demonstre três estados: carga inicial,
# MAGIC reexecução sem novidades e carga do lote seguinte. Uma identificação exclusiva
# MAGIC mantém coerentes origem, checkpoint e tabela a cada execução completa do lab.
# MAGIC Solução: `../solucoes/03_auto_loader.py`.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from uuid import uuid4
from pyspark.sql import functions as F

execucao = uuid4().hex[:12]
base = f"{volume_path}/m03/auto_{execucao}"
origem = f"{base}/entrada"
estado = f"{base}/estado"
destino = f"{qi(my_catalog)}.{qi(schema_labs)}.{qi('m03_auto_' + execucao)}"
schema_pedido = "pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING"
dbutils.fs.mkdirs(origem)
dbutils.fs.cp(f"{volume_path}/pedidos/00.json", f"{origem}/00.json")
esperado_00 = spark.read.schema(schema_pedido).json(f"{origem}/00.json").count()
print({"origem": origem, "estado": estado, "destino": destino})

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Implementar uma execução finita
# MAGIC Complete `ingerir_disponivel`: fonte cloudFiles/json, schema explícito,
# MAGIC política `rescue`, rescuedDataColumn, schemaLocation e metadata do arquivo.
# MAGIC Grave em `destino`, com checkpoint exclusivo em `estado/checkpoint`, usando
# MAGIC `availableNow=True`. Aguarde o término antes de devolver a contagem.
# MAGIC Reutilize essas mesmas variáveis nas próximas chamadas da função.

# COMMAND ----------
def ingerir_disponivel():
    # TODO: montar readStream, writeStream e awaitTermination.
    raise NotImplementedError("TODO 1: executar Auto Loader com estado persistente.")

# COMMAND ----------
inicial = ingerir_disponivel()
assert inicial == esperado_00
sem_novidades = ingerir_disponivel()
assert sem_novidades == inicial

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Acrescentar o lote seguinte
# MAGIC Publique lote 01 e copie somente esse arquivo para a entrada isolada.
# MAGIC Não altere a origem, o destino nem o checkpoint da função existente.

# COMMAND ----------
copiar_lote(1, grupos=["pedidos"])
dbutils.fs.cp(f"{volume_path}/pedidos/01.json", f"{origem}/01.json")
esperado_01 = spark.read.schema(schema_pedido).json(f"{origem}/01.json").count()
# TODO: executar a mesma função e armazenar a contagem em final.
raise NotImplementedError("TODO 2: executar novamente após a chegada do lote.")

# COMMAND ----------
assert final == esperado_00 + esperado_01
assert ingerir_disponivel() == final
display(spark.table(destino).groupBy("arquivo_origem").count())
display(spark.sql(f"DESCRIBE HISTORY {destino}"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Explicar a recuperação
# MAGIC Sem apagar nenhum recurso, responda: o que protege contra a reingestão do
# MAGIC arquivo 00? O que aconteceria se apenas o checkpoint fosse removido?
# MAGIC Por que a unicidade de pedido_id não decorre da unicidade dos arquivos?
# MAGIC
# MAGIC ## Extensão SQL
# MAGIC Em SQL Warehouse compatível, reproduza a aula 03 com uma streaming table
# MAGIC de nome próprio. Use REFRESH STREAMING TABLE e compare seu estado gerenciado
# MAGIC com os diretórios explícitos deste fluxo Python. Agendamento é opcional.
# MAGIC
# MAGIC ## Limpeza
# MAGIC Anote `destino` e `base`. Após revisar as evidências, você pode remover
# MAGIC somente essa tabela e esse diretório exclusivo. Não remova o volume do curso
# MAGIC nem checkpoints de outros exercícios.
