# Databricks notebook source
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
tabela = f"{qi(my_catalog)}.{qi(schema_labs)}.m02_funcionarios"
spark.sql(f"""CREATE OR REPLACE TABLE {tabela} AS
SELECT * FROM VALUES (1,'Pessoa Um','Analista'),(2,'Pessoa Dois','Engenheiro'),
(3,'Pessoa Três','Analista'),(4,'Pessoa Quatro','Cientista')
AS t(funcionario_id,nome,cargo)""")
versao_inicial = spark.sql(f"DESCRIBE HISTORY {tabela}").first()["version"]
spark.sql(f"INSERT INTO {tabela} VALUES (5,'Pessoa Cinco','Engenheiro'),(6,'Pessoa Seis','Analista')")
spark.sql(f"UPDATE {tabela} SET cargo='Engenheiro Sênior' WHERE funcionario_id=5")
spark.sql(f"DELETE FROM {tabela} WHERE funcionario_id=6")
versao_modificada = spark.sql(f"DESCRIBE HISTORY {tabela}").first()["version"]
assert spark.table(tabela).count() == 5
assert spark.sql(f"SELECT * FROM {tabela} VERSION AS OF {versao_inicial}").count() == 4
assert spark.table(tabela).filter("funcionario_id=5 AND cargo='Engenheiro Sênior'").count() == 1
display(spark.sql(f"DESCRIBE HISTORY {tabela}"))

# COMMAND ----------
# Recuperação somente da tabela criada neste exercício.
spark.sql(f"RESTORE TABLE {tabela} TO VERSION AS OF {versao_inicial}")
assert spark.table(tabela).count() == 4
spark.sql(f"RESTORE TABLE {tabela} TO VERSION AS OF {versao_modificada}")
assert spark.table(tabela).count() == 5
print("RESTORE criou novas versões; o histórico intermediário foi preservado.")
