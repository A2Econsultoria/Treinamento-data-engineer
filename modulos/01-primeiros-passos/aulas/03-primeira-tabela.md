# Do arquivo à primeira tabela

## Objetivo

Ler um CSV com opções explícitas e criar uma tabela reproduzível com CTAS.

Antes de criar uma tabela, observe o arquivo. Nos dados deste curso, `csv/00.csv` contém dez pedidos com cabeçalho. A função `read_files` permite consultar arquivos sem primeiro criar uma tabela persistente.

```sql
SELECT pedido_id, cliente_id, data_pedido, total, canal
FROM read_files('/Volumes/SEU_CATALOGO/de_curso_bronze/entrada/csv/00.csv',
                format => 'csv', header => true, inferSchema => true);
```

Substitua o caminho ou execute o notebook parametrizado. `format` informa como interpretar o arquivo; `header` informa que a primeira linha contém nomes. Inferência é útil para exploração, mas um contrato explícito é preferível quando tipos precisam ser estáveis.

## CTAS

```sql
CREATE TABLE catalogo.schema.m01_pedidos AS
SELECT pedido_id, cliente_id, data_pedido, total, canal
FROM read_files('/Volumes/SEU_CATALOGO/de_curso_bronze/entrada/csv/00.csv',
                format => 'csv', header => true, inferSchema => true);
```

CTAS significa `CREATE TABLE AS SELECT`. Ele cria uma tabela e grava o resultado da consulta. Sem outro formato especificado, o padrão Databricks é Delta. `IF NOT EXISTS` evita erro quando o objeto já existe, mas também significa que uma reexecução pode deixar dados anteriores intactos. `CREATE OR REPLACE` substitui a definição/conteúdo conforme o comando e deve ser usado conscientemente.

A lista explícita de colunas evita carregar campos técnicos sem perceber. Ao ler arquivos, `_rescued_data` pode preservar valores que não se encaixam no schema. Não remova esse campo indiscriminadamente em uma ingestão real; a bronze normalmente mantém informação suficiente para investigar problemas. Neste primeiro exercício, o arquivo é limpo e o objetivo é comparar arquivo e tabela.

## Upload pela interface

Também é possível usar a interface de upload: selecione o CSV local, confira separador, cabeçalho e tipos, escolha catálogo/schema/nome e crie a tabela. Esse caminho atende exploração pontual. Registre o procedimento se ele precisar ser reproduzido; uma pipeline versionada normalmente usa código.

## Confirme o resultado

Consulte a tabela, conte linhas e descreva seu schema. Compare com o arquivo. Abra Catalog Explorer e veja a nova tabela no schema de laboratório. Você deve obter dez linhas neste exercício, independentemente de já ter enviado o lote01 para outra pasta, pois a consulta aponta especificamente para `00.csv`.

**Armadilha:** usar `SELECT *` e depois assumir que a quinta coluna sempre será `canal`. Colunas podem evoluir, e ordem não substitui um contrato por nome.

Referência: [read_files](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_files).
