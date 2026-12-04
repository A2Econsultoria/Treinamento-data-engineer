import pytest
pytest.importorskip("pyspark")
from pyspark.sql.types import StructType, StructField, LongType, StringType, DoubleType
from pyspark.testing.utils import assertDataFrameEqual, assertSchemaEqual
from varejo_devops.regras import classificar_total
from varejo_devops.transformacoes import schema_pedidos, transformar_pedidos


def test_schema_de_entrada():
    esperado = StructType([
        StructField("pedido_id", LongType(), True),
        StructField("cliente_id", LongType(), True),
        StructField("data_pedido", StringType(), True),
        StructField("total", DoubleType(), True),
        StructField("canal", StringType(), True),
    ])
    assertSchemaEqual(schema_pedidos(), esperado)


def test_limites_nulos_e_canais(spark):
    linhas = [
        (1, 1, "2026-01-01T10:00:00", 99.99, " app "),
        (2, 1, "2026-01-01T10:00:00", 100.0, "site"),
        (3, 1, "2026-01-01T10:00:00", 500.0, "LOJA"),
        (4, 1, None, None, None),
        (5, 1, "2026-01-01T10:00:00", -1.0, "EMAIL"),
        (6, 1, "2026-01-01T10:00:00", float("inf"), "APP"),
    ]
    atual = transformar_pedidos(spark.createDataFrame(linhas, schema_pedidos()))
    esperado = spark.createDataFrame([
        (1, "APP", "BAIXO"), (2, "SITE", "MEDIO"), (3, "LOJA", "ALTO"),
        (4, "OUTRO", "INVALIDO"), (5, "OUTRO", "INVALIDO"), (6, "APP", "INVALIDO"),
    ], "pedido_id LONG, canal STRING, faixa STRING")
    assertDataFrameEqual(atual.select("pedido_id", "canal", "faixa"), esperado)
    assert dict(atual.dtypes)["data_pedido"] == "timestamp"


def test_expressao_spark_alinhada_com_regra_escalar(spark):
    totais = [0.0, 99.99, 100.0, 499.99, 500.0, None, -1.0, float("nan")]
    entrada = [(i, 1, "2026-01-01T10:00:00", v, "APP") for i, v in enumerate(totais)]
    atual = transformar_pedidos(spark.createDataFrame(entrada, schema_pedidos()))
    valores = {r.pedido_id: r.faixa for r in atual.select("pedido_id", "faixa").collect()}
    assert valores == {i: classificar_total(v) for i, v in enumerate(totais)}


def test_vazio_preserva_contrato(spark):
    vazio = spark.createDataFrame([], schema_pedidos())
    atual = transformar_pedidos(vazio)
    assert atual.count() == 0
    assert atual.columns == ["pedido_id", "cliente_id", "data_pedido", "total", "canal", "faixa"]
