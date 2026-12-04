# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 01 — Batch e incremental por arquivo
# MAGIC **Tempo:** 35–45 min. **Pré-requisito:** aulas 01 e 02.
# MAGIC Você recebeu pedidos em JSON. Crie um retrato batch e depois prove que
# MAGIC COPY INTO acompanha arquivos novos. Use apenas tabelas `m03_` em `schema_labs`.
# MAGIC A solução está em `../solucoes/01_batch_e_copy_into.py`.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from uuid import uuid4

schema_pedido = "pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING"
tabela_ctas = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_pedidos_ctas"
tabela_copy = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_pedidos_copy"
origem = f"{volume_path}/m03/batch_{uuid4().hex[:12]}/entrada"
dbutils.fs.mkdirs(origem)
dbutils.fs.cp(f"{volume_path}/pedidos/00.json", f"{origem}/00.json")
display(spark.sql(f"LIST '{origem}'"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Criar um retrato do lote inicial
# MAGIC Crie `tabela_ctas` com CTAS/USING DELTA e `read_files`, aplicando
# MAGIC `schema_pedido`. Acrescente `arquivo_origem` e `ingerido_em`.
# MAGIC Use `CREATE OR REPLACE` porque o objetivo desta tabela é um retrato.
# MAGIC Antes de executar, escreva por que ler novamente a origem não faz desse CTAS
# MAGIC uma ingestão incremental.

# COMMAND ----------
# TODO: executar o CTAS com metadata e timestamp.
raise NotImplementedError("TODO 1: criar o retrato batch.")

# COMMAND ----------
esperado_00 = spark.read.schema(schema_pedido).json(f"{origem}/00.json").count()
assert spark.table(tabela_ctas).count() == esperado_00
assert {"arquivo_origem", "ingerido_em"}.issubset(spark.table(tabela_ctas).columns)
display(spark.table(tabela_ctas))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Preparar o destino e executar COPY INTO
# MAGIC Recrie somente `tabela_copy` como Delta vazia com as cinco colunas do contrato.
# MAGIC Execute COPY INTO da pasta `origem`, sem `force=true`.
# MAGIC Registre o resultado retornado pelo comando.

# COMMAND ----------
# TODO: criar destino vazio e executar COPY INTO.
raise NotImplementedError("TODO 2: carregar o primeiro arquivo com COPY INTO.")

# COMMAND ----------
assert spark.table(tabela_copy).count() == esperado_00
antes = spark.table(tabela_copy).count()

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Reexecutar sem arquivos novos
# MAGIC Repita somente COPY INTO. A contagem deve permanecer igual.
# MAGIC Qual unidade de idempotência essa verificação demonstra?

# COMMAND ----------
# TODO: repetir COPY INTO sem recriar o destino.
raise NotImplementedError("TODO 3: provar a reexecução sem novas entradas.")

# COMMAND ----------
assert spark.table(tabela_copy).count() == antes

# COMMAND ----------
# MAGIC %md
# MAGIC ## 4. Simular uma chegada
# MAGIC Publique o lote 01, copie-o para a origem isolada e repita a cópia.
# MAGIC Não recrie o destino. A tabela CTAS deve continuar sendo o retrato do lote 00.

# COMMAND ----------
copiar_lote(1, grupos=["pedidos"])
dbutils.fs.cp(f"{volume_path}/pedidos/01.json", f"{origem}/01.json")
esperado_01 = spark.read.schema(schema_pedido).json(f"{origem}/01.json").count()
# TODO: executar COPY INTO e conferir o total acumulado.
raise NotImplementedError("TODO 4: ingerir somente a novidade.")

# COMMAND ----------
assert spark.table(tabela_copy).count() == esperado_00 + esperado_01
assert spark.table(tabela_ctas).count() == esperado_00
display(spark.sql(f"DESCRIBE HISTORY {tabela_copy}"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## Entrega e desafio
# MAGIC Registre contagem inicial, repetida e final; explique a diferença entre
# MAGIC o retrato CTAS e o destino acumulado. Desafio: publicar o conteúdo do lote 00
# MAGIC com outro nome produziria duplicatas de pedidos? Faça uma previsão antes de
# MAGIC experimentar em outra tabela `m03_`. Não use a tabela deste lab para o desafio.
