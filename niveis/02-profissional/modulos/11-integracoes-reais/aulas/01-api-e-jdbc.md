# API s paginadas e extração JDBC

## Objetivo

Implementar uma extração que termine corretamente, não perca páginas e não sobrecarregue a origem.

Uma API pode devolver apenas parte dos registros. O próximo cursor pode ser um identificador opaco, e não um número de página. Persista o resultado de uma página antes de avançar o checkpoint da extração. Se houver falha depois da escrita e antes do checkpoint, a página poderá ser repetida; a bronze deve conservar uma identidade de entrega e o tratamento deve ser idempotente.

No laboratório local, um transporte determinístico em memória representa duas páginas. Você testa os mesmos requisitos de paginação sem depender de uma conta externa: cursor repetido deve falhar, limite de páginas evita um loop e a conciliação verifica as chaves recebidas. A extensão HTTP executa uma requisição real para um endpoint de teste fornecido por você.

## Tratar limites e autenticação

Configure timeout, tamanho máximo de resposta, retry limitado para falhas transitórias e tratamento de 429/503. Respeite `Retry-After` dentro de um limite aceitável. Não registre cabeçalhos Authorization, senha ou corpo que contenha dados pessoais. Ao seguir paginação, preserve o host autorizado; não envie um token a uma URL arbitrária recebida em `next`.

Uma extração completa precisa conhecer o contrato de consistência: os dados podem mudar entre páginas? Há snapshot, cursor estável ou filtro por instante de atualização? Sem essa informação, “li todas as páginas” não prova que a fotografia é consistente.

## JDBC

JDBC lê uma fonte de banco com driver, URL, credenciais e rede compatíveis. O endereço `localhost` do laptop não é o banco visto pelo compute Databricks. Configure uma origem de teste acessível pelo ambiente de execução e privilégios mínimos de leitura.

```python
leitura = (spark.read.format('jdbc')
  .option('url', jdbc_url).option('dbtable', '(SELECT id, total FROM pedidos) origem')
  .option('user', usuario).option('password', senha)
  .option('driver', 'org.postgresql.Driver').load())
```

Se usar leitura particionada, escolha uma coluna de distribuição e limite `numPartitions` segundo a capacidade do banco. `lowerBound` e `upperBound` orientam o particionamento, não substituem o filtro de negócio da consulta. Não abra centenas de conexões somente porque o Spark consegue.

**Entrega:** contagem de origem/destino na mesma população, chaves distintas, intervalo extraído, checkpoint de origem e justificativa de retry/conexões. Execute o notebook JDBC adicional apenas depois de configurar seus widgets e segredos; uma simulação local não conta como evidência dessa conexão.

Referências: [JDBC no Spark](https://spark.apache.org/docs/latest/sql-data-sources-jdbc.html), [segredos](https://docs.databricks.com/aws/en/security/secrets/) e [Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/).
