-- Fonte declarativa: incluir somente pipelines/sql/** na pipeline do módulo 04.
-- Os cinco parâmetros são definidos nas configurações da pipeline, não neste arquivo.
CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_bronze}`.m04_pedidos
COMMENT 'Pedidos recebidos; uma linha por registro de origem'
TBLPROPERTIES ('quality' = 'bronze', 'pipelines.reset.allowed' = 'false')
AS SELECT *, current_timestamp() AS ingerido_em,
          _metadata.file_name AS arquivo_origem
FROM STREAM read_files('${entrada}/pedidos', format => 'json',
  schema => 'pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING');

CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m04_pedidos
COMMENT 'Novos pedidos com data e valor tipados'
TBLPROPERTIES ('quality' = 'silver')
AS SELECT pedido_id, cliente_id,
          try_cast(data_pedido AS TIMESTAMP) AS instante_pedido,
          CAST(total AS DECIMAL(12,2)) AS total, upper(canal) AS canal
FROM STREAM `${catalogo}`.`${schema_bronze}`.m04_pedidos;

-- A view temporária organiza a lógica e não é publicada no catálogo.
CREATE TEMPORARY VIEW m04_pedidos_analise AS
SELECT pedido_id, date(instante_pedido) AS dia, total
FROM `${catalogo}`.`${schema_prata}`.m04_pedidos;

CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_ouro}`.m04_vendas_dia
COMMENT 'Quantidade e faturamento por dia do pedido'
TBLPROPERTIES ('quality' = 'gold')
AS SELECT dia, count(*) AS quantidade, sum(total) AS faturamento
FROM m04_pedidos_analise GROUP BY dia;

-- Esta view publica uma consulta sem armazenar outra cópia dos resultados.
CREATE VIEW `${catalogo}`.`${schema_ouro}`.m04_vendas_dia_consulta AS
SELECT dia, quantidade, faturamento
FROM `${catalogo}`.`${schema_ouro}`.m04_vendas_dia;
