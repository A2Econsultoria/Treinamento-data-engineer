CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_bronze}`.m04_status
COMMENT 'Eventos de status, sem reduzir a uma linha por pedido'
TBLPROPERTIES ('quality' = 'bronze', 'pipelines.reset.allowed' = 'false')
AS SELECT *, _metadata.file_name AS arquivo_origem
FROM STREAM read_files('${entrada}/status', format => 'json',
  schema => 'pedido_id LONG, status STRING, data_status STRING');

CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m04_status
AS SELECT pedido_id, upper(status) AS status,
          try_cast(data_status AS TIMESTAMP) AS instante_status
FROM STREAM `${catalogo}`.`${schema_bronze}`.m04_status;

-- Sem STREAM: o resultado representa o join dos conjuntos atuais.
CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_ouro}`.m04_pedidos_status
AS SELECT p.pedido_id, p.cliente_id, p.instante_pedido, p.total,
          s.status, s.instante_status,
          timestampdiff(HOUR, p.instante_pedido, s.instante_status) AS horas_ate_status
FROM `${catalogo}`.`${schema_prata}`.m04_pedidos p
INNER JOIN `${catalogo}`.`${schema_prata}`.m04_status s
ON p.pedido_id = s.pedido_id;

CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_ouro}`.m04_entregas_dia
AS SELECT date(instante_status) AS dia_entrega,
          count(*) AS eventos_entrega, avg(horas_ate_status) AS media_horas
FROM `${catalogo}`.`${schema_ouro}`.m04_pedidos_status
WHERE status = 'ENTREGUE'
GROUP BY date(instante_status);
