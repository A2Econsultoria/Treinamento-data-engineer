CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_bronze}`.m05_clientes_brutos
COMMENT 'Eventos NEW, UPDATE e DELETE do cadastro de clientes'
TBLPROPERTIES ('quality' = 'bronze', 'pipelines.reset.allowed' = 'false')
AS SELECT *, _metadata.file_name AS arquivo_origem,
          current_timestamp() AS ingerido_em
FROM STREAM read_files('${entrada}/clientes', format => 'json',
  schema => 'cliente_id LONG, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING');

CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m05_clientes_eventos
(
  CONSTRAINT chave_obrigatoria EXPECT (cliente_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT sequencia_obrigatoria EXPECT (sequencia IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT operacao_conhecida EXPECT (operacao IN ('NEW', 'UPDATE', 'DELETE')) ON VIOLATION DROP ROW,
  CONSTRAINT cadastro_completo EXPECT (
    operacao = 'DELETE' OR (nome IS NOT NULL AND cidade IS NOT NULL AND uf IS NOT NULL)
  ),
  CONSTRAINT email_formato_basico EXPECT (
    operacao = 'DELETE' OR (email IS NOT NULL AND email LIKE '%_@_%._%')
  ) ON VIOLATION DROP ROW
)
COMMENT 'Eventos preparados: chave e sequência válidas; delete pode ter atributos nulos'
AS SELECT cliente_id, nome, email, cidade, upper(uf) AS uf,
          upper(operacao) AS operacao,
          try_cast(`timestamp` AS TIMESTAMP) AS sequencia
FROM STREAM `${catalogo}`.`${schema_bronze}`.m05_clientes_brutos;

CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m05_clientes_atuais
COMMENT 'Estado atual de cada cliente, SCD Type 1';

CREATE FLOW m05_manter_clientes_atuais AS AUTO CDC INTO `${catalogo}`.`${schema_prata}`.m05_clientes_atuais
FROM STREAM `${catalogo}`.`${schema_prata}`.m05_clientes_eventos
KEYS (cliente_id)
APPLY AS DELETE WHEN operacao = 'DELETE'
SEQUENCE BY sequencia
COLUMNS * EXCEPT (operacao, sequencia)
STORED AS SCD TYPE 1;

CREATE OR REFRESH STREAMING TABLE `${catalogo}`.`${schema_prata}`.m05_clientes_historico
COMMENT 'Versões de clientes com intervalos de validade, SCD Type 2';

CREATE FLOW m05_manter_clientes_historico AS AUTO CDC INTO `${catalogo}`.`${schema_prata}`.m05_clientes_historico
FROM STREAM `${catalogo}`.`${schema_prata}`.m05_clientes_eventos
KEYS (cliente_id)
APPLY AS DELETE WHEN operacao = 'DELETE'
SEQUENCE BY sequencia
COLUMNS * EXCEPT (operacao, sequencia)
STORED AS SCD TYPE 2
-- O contrato de saída contém apenas a chave e nome/email/cidade/uf.
-- Esta forma evita diferenças de parser na lista explícita de atributos.
TRACK HISTORY ON * EXCEPT (cliente_id);

-- Leitura batch em MV: a origem SCD1 pode sofrer update/delete.
CREATE OR REFRESH MATERIALIZED VIEW `${catalogo}`.`${schema_ouro}`.m05_clientes_por_uf
AS SELECT uf, count(*) AS clientes_atuais
FROM `${catalogo}`.`${schema_prata}`.m05_clientes_atuais GROUP BY uf;
