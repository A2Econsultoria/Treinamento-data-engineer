-- Referência fixa: esta aula usa apenas o cadastro inicial, não aplica CDC.
CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_prata}`.m04_clientes_referencia
AS SELECT cliente_id, nome, cidade, uf
FROM read_files('${entrada}/clientes/00.json', format => 'json',
  schema => 'cliente_id LONG, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING');

-- Só o lado dos pedidos é streaming. LEFT JOIN preserva pedidos sem cadastro.
CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m04_pedidos_enriquecidos
AS SELECT p.*, c.nome, c.cidade, c.uf
FROM STREAM `${catalogo}`.`${schema_prata}`.m04_pedidos p
LEFT JOIN `${catalogo}`.`${schema_prata}`.m04_clientes_referencia c
ON p.cliente_id = c.cliente_id;
