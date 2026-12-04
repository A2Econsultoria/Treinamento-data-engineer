-- DEMONSTRAÇÃO OPCIONAL: incluir SOMENTE este diretório em OUTRA pipeline.
-- O ID nulo da fixture deve fazer a atualização falhar. Não incluir no fluxo principal.
CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m05_falha_critica
(
  CONSTRAINT id_critico EXPECT (pedido_id IS NOT NULL) ON VIOLATION FAIL UPDATE
)
AS SELECT *
FROM STREAM read_files('${entrada}/qualidade_m05/pedidos', format => 'json',
  schema => 'pedido_id LONG, cliente_id LONG, data_pedido STRING, total DOUBLE, canal STRING');
