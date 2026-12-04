# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 05 — Investigar qualidade e aplicar mudanças
# MAGIC Primeiro prepare a fonte isolada; depois crie/execute a pipeline no editor.
# MAGIC Use os arquivos de `../pipelines/sql` ou a variante `../pipelines/python`.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
import json

print(json.dumps({"catalogo": my_catalog, "schema_bronze": schema_bronze,
                  "schema_prata": schema_prata, "schema_ouro": schema_ouro,
                  "entrada": volume_path}, ensure_ascii=False, indent=2))

pedidos_teste = [
    {"pedido_id": 9001, "cliente_id": 1, "data_pedido": "2026-01-20T10:00:00Z", "total": 50.0, "canal": "SITE"},
    {"pedido_id": 9002, "cliente_id": 2, "data_pedido": "2026-01-20T11:00:00Z", "total": 80.0, "canal": "TELEFONE"},
    {"pedido_id": 9003, "cliente_id": 3, "data_pedido": "2026-01-20T12:00:00Z", "total": -10.0, "canal": "APP"},
    {"pedido_id": 9004, "cliente_id": 4, "data_pedido": "data-desconhecida", "total": 40.0, "canal": "SITE"},
    {"pedido_id": None, "cliente_id": 5, "data_pedido": "2026-01-20T13:00:00Z", "total": 20.0, "canal": "APP"},
]
pasta_teste = f"{volume_path}/qualidade_m05/pedidos"
dbutils.fs.mkdirs(pasta_teste)
arquivo_teste = f"{pasta_teste}/00.json"
existentes = {item.name for item in dbutils.fs.ls(pasta_teste)}
if "00.json" not in existentes:
    dbutils.fs.put(arquivo_teste, "\n".join(json.dumps(p, ensure_ascii=False) for p in pedidos_teste), overwrite=False)
else:
    print("Fonte didática já existe; preservada para não alterar um arquivo processado.")
display(spark.read.schema("pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING").json(pasta_teste))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Prever antes de executar
# MAGIC Para cada um dos cinco registros, anote: aceito, aviso, descarte ou falha.
# MAGIC Leia as regras em `pipelines/sql/01-qualidade.sql` e revise sua previsão.
# MAGIC Crie uma pipeline Triggered/Serverless com os cinco valores acima no campo Configuration / Configuração.
# MAGIC Inclua somente `pipelines/sql/**` ou somente `pipelines/python/**`, deste módulo.
# MAGIC Não inclua `pipelines/falha`: é outra demonstração, deliberadamente inválida.
# MAGIC Execute dry run e atualização normal. Continue neste notebook após terminar.

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Conferir qualidade
# MAGIC Escreva consultas para mostrar 5 brutos, 2 aceitos, 3 em quarentena e seus motivos.
# MAGIC Mostre qual registro aceito viola a regra de canal. Uma linha rejeitada não é
# MAGIC automaticamente guardada pelo DROP ROW; encontre no código como a quarentena foi criada.

# COMMAND ----------
consulta_quarentena = ""  # TODO: SELECT com catálogo e schema reais.
if consulta_quarentena.strip():
    display(spark.sql(consulta_quarentena))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Conferir cadastro
# MAGIC Conte clientes brutos, atuais e históricos. Se apenas `00.json` estiver na fonte,
# MAGIC espere 10 em cada tabela. Se o lote 01 já existir, use as contagens finais abaixo.
# MAGIC Antes de continuar, preveja o efeito de duas alterações, uma exclusão e uma inclusão.

# COMMAND ----------
display(dbutils.fs.ls(f"{volume_path}/clientes"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 4. Publicar mudanças e atualizar a pipeline
# MAGIC A célula copia o arquivo; execute uma atualização normal no editor em seguida.

# COMMAND ----------
copiar_lote(1, grupos=["clientes"])

# COMMAND ----------
# MAGIC %md
# MAGIC ## 5. Provar o resultado
# MAGIC Após a atualização: 14 eventos, 10 clientes atuais, 13 versões históricas e 10 ativas.
# MAGIC Consulte IDs 2, 5, 8 e 11; explique por que ID 8 desaparece de SCD1 e permanece encerrado em SCD2.
# MAGIC Reexecute sem arquivos novos e confirme que as contagens se mantêm.
# MAGIC Compare com `solucoes/01-qualidade-cdc.py` após tentar suas consultas.

# COMMAND ----------
consulta_historico = ""  # TODO: mostrar cliente_id, cidade, __START_AT e __END_AT.
if consulta_historico.strip():
    display(spark.sql(consulta_historico))

# COMMAND ----------
# MAGIC %md
# MAGIC ## Desafio: medir e explicar uma falha
# MAGIC Opcionalmente publique o log como `<catalogo>.<schema_bronze>.m05_eventos`.
# MAGIC Em OUTRA pipeline, inclua somente `pipelines/falha/**` com os mesmos parâmetros.
# MAGIC Sua atualização deve falhar pela constraint `id_critico`.
# MAGIC Explique como corrigir o produtor e qual política de retomada adotaria.
# MAGIC Não é necessário remover regras para fazer o exercício principal passar.
