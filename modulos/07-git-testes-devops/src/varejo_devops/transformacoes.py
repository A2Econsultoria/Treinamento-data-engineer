"""Expressões Spark sem ações, dbutils, leitura ou escrita."""
def schema_pedidos():
    """Contrato de leitura dos lotes JSON compartilhados."""
    from pyspark.sql.types import StructType, StructField, LongType, StringType, DoubleType
    return StructType([
        StructField("pedido_id", LongType(), True),
        StructField("cliente_id", LongType(), True),
        StructField("data_pedido", StringType(), True),
        StructField("total", DoubleType(), True),
        StructField("canal", StringType(), True),
    ])


def transformar_pedidos(df):
    """Retorna contrato tipado, canal normalizado e faixa; preserva todas as linhas."""
    from pyspark.sql import functions as F
    total = F.col("total").cast("double")
    canal = F.upper(F.trim(F.col("canal")))
    invalido = total.isNull() | F.isnan(total) | (F.abs(total) == F.lit(float("inf"))) | (total < 0)
    return (df.select(
        F.col("pedido_id").cast("long").alias("pedido_id"),
        F.col("cliente_id").cast("long").alias("cliente_id"),
        F.to_timestamp("data_pedido").alias("data_pedido"),
        total.alias("total"),
        F.when(canal.isin("APP", "SITE", "LOJA"), canal).otherwise("OUTRO").alias("canal"),
    ).withColumn("faixa", F.when(invalido, "INVALIDO")
                 .when(F.col("total") < 100, "BAIXO")
                 .when(F.col("total") < 500, "MEDIO").otherwise("ALTO")))
