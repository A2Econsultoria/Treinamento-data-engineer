# SQL essencial

## Objetivo

Consultar linhas, tratar ausências, agregar resultados e combinar fontes sem alterar sua granularidade por acidente.

SQL descreve o resultado desejado. Para praticar, crie uma view temporária na sessão do notebook:

```sql
CREATE OR REPLACE TEMP VIEW exemplo_pedidos AS
SELECT * FROM VALUES
  (1, 10, 'APP', 100.0),
  (2, 20, 'SITE', 50.0),
  (3, 10, 'APP', 75.0),
  (4, 30, 'SITE', NULL)
AS t(pedido_id, cliente_id, canal, total);
```

`SELECT` escolhe colunas e expressões; `FROM` indica a origem; `WHERE` filtra linhas; `ORDER BY` ordena a apresentação. Use `LIMIT` para explorar, lembrando que sem uma ordenação estável as linhas retornadas não são uma amostra reproduzível.

```sql
SELECT pedido_id, total, total * 0.10 AS desconto
FROM exemplo_pedidos
WHERE canal = 'APP' AND total >= 80
ORDER BY pedido_id;
```

O resultado contém o pedido1, com desconto10. Multiplicar uma coluna cria uma expressão; o dado original não foi atualizado.

## NULL e tipos

`NULL` representa ausência ou desconhecimento. Use `IS NULL`, pois `total = NULL` não testa ausência. `SUM` e `AVG` ignoram valores nulos; `COUNT(*)` conta linhas e `COUNT(total)` conta apenas valores não nulos. Neste exemplo são4 e3. Não substitua toda ausência por zero: total desconhecido e pedido gratuito têm significados diferentes.

`CAST(total AS DECIMAL(12,2))` converte um tipo. `try_cast` devolve nulo quando uma conversão compatível falha; assim você pode separar registros inválidos. Escolha uma regra explícita para esses nulos, em vez de escondê-los.

## Agregações

```sql
SELECT canal, COUNT(*) AS pedidos, SUM(total) AS receita
FROM exemplo_pedidos
GROUP BY canal
HAVING SUM(total) > 60
ORDER BY receita DESC;
```

`GROUP BY` muda a granularidade para uma linha por canal. `WHERE` filtra as linhas antes de agregar; `HAVING` filtra os grupos. O APP soma175; SITE soma50. A cláusula `HAVING` deixa apenas APP.

## Joins e cardinalidade

```sql
CREATE OR REPLACE TEMP VIEW exemplo_clientes AS
SELECT * FROM VALUES (10, 'Ana'), (20, 'Beto') AS t(cliente_id, nome);

SELECT p.pedido_id, c.nome, p.total
FROM exemplo_pedidos p
LEFT JOIN exemplo_clientes c ON p.cliente_id = c.cliente_id;
```

`LEFT JOIN` preserva os quatro pedidos, incluindo o cliente30 sem cadastro correspondente. `INNER JOIN` retornaria três. Se o cadastro tiver duas linhas para o cliente10, os pedidos desse cliente aparecerão duas vezes. Antes de somar, verifique se o lado que deveria ser único realmente é único.

## Datas e janelas

Use `to_date` e `to_timestamp` para interpretar dados e defina o fuso de negócio. A data da venda e o instante da ingestão são campos diferentes. Uma janela como `ROW_NUMBER() OVER (PARTITION BY cliente_id ORDER BY data_pedido DESC, pedido_id DESC)` numera as linhas dentro de cada cliente sem agregá-las. É útil para selecionar o pedido mais recente; o segundo campo resolve empates.

## Pratique

Consulte pedidos sem total, conte clientes distintos e compare `COUNT(*)` com `COUNT(total)`. Calcule a receita por cliente, faça o join e explique por que a quantidade de linhas mudou ou permaneceu igual. A resposta correta inclui o significado do resultado, além da consulta.

Referência: [SQL no Databricks](https://docs.databricks.com/aws/en/sql/language-manual/).
