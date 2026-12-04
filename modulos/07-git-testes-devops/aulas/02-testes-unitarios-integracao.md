# Testes unitários e integração

Um teste é uma pergunta verificável sobre o contrato. "O notebook rodou" responde pouco: ele pode ter escrito schema errado, perdido registros ou calculado um indicador incorreto.

A pirâmide prioriza muitos testes pequenos, alguns testes de integração e poucos fluxos completos. Testes rápidos fornecem retorno durante a edição; integração confirma conexões entre leitura, transformação, catálogo e orquestração.

## Unidade

tests/unit testa a regra escalar sem Spark. tests/spark cria pequenos DataFrames e usa assertDataFrameEqual e assertSchemaEqual. A fixture de sessão em conftest.py compartilha Spark entre testes; ela encerra apenas a sessão local que criou e preserva uma sessão ativa fornecida pelo ambiente.

~~~python
from pyspark.testing.utils import assertDataFrameEqual, assertSchemaEqual
assertSchemaEqual(atual.schema, esperado.schema)
assertDataFrameEqual(atual, esperado)
~~~

A comparação padrão de DataFrames não exige ordem de linhas. Se a ordem é requisito, ordene por chave e configure a comparação apropriada. Schema inclui tipos e nomes; diferenças de nullable podem ser ignoradas pelo helper conforme a versão. Para nullable como requisito, teste explicitamente a propriedade. Não compare listas coletadas sem ordenar quando a ordem não é garantida.

Cubra limites, valores desconhecidos, nulos e casos vazios. Declare schema para dados com nulos: inferência pode falhar numa coluna inteiramente nula. Para dinheiro, defina escala e tolerância de comparação; não aceite uma tolerância maior que o erro relevante.

pytest descobre funções test_* e classes apropriadas. A configuração pytest.ini define pythonpath=src e os diretórios padrão. Uma asserção deve falhar quando você introduz um erro plausível. Repetir a mesma expressão da implementação no resultado esperado mascara regressões.

## Integração declarativa

src/pipeline.py declara bronze, prata e ouro. As expectations rejeitam qualidade inválida. Em dev/stage, materialized views de teste comparam a contagem produzida com linhas_esperadas. Em prod, o exemplo mantém contratos de qualidade e não fixa contagem de um conjunto que pode crescer.

Essas views retornam uma linha de métricas; expect_or_fail nessa linha faz a atualização falhar quando o contrato não é cumprido. Expectations de linhas na bronze não detectam sozinhas um arquivo inteiro ausente. É por isso que a contagem integrada é um teste separado.

O dataset sintético tem 100 pedidos em 00 e mais 20 em 01. Defina linhas_esperadas=100 ou 120 conforme os arquivos presentes. Execute em um destino de teste novo ou avalie checkpoints/estado antes de interpretar o resultado.

## Integração com Jobs

A sequência unitários → pipeline → verificar resultado só avança após sucesso. O job de teste deve falhar quando pytest retorna código diferente de zero. Não transforme erro em print seguido de sucesso.

A verificação final compara quantidade e receita da prata com o agregado ouro. Conciliação evita aprovar um agregado vazio. Falha no teste exige examinar dados, regra e ambiente; não altere o esperado apenas para deixar o teste verde.

Fonte: [guia de testes PySpark](https://spark.apache.org/docs/latest/api/python/getting_started/testing_pyspark.html).
