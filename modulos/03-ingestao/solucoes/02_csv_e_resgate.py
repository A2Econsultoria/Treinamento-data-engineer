# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 02 — Contrato, resgate e duas saídas
# MAGIC A Bronze preserva o valor problemático. A normalização acrescenta uma
# MAGIC interpretação documentada; a pendência mantém o motivo e a origem.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F

copiar_lote(1, grupos=["csv"])
bronze = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_csv_bronze"
aceitos = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_csv_aceitos"
pendentes = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_csv_pendentes"
schema_pedido = "pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING"

spark.sql(f"""
CREATE OR REPLACE TABLE {bronze} USING DELTA AS
SELECT *,
       _metadata.file_name AS arquivo_origem,
       _metadata.file_modification_time AS arquivo_modificado_em,
       current_timestamp() AS ingerido_em
FROM read_files(
  '{volume_path}/csv', format => 'csv', header => true, sep => ',',
  schema => '{schema_pedido}', rescuedDataColumn => '_rescued_data'
)
""")
dados = spark.table(bronze)
assert {"_rescued_data", "arquivo_origem", "arquivo_modificado_em", "ingerido_em"}.issubset(dados.columns)
display(dados.where(F.col("_rescued_data").isNotNull()))

# COMMAND ----------
normalizados = (
    dados
    .withColumn("total_original_resgatado", F.get_json_object("_rescued_data", "$.total"))
    .withColumn("total_recuperado", F.expr("""
      try_cast(replace(replace(trim(total_original_resgatado), '$', ''), ',', '.') AS DOUBLE)
    """))
    .withColumn("total_normalizado", F.coalesce("total", "total_recuperado"))
)

# Campos inesperados no resgate não são corrigidos pela regra de preço.
mapa_resgate = F.from_json(F.col("_rescued_data"), "MAP<STRING,STRING>")
campos_nao_cobertos = F.array_except(
    F.map_keys(mapa_resgate), F.array(F.lit("total"), F.lit("_file_path"))
)
tem_desvio_nao_coberto = F.coalesce(F.size(campos_nao_cobertos) > 0, F.lit(False))

classificados = normalizados.withColumn(
    "motivo_pendencia",
    F.when(F.col("pedido_id").isNull(), F.lit("pedido_id_ausente_ou_invalido"))
     .when(F.col("cliente_id").isNull(), F.lit("cliente_id_ausente"))
     .when(F.col("total_normalizado").isNull(), F.lit("total_irrecuperavel"))
     .when(F.col("total_normalizado") < 0, F.lit("total_negativo"))
     .when(tem_desvio_nao_coberto, F.lit("desvio_fora_da_regra"))
     .otherwise(F.lit(None).cast("string")),
)

# COMMAND ----------
validos = classificados.where(F.col("motivo_pendencia").isNull())
quarentena = classificados.where(F.col("motivo_pendencia").isNotNull())
validos.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(aceitos)
quarentena.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(pendentes)

# COMMAND ----------
n_lidos = dados.count()
n_aceitos = spark.table(aceitos).count()
n_pendentes = spark.table(pendentes).count()
assert n_lidos == n_aceitos + n_pendentes
assert spark.table(aceitos).where("pedido_id IS NULL OR total_normalizado IS NULL").count() == 0
assert spark.table(pendentes).where("get_json_object(_rescued_data, '$.pedido_id') = 'ERRO'").count() == 1
assert spark.table(aceitos).where("total_original_resgatado = '$100,00' AND total_normalizado = 100").count() == 1
display(classificados.groupBy("arquivo_origem", "motivo_pendencia").count())
display(spark.table(pendentes))
print({"lidos": n_lidos, "aceitos": n_aceitos, "pendentes": n_pendentes})

# COMMAND ----------
# MAGIC %md
# MAGIC ## Interpretação
# MAGIC No conjunto distribuído, o preço monetário é recuperável, enquanto ERRO
# MAGIC não identifica um pedido confiável. Guardamos o total bruto, o valor
# MAGIC resgatado, o normalizado e o motivo. Uma regra para separadores de milhar
# MAGIC precisaria reconhecer formatos aceitos e rejeitar interpretações ambíguas.
# MAGIC Essas verificações não validam todas as regras possíveis do domínio: datas,
# MAGIC canais permitidos e duplicidades exigiriam contratos adicionais.
