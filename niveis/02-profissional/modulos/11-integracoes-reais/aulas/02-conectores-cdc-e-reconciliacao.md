# Conectores gerenciados, CDC e reconciliação

## Objetivo

Separar a facilidade de provisionamento da responsabilidade por demonstrar que os dados chegaram corretamente.

Um conector gerenciado reduz código operacional, mas ainda depende da configuração da origem: permissões, logs de mudanças, retenção, tipo de autenticação, rede e tabelas selecionadas. Em CDC de banco, snapshot inicial e fluxo de alterações precisam se conectar sem lacunas. Uma carga batch por JDBC não vira CDC apenas por ser agendada.

```mermaid
flowchart LR
    A[Banco: snapshot e log] --> B[Gateway ou mecanismo do conector]
    B --> C[Área de staging governada]
    C --> D[Tabelas ingeridas]
    D --> E[Conciliação e consumo]
```

A arquitetura concreta muda conforme a origem e o recurso. Alguns cenários exigem compute/rede que não existem na Free Edition. Use uma conexão de teste autorizada; documente o mecanismo real adotado e não marque o cenário como executado apenas por concluir uma configuração na interface.

## Reconciliação

Compare contagem, chaves, valores e janela temporal no mesmo recorte. Somar receitas de uma fotografia de origem com outra fotografia de destino pode produzir uma diferença legítima causada por alterações concorrentes. Combine um snapshot ou limite de atualização e registre o instante da observação.

Teste pelo menos uma inclusão, atualização e exclusão. Verifique exclusões físicas, soft deletes e tombstones conforme o contrato. O atraso deve ser medido do evento até o destino, distinguindo atraso da origem, extração, processamento e publicação.

Para uma API, confirme se o cursor significa “tudo até este ponto” e por quanto tempo é válido. Para um banco, confirme retenção de logs e o que acontece quando o consumidor fica offline além dela. Recomeçar um snapshot pode exigir plano próprio de reconstrução.

## Ingerir, federar ou compartilhar

Federação consulta a origem sem uma cópia gerenciada igual à da ingestão; a disponibilidade, rede e carga da origem passam a afetar a consulta. Sharing entrega acesso governado a dados compartilhados, com capacidades que dependem do formato e do destinatário. Nenhum dos dois elimina a necessidade de contrato, controle de acesso e observabilidade.

## Laboratório externo orientado

Escolha banco ou SaaS de teste. Registre inventário, permissões, limites, frequência e custo previsto. Implemente a conexão, faça as três mudanças e capture os resultados. Simule indisponibilidade breve e uma alteração de schema; descreva se houve retomada, resgate ou falha. Remova a conexão de laboratório e suas credenciais ao terminar.

A solução local deste módulo valida paginação/repetição e reconciliação. O notebook JDBC fornece um caminho executável para uma origem real; o roteiro do conector gerenciado exige uma conta externa e é entregue como exercício de integração com evidências.

**Armadilha:** comparar apenas contagens. Uma atualização de preço ou substituição de um registro pode manter a mesma quantidade de linhas.

Referências: [conectores](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/), [federação](https://docs.databricks.com/aws/en/query-federation/) e [OpenSharing](https://docs.databricks.com/aws/en/delta-sharing/).
