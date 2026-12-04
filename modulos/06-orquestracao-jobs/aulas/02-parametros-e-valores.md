# Parâmetros, widgets e task values

Um notebook reutilizável recebe contexto. O caminho de entrada, catálogo e nome do ambiente não devem ficar escondidos em células copiadas manualmente.

| Mecanismo | Momento de definição | Exemplo |
|---|---|---|
| Parâmetro do job | Antes do run; pode ser sobrescrito ao iniciá-lo | ambiente=dev |
| Parâmetro da task | Configuração daquela task | canal=SITE |
| Widget | Interface de leitura no notebook | dbutils.widgets.get("canal") |
| Task value | Resultado pequeno calculado durante execução | quantidade de pedidos |
| Referência dinâmica | Resolvida pelo Jobs no contexto do run | {{job.run_id}} |

Um parâmetro de job com a mesma chave prevalece sobre o parâmetro da task. Portanto, defina catalogo/ambiente no job, mas não defina canal no job quando cada iteração precisa passar um canal diferente.

~~~python
# Dentro de um notebook de task:
canal = dbutils.widgets.get("canal")

# Depois de calcular um resultado:
dbutils.jobs.taskValues.set(key="quantidade", value=120)
dbutils.jobs.taskValues.set(key="canais", value=["SITE", "APP", "LOJA"])
~~~

Na configuração downstream, use {{tasks.preparar.values.quantidade}} ou {{tasks.preparar.values.canais}}. O Jobs substitui a referência em campos de configuração. Essa expressão não é uma variável Python: no notebook, receba o valor como parâmetro ou use dbutils.jobs.taskValues.get(taskKey="preparar", key="quantidade") em contexto de job.

Referências úteis: {{job.run_id}}, {{task.name}}, {{job.parameters.ambiente}}. Evite compor nomes de tabelas com entrada livre: o exercício limita canais a SITE, APP e LOJA. Task values transportam métricas e caminhos, não grandes DataFrames; os dados completos pertencem a tabelas/volumes.

## O setup comum e os parâmetros do job

Os notebooks deste curso executam ../../../notebooks/00_configurar. Ele define my_catalog, prefixo, schema_bronze, schema_prata, schema_ouro, schema_labs e volume_path. Na UI, confirme que todas as tasks usam o mesmo catálogo e prefixo. Se você adicionou parâmetros ao setup comum em outro ponto do curso, mantenha os valores coerentes.

No notebook tarefas/03_resumo_canal.py, o widget canal é criado apenas quando ausente. Isso mantém o valor injetado pelo job e permite uma execução manual com SITE. Um default é conveniência de desenvolvimento; em produção, parâmetros obrigatórios devem falhar cedo se ausentes.

## Diagnosticar parâmetros

1. Registre valores não sensíveis no início do run.
2. Compare parâmetros do job e da task quando o valor parecer ignorado.
3. Confira o task_key exato: ele pode ser diferente do título do notebook.
4. Verifique se a task produtora realmente executou antes da consumidora.
5. Confirme a representação: widgets retornam strings, inclusive "true" e números.

Uma flag lida por widget deve ser convertida explicitamente: valor.strip().lower() == "true". A string "false" é verdadeira em bool("false"), o que causa decisões incorretas.

Fonte: [referências dinâmicas](https://docs.databricks.com/aws/en/jobs/dynamic-value-references).
