# Quiz — Fundamentos de engenharia de dados

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Uma linha da tabela de itens representa um item de pedido. O total do pedido se repete em cada item. Como calcular receita?

- **A.** Consolidar na granularidade de pedido antes de somar o total.
- **B.** Somar total diretamente em todas as linhas de itens.
- **C.** Contar as colunas da tabela.
- **D.** Somar somente os IDs dos clientes.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Somar um total repetido por item multiplica a receita. Defina a granularidade e mantenha uma ocorrência do valor por pedido.

[Revisar o conteúdo](aulas/01-dados-e-pipelines.md)

</details>

## 2. Um processo ignora arquivos já lidos. Dois arquivos distintos contêm o mesmo pedido. O que essa garantia permite concluir?

- **A.** Todo pedido será automaticamente único.
- **B.** Há controle por arquivo, mas ainda pode existir duplicação de pedidos.
- **C.** Os arquivos não podem ter nomes diferentes.
- **D.** A tabela sempre terá uma linha por cliente.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Idempotência por arquivo e unicidade de uma entidade são contratos diferentes. A chave de negócio também precisa ser validada.

[Revisar o conteúdo](aulas/01-dados-e-pipelines.md)

</details>

## 3. Qual expressão encontra totais ausentes em SQL?

- **A.** total = NULL
- **B.** total == None
- **C.** total IS NULL
- **D.** total = 0

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

NULL é ausência e deve ser testado com IS NULL. Zero é um valor conhecido, com outro significado.

[Revisar o conteúdo](aulas/02-sql-essencial.md)

</details>

## 4. Há quatro linhas e uma delas tem total NULL. Qual par de resultados corresponde a COUNT(*) e COUNT(total)?

- **A.** 3 e4.
- **B.** 4 e4.
- **C.** 3 e3.
- **D.** 4 e3.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

COUNT(*) conta linhas; COUNT(total) ignora os valores nulos da coluna.

[Revisar o conteúdo](aulas/02-sql-essencial.md)

</details>

## 5. Um LEFT JOIN de pedidos com clientes retorna mais linhas que pedidos. Qual hipótese deve ser investigada primeiro?

- **A.** Há mais de uma linha de cadastro para alguma chave cliente_id.
- **B.** LEFT JOIN sempre remove registros.
- **C.** SQL converte todo total em zero.
- **D.** O catálogo mudou o nome do arquivo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Uma chave repetida no lado cadastro pode multiplicar cada pedido correspondente. Verifique cardinalidade antes da agregação.

[Revisar o conteúdo](aulas/02-sql-essencial.md)

</details>

## 6. Qual prática torna uma função Python de cálculo mais fácil de testar?

- **A.** Buscar credenciais dentro da função.
- **B.** Receber entradas explícitas e devolver o resultado sem gravar tabelas.
- **C.** Ler produção e enviar email a cada chamada.
- **D.** Substituir return por print em todos os casos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Uma função com entradas e saídas claras permite testar casos pequenos sem efeitos externos. print não substitui o valor retornado.

[Revisar o conteúdo](aulas/03-python-essencial.md)

</details>

## 7. Uma função apenas executa print(10), sem return. O que ela devolve?

- **A.** 10 em qualquer situação.
- **B.** Uma tabela Spark.
- **C.** None.
- **D.** A string return.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Sem return explícito, a função devolve None. Exibir uma mensagem e devolver um resultado são operações distintas.

[Revisar o conteúdo](aulas/03-python-essencial.md)

</details>

## 8. Qual chamada normalmente exige que o Spark execute o plano?

- **A.** df.select("total")
- **B.** df.filter("total > 0")
- **C.** df.withColumnRenamed("a", "b")
- **D.** df.count()

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

count é uma ação. As outras chamadas constroem transformações que serão executadas quando uma ação exigir o resultado.

[Revisar o conteúdo](aulas/04-pyspark-essencial.md)

</details>

## 9. Por que evitar toPandas() diretamente em uma tabela muito grande?

- **A.** Ele pode transferir os dados para a memória do driver.
- **B.** Ele cria automaticamente um cluster maior.
- **C.** Ele valida todas as regras de negócio.
- **D.** Ele converte todo dado em JSON sem memória.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

toPandas exige acomodar o resultado localmente. Agregue ou limite de maneira consciente antes de usar uma visualização local.

[Revisar o conteúdo](aulas/04-pyspark-essencial.md)

</details>

## 10. Uma função Python devolve F.upper(F.col(nome)). Isso basta para classificá-la como UDF Python?

- **A.** Sim, toda função escrita em Python é uma UDF Spark.
- **B.** Não; ela pode ser apenas um helper que devolve uma expressão Spark nativa.
- **C.** Sim, desde que seu nome comece com map.
- **D.** Não, porque DataFrames só aceitam SQL.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Funções Python podem montar expressões Column nativas. Uma UDF tem um mecanismo específico de registro/execução.

[Revisar o conteúdo](aulas/04-pyspark-essencial.md)

</details>
