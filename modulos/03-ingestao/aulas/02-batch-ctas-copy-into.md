# Aula 02 — Batch com CTAS e COPY INTO

## Objetivos

- Inspecionar arquivos antes de criar uma tabela.
- Criar uma tabela Delta por CTAS e `read_files`.
- Explicar o controle incremental e a evolução de schema em COPY INTO.
- Verificar uma reexecução com evidências.

## Da pasta para a tabela

Uma pasta é uma unidade de armazenamento, não um contrato tabular. Antes da ingestão, confirme extensão, separador, cabeçalho, codificação, campos e quantidade de arquivos. Arquivos com a extensão correta ainda podem conter outro formato ou valores incompatíveis.

No notebook configurado, liste a entrada e leia uma amostra. A função `read_files` permite opções nomeadas; a leitura pode usar schema explícito em vez de inferir tipos. Sua referência descreve os [formatos e opções](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_files).

```python
display(spark.sql(f"LIST '{volume_path}/pedidos'"))
display(spark.sql(f"""
  SELECT * FROM read_files(
    '{volume_path}/pedidos/00.json',
    format => 'json',
    schema => 'pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING'
  ) LIMIT 20
"""))
```

O `LIMIT` limita as linhas devolvidas para exploração. Ele não transforma a consulta em uma validação de todos os arquivos e não garante que o schema inferido cubra cada caso. Para o contrato estável do exercício, escrevemos os tipos.

## CTAS: criar e preencher

CTAS significa `CREATE TABLE AS SELECT`. Sua consulta define as linhas e as colunas iniciais. Use `USING DELTA` para tornar explícito o formato escolhido. Os nomes abaixo são montados com variáveis da configuração; cada parte do identificador recebe crases.

```python
tabela = f"`{my_catalog}`.`{schema_labs}`.`m03_pedidos_ctas`"
spark.sql(f"""
  CREATE OR REPLACE TABLE {tabela} USING DELTA AS
  SELECT pedido_id, cliente_id, data_pedido, total, canal,
         _metadata.file_name AS arquivo_origem,
         current_timestamp() AS ingerido_em
  FROM read_files(
    '{volume_path}/pedidos/00.json', format => 'json',
    schema => 'pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING'
  )
""")
display(spark.sql(f"SELECT * FROM {tabela} ORDER BY pedido_id"))
```

`CREATE OR REPLACE` facilita repetir este exemplo: ele recompõe o destino a partir da consulta. Uma carga batch que apenas fizesse append não teria esse comportamento. Escolher substituição ou acréscimo faz parte da semântica da carga, e não do formato JSON.

Para uma carga completa recorrente, calcule o custo de reler todo o histórico e confirme se a origem representa um retrato completo. Recriar uma tabela a partir de um lote parcial pode remover registros válidos do retrato anterior.

## COPY INTO: acompanhar arquivos processados

COPY INTO carrega arquivos em uma tabela Delta existente e registra o que já processou. Repetir o comando sem novos arquivos não deve acrescentar dados. A referência também esclarece que um arquivo já carregado é ignorado mesmo que seu conteúdo tenha sido modificado. Prefira publicar arquivos novos e imutáveis, com nomes estáveis, em vez de editar entradas anteriores. Veja [COPY INTO](https://docs.databricks.com/aws/en/sql/language-manual/delta-copy-into).

```python
destino = f"`{my_catalog}`.`{schema_labs}`.`m03_pedidos_copy`"
spark.sql(f"""CREATE TABLE IF NOT EXISTS {destino} (
  pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING,
  total DOUBLE, canal STRING
) USING DELTA""")

resultado = spark.sql(f"""
  COPY INTO {destino}
  FROM '{volume_path}/pedidos'
  FILEFORMAT = JSON
""")
display(resultado)
```

No laboratório, a pasta de origem é exclusiva da execução, começa só com `00.json` e depois recebe `01.json`. Isso isola a demonstração de arquivos publicados anteriormente por outro módulo.

## Schema: falhar, evoluir ou resgatar?

Essas decisões respondem a problemas diferentes. Se uma origem passa a mandar a coluna `cupom`, a equipe pode aceitar uma mudança de estrutura. Se `total` contém `"R$ cem"`, aceitar uma coluna nova não transforma esse texto em um número válido.

`FORMAT_OPTIONS` controla a leitura da origem. `COPY_OPTIONS` controla aspectos da cópia. Para permitir acréscimos de colunas no destino, o exemplo abaixo habilita `mergeSchema` no COPY. Não o use como substituto da revisão do contrato.

```sql
COPY INTO catalogo.schema.destino
FROM '/Volumes/catalogo/schema/entrada/pedidos'
FILEFORMAT = JSON
COPY_OPTIONS ('mergeSchema' = 'true');
```

Uma política prática é aceitar apenas mudanças previamente combinadas e preservar os valores incompatíveis para investigação. Na aula 04 você verá resgate na leitura de CSV; o formato de destino continua sendo Delta.

## Verificação antes e depois

Uma verificação útil demonstra a propriedade esperada, sem depender de números decorados:

```python
antes = spark.table(destino).count()
spark.sql(f"COPY INTO {destino} FROM '{volume_path}/pedidos' FILEFORMAT = JSON")
depois = spark.table(destino).count()
assert depois == antes, "Sem arquivo novo, a cópia não deveria acrescentar linhas."
```

Além da contagem, consulte `DESCRIBE HISTORY` e os arquivos da pasta. O histórico registra operações, mas operações automáticas podem criar versões adicionais. Em um curso com múltiplos recursos, evite assumir que a terceira operação será sempre a versão 2.

Para comparar uma versão conhecida, use `VERSION AS OF`. Esse recurso depende da existência dos arquivos e logs necessários; não é uma estratégia ilimitada de backup.

## Armadilha: forçar uma releitura sem desenhar o destino

`force = true` manda reprocessar arquivos. Se o destino já contém seus registros, você pode criar duplicatas. A opção é útil em cenários controlados de reprocessamento; antes de usá-la, defina se vai substituir uma partição, recriar a tabela, reconciliar por chave ou escrever um novo resultado.

Outra armadilha é misturar na mesma pasta CSV com schemas ou delimitadores diferentes. O caminho deve selecionar um conjunto compatível com o contrato da leitura. Se as origens têm contratos diferentes, mantenha entradas e tabelas separadas até poder conciliá-las.

## Prática e reflexão

Faça o [laboratório 01](../laboratorios/01_batch_e_copy_into.py). Ao final, explique por que CTAS e COPY podem chegar à mesma contagem com significados operacionais diferentes. Em seguida, imagine que um pedido apareça em `00.json` e novamente em `01.json`: o controle de arquivos basta para produzir uma linha por pedido? A resposta depende da regra de negócio, que será retomada no MERGE.
