# Databricks notebook source
# MAGIC %md
# MAGIC # Tabela fictícia com row filter e máscara
# MAGIC Execute no Databricks. Recursos m15_* ficam no schema de laboratório.
# MAGIC Confira as aulas e registre resultados reais; este arquivo não foi executado na nuvem pela CI.

# COMMAND ----------
# MAGIC %run ../../../../../notebooks/00_configurar

# COMMAND ----------

# As funções/tabela são exclusivas deste lab. Não são feitos GRANTs automáticos.
tabela=f'{qi(my_catalog)}.{qi(schema_labs)}.m15_clientes'
mascara=f'{qi(my_catalog)}.{qi(schema_labs)}.m15_mascara'
filtro=f'{qi(my_catalog)}.{qi(schema_labs)}.m15_filtro'
dbutils.widgets.text('grupo_autorizado','grupo_laboratorio_dados')
grupo=dbutils.widgets.get('grupo_autorizado').replace("'","''")
# Recriamos apenas os dados fictícios do laboratório e reaplicamos as políticas explicitamente.
spark.sql(f"""CREATE OR REPLACE TABLE {tabela} AS SELECT * FROM VALUES
(1,'a@example.invalid','PE'),(2,'b@example.invalid','PR'),(3,'c@example.invalid','AM')
AS t(cliente_id,email,uf)""")
spark.sql(f"CREATE OR REPLACE FUNCTION {mascara}(v STRING) RETURN '***'")
spark.sql(f"CREATE OR REPLACE FUNCTION {filtro}(regiao STRING) RETURN is_account_group_member('{grupo}') OR regiao='PE'")
spark.sql(f'ALTER TABLE {tabela} ALTER COLUMN email SET MASK {mascara}')
spark.sql(f'ALTER TABLE {tabela} SET ROW FILTER {filtro} ON (uf)')
identidade = spark.sql(f"SELECT current_user() AS usuario, is_account_group_member('{grupo}') AS autorizado")
autorizado = identidade.first().autorizado
display(identidade)
display(spark.table(tabela))
assert spark.table(tabela).where("email <> '***' OR email IS NULL").count()==0
esperado = 3 if autorizado else 1
assert spark.table(tabela).count() == esperado, 'O filtro deve corresponder à associação efetiva ao grupo.'
if not autorizado:
    assert spark.table(tabela).where("uf <> 'PE' OR uf IS NULL").count() == 0
display(spark.sql(f'SHOW GRANTS ON TABLE {tabela}'))
print('Teste real com segunda identidade ainda necessário. Grupo inexistente não concede privilégio.')
