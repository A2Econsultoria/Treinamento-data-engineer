"""Fonte de pipeline SDP Databricks. Não executar como script Python comum."""
import re
from pyspark import pipelines as dp
from pyspark.sql import functions as F
from varejo_devops.transformacoes import schema_pedidos, transformar_pedidos

# spark é fornecido pelo runtime do pipeline.
catalogo = spark.conf.get("catalogo")
bronze = spark.conf.get("schema_bronze")
prata = spark.conf.get("schema_prata")
ouro = spark.conf.get("schema_ouro")
entrada = spark.conf.get("entrada")
ambiente = spark.conf.get("ambiente", "dev")
esperado = int(spark.conf.get("linhas_esperadas", "100"))
for identificador in (catalogo, bronze, prata, ouro):
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", identificador):
        raise ValueError("Use identificadores simples de catálogo/schema neste exemplo.")

bronze_nome = f"{catalogo}.{bronze}.devops_pedidos_bronze"
prata_nome = f"{catalogo}.{prata}.devops_pedidos_prata"
ouro_nome = f"{catalogo}.{ouro}.devops_resumo_ouro"


@dp.table(name=bronze_nome, comment="Pedidos sintéticos com metadados da origem.")
@dp.expect_all_or_fail({"chave": "pedido_id IS NOT NULL", "data": "data_pedido IS NOT NULL"})
def pedidos_bronze():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "json").schema(schema_pedidos())
            .load(entrada).select("*", F.col("_metadata.file_name").alias("arquivo_origem"),
                                    F.current_timestamp().alias("processado_em")))


@dp.table(name=prata_nome)
@dp.expect_all_or_fail({
    "total_valido": "faixa <> 'INVALIDO'",
    "canal_conhecido": "canal <> 'OUTRO'",
    "timestamp_valido": "data_pedido IS NOT NULL",
})
def pedidos_prata():
    return transformar_pedidos(spark.readStream.table(bronze_nome))


@dp.materialized_view(name=ouro_nome)
def resumo_ouro():
    return (spark.read.table(prata_nome).groupBy("canal", "faixa")
            .agg(F.count("*").alias("quantidade"), F.sum("total").alias("receita")))


@dp.materialized_view(name=f"{catalogo}.{ouro}.devops_teste_qualidade")
@dp.expect_all_or_fail({
    "categorias": "invalidos = 0",
    "unicidade": "linhas = chaves",
})
def teste_qualidade():
    return spark.read.table(prata_nome).agg(
        F.count("*").alias("linhas"),
        F.countDistinct("pedido_id").alias("chaves"),
        F.sum(F.when(~F.col("faixa").isin("BAIXO", "MEDIO", "ALTO"), 1).otherwise(0)).alias("invalidos"),
    )


if ambiente in {"dev", "stage"}:
    @dp.materialized_view(name=f"{catalogo}.{ouro}.devops_teste_contagem")
    @dp.expect_or_fail("fixture_completo", f"bronze = {esperado} AND prata = {esperado}")
    def teste_contagem():
        b = spark.read.table(bronze_nome).agg(F.count("*").alias("bronze"))
        p = spark.read.table(prata_nome).agg(F.count("*").alias("prata"))
        return b.crossJoin(p)
