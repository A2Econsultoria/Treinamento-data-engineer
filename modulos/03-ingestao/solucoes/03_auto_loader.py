# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 03 — Auto Loader com execução finita
# MAGIC A solução cria um novo par destino/checkpoint por execução completa do
# MAGIC notebook. Chamadas da função nesta execução reutilizam o mesmo estado.
# MAGIC Use compute compatível com UC e Auto Loader. AvailableNow permite concluir
# MAGIC o experimento também em notebook Serverless, sem trigger infinito.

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

# COMMAND ----------
def ingerir_disponivel():
    entrada = (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.schemaLocation", f"{estado}/schema")
        .option("cloudFiles.schemaEvolutionMode", "rescue")
        .option("rescuedDataColumn", "_rescued_data")
        .schema(schema_pedido)
        .load(origem)
        .select(
            "*",
            F.col("_metadata.file_name").alias("arquivo_origem"),
            F.current_timestamp().alias("ingerido_em"),
        )
    )
    consulta = (
        entrada.writeStream.format("delta")
        .option("checkpointLocation", f"{estado}/checkpoint")
        .trigger(availableNow=True)
        .toTable(destino)
    )
    consulta.awaitTermination()
    return spark.table(destino).count()

# COMMAND ----------
inicial = ingerir_disponivel()
assert inicial == esperado_00
sem_novidades = ingerir_disponivel()
assert sem_novidades == inicial

# COMMAND ----------
copiar_lote(1, grupos=["pedidos"])
dbutils.fs.cp(f"{volume_path}/pedidos/01.json", f"{origem}/01.json")
esperado_01 = spark.read.schema(schema_pedido).json(f"{origem}/01.json").count()
final = ingerir_disponivel()
assert final == esperado_00 + esperado_01
assert ingerir_disponivel() == final
display(spark.table(destino).groupBy("arquivo_origem").count())
display(spark.sql(f"DESCRIBE HISTORY {destino}"))
print({"inicial": inicial, "sem_novidades": sem_novidades, "final": final})
print({"tabela_desta_execucao": destino, "diretorio_desta_execucao": base})

# COMMAND ----------
# MAGIC %md
# MAGIC ## Extensão em Databricks SQL
# MAGIC O código abaixo gera comandos com os valores concretos desta execução.
# MAGIC Copie-os para um SQL Warehouse compatível com streaming tables. Eles não
# MAGIC são executados aqui. A criação gera o pipeline gerenciado; o estado pertence
# MAGIC à streaming table, não ao checkpoint do fluxo Python. Omitimos uma agenda
# MAGIC para que a atualização permaneça manual durante a prática.

# COMMAND ----------
destino_sql = f"{qi(my_catalog)}.{qi(schema_labs)}.{qi('m03_auto_sql_' + execucao)}"
print(f"""
CREATE OR REFRESH STREAMING TABLE {destino_sql}
AS
SELECT pedido_id, cliente_id, data_pedido, total, canal,
       _metadata.file_name AS arquivo_origem
FROM STREAM read_files(
  '{origem}', format => 'json', schema => '{schema_pedido}',
  rescuedDataColumn => '_rescued_data'
);

SELECT count(*) AS total FROM {destino_sql};
REFRESH STREAMING TABLE {destino_sql};
DESCRIBE TABLE EXTENDED {destino_sql};
DESCRIBE HISTORY {destino_sql};
""")

# COMMAND ----------
# MAGIC %md
# MAGIC ## Interpretação e limpeza opcional
# MAGIC O checkpoint acompanha progresso; a tabela mantém o resultado. Excluir
# MAGIC apenas um dos dois rompe a coerência do fluxo. Outro arquivo contendo os
# MAGIC mesmos pedidos continua sendo outro arquivo e pede deduplicação de negócio.
# MAGIC A ordem dos nomes 00/01 não é uma garantia da descoberta de arquivos.
# MAGIC Após revisar as evidências, remova somente os recursos exibidos desta
# MAGIC execução, se desejar. A célula abaixo apenas mostra os comandos.

# COMMAND ----------
print(f"Limpeza opcional da tabela: DROP TABLE IF EXISTS {destino}")
print(f"Limpeza opcional da streaming table SQL, se criada: DROP TABLE IF EXISTS {destino_sql}")
print(f"Limpeza opcional da pasta: dbutils.fs.rm({base!r}, recurse=True)")
