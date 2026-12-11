# Databricks notebook source
# MAGIC %md
# MAGIC # Integração JDBC real com PostgreSQL de teste
# MAGIC Requer rede do compute até o banco, driver PostgreSQL e secrets preparados.
# MAGIC Não use localhost do laptop como endereço do banco no Databricks.

# COMMAND ----------
# MAGIC %run ../../../../../notebooks/00_configurar

# COMMAND ----------
dbutils.widgets.text("jdbc_url", "", "JDBC URL sem senha")
dbutils.widgets.text("secret_scope", "", "Scope autorizado")
dbutils.widgets.text("consulta_origem", "(SELECT pedido_id, total FROM pedidos_teste) origem")
url = dbutils.widgets.get("jdbc_url")
scope = dbutils.widgets.get("secret_scope")
if not url.startswith("jdbc:postgresql:") or not scope:
    raise ValueError("Configure URL PostgreSQL de teste e scope. Não coloque senha na URL.")
usuario = dbutils.secrets.get(scope=scope, key="usuario_banco")
senha = dbutils.secrets.get(scope=scope, key="senha_banco")
df = (spark.read.format("jdbc").option("url", url)
      .option("dbtable", dbutils.widgets.get("consulta_origem"))
      .option("driver", "org.postgresql.Driver")
      .option("user", usuario).option("password", senha)
      .option("fetchsize", "1000").load())
# Esta ação é uma extração. Para comparar com a origem, use a mesma fotografia/recorte.
destino = f"{qi(my_catalog)}.{qi(schema_labs)}.m11_jdbc"
df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(destino)
print({"linhas_destino": spark.table(destino).count(), "destino": destino})
# Não imprimir df/options/url/credenciais. Registre contagem e soma obtidas na mesma fotografia de origem.
