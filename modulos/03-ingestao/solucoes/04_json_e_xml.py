# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 04 — JSON, granularidade e XML
# MAGIC Mantemos o envelope e o documento decodificado para comparar as
# MAGIC representações. A tabela de itens tem granularidade diferente da de eventos.
# MAGIC VARIANT exige ambiente compatível; os exemplos usam parse_json em SQL.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F

prefixo_tabela = f"{qi(my_catalog)}.{qi(schema_labs)}"
schema_envelope = "key STRING, value STRING, timestamp STRING"
schema_evento = """STRUCT<user_id: STRING, event_type: STRING, event_timestamp: STRING,
items: ARRAY<STRUCT<item_id: STRING, quantity: BIGINT, price: DOUBLE>>>"""
envelope = spark.read.schema(schema_envelope).json(f"{volume_path}/eventos/00.json")
decodificado = envelope.select(
    "key", "value",
    F.unbase64("key").cast("string").alias("chave"),
    F.col("timestamp").alias("timestamp_envelope"),
    F.unbase64("value").cast("string").alias("conteudo_json"),
)
decodificado.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(
    f"{prefixo_tabela}.m03_eventos_decodificados"
)
decodificado.createOrReplaceTempView("m03_eventos_decodificados_tmp")

# COMMAND ----------
comparacao = spark.sql(f"""
WITH tipos AS (
  SELECT chave, conteudo_json,
         from_json(conteudo_json, '{schema_evento}') AS evento_struct,
         parse_json(conteudo_json) AS evento_variant
  FROM m03_eventos_decodificados_tmp
)
SELECT chave,
       conteudo_json:user_id AS usuario_string,
       evento_struct.user_id AS usuario_struct,
       evento_variant:user_id::STRING AS usuario_variant
FROM tipos
""")
assert comparacao.count() == envelope.count()
assert comparacao.where("usuario_string <> usuario_struct OR usuario_string <> usuario_variant").count() == 0
assert comparacao.where("usuario_string IS NULL OR usuario_struct IS NULL OR usuario_variant IS NULL").count() == 0
display(comparacao)

# COMMAND ----------
tipado = decodificado.withColumn("evento", F.from_json("conteudo_json", schema_evento))
expandido = tipado.select(
    "chave", "timestamp_envelope",
    F.col("evento.user_id").alias("usuario"),
    F.col("evento.event_type").alias("tipo"),
    F.col("evento.event_timestamp").alias("timestamp_evento"),
    F.explode_outer("evento.items").alias("item"),
)
itens = expandido.select(
    "chave", "usuario", "tipo", "timestamp_envelope", "timestamp_evento",
    F.col("item.item_id").alias("item_id"),
    F.col("item.quantity").alias("quantity"),
    F.col("item.price").alias("price"),
)
itens.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(
    f"{prefixo_tabela}.m03_eventos_itens"
)
# Cada array não vazio deve gerar seu número de elementos; vazio/nulo gera uma
# linha na versão outer. Esta expectativa se adapta à quantidade do lote.
esperado_itens = tipado.select(
    F.sum(F.greatest(F.coalesce(F.size("evento.items"), F.lit(0)), F.lit(1))).alias("n")
).first()["n"]
assert itens.count() == esperado_itens
display(itens)

# COMMAND ----------
amostra = spark.sql("""
SELECT * FROM VALUES
 ('com_itens', array(10, 20)),
 ('vazio', cast(array() AS ARRAY<INT>)),
 ('nulo', cast(NULL AS ARRAY<INT>))
AS t(caso, elementos)
""")
comum = amostra.select("caso", F.explode("elementos").alias("elemento"))
externo = amostra.select("caso", F.explode_outer("elementos").alias("elemento"))
assert comum.count() == 2
assert externo.count() == 4
display(externo)

# COMMAND ----------
livros = spark.sql(f"""
SELECT _id AS livro_id, autor, titulo, _rescued_data,
       _metadata.file_name AS arquivo_origem,
       current_timestamp() AS ingerido_em
FROM read_files(
  '{volume_path}/xml/livros.xml', format => 'xml', rowTag => 'livro',
  schema => '_id BIGINT, autor STRING, titulo STRING',
  rescuedDataColumn => '_rescued_data'
)
""")
livros.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(
    f"{prefixo_tabela}.m03_livros_xml"
)
assert livros.count() == 2
assert livros.select("livro_id").distinct().count() == livros.count()
display(livros)

# COMMAND ----------
# MAGIC %md
# MAGIC ## Interpretação
# MAGIC A extração escalar retorna o mesmo usuário nas três técnicas. STRUCT aplica
# MAGIC um contrato tipado; VARIANT mantém estrutura flexível e usa cast na projeção.
# MAGIC O documento STRING conserva texto. Depois da expansão, uma chave de evento
# MAGIC pode se repetir para vários itens: conte eventos antes dessa mudança de
# MAGIC granularidade, ou use uma chave de evento realmente única e uma regra própria.
# MAGIC Para XML, a unidade de registro escolhida foi o elemento livro, não a raiz.
