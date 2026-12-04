# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 01 — Batch e COPY INTO
# MAGIC O CTAS representa o lote inicial; COPY acumula arquivos inéditos.
# MAGIC A origem isolada torna a sequência reproduzível mesmo quando o volume
# MAGIC principal já recebeu o lote 01. Esta solução recria apenas suas duas tabelas.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from uuid import uuid4

schema_pedido = "pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING"
tabela_ctas = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_pedidos_ctas"
tabela_copy = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_pedidos_copy"
origem = f"{volume_path}/m03/batch_{uuid4().hex[:12]}/entrada"
dbutils.fs.mkdirs(origem)
dbutils.fs.cp(f"{volume_path}/pedidos/00.json", f"{origem}/00.json")

# COMMAND ----------
spark.sql(f"""
CREATE OR REPLACE TABLE {tabela_ctas} USING DELTA AS
SELECT pedido_id, cliente_id, data_pedido, total, canal,
       _metadata.file_name AS arquivo_origem,
       current_timestamp() AS ingerido_em
FROM read_files(
  '{origem}/00.json', format => 'json', schema => '{schema_pedido}'
)
""")
esperado_00 = spark.read.schema(schema_pedido).json(f"{origem}/00.json").count()
assert spark.table(tabela_ctas).count() == esperado_00
assert {"arquivo_origem", "ingerido_em"}.issubset(spark.table(tabela_ctas).columns)
display(spark.table(tabela_ctas))

# COMMAND ----------
spark.sql(f"""
CREATE OR REPLACE TABLE {tabela_copy} (
  pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING,
  total DOUBLE, canal STRING
) USING DELTA
""")

def copiar_novidades():
    return spark.sql(f"""
      COPY INTO {tabela_copy}
      FROM '{origem}'
      FILEFORMAT = JSON
    """)

display(copiar_novidades())
inicial = spark.table(tabela_copy).count()
assert inicial == esperado_00

# COMMAND ----------
# MAGIC %md
# MAGIC A segunda execução preserva o destino. Recriar a tabela aqui apagaria
# MAGIC a evidência de acompanhamento de arquivos e mudaria o experimento.

# COMMAND ----------
display(copiar_novidades())
sem_novidades = spark.table(tabela_copy).count()
assert sem_novidades == inicial

# COMMAND ----------
copiar_lote(1, grupos=["pedidos"])
dbutils.fs.cp(f"{volume_path}/pedidos/01.json", f"{origem}/01.json")
esperado_01 = spark.read.schema(schema_pedido).json(f"{origem}/01.json").count()
display(copiar_novidades())
final = spark.table(tabela_copy).count()
assert final == esperado_00 + esperado_01
assert spark.table(tabela_ctas).count() == esperado_00
display(copiar_novidades())
assert spark.table(tabela_copy).count() == final
display(spark.sql(f"DESCRIBE HISTORY {tabela_copy}"))
print({"lote_00": esperado_00, "repeticao": sem_novidades, "lote_01": esperado_01, "acumulado": final})

# COMMAND ----------
# MAGIC %md
# MAGIC ## Interpretação
# MAGIC A repetição sem novidade comprova idempotência por arquivo. Outro nome
# MAGIC contendo os mesmos pedidos é outra entrada e pode gerar duplicidade de
# MAGIC negócio. O CTAS não muda após a chegada do lote 01 porque não o executamos
# MAGIC novamente; uma nova execução de seu SELECT continuaria selecionando só 00.
# MAGIC Os recursos deste lab são as tabelas m03_pedidos_ctas/m03_pedidos_copy e
# MAGIC a pasta isolada exibida em `origem`.
