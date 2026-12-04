# Código modular e contratos de transformação

Uma célula que lê arquivos, trata dados, grava tabelas e publica um relatório tem muitas razões para mudar. Separe entrada/saída da regra de transformação. Assim, uma mudança em "pedido alto" pode ser testada com poucas linhas, sem ler todo o volume.

~~~mermaid
flowchart LR
    A[Arquivos sintéticos] --> B[Leitura e schema]
    B --> C[Funções de transformação]
    C --> D[Tabelas devops]
    T[Testes com poucos registros] --> C
~~~

Neste projeto, as regras são:

| Total do pedido | Faixa |
|---|---|
| Ausente, NaN, infinito ou negativo | INVALIDO |
| 0 ≤ total < 100 | BAIXO |
| 100 ≤ total < 500 | MEDIO |
| total ≥ 500 | ALTO |

Canal conhecido é APP, SITE ou LOJA, após trim/uppercase; qualquer outro vira OUTRO. Classificar um valor desconhecido permite medir qualidade; não significa autorizá-lo na publicação. O pipeline aplica expectations para impedir canal OUTRO e faixa INVALIDO.

src/varejo_devops/regras.py implementa regras escalares. src/varejo_devops/transformacoes.py expressa a mesma regra com funções nativas de coluna. Os testes mantêm ambos alinhados. Não use uma Python UDF para simples when/otherwise: as expressões Spark preservam o plano de execução e evitam serialização desnecessária.

Uma função que recebe DataFrame deve retornar um novo DataFrame, sem salvar tabelas e sem depender de dbutils. Schema explícito protege contra inferência diferente entre lotes. Docstring descreve entradas, saídas, tratamento de nulos e limites. Nomes de coluna e tipos fazem parte do contrato, tanto quanto os valores.

## O que fica fora do helper

Leitura de volume, configuração de ambiente, credenciais e escrita ficam na camada de composição. Em pipeline declarativo, funções decoradas retornam DataFrames; não execute count, collect, saveAsTable ou ações externas dentro dessas definições.

A fonte src/pipeline.py usa as configurações catalogo, schema_bronze, schema_prata, schema_ouro e entrada. Nomes devops_* isolam seus resultados. A entrada é o caminho completo do diretório pedidos, não do diretório entrada inteiro.

## Refatorar sem perder comportamento

Antes de mover células, escreva exemplos de fronteira: 99,99; 100; 499,99; 500; nulo; negativo; infinito; canal com espaços. Extraia a função, rode o teste e compare o schema. Só depois conecte novamente à leitura e à escrita.

A regra escalar é útil como referência de domínio e em ferramentas locais. A transformação Spark atende a escala; ambas precisam da mesma decisão de negócio. Não considere equivalência demonstrada apenas porque os nomes das funções se parecem.
