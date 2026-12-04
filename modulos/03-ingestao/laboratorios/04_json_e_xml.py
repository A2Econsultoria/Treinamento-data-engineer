# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 04 — Do envelope ao documento e aos itens
# MAGIC **Tempo:** 60–75 min. **Pré-requisito:** aula 05.
# MAGIC Compare três representações do mesmo evento e depois ingira XML.
# MAGIC A granularidade deve estar explícita em todas as saídas.
# MAGIC Solução: `../solucoes/04_json_e_xml.py`.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F

prefixo_tabela = f"{qi(my_catalog)}.{qi(schema_labs)}"
schema_envelope = "key STRING, value STRING, timestamp STRING"
schema_evento = """STRUCT<user_id: STRING, event_type: STRING, event_timestamp: STRING,
items: ARRAY<STRUCT<item_id: STRING, quantity: BIGINT, price: DOUBLE>>>"""
envelope = spark.read.schema(schema_envelope).json(f"{volume_path}/eventos/00.json")
display(envelope)

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Decodificar e preservar o envelope
# MAGIC Crie `decodificado` com `chave`, `timestamp_envelope`, `conteudo_json` e
# MAGIC os valores base64 originais `key`/`value`. Use unbase64 e cast STRING.
# MAGIC Registre `m03_eventos_decodificados` como Delta.

# COMMAND ----------
# TODO: construir decodificado e gravar a tabela.
raise NotImplementedError("TODO 1: decodificar key e value.")

# COMMAND ----------
decodificado.createOrReplaceTempView("m03_eventos_decodificados_tmp")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Extrair o mesmo usuário de três maneiras
# MAGIC Crie `comparacao`, uma linha por evento, com `chave`, `usuario_string`,
# MAGIC `usuario_struct`, `usuario_variant`. Use, respectivamente, a extração
# MAGIC `conteudo_json:user_id`, from_json com `schema_evento` e parse_json com cast
# MAGIC explícito para STRING. CTEs deixam as etapas fáceis de inspecionar.

# COMMAND ----------
# TODO: montar a consulta SQL e atribuir seu resultado a comparacao.
raise NotImplementedError("TODO 2: comparar STRING, STRUCT e VARIANT.")

# COMMAND ----------
assert comparacao.count() == envelope.count()
assert comparacao.where("usuario_string <> usuario_struct OR usuario_string <> usuario_variant").count() == 0
assert comparacao.where("usuario_string IS NULL OR usuario_struct IS NULL OR usuario_variant IS NULL").count() == 0
display(comparacao)

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Transformar itens em linhas
# MAGIC Aplique schema_evento, crie `tipado` e use explode_outer para criar `itens`.
# MAGIC A saída deve ter chave do evento, usuário, tipo, timestamp interno,
# MAGIC item_id, quantity e price. Grave `m03_eventos_itens`.
# MAGIC Qual coluna deixa de ser única depois da expansão?

# COMMAND ----------
# TODO: criar tipado, itens e a tabela de itens.
raise NotImplementedError("TODO 3: expandir o array sem perder o contexto.")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 4. Observar arrays vazio e nulo
# MAGIC O dado deste lote pode não conter esses casos. Use a amostra independente
# MAGIC abaixo e compare explode e explode_outer. Dê uma previsão antes de executar.

# COMMAND ----------
amostra = spark.sql("""
SELECT * FROM VALUES
 ('com_itens', array(10, 20)),
 ('vazio', cast(array() AS ARRAY<INT>)),
 ('nulo', cast(NULL AS ARRAY<INT>))
AS t(caso, elementos)
""")
# TODO: construir comum e externo usando explode e explode_outer.
raise NotImplementedError("TODO 4: comparar semânticas de expansão.")

# COMMAND ----------
assert comum.count() == 2
assert externo.count() == 4
display(externo)

# COMMAND ----------
# MAGIC %md
# MAGIC ## 5. Ingerir livros XML
# MAGIC Use read_files/xml, rowTag livro e schema `_id BIGINT, autor STRING,
# MAGIC titulo STRING`. Renomeie `_id` para livro_id, acrescente origem e instante
# MAGIC da ingestão, preserve rescued data e grave `m03_livros_xml`.

# COMMAND ----------
# TODO: criar livros e gravar como tabela Delta.
raise NotImplementedError("TODO 5: transformar elementos livro em linhas.")

# COMMAND ----------
assert livros.count() == 2
assert livros.select("livro_id").distinct().count() == livros.count()
display(livros)

# COMMAND ----------
# MAGIC %md
# MAGIC ## Entrega
# MAGIC Explique por que base64 não protege um segredo; compare os tipos retornados
# MAGIC nas três extrações; explique qual tabela usar para contar eventos e qual usar
# MAGIC para contar itens. Desafio: trocar rowTag livro por livros e inspecionar a
# MAGIC estrutura, sem substituir a tabela final do exercício.
