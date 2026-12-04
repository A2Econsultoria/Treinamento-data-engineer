"""Fontes Python do módulo 04. Incluir somente pipelines/python/**.

Executar no contexto de uma pipeline Databricks, não como script local.
Não realiza setup nem ações de DataFrame durante a definição dos objetos.
"""
from pyspark import pipelines as dp
from pyspark.sql import functions as F

catalogo = spark.conf.get("catalogo")
bronze = spark.conf.get("schema_bronze")
prata = spark.conf.get("schema_prata")
ouro = spark.conf.get("schema_ouro")
entrada = spark.conf.get("entrada").rstrip("/")


def nome(schema, tabela):
    partes = [catalogo, schema, f"m04_py_{tabela}"]
    return ".".join("`" + parte.replace("`", "``") + "`" for parte in partes)


@dp.table(name=nome(bronze, "pedidos"),
          comment="Pedidos brutos com metadados de chegada",
          table_properties={"quality": "bronze", "pipelines.reset.allowed": "false"})
def pedidos_bronze():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "json")
            .schema("pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING")
            .load(f"{entrada}/pedidos")
            .select("*", F.col("_metadata.file_name").alias("arquivo_origem"),
                    F.current_timestamp().alias("ingerido_em")))


@dp.table(name=nome(prata, "pedidos"))
def pedidos_prata():
    return (spark.readStream.table(nome(bronze, "pedidos"))
            .select("pedido_id", "cliente_id",
                    F.expr("try_cast(data_pedido AS TIMESTAMP)").alias("instante_pedido"),
                    F.col("total").cast("decimal(12,2)").alias("total"),
                    F.upper("canal").alias("canal")))


@dp.temporary_view(name="m04_py_pedidos_analise")
def pedidos_analise():
    return (spark.read.table(nome(prata, "pedidos"))
            .select("pedido_id", F.to_date("instante_pedido").alias("dia"), "total"))


@dp.materialized_view(name=nome(ouro, "vendas_dia"))
def vendas_dia():
    return (spark.read.table("m04_py_pedidos_analise").groupBy("dia")
            .agg(F.count("*").alias("quantidade"), F.sum("total").alias("faturamento")))


@dp.table(name=nome(bronze, "status"),
          table_properties={"pipelines.reset.allowed": "false"})
def status_bronze():
    return (spark.readStream.format("cloudFiles").option("cloudFiles.format", "json")
            .schema("pedido_id LONG, status STRING, data_status STRING")
            .load(f"{entrada}/status")
            .select("*", F.col("_metadata.file_name").alias("arquivo_origem")))


@dp.table(name=nome(prata, "status"))
def status_prata():
    return (spark.readStream.table(nome(bronze, "status"))
            .select("pedido_id", F.upper("status").alias("status"),
                    F.expr("try_cast(data_status AS TIMESTAMP)").alias("instante_status")))


@dp.materialized_view(name=nome(ouro, "pedidos_status"))
def pedidos_status():
    pedidos = spark.read.table(nome(prata, "pedidos")).alias("p")
    status = spark.read.table(nome(prata, "status")).alias("s")
    return (pedidos.join(status, F.col("p.pedido_id") == F.col("s.pedido_id"), "inner")
            .select("p.pedido_id", "p.cliente_id", "p.instante_pedido", "p.total",
                    "s.status", "s.instante_status",
                    F.expr("timestampdiff(HOUR, p.instante_pedido, s.instante_status)")
                    .alias("horas_ate_status")))


@dp.materialized_view(name=nome(ouro, "entregas_dia"))
def entregas_dia():
    return (spark.read.table(nome(ouro, "pedidos_status"))
            .where(F.col("status") == "ENTREGUE")
            .groupBy(F.to_date("instante_status").alias("dia_entrega"))
            .agg(F.count("*").alias("eventos_entrega"),
                 F.avg("horas_ate_status").alias("media_horas")))


@dp.materialized_view(name=nome(prata, "clientes_referencia"))
def clientes_referencia():
    return (spark.read.schema("cliente_id LONG, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING")
            .json(f"{entrada}/clientes/00.json").select("cliente_id", "nome", "cidade", "uf"))


@dp.table(name=nome(prata, "pedidos_enriquecidos"))
def pedidos_enriquecidos():
    pedidos = spark.readStream.table(nome(prata, "pedidos")).alias("p")
    clientes = spark.read.table(nome(prata, "clientes_referencia")).alias("c")
    return (pedidos.join(clientes, F.col("p.cliente_id") == F.col("c.cliente_id"), "left")
            .select("p.*", "c.nome", "c.cidade", "c.uf"))
