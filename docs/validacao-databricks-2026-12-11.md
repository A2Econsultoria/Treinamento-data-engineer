# Validação dos laboratórios — 11/12/2026

Revisão de runtime no workspace de testes indicado pelo mantenedor, em AWS, com Unity Catalog, notebooks/pipelines serverless e SQL warehouse. Base do material: `c7c1bde`. Foram usados dados fictícios e namespaces exclusivos com prefixo `de_val_20261211_e22`; o ensaio Terraform criou `de_iac_val_20261211_e22`.

**Revisão concluída no escopo disponível.** Os cenários externos abaixo permanecem pendentes por decisão do mantenedor, que confirmou a ausência dos serviços e identidades necessários. A bateria inicial teve 15 notebooks aprovados; a bateria sequencial de pipelines e verificadores teve 28 etapas aprovadas.

## Correções encontradas

| Área | Problema | Ajuste |
|---|---|---|
| AUTO CDC SQL | O parser deste workspace rejeitou a lista em `TRACK HISTORY ON (...)` | Forma `TRACK HISTORY ON * EXCEPT (cliente_id)`, equivalente para as cinco colunas de saída desta aula; documentação atualizada |
| Testes Spark | pytest falhou ao tentar criar `__pycache__` em Workspace Files | Desativar bytecode antes da descoberta, manter `no:cacheprovider` e executar pelo widget `testar_spark=true` |
| Verificadores 04/05 | Seleção da variante Python exigia editar o código | Widget `variante=sql/python` seleciona os destinos correspondentes |
| Governança | A asserção aceitava 1 ou 3 linhas sem relacionar a contagem à identidade | Conferir associação ao grupo, contagem exata e região das linhas visíveis |
| Clustering | O filtro usava um cliente inexistente na distribuição sintética | Usar cliente 989, exigir registros e comparar contagem/receita nas duas tabelas |

A forma alternativa de histórico está na [referência de AUTO CDC SQL](https://docs.databricks.com/aws/en/ldp/developer/ldp-sql-ref-apply-changes-into/). A desativação de bytecode também aparece no [runner oficial de testes](https://docs.databricks.com/aws/en/dev-tools/ci-cd/azure-devops).

## Cobertura observada

“Fixture” significa ensaio determinístico em Python, mesmo quando o processo foi executado no Databricks. Esse resultado não comprova uma conexão externa ou uma política real de infraestrutura.

| Módulo(s) | Resultado e limite da evidência |
|---|---|
| 00–03 | Aprovados: transformações, CTAS, DML, histórico/RESTORE, COPY INTO, CSV/resgate, Auto Loader, JSON/VARIANT/XML e MERGE com replay |
| 04 | Aprovado em SQL/Python: 100→120 pedidos, 190→227 eventos de status e repetição estável |
| 05 | Aprovado em SQL/Python: 5 brutos = 2 aceitos + 3 em quarentena; 10 clientes atuais, 13 versões SCD2 após incremento e replay estável; falha crítica confirmada em `id_critico` |
| 06 | Condição, For Each, task values, falha controlada, Repair Run e Job filho aprovados; run `FILE_ARRIVAL` aprovado com 120 pedidos reconciliados e trigger pausado |
| 07 | 7 testes unitários e 4 testes Spark aprovados no workspace; bundle dev implantado, pipeline com 100 pedidos e verificador de saída aprovados |
| 08 | Projeto batch aprovado, incluindo reconciliação e reexecução com 120 pedidos |
| 09 | Join e clustering/OPTIMIZE aprovados com 50.000 linhas; filtro com registros e igualdade de contagem/receita |
| 10 | Streaming com watermark, deduplicação, foreachBatch/MERGE e checkpoint aprovado |
| 11 | Fixture de paginação/replay aprovada; JDBC, Kafka e transporte HTTP real pendentes |
| 12 | Contratos e reconstrução via Change Data Feed aprovados no workspace |
| 13 | Bundle dev implantado; contrato válido aprovado, negativo rejeitado e fixture corrigida aprovada; stage/prod pendentes |
| 14 | Fixture do projeto profissional aprovada; integração externa e entrega completa da rubrica pendentes |
| 15 | Máscara e verificação exata do filtro aprovadas para a identidade atual; segunda identidade pendente |
| 16 | Matriz de autorização com fixture aprovada; OAuth/revogação, rede e identidades reais pendentes |
| 17 | Fixture de SLO/custo e consulta real de `system.billing` aprovadas; alerta operacional pendente |
| 18 | Backfill por janela e replay aprovados; recuperação entre regiões e RPO/RTO pendentes |
| 19 | Terraform fmt/init/validate/plan/apply, drift por comentário e reconciliação aprovados; plano final sem mudanças; backend compartilhado pendente |
| 20 | Fixture enterprise aprovada; game day com ambientes/identidades reais pendente |

## Execução e reprodução

1. Importe a árvore completa do curso. Execute o setup com catálogo autorizado e prefixos novos; use prefixos distintos para os experimentos 04, 05, 06 e para a entrada do bundle 07.
2. Execute as soluções 00–03, 07 (com `testar_spark=true`), 08 e os notebooks Spark dos módulos 09, 10, 12, 15 e 18. Para o experimento de layout, use `testar_clustering=true`.
3. Prepare os cinco pedidos de qualidade pelo laboratório 05 antes de executar suas pipelines. Use somente o diretório de fontes da variante escolhida. Selecione o mesmo valor no widget `variante` do verificador.
4. Execute uma pipeline por vez, aguardando seu término. Confira lote inicial, copie o incremento, atualize e confira novamente; repita sem arquivos novos. Não use full refresh para comprovar replay.
5. Execute a falha crítica em pipeline separada e confirme a constraint responsável. Uma falha por cota ou permissão não vale como teste da expectation.
6. No módulo 06, compare os IDs das tarefas antes/depois do Repair Run. Confira o Job filho e pause o trigger após o teste.
7. Nos bundles, use destinos exclusivos. O modo development exige um root associado ao usuário. Para 13, prepare a tabela antes de iniciar o contrato; mantenha as fixtures positiva e negativa separadas.
8. Para Terraform, revise o plano antes do apply. Neste ensaio houve somente criação de um schema e alteração/reconciliação do seu comentário, com zero destruições; state e planos ficaram fora do repositório.

O workspace limitou a uma pipeline ativa e enfileirou tarefas de Jobs. As primeiras tentativas concorrentes falharam por cota e foram reorganizadas em sequência. Também foi necessário parar as pipelines de ensaio já encerradas antes de repetir a integração final. Um primeiro contrato 13 também começou antes da fixture e falhou por tabela ausente; ele foi repetido com os dados preparados. Essas ocorrências foram separadas dos testes de falha de negócio.

O teste de file arrival entregou o lote 01 e, após a inicialização do monitor, um arquivo JSON vazio adicional. Os arquivos anteriores foram preservados; a execução automática reconciliou 120 pedidos sem duplicá-los.

Os bundles foram copiados para destinos de ensaio, alterando somente nomes/roots para isolamento e variáveis de catálogo/schema/entrada. A validação autenticada e os runs de desenvolvimento não representam promoção para produção.

## Evidências e pendências

O [registro resumido de execuções](evidencias/2026-12-11.json) contém os IDs e resultados dos ensaios. Logs brutos, saídas de billing, credenciais e state Terraform não fazem parte da publicação. Os runs exigem acesso ao workspace para consulta.

As 222 questões, os links e os dados do curso passaram no verificador local; os 27 testes locais também passaram. Essa CI permanece separada da validação de runtime descrita aqui.

Para concluir os critérios restantes, são necessários banco/broker/serviço HTTP de teste, segunda identidade e grupos autorizados, cenários OAuth/rede, ambientes regionais e configuração de alertas/backend compartilhado. As rubricas dos projetos 14 e 20 continuam parciais até existirem essas evidências.
