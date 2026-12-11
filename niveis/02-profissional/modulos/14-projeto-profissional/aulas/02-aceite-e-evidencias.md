# Aceite profissional e apresentação técnica

## Objetivo

Avaliar a solução por evidências, incluindo suas limitações. Uma boa apresentação explica decisões e comportamentos de falha, não somente a arquitetura ideal.

## Rubrica

|Critério|Pontos|Evidência|
|---|---:|---|
|Contrato e reconciliação|25|120 chaves, receita decimal e rejeições explicadas|
|Incremento, repetição e CDC|25|Lotes, ordem lógica, exclusão e reexecução|
|Performance|15|Planos, hipóteses, métricas comparáveis e custo|
|Integração externa|15|Página/offset/snapshot, credencial governada e conciliação|
|Release e testes|20|Commit, target, validações, run e falha blo queada|

Sugestão:80 pontos, sem duplicação de chave nem perda silenciosa de dados. Se você só executou o ensaio local, marque os critérios de workspace/integração como pendentes. Não atribua pontos a uma conexão apenas desenhada.

## Perguntas da banca

Por que escolher uma ST, uma MV ou uma tarefa batch? Qual hipótese de ordenação permite aplicar CDC? Como o destino reage a uma repetição do microbatch? O que a watermark garante e o que ela não garante? Seu experimento alterou uma variável por vez? De qual ambiente é a identidade Run as?

Mostre um caso em que contagens iguais escondem dados diferentes. Demonstre que o teste unitário cobre a fronteira de uma regra e que o teste de integração compara a mesma população entre camadas.

## Incidente proposto

Uma release mudou a interpretação de moeda. A execução terminou sem erro, mas a receita aumentou cem vezes. Identifique o primeiro commit afetado, congele a promoção, delimite o intervalo, corrija o contrato e planeje a reconstrução. A correção de código não elimina o efeito já publicado; a reconstrução precisa considerar escritas válidas posteriores.

## Dossiê

Inclua README de reprodução, parâmetros sem segredos, diagrama, contratos, testes, manifesto de release, medidas, limitações e limpeza. Guarde apenas dados fictícios nas evidências públicas. Nomes de contas e IDs podem ser substituídos por exemplos quando a política da organização exigir.

A solução de referência valida contratos e lógica de negócio localmente. Use os laboratórios anteriores para montar a pipeline real. Você pode escolher outro domínio, desde que forneça granularidade e métricas equivalentes e demonstre as mesmas propriedades.

Referências de revisão: [boas práticas de pipelines](https://docs.databricks.com/aws/en/ldp/best-practices) e [CI/CD](https://docs.databricks.com/aws/en/dev-tools/ci-cd/).
