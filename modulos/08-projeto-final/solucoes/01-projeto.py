# Databricks notebook source
# MAGIC %md
# MAGIC # Referência batch para conferir a lógica do projeto
# MAGIC Esta solução lê todos os lotes já entregues e substitui somente suas tabelas
# MAGIC projeto_*. Migre a ingestão para ST/Auto Loader no desafio declarativo.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F
from pyspark.sql import Window

def destino(schema, nome):
    return f"{qi(my_catalog)}.{qi(schema)}.{qi(nome)}"

def executar_referencia():
    bruto = (spark.read.schema("pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING")
             .json(f"{volume_path}/pedidos")
             .select("*", F.col("_metadata.file_name").alias("arquivo_origem"), F.current_timestamp().alias("ingestao_em")))
    bruto.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino(schema_bronze, "projeto_pedidos_bronze"))
    tratado = (bruto.withColumn("data_pedido", F.expr("try_to_timestamp(data_pedido)"))
               .withColumn("total", F.expr("try_cast(total AS DECIMAL(12,2))"))
               .withColumn("canal", F.upper(F.trim("canal"))))
    condicao = "pedido_id IS NOT NULL AND cliente_id IS NOT NULL AND data_pedido IS NOT NULL AND total >=0 AND canal IN ('APP','SITE')"
    valido = tratado.filter(condicao)
    # Com schema e condição explícitos, inválidos incluem predicados NULL.
    invalido = tratado.filter(~F.coalesce(F.expr(condicao), F.lit(False)))
    invalido.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino(schema_prata, "projeto_quarentena"))
    if valido.count() != valido.select("pedido_id").distinct().count():
        raise ValueError("Pedidos duplicados exigem regra de precedência antes de continuar.")
    valido.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino(schema_prata, "projeto_pedidos_prata"))
    ouro = valido.groupBy(F.to_date("data_pedido").alias("data"), "canal").agg(F.count("*").alias("pedidos"), F.sum("total").alias("receita"))
    ouro.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino(schema_ouro, "projeto_vendas_diarias"))

    eventos = (spark.read.schema("cliente_id BIGINT, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING")
               .json(f"{volume_path}/clientes").withColumn("instante", F.to_timestamp("timestamp")))
    # Empates conflitantes devem falhar, e não escolher uma linha arbitrariamente.
    if eventos.groupBy("cliente_id", "instante").count().filter("count>1").count():
        raise ValueError("CDC com empate de sequência: acrescente desempate definido pelo contrato.")
    janela = Window.partitionBy("cliente_id").orderBy(F.col("instante").desc())
    clientes = (eventos.withColumn("ordem", F.row_number().over(janela)).filter("ordem=1 AND operacao<>'DELETE'")
                .drop("ordem", "operacao", "timestamp"))
    clientes.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino(schema_prata, "projeto_clientes_atuais"))
    enriquecido = valido.join(clientes, "cliente_id", "left")
    assert enriquecido.count() == valido.count()

    status = spark.read.schema("pedido_id BIGINT, status STRING, data_status STRING").json(f"{volume_path}/status")
    resumo = status.groupBy("status").agg(F.countDistinct("pedido_id").alias("pedidos"))
    resumo.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino(schema_ouro, "projeto_status_resumo"))
    assert ouro.agg(F.sum("pedidos")).first()[0] == valido.count()
    assert ouro.agg(F.sum("receita")).first()[0] == valido.agg(F.sum("total")).first()[0]
    assert invalido.count() == 0
    assert clientes.count() == 10
    display(ouro.orderBy("data", "canal"))
    display(resumo)
    return valido.count()

# COMMAND ----------
antes = executar_referencia()
assert antes in (100, 120), "Use os lotes sintéticos documentados."
copiar_lote(1, grupos=["pedidos", "clientes", "status"])
assert executar_referencia() == 120
assert executar_referencia() == 120
print("Lógica reconciliada. Próximo: pipeline declarativa, testes e Job da sua entrega.")
