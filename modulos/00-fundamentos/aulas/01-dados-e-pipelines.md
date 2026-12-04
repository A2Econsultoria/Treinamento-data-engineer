# Dados, arquivos e pipelines

## Objetivo

Explicar de onde vem um dado, qual pergunta ele permite responder e quais etapas o tornam confiável.

Uma loja registra pedidos no aplicativo e no site. O time comercial quer saber quanto vendeu por dia. Os dados do sistema operacional não são, necessariamente, o melhor lugar para executar essa análise: podem estar distribuídos, mudar durante a consulta e conter formatos diferentes. A engenharia de dados prepara um caminho repetível entre essas fontes e quem precisa consumir a informação.

Uma **pipeline** é uma sequência de processamento com entradas, regras e saídas conhecidas. O engenheiro define contratos, trata mudanças, verifica qualidade, organiza acesso e acompanha falhas. Um notebook que funciona uma vez é um começo; para virar uma pipeline confiável, também precisa funcionar quando chegam novos arquivos ou quando uma execução precisa ser repetida.

## Arquivo, tabela e registro

Um arquivo CSV contém texto separado por delimitadores; o número `100` pode chegar como caracteres, sem qualquer garantia de tipo. JSON representa objetos, listas, valores e campos opcionais. Parquet organiza dados por colunas e armazena informações de schema. O formato afeta leitura e armazenamento, mas não define sozinho a qualidade dos dados.

Uma tabela organiza registros segundo um schema. O schema descreve nomes e tipos, como `pedido_id BIGINT`, `data_pedido TIMESTAMP` e `total DECIMAL(12,2)`. Cada linha precisa ter uma granularidade clara. Em `pedidos`, uma linha representa um pedido; em `itens_pedido`, representa um item. Somar o total de um pedido depois de juntá-lo aos seus cinco itens pode multiplicar o valor por cinco.

Uma chave identifica um registro. `pedido_id` é uma chave candidata dos pedidos. `cliente_id` aparece em vários pedidos e permite relacioná-los ao cadastro de clientes. Uma coluna chamada `id` não se torna única por causa do nome: é preciso verificar duplicações e definir a regra de negócio.

## ETL, ELT e camadas

ETL significa extrair, transformar e carregar. ELT carrega os dados antes das transformações principais. A arquitetura Medallion organiza esse refinamento: bronze guarda o recebido; prata aplica limpeza, tipos e regras; ouro atende uma pergunta de negócio. Guardar a origem ajuda a refazer uma transformação corrigida sem pedir os dados novamente.

```mermaid
flowchart LR
    A[Arquivos da loja] --> B[Bronze: recebido]
    B --> C[Prata: validado]
    C --> D[Ouro: vendas por dia]
    D --> E[Analista e painel]
```

## Batch, incremental e streaming

Batch processa um conjunto delimitado, como um arquivo diário. Incremental processa apenas mudanças ainda não consumidas. Streaming descreve o processamento contínuo de uma sequência de dados; também pode ser executado em atualizações delimitadas. Uma pipeline incremental não precisa ficar ligada o tempo todo.

Idempotência significa poder repetir uma operação sem produzir um efeito adicional indevido. Se a ingestão lembra que leu `00.json`, a repetição pode ignorá-lo. Isso não garante que dois arquivos diferentes não contenham o mesmo pedido: acompanhar arquivos e deduplicar entidades são problemas diferentes.

## Exercício

Escreva o contrato de uma fonte de pedidos: formato, granularidade, chave, tipos, frequência e regra para valores ausentes. Depois responda: o que deve acontecer se o mesmo pedido chegar duas vezes? E se chegar com um valor corrigido? Compare suas respostas com os módulos de ingestão e CDC quando chegar a eles.

**Armadilha comum:** começar escolhendo uma ferramenta sem definir a pergunta, a granularidade e o significado de uma atualização.
