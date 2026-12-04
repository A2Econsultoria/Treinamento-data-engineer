# 3. Criar, executar e investigar a pipeline

Execute primeiro o notebook de laboratório. A célula `%run ../../../notebooks/00_configurar` prepara o contexto compartilhado e imprime nomes reais para seu usuário. As fontes declarativas usam esses nomes por configuração, sem executar o setup internamente.

## Criar pelo workspace

No workspace, abra **Jobs & Pipelines** e procure a criação de uma pipeline ETL. Também é possível iniciar pelo menu de criação de arquivos/pastas. Selecione o editor de pipelines disponível em seu ambiente. O nome pode aparecer como Lakeflow Pipelines Editor.

Crie `curso-m04-seu-nome`, escolha Serverless e modo Triggered. Em code assets, selecione **somente** a pasta `pipelines/sql` deste módulo, ou **somente** `pipelines/python`. Os caminhos são os caminhos importados no seu workspace, não os do computador do mantenedor.

| Chave | Valor obtido do notebook |
|---|---|
| `catalogo` | `my_catalog` |
| `schema_bronze` | `schema_bronze` |
| `schema_prata` | `schema_prata` |
| `schema_ouro` | `schema_ouro` |
| `entrada` | `volume_path` |

Adicione as cinco entradas no campo **Configuration / Configuração**. Nos arquivos SQL, `${entrada}/pedidos` recebe o caminho do volume. Em Python, `spark.conf.get("entrada")` lê a configuração equivalente. A interface também pode oferecer uma seção Parameters com parâmetros SQL `:nome`; os exemplos deste curso usam o campo Configuration. O catálogo/schema padrão ajudam a resolver nomes não qualificados; as fontes do curso também explicitam o destino por camada.

## O que observar no editor

Explore o navegador de arquivos, editor de código, grafo, tabelas, dados e performance. Uma seta do grafo representa dependência; não é uma transferência manual que você precisa disparar. O painel de tabelas deve permitir identificar catálogo, schema e tipo de cada objeto.

1. Faça um **dry run**. Ele verifica a definição e resolução da pipeline sem realizar a atualização dos dados de saída. Não comprova que a regra de negócio está correta nem substitui testes.
2. Corrija nomes e caminhos caso alguma referência não seja resolvida.
3. Execute uma atualização normal.
4. Na bronze, confira `arquivo_origem` e `ingerido_em`.
5. Execute as consultas do notebook de verificação.

## O experimento incremental

Com somente `pedidos/00.json`, espere 100 pedidos. Reexecute sem criar um arquivo: a consulta continua retornando 100. Execute o notebook compartilhado de chegada de lote ou `copiar_lote(1, grupos=["pedidos", "status"])`, conforme explicado no laboratório. A nova atualização deve levar a bronze e a prata a 120 pedidos.

O setup inicial apenas acrescenta/prepara o lote `00`; se você já publicou `01`, abrir o módulo novamente pode encontrar ambos. Use a listagem de arquivos e adapte a contagem esperada. A ação de preparar o curso não deve ser confundida com apagar a história de uma pipeline.

```sql
SELECT arquivo_origem, count(*) AS quantidade
FROM seu_catalogo.seu_schema_bronze.m04_pedidos
GROUP BY arquivo_origem;

DESCRIBE HISTORY seu_catalogo.seu_schema_bronze.m04_pedidos;
```

Compare a história com a contagem acumulada. Métricas de uma execução podem mostrar quantas linhas foram processadas naquele momento; a tabela contém o resultado acumulado. Interfaces e versões podem apresentar métricas diferentes, por isso registre também consultas e nomes dos arquivos.

## Refresh normal e full refresh

Refresh normal acompanha progresso nas streaming tables e atualiza MVs. Full refresh pode limpar dados/estado e reler toda a fonte. Se a origem já não contém arquivos antigos, uma reconstrução pode não recuperar a mesma história. Não use full refresh como primeira resposta a qualquer erro.

O bronze do exemplo usa `pipelines.reset.allowed=false`. Assim, um reset não pode reconstruí-lo inadvertidamente. Para uma experiência deliberada de full refresh, crie outra pipeline com outros nomes e fonte preservada; não remova proteções das tabelas que você quer manter. Mudanças de transformação numa ST podem exigir reconstrução para aplicar a regra aos registros antigos, pois atualizações normais tratam somente dados novos.

## Diagnóstico guiado

| Sintoma | Verificação inicial |
|---|---|
| Fonte não existe | Valor de `entrada`, arquivo copiado e permissão no volume |
| Tabela não resolvida | Catálogo/schema, nome escrito e source assets incluídos |
| Mesmo destino gerenciado em dois lugares | Outra pipeline ou variante definindo o mesmo objeto |
| Nova regra não altera registros antigos | Semântica incremental e necessidade de reconstrução planejada |
| Nenhum registro novo | Arquivo já processado ou nenhum arquivo novo publicado |

Referências: [editor de pipelines](https://docs.databricks.com/aws/en/ldp/multi-file-editor), [parâmetros](https://docs.databricks.com/aws/en/ldp/parameters), [semântica de refresh](https://docs.databricks.com/aws/en/ldp/updates#pipeline-refresh-semantics).
