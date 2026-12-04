# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 05 — Estado atual com tombstones
# MAGIC Uma linha por chave, atualização ordenada e soft delete conservam o último
# MAGIC timestamp conhecido. Assim, um evento antigo não ressuscita uma chave excluída.
# MAGIC Recriar o estado inicial nesta solução é apenas um reset didático.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F
from pyspark.sql.window import Window

copiar_lote(1, grupos=["clientes"])
destino = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_clientes_estado"
schema_cliente = "cliente_id BIGINT, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING"
lote_00 = spark.read.schema(schema_cliente).json(f"{volume_path}/clientes/00.json")
lote_01 = spark.read.schema(schema_cliente).json(f"{volume_path}/clientes/01.json")

# COMMAND ----------
def preparar_lote(df):
    preparado = df.select(
        "cliente_id", "nome", "email", "cidade", "uf",
        F.upper(F.col("operacao")).alias("operacao"),
        F.expr("try_cast(`timestamp` AS TIMESTAMP)").alias("atualizado_em"),
    )
    invalidos = preparado.where(
        F.col("cliente_id").isNull()
        | F.col("atualizado_em").isNull()
        | F.col("operacao").isNull()
        | ~F.col("operacao").isin("NEW", "UPDATE", "DELETE")
    )
    if invalidos.limit(1).count():
        raise ValueError("Lote com chave, timestamp ou operação inválida; revise a origem.")

    unicos = preparado.dropDuplicates()
    ambiguos = (unicos.groupBy("cliente_id", "atualizado_em")
                .count().where(F.col("count") > 1))
    if ambiguos.limit(1).count():
        raise ValueError("Duas mudanças diferentes têm a mesma chave e timestamp; falta desempate da origem.")

    janela = Window.partitionBy("cliente_id").orderBy(F.col("atualizado_em").desc())
    return (unicos.withColumn("ordem", F.row_number().over(janela))
            .where(F.col("ordem") == 1).drop("ordem"))

# COMMAND ----------
inicial = (preparar_lote(lote_00)
    .withColumn("excluido", F.col("operacao") == "DELETE")
    .drop("operacao"))
inicial.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino)

# COMMAND ----------
def aplicar_lote(df):
    fonte = preparar_lote(df)
    # Mesmo timestamp também precisa significar o mesmo evento entre lotes.
    # O teste abaixo detecta conflitos com o estado que já foi aplicado.
    atual = spark.table(destino)
    candidatos = fonte.alias("s").join(atual.alias("t"), "cliente_id")
    mudou_atributo = F.lit(False)
    for campo in ["nome", "email", "cidade", "uf"]:
        mudou_atributo = mudou_atributo | ~F.col(f"s.{campo}").eqNullSafe(F.col(f"t.{campo}"))
    excluido_fonte = F.col("s.operacao") == "DELETE"
    conflito = (
        (F.col("s.atualizado_em") == F.col("t.atualizado_em"))
        & (
            ~excluido_fonte.eqNullSafe(F.col("t.excluido"))
            | ((~excluido_fonte) & mudou_atributo)
        )
    )
    if candidatos.where(conflito).limit(1).count():
        raise ValueError("Conflito entre lotes: mesma chave/tempo com estados diferentes.")

    fonte.createOrReplaceTempView("m03_alteracoes_preparadas")
    spark.sql(f"""
    MERGE INTO {destino} AS t
    USING m03_alteracoes_preparadas AS s
    ON t.cliente_id = s.cliente_id
    WHEN MATCHED AND s.operacao = 'DELETE'
      AND s.atualizado_em >= t.atualizado_em THEN UPDATE SET
      t.excluido = true, t.atualizado_em = s.atualizado_em
    WHEN MATCHED AND s.operacao <> 'DELETE'
      AND s.atualizado_em >= t.atualizado_em THEN UPDATE SET
      t.nome = s.nome, t.email = s.email, t.cidade = s.cidade, t.uf = s.uf,
      t.excluido = false, t.atualizado_em = s.atualizado_em
    WHEN NOT MATCHED THEN INSERT
      (cliente_id, nome, email, cidade, uf, atualizado_em, excluido)
    VALUES
      (s.cliente_id, s.nome, s.email, s.cidade, s.uf, s.atualizado_em, s.operacao = 'DELETE')
    """)

# COMMAND ----------
aplicar_lote(lote_01)
estado = spark.table(destino)
assert estado.count() == estado.select("cliente_id").distinct().count()
assert estado.where("cliente_id = 8 AND excluido").count() == 1
assert estado.where("cliente_id = 2 AND cidade = 'Salvador' AND NOT excluido").count() == 1
assert estado.where("cliente_id = 11 AND NOT excluido").count() == 1
display(estado.orderBy("cliente_id"))

# COMMAND ----------
def retrato_pequeno():
    # collect é aceitável aqui porque o conjunto distribuído tem poucos clientes.
    # Para grandes conjuntos, compare diferenças distribuídas e métricas por chave.
    return [tuple(linha) for linha in spark.table(destino).orderBy("cliente_id").collect()]

antes = retrato_pequeno()
aplicar_lote(lote_01)
assert retrato_pequeno() == antes, "Reaplicar o mesmo lote deve preservar o estado."

aplicar_lote(lote_00.where("cliente_id IN (2, 8)"))
assert retrato_pequeno() == antes, "Mudanças antigas não podem desfazer versões mais recentes."

ativos = spark.table(destino).where(~F.col("excluido"))
display(ativos.orderBy("cliente_id"))
display(spark.sql(f"DESCRIBE HISTORY {destino}"))
assert ativos.count() == 10

# COMMAND ----------
# MAGIC %md
# MAGIC ## Interpretação
# MAGIC O cliente 2 mudou para Salvador, o 5 teve o nome atualizado, o 8 permaneceu
# MAGIC como tombstone e o 11 entrou no cadastro. Há 11 chaves no estado e 10 ativas.
# MAGIC A ausência dos demais clientes no lote 01 não indica exclusão. Guardar o
# MAGIC timestamp do DELETE permite rejeitar atualizações antigas. Uma solução com
# MAGIC exclusão física precisaria conservar essa informação em outro lugar ou
# MAGIC garantir estritamente a ordem e a janela de reprocessamento.
