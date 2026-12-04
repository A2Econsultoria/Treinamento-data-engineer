# Run-if, If/Else e For Each

Run-if verifica o estado de execução upstream. If/Else avalia um valor de negócio. For Each repete uma task para entradas diferentes. Esses mecanismos resolvem problemas distintos.

| Run-if | Intenção |
|---|---|
| All succeeded | Todas as dependências necessárias tiveram sucesso |
| At least one succeeded | Ao menos um caminho terminou com sucesso |
| None failed | Nenhuma dependência falhou; permite caminhos excluídos |
| All done | Esperar finalização, mesmo com falhas |
| At least one failed / All failed | Tratamento de falha |

Confira também tarefas excluídas e canceladas na execução. Não use All done para publicar dados sem validar sua qualidade.

## Um gate baseado na entrada

A task preparar registra quantidade e canais. Adicione a condição {{tasks.preparar.values.quantidade}} > 0. O ramo true executa o resumo; o false pode terminar sem publicação. Operadores incluem ==, !=, >, >=, < e <=. Observe tipos e representação dos operandos; a UI não executa Python arbitrário.

~~~mermaid
flowchart LR
    A[Preparar e publicar métricas] --> B{quantidade > 0}
    B -->|true| C[For Each canal]
    B -->|false| D[Registrar ausência de dados]
    C --> E[Validar resumo]
~~~

O exemplo de duplicação da leitura original pode ser generalizado: detectar duplicatas → deduplicar somente no ramo true → transformar depois. A task de transformação depende do ramo false e da deduplicação, com None failed. Ela aguarda o caminho efetivamente executado sem exigir sucesso de um ramo excluído.

## Iteração

Configure Inputs com {{tasks.preparar.values.canais}} e crie a nested task resumo_canal. Passe o parâmetro canal={{input}}. Um array de objetos permitiria usar {{input.canal}}. A concorrência padrão é 1; aumente somente se as iterações forem independentes e o compute comportar a carga.

Cada iteração grava a tabela do canal recebido, como jobs_resumo_site ou jobs_resumo_app. Os dados compartilhados contêm SITE e APP; LOJA é um valor adicional permitido pelo contrato, mas não gera uma iteração se estiver ausente. Isso evita sobrescrita concorrente no mesmo destino. A task seguinte depende do container For Each, não diretamente da task interna. Não aninhe outro For Each dentro dele.

Condições não substituem integridade dos dados. O gate de quantidade não verifica duplicatas, totais negativos ou ausência de um canal esperado. A validação final deve conferir aquilo que a publicação promete.

**Desafio:** suponha que uma iteração falhe. O resumo das demais pode existir; a publicação final com All succeeded deve aguardar a recuperação, preservando o contrato do conjunto.

Fonte: [For Each](https://docs.databricks.com/aws/en/jobs/tasks/for-each).
