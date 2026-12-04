# Jobs, tarefas, compute e DAG

O pipeline de pedidos precisa respeitar uma ordem: não é possível publicar indicadores de uma tabela que ainda não existe. Lakeflow Jobs representa essa ordem e acompanha cada execução. O job é a definição do processo; a task é uma unidade de trabalho; o run é uma execução concreta dessa definição.

Um DAG possui vértices e arestas direcionadas, sem ciclos. Uma tarefa depende de resultados anteriores; um loop de negócio usa uma task For Each, sem criar uma aresta que volte para o início do DAG.

~~~mermaid
flowchart LR
    A[Conferir arquivos] --> B[Preparar pedidos]
    B --> C[Resumo por canal]
    B --> D[Verificar unicidade]
    C --> E[Validar publicação]
    D --> E
~~~

Sequência atende etapas bronze → prata → ouro. Fan-out distribui uma entrada entre tarefas independentes, como resumo e verificação. Funil reúne resultados antes da publicação. Paralelismo exige independência real: duas tarefas sobrescrevendo a mesma tabela produzem uma disputa mesmo que o desenho permita executá-las juntas.

## O tipo de task deve corresponder ao trabalho

| Tipo | Entrada principal | Uso no varejo |
|---|---|---|
| Notebook | Caminho Workspace ou Git e parâmetros | Preparar e validar pedidos |
| Python script/wheel | Arquivo ou pacote, argumentos e bibliotecas | Código modular versionado |
| SQL query/file | SQL e warehouse | Indicadores operacionais |
| Pipeline | Identificador do pipeline | Atualizar streaming tables e materialized views |
| Dashboard | Dashboard publicado e warehouse | Atualizar consumo analítico |
| Run Job | Identificador de outro job | Reutilizar publicação de indicadores |
| If/Else / For Each | Condição ou array e task interna | Controle do processo |
| dbt / JAR / Spark Submit | Projeto ou artefato correspondente | Integrar aplicações existentes |

As opções variam: não escolha cluster de notebook para uma task SQL que pede warehouse. Bibliotecas, timeout, retries, notificações e parâmetros também dependem do tipo. A UI oferece uma visão do DAG; API, CLI, SDK e bundles representam a mesma intenção como configuração.

## Escolher compute

All-purpose serve à exploração e ao desenvolvimento colaborativo. Job compute acompanha o ciclo de vida do job e permite isolamento. Serverless reduz configuração de infraestrutura, respeitando as capacidades disponíveis no workspace. SQL warehouse executa workloads SQL e BI. Compare duração, inicialização, concorrência e custo observado; não use um desconto fixo como regra de dimensionamento.

Tarefas compatíveis podem compartilhar job compute para reduzir inicializações. Isso não compartilha automaticamente variáveis Python ou views temporárias entre notebooks: grave resultados duráveis e passe pequenas informações por parâmetros/task values. Para serverless, compare Standard e Performance Optimized conforme a urgência. Performance Optimized troca economia potencial por início mais rápido; meça o resultado no seu caso.

## Exercício de desenho

A loja precisa preparar pedidos, validar chaves e produzir relatórios por canal. Desenhe duas tarefas paralelas após a preparação e um funil de validação final. Para cada aresta, escreva qual resultado durável é necessário. Se não conseguir explicar uma dependência, reavalie sua necessidade.

**Verificação:** resumo e validação de unicidade podem ser paralelos; ambos devem aguardar a preparação. A publicação final precisa dos resultados esperados, não apenas de um atraso arbitrário.
