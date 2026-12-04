import pytest
pyspark = pytest.importorskip("pyspark")
from pyspark.sql import SparkSession


@pytest.fixture(scope="session")
def spark():
    existente = SparkSession.getActiveSession()
    sessao = existente or (SparkSession.builder.master("local[2]")
                           .appName("curso-devops-testes")
                           .config("spark.sql.session.timeZone", "UTC")
                           .getOrCreate())
    yield sessao
    if existente is None:
        sessao.stop()
