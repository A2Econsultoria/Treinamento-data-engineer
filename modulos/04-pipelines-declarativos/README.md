# 04 — Pipelines declarativos: dos arquivos aos indicadores

Uma loja recebe novos pedidos todos os dias. Ler todo o histórico para acrescentar vinte pedidos custa cada vez mais. Neste módulo você transforma esse processo em uma pipeline que acompanha o que já foi processado e publica dados prontos para análise.

**Pré-requisitos:** módulos anteriores; conseguir executar `SELECT`, `JOIN`, `GROUP BY` e ler um DataFrame. **Tempo sugerido:** 4–6 horas, incluindo o laboratório. **Entrega:** pipeline de pedidos e status, com SQL ou Python, acompanhada de evidências de duas execuções.

Ao terminar, você conseguirá distinguir streaming table, materialized view e view; configurar uma pipeline; acompanhar seu grafo; comprovar ingestão incremental; enriquecer pedidos e operar a atualização com segurança.

## Roteiro

1. [Medallion e processamento incremental](aulas/01-medallion-incremental.md).
2. [Objetos, SQL e Python](aulas/02-objetos-sql-python.md).
3. [Editor, configuração e laboratório](aulas/03-editor-laboratorio.md).
4. [Joins e operação](aulas/04-joins-operacao.md).
5. Importe e execute o [laboratório](laboratorios/01-construir-pipeline.py); compare com a [solução](solucoes/01-construir-pipeline.py).
6. Responda ao [quiz com 10 questões](quiz.json).

## Arquivos que realmente executam a pipeline

Escolha **um** diretório de fontes: [`pipelines/sql`](pipelines/sql) ou [`pipelines/python`](pipelines/python). Os notebooks do laboratório preparam e verificam a prática; os arquivos dessas pastas são as definições que devem ser adicionadas à pipeline. Eles não executam `%run`.

| Opção | Prefixo das tabelas | Fonte incluída na pipeline |
|---|---|---|
| SQL, trilha principal | `m04_` | Somente `pipelines/sql/**` |
| Python, prática equivalente | `m04_py_` | Somente `pipelines/python/**` |

Não adicione a pasta inteira do módulo como fonte: ela também contém notebooks de exercício e solução. Cada definição precisa de um único proprietário; duas pipelines não devem tentar gerenciar a mesma tabela.

No notebook de solução, selecione `sql` ou `python` no widget `variante` antes de executar as verificações. Isso consulta os destinos correspondentes sem editar o código.

O laboratório imprime cinco valores: `catalogo`, `schema_bronze`, `schema_prata`, `schema_ouro` e `entrada`. Adicione-os no campo **Configuration / Configuração** da pipeline: os arquivos usam `${chave}` em SQL e `spark.conf.get` em Python. Use Serverless, catálogo padrão igual a `my_catalog`, schema padrão igual a `schema_bronze` e modo **Triggered**. O nome `prata` corresponde à camada *silver* e `ouro` à camada *gold*.

Os dados compartilhados contêm 100 pedidos em `00.json` e 20 em `01.json`. Com apenas o lote inicial, o fluxo de status tem 190 eventos; com os dois lotes, 227. As métricas da interface podem mostrar somente a atualização corrente; as consultas de validação mostram o conteúdo acumulado das tabelas.

## Critérios de conclusão

- O dry run resolve as dependências sem erros.
- Bronze e prata contêm 100 pedidos após o primeiro lote e 120 após o segundo.
- Reexecutar sem arquivos novos mantém a quantidade de pedidos.
- A soma da coluna de contagem diária na ouro coincide com a quantidade da prata.
- Você explica por que o join de status tem mais linhas que a tabela de pedidos.

As regras de qualidade e o cadastro de clientes com histórico serão tratados no [módulo 05](../05-qualidade-cdc/README.md). Aqui o objetivo é entender o fluxo e sua execução.

## Origem e atualização

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.

Os exemplos e diagramas deste módulo usam o projeto brasileiro do curso. Os nomes de menus podem variar entre workspaces; as referências oficiais em cada aula permitem conferir a interface e os recursos disponíveis. As fontes originais da Academy permanecem preservadas fora desta pasta.
