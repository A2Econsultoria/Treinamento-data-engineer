# Avaliar e operar a solução

## Rubrica prática

| Critério | Pontos | Evidência |
|---|---:|---|
| Ingestão reproduzível e incremental |20| Primeira execução, lote novo e repetição sem novos efeitos |
| Tipos, qualidade e rejeições |20| Regras explícitas e contagem reconciliada |
| CDC e granularidade dos joins |20| Cliente atualizado/excluído corretamente; receita sem multiplicação |
| Ouro e testes de integração |15| Indicadores conciliados com a prata |
| Job, observabilidade e recuperação |15| DAG, execução com falha e repair explicado |
| Organização, documentação e Git |10| Instruções reproduzíveis e histórico de revisão |

Sugestão de conclusão: ao menos80 pontos e nenhum erro crítico de duplicação ou perda silenciosa de dados. O quiz é uma autoavaliação complementar; acertar alternativas não substitui demonstrar o projeto.

## Contagens e invariantes

Depois dos dois lotes, os JSONs somam120 pedidos e227 eventos de status. Há95 eventos de entrega e12 de cancelamento nos dados sintéticos. O cadastro atual tem10 pessoas, embora a bronze CDC contenha14 eventos. Isso é esperado: eventos e entidades têm granularidades diferentes.

Invariantes úteis: `COUNT(*) = COUNT(DISTINCT pedido_id)` na prata; nenhuma data convertida nula; nenhum total negativo; canais válidos; soma da receita ouro igual à soma prata; cada cliente ativo com no máximo uma linha no estado atual. Registros órfãos após exclusão de cadastro exigem regra explícita: no exemplo, LEFT JOIN preserva pedidos e mantém atributos ausentes.

Um join de pedidos com todos os status pode ter mais linhas que pedidos. Para calcular o último estado, use uma ordenação por data do evento e um desempate determinístico. Para contar entregas/cancelamentos, filtre o estado relevante e deduplique a chave adequada. Não use `COUNT(flag_booleana)` esperando contar somente os valores verdadeiros.

## Roteiro de falha

1. Altere uma cópia de uma tarefa para referenciar uma coluna inexistente.
2. Execute e identifique a primeira tarefa que falhou e quais downstream foram bloqueadas.
3. Corrija a definição persistente; se usar override em repair, registre que o override não altera necessariamente a configuração futura.
4. Repare a execução e reconcilie novamente contagens/receita.
5. Documente qual erro merecia retry automático e qual exigia correção de código.

Não reduza retenções para simular problemas e não execute limpeza em fontes de outras pessoas. Use os schemas criados com seu prefixo.

## Revisão de produção

Explique quem executa o Job (`Run as`), de onde vem o código versionado, quais dados cada ambiente acessa e como os testes bloqueiam uma promoção incorreta. Compare continuous delivery com continuous deployment. A primeira mantém uma decisão de promoção para produção; a segunda automatiza essa promoção depois das verificações definidas.

SCD1 atualiza o estado por chave; SCD2 preserva versões. Checkpoints acompanham progresso de streaming; eles não são um cadastro mestre e não substituem regras de deduplicação. Full refresh pode apagar estado e reler a origem; depende da disponibilidade da fonte. Views comuns não armazenam o resultado; MVs o mantêm e seu mecanismo de atualização depende da consulta e do ambiente. Esses conceitos devem aparecer na apresentação com exemplos concretos.

## Dossiê de entrega

Entregue README de execução, parâmetros, fontes, DAG próprio em Mermaid, contratos, testes, duas execuções com lotes diferentes e uma reexecução sem novidade. Acrescente o diagnóstico da falha provocada e decisões ainda pendentes. Nunca inclua tokens, arquivos de credenciais ou dados pessoais reais no repositório.
