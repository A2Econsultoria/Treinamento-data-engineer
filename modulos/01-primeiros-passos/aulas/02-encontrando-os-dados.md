# Encontrando os dados

## Objetivo

Distinguir os objetos do Unity Catalog e navegar do arquivo de origem à tabela que o consome.

Unity Catalog oferece organização, descoberta, controle de acesso e linhagem. O namespace tem três níveis: `catalogo.schema.objeto`. Um schema pode conter tabelas, views, volumes e outros objetos; ele não é apenas uma pasta de arquivos.

```mermaid
flowchart TD
    C[Catálogo escolhido pelo aluno] --> B[de_curso_bronze]
    C --> P[de_curso_prata]
    C --> O[de_curso_ouro]
    C --> L[de_curso_labs]
    B --> V[Volume entrada]
    V --> F[pedidos/00.json]
    L --> T[Tabela m01_pedidos]
```

Uma tabela oferece linhas e colunas para consulta. Um volume governa arquivos acessados por um caminho como `/Volumes/catalogo/schema/volume/pasta/arquivo`. Uma view comum guarda uma consulta; uma materialized view mantém um resultado materializado. O formato Delta Lake e o serviço Unity Catalog resolvem problemas distintos: formato/transações e governança, respectivamente.

## Navegação prática

Abra Catalog Explorer, selecione o catálogo informado no setup e expanda os quatro schemas. Em `de_curso_bronze`, procure o volume `entrada` e suas pastas. O prefixo pode variar: use os nomes mostrados pelo notebook, não suponha que sempre serão os exemplos da aula.

```sql
SHOW CATALOGS;
SHOW SCHEMAS;
SHOW TABLES;
SHOW VOLUMES;
```

Os últimos comandos usam o contexto atual. Para listar outro schema, qualifique o nome. O notebook de laboratório faz isso com os parâmetros efetivos. `LIST '/Volumes/...'` lista arquivos, enquanto `SHOW TABLES` lista objetos de tabela/view. São inventários diferentes.

## Permissões e colaboração

Para acessar dados, o usuário pode precisar de permissões no catálogo, no schema e no objeto. Criar uma tabela não significa disponibilizá-la para todos. Use grupos e a menor permissão necessária em ambientes reais; os exercícios criam recursos no espaço do aluno.

Na página de uma tabela, inspecione schema, descrição, amostra, permissões e linhagem. A linhagem ajuda a responder quais fontes alimentam um indicador e quais consumidores podem ser afetados por uma mudança. Ela depende das operações rastreadas e pode levar algum tempo para aparecer.

**Armadilha:** confundir o nome de um catálogo com um caminho de volume. `catalogo.schema.tabela` é um identificador; `/Volumes/.../arquivo.json` é um caminho. Não passe um identificador onde a API exige caminho ou vice-versa.

**Desafio:** explique a um colega onde colocar um CSV e onde encontrar a tabela criada a partir dele. Inclua o nome do volume, o caminho do arquivo e o nome completo da tabela.

Referência: [Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/).
