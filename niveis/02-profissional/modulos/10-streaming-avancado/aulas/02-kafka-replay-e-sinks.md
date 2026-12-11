# Kafka, replay e sinks idempotentes

## Objetivo

Planejar a leitura de um broker, controlar retomada e tornar uma escrita por microbatch segura para repetição.

Kafka organiza registros por tópico, partição e offset. Um offset não é a chave de negócio da compra. A retenção do broker define por quanto tempo um replay será possível. Antes de implantar, dimensione partições, volume, latência, autenticação, TLS, conectividade e evolução do payload.

```python
fonte = (spark.readStream.format('kafka')
         .option('kafka.bootstrap.servers', servidores)
         .option('subscribe', topico)
         .option('startingOffsets', 'earliest').load())
```

Na primeira execução, `startingOffsets` define o ponto inicial. Uma consulta retomada com checkpoint usa o progresso registrado. Trocar essa opção não é um mecanismo universal de voltar ao começo. Para um replay independente, crie uma consulta/checkpoint próprios e um destino controlado, conservando a origem e o estado de produção.

Os bytes de `value` precisam ser decodificados e interpretados com schema explícito. Preserve tópico, partição, offset e timestamp para investigação. Não use segredos em strings de notebooks versionados: leia-os de um mecanismo autorizado. O exemplo externo inclui parâmetros, mas só executa quando você configurar broker e credenciais; o laboratório principal usa arquivos para isolar a semântica do engine.

## foreachBatch

`foreachBatch` permite executar lógica batch para cada microbatch, inclusive MERGE. A função pode ser chamada novamente depois de uma falha; ela não oferece, sozinha, uma garantia de exactly-once para qualquer destino. Faça a escrita idempotente com chave e sequência, ou registre uma identificação de lote no mecanismo transacional do sink.

No laboratório, cada evento é imutável e tem ID único. A função elimina IDs repetidos no microbatch e insere apenas os ainda ausentes no destino. Se o domínio permitir correções, apenas ignorar matches perderia a atualização: compare sequência e defina tratamento de empates conflitantes, como no módulo de CDC.

## Quando falhar e quando repetir

Erro transitório de rede pode merecer retry com limite e backoff. Payload incompatível exige contrato, quarentena e correção; repetir indefinidamente aumenta atraso e custo. `failOnDataLoss=false` não recupera offsets já removidos: pode permitir continuidade com perda e precisa de uma decisão de negócio documentada.

Kafka pode ser autogerenciado ou um serviço compatível. Event Hubs e Kinesis têm caminhos e particularidades próprios; não trate todos como o mesmo conector. A escolha também depende de cloud, edição e compute.

**Desafio externo:** leia um tópico de teste, gere repetição de uma chave e interrompa/reinicie a consulta. Entregue offsets, checkpoint, contagem única, atraso e o comportamento de uma falha. Não aponte o laboratório para um tópico de produção.

Referências: [Kafka](https://docs.databricks.com/aws/en/connect/streaming/kafka) e [foreachBatch](https://docs.databricks.com/aws/en/structured-streaming/foreach).
