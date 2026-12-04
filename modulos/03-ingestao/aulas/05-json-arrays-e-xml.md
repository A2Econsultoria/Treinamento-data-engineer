# Aula 05 — JSON, arrays, VARIANT e XML

## Objetivos

- Decodificar campos base64 sem confundir codificação e criptografia.
- Extrair dados de STRING JSON, STRUCT e VARIANT.
- Preservar o significado de arrays ao transformá-los em linhas.
- Ingerir XML escolhendo corretamente a unidade de registro.

## Duas camadas no mesmo evento

Os arquivos de `eventos` simulam uma exportação de mensagens. Cada linha tem `key`, `value` e `timestamp`. `key` e `value` estão em base64; após decodificar `value`, encontramos um JSON com `user_id`, `event_type`, `event_timestamp` e `items`.

O timestamp externo pertence ao envelope da mensagem; o interno pertence ao evento descrito pela aplicação. Não os intercambie só porque ambos representam instantes. Guarde os nomes de maneira que o consumidor saiba o significado.

```python
from pyspark.sql import functions as F

envelope = (spark.read
    .schema("key STRING, value STRING, timestamp STRING")
    .json(f"{volume_path}/eventos/00.json"))

decodificado = envelope.select(
    F.unbase64("key").cast("string").alias("chave"),
    F.col("timestamp").alias("timestamp_envelope"),
    F.unbase64("value").cast("string").alias("conteudo_json"),
)
display(decodificado)
```

Base64 transforma bytes em uma representação textual. `unbase64` devolve BINARY; o cast para STRING interpreta esses bytes como texto. Essa codificação não é proteção para informação sensível e não valida se o conteúdo decodificado é um JSON adequado.

## Três representações, três contratos

| Representação | Como consultar | Quando ajuda | Cuidado |
|---|---|---|---|
| STRING JSON | `conteudo_json:user_id` | Exploração rápida e preservação textual | Tipos e parsing ficam para a consulta |
| STRUCT | `evento.user_id` | Campos e tipos estáveis para consumidores | Campos não previstos exigem política de evolução |
| VARIANT | `evento:user_id::STRING` | Estruturas variáveis e semiestruturadas | Extraia tipos escalares para operações que os exigem |

Uma arquitetura pode manter JSON bruto na Bronze e projetar campos tipados para a Prata. Isso evita obrigar cada consumidor a reinterpretar o mesmo documento. Não declare que uma representação é sempre melhor: avalie estabilidade do contrato, consultas, tipos e custo de evolução.

### STRING: extrair rapidamente

```sql
SELECT conteudo_json:user_id AS usuario_texto,
       conteudo_json:event_type AS tipo_texto,
       conteudo_json:items AS itens_texto
FROM eventos_decodificados;
```

Os campos extraídos de STRING JSON continuam sendo texto. Para calcular ou comparar, converta para o tipo apropriado e trate valores inválidos. Esse caminho é adequado para exploração; os consumidores recorrentes merecem um contrato mais claro.

### STRUCT: aplicar um schema

```sql
SELECT from_json(
  conteudo_json,
  'STRUCT<user_id: STRING, event_type: STRING, event_timestamp: STRING,
          items: ARRAY<STRUCT<item_id: STRING, quantity: BIGINT, price: DOUBLE>>>'
) AS evento
FROM eventos_decodificados;
```

O nome `price` pertence ao contrato sintético do evento. Em um sistema real, documente também a moeda e a precisão; um número isolado não informa se ele representa reais, dólares ou outra unidade.

Para explorar um exemplo literal, `schema_of_json('{"user_id":"u1","items":[]}')` deriva uma descrição DDL. Um array vazio não demonstra os campos de seus elementos; escolha amostras representativas e revise o resultado. Não confunda um schema inferido de uma amostra com a aprovação de um contrato inteiro. Consulte [schema_of_json](https://docs.databricks.com/aws/en/sql/language-manual/functions/schema_of_json) e [from_json](https://docs.databricks.com/aws/en/sql/language-manual/functions/from_json).

### VARIANT: manter uma estrutura flexível

```sql
WITH documentos AS (
  SELECT parse_json(conteudo_json) AS evento
  FROM eventos_decodificados
)
SELECT evento:user_id::STRING AS usuario,
       evento:event_type::STRING AS tipo,
       evento:items AS itens
FROM documentos;
```

VARIANT está disponível em ambientes compatíveis, incluindo Databricks Runtime 15.4 ou superior. Campos são sensíveis a maiúsculas/minúsculas; para agrupar por usuário, extraia um STRING em vez de tentar agrupar a estrutura inteira. A [referência de consulta VARIANT](https://docs.databricks.com/aws/en/semi-structured/variant) apresenta funções e limitações. O lab usa uma transformação compatível sem depender de uma antiga classificação de preview.

## Arrays mudam a granularidade

Um evento com três itens vira três linhas ao explodir seu array. O identificador do evento passa a se repetir. Se você somar uma métrica do envelope depois dessa expansão, poderá multiplicá-la por três.

```mermaid
flowchart LR
    A[Evento E1 com 2 itens] --> B[Uma linha por evento]
    B --> C[Explosão do array]
    C --> D[Linha E1 item A]
    C --> E[Linha E1 item B]
```

`explode` não produz elementos para um array nulo ou vazio. `explode_outer` preserva uma linha com elemento nulo nesses casos. A escolha depende da pergunta: “quais itens foram comprados?” e “quais eventos chegaram, mesmo sem itens?” têm granularidades diferentes. Veja [explode_outer](https://docs.databricks.com/aws/en/sql/language-manual/functions/explode_outer).

No exemplo Python, a intenção fica explícita:

```python
tipado = decodificado.withColumn("evento", F.from_json("conteudo_json", schema_evento))
itens = tipado.select(
    "chave",
    F.col("evento.user_id").alias("usuario"),
    F.explode_outer("evento.items").alias("item"),
)
display(itens.select("chave", "usuario", "item.*"))
```

O laboratório define `schema_evento` e inclui uma comparação independente com arrays de dois elementos, vazio e nulo, para tornar o efeito observável mesmo se o lote de eventos mudar.

## XML: escolha o que conta como uma linha

No arquivo `livros.xml`, o elemento raiz agrupa elementos `livro`. O atributo `id` aparece como `_id` no schema do leitor. Com `rowTag => 'livro'`, cada livro vira uma linha. Escolher a tag do contêiner pode produzir uma linha aninhada em vez de várias linhas tabulares.

```python
livros = spark.sql(f"""
  SELECT _id AS livro_id, autor, titulo,
         _metadata.file_name AS arquivo_origem
  FROM read_files(
    '{volume_path}/xml/livros.xml', format => 'xml',
    rowTag => 'livro',
    schema => '_id BIGINT, autor STRING, titulo STRING',
    rescuedDataColumn => '_rescued_data'
  )
""")
display(livros)
```

O `rowTag` é parte do contrato de ingestão, assim como delimitador no CSV. Um schema explícito ajuda a perceber um campo incompatível e o resgate preserva o desvio. A leitura XML por `read_files` está na [referência de formatos](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_files#xml-options).

## Armadilha: o documento bruto ser válido não garante os tipos internos

Um JSON com `"quantity":"muitos"` é um documento válido, mas não atende ao campo BIGINT. Sua validação precisa considerar tanto a estrutura quanto os tipos e regras. Outro erro comum é concluir que a decodificação base64 já fez esse trabalho; ela apenas recuperou os bytes.

No [laboratório 04](../laboratorios/04_json_e_xml.py), compare o mesmo `user_id` pelos três caminhos, inspecione o timestamp externo e o do evento, conte linhas antes/depois de expandir itens e explique qual tabela deve sustentar uma métrica por evento. Depois ingira os livros e demonstre a relação entre `rowTag` e quantidade de linhas.
