-- Requer a fonte isolada criada pelo notebook do laboratório 05.
CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_bronze}`.m05_pedidos_brutos
COMMENT 'Cinco pedidos didáticos para observar políticas de qualidade'
TBLPROPERTIES ('quality' = 'bronze', 'pipelines.reset.allowed' = 'false')
AS SELECT *, _metadata.file_name AS arquivo_origem,
          current_timestamp() AS ingerido_em
FROM STREAM read_files('${entrada}/qualidade_m05/pedidos', format => 'json',
  schema => 'pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING');

CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m05_pedidos_validos
(
  CONSTRAINT pedido_com_id EXPECT (pedido_id IS NOT NULL) ON VIOLATION DROP ROW,
  CONSTRAINT data_interpretavel EXPECT (instante_pedido IS NOT NULL) ON VIOLATION DROP ROW,
  CONSTRAINT total_nao_negativo EXPECT (total IS NOT NULL AND total >= 0) ON VIOLATION DROP ROW,
  CONSTRAINT canal_conhecido EXPECT (canal IN ('SITE', 'APP'))
)
AS SELECT pedido_id, cliente_id,
          try_cast(data_pedido AS TIMESTAMP) AS instante_pedido,
          CAST(total AS DECIMAL(12,2)) AS total, upper(canal) AS canal
FROM STREAM `${catalogo}`.`${schema_bronze}`.m05_pedidos_brutos;

-- O predicado reproduz somente regras de DROP, não a regra de aviso.
CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_prata}`.m05_pedidos_quarentena
AS SELECT *, concat_ws('; ',
    CASE WHEN pedido_id IS NULL THEN 'ID ausente' END,
    CASE WHEN try_cast(data_pedido AS TIMESTAMP) IS NULL THEN 'Data invalida' END,
    CASE WHEN total IS NULL OR total < 0 THEN 'Total invalido' END
  ) AS motivo
FROM `${catalogo}`.`${schema_bronze}`.m05_pedidos_brutos
WHERE pedido_id IS NULL OR try_cast(data_pedido AS TIMESTAMP) IS NULL
   OR total IS NULL OR total < 0;

CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_ouro}`.m05_aceitos_por_canal
AS SELECT canal, count(*) AS quantidade, sum(total) AS valor
FROM `${catalogo}`.`${schema_prata}`.m05_pedidos_validos GROUP BY canal;
