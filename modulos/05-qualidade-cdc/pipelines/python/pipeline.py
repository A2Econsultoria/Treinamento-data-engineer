"""Qualidade e CDC do módulo 05; fonte de uma pipeline, não um script local."""
from pyspark import pipelines as dp
from pyspark.sql import functions as F

catalogo = spark.conf.get("catalogo")
bronze = spark.conf.get("schema_bronze")
prata = spark.conf.get("schema_prata")
ouro = spark.conf.get("schema_ouro")
entrada = spark.conf.get("entrada").rstrip("/")


def nome(schema, tabela):
    partes = [catalogo, schema, f"m05_py_{tabela}"]
    return ".".join("`" + parte.replace("`", "``") + "`" for parte in partes)


@dp.table(name=nome(bronze, "pedidos_brutos"),
          table_properties={"pipelines.reset.allowed": "false"})
def pedidos_brutos():
    return (spark.readStream.format("cloudFiles").option("cloudFiles.format", "json")
            .schema("pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING")
            .load(f"{entrada}/qualidade_m05/pedidos")
            .select("*", F.col("_metadata.file_name").alias("arquivo_origem"),
                    F.current_timestamp().alias("ingerido_em")))


@dp.table(name=nome(prata, "pedidos_validos"))
@dp.expect_or_drop("pedido_com_id", "pedido_id IS NOT NULL")
@dp.expect_or_drop("data_interpretavel", "instante_pedido IS NOT NULL")
@dp.expect_or_drop("total_nao_negativo", "total IS NOT NULL AND total >= 0")
@dp.expect("canal_conhecido", "canal IN ('SITE', 'APP')")
def pedidos_validos():
    return (spark.readStream.table(nome(bronze, "pedidos_brutos"))
            .select("pedido_id", "cliente_id",
                    F.expr("try_cast(data_pedido AS TIMESTAMP)").alias("instante_pedido"),
                    F.col("total").cast("decimal(12,2)").alias("total"),
                    F.upper("canal").alias("canal")))


@dp.materialized_view(name=nome(prata, "pedidos_quarentena"))
def pedidos_quarentena():
    dados = spark.read.table(nome(bronze, "pedidos_brutos"))
    sem_id = F.col("pedido_id").isNull()
    data_invalida = F.expr("try_cast(data_pedido AS TIMESTAMP)").isNull()
    total_invalido = F.col("total").isNull() | (F.col("total") < 0)
    return (dados.where(sem_id | data_invalida | total_invalido)
            .withColumn("motivo", F.concat_ws("; ",
                        F.when(sem_id, "ID ausente"),
                        F.when(data_invalida, "Data invalida"),
                        F.when(total_invalido, "Total invalido"))))


@dp.materialized_view(name=nome(ouro, "aceitos_por_canal"))
def aceitos_por_canal():
    return (spark.read.table(nome(prata, "pedidos_validos")).groupBy("canal")
            .agg(F.count("*").alias("quantidade"), F.sum("total").alias("valor")))


@dp.table(name=nome(bronze, "clientes_brutos"),
          table_properties={"pipelines.reset.allowed": "false"})
def clientes_brutos():
    return (spark.readStream.format("cloudFiles").option("cloudFiles.format", "json")
            .schema("cliente_id LONG, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING")
            .load(f"{entrada}/clientes")
            .select("*", F.col("_metadata.file_name").alias("arquivo_origem"),
                    F.current_timestamp().alias("ingerido_em")))


@dp.table(name=nome(prata, "clientes_eventos"))
@dp.expect_or_fail("chave_obrigatoria", "cliente_id IS NOT NULL")
@dp.expect_or_fail("sequencia_obrigatoria", "sequencia IS NOT NULL")
@dp.expect_or_drop("operacao_conhecida", "operacao IN ('NEW', 'UPDATE', 'DELETE')")
@dp.expect("cadastro_completo", "operacao = 'DELETE' OR (nome IS NOT NULL AND cidade IS NOT NULL AND uf IS NOT NULL)")
@dp.expect_or_drop("email_formato_basico", "operacao = 'DELETE' OR (email IS NOT NULL AND email LIKE '%_@_%._%')")
def clientes_eventos():
    return (spark.readStream.table(nome(bronze, "clientes_brutos"))
            .select("cliente_id", "nome", "email", "cidade", F.upper("uf").alias("uf"),
                    F.upper("operacao").alias("operacao"),
                    F.expr("try_cast(`timestamp` AS TIMESTAMP)").alias("sequencia")))


# Destinos diferentes recebem o mesmo feed de eventos, com políticas de história diferentes.
dp.create_streaming_table(name=nome(prata, "clientes_atuais"), comment="Cadastro atual SCD1")
dp.create_auto_cdc_flow(
    name="m05_py_manter_clientes_atuais", target=nome(prata, "clientes_atuais"),
    source=nome(prata, "clientes_eventos"), keys=["cliente_id"],
    sequence_by=F.col("sequencia"), apply_as_deletes=F.expr("operacao = 'DELETE'"),
    except_column_list=["operacao", "sequencia"], stored_as_scd_type=1,
)

dp.create_streaming_table(name=nome(prata, "clientes_historico"), comment="Versões de cadastro SCD2")
dp.create_auto_cdc_flow(
    name="m05_py_manter_clientes_historico", target=nome(prata, "clientes_historico"),
    source=nome(prata, "clientes_eventos"), keys=["cliente_id"],
    sequence_by=F.col("sequencia"), apply_as_deletes=F.expr("operacao = 'DELETE'"),
    except_column_list=["operacao", "sequencia"], stored_as_scd_type=2,
    track_history_column_list=["nome", "email", "cidade", "uf"],
)


@dp.materialized_view(name=nome(ouro, "clientes_por_uf"))
def clientes_por_uf():
    return (spark.read.table(nome(prata, "clientes_atuais")).groupBy("uf")
            .agg(F.count("*").alias("clientes_atuais")))
