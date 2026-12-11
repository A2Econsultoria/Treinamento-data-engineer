"""Trecho para notebook Databricks; configure as variáveis e secrets antes de usar.

Não é executado pela CI. Requer broker de teste, TLS, SASL e rede compatíveis.
"""
def ler_kafka(spark, dbutils, servidores, topico, scope):
    usuario = dbutils.secrets.get(scope=scope, key="kafka_usuario")
    senha = dbutils.secrets.get(scope=scope, key="kafka_senha")
    # Exemplo SASL/PLAIN sobre TLS; use o mecanismo exigido pelo broker.
    def escapar(v):
        return v.replace("\\", "\\\\").replace('"', '\\"')
    jaas = ('org.apache.kafka.common.security.plain.PlainLoginModule required '
            f'username="{escapar(usuario)}" password="{escapar(senha)}";')
    return (spark.readStream.format("kafka")
            .option("kafka.bootstrap.servers", servidores).option("subscribe", topico)
            .option("kafka.security.protocol", "SASL_SSL")
            .option("kafka.sasl.mechanism", "PLAIN").option("kafka.sasl.jaas.config", jaas)
            .option("startingOffsets", "earliest").option("failOnDataLoss", "true").load())
