# Aula 01 — Escolher uma estratégia de ingestão

## Objetivos

- Distinguir origem, transporte, formato, governança e processamento.
- Comparar batch, incremental e streaming pela necessidade do negócio.
- Relacionar Lakeflow Connect, Spark Declarative Pipelines e Lakeflow Jobs.
- Definir um contrato mínimo para a camada Bronze.

## Comece pela pergunta de negócio

A loja precisa calcular as vendas do dia seguinte ou detectar uma falha de pagamento em segundos? Ambos os problemas podem usar pedidos em uma tabela, mas têm necessidades diferentes de latência, disponibilidade e operação. A frequência do dashboard não determina sozinha a estratégia: também importam volume, reenvios, possibilidade de apagar registros e impacto da leitura sobre o sistema de origem.

Antes de escolher uma ferramenta, escreva cinco respostas: de onde os dados vêm; o que significa um registro; qual é a chave; quanto atraso é aceitável; e como a origem comunica mudanças. Um diretório que recebe arquivos imutáveis pede uma abordagem diferente de uma tabela operacional que muda por UPDATE e DELETE.

Imagine que `pedido_id=101` aparece hoje com total 80 e amanhã com total 90. Se a origem produz eventos de alteração, o segundo registro pode ser uma atualização legítima. Se ela apenas retransmite uma exportação, pode ser uma duplicata. A ferramenta não resolve essa ambiguidade sem um contrato.

## As responsabilidades da plataforma

Neste curso, **ingestão** traz dados de uma origem para um destino governado. **Transformação** aplica regras e deriva conjuntos úteis. **Orquestração** coordena quando e sob quais condições as etapas executam. Lakeflow Connect, Spark Declarative Pipelines e Lakeflow Jobs atendem essas responsabilidades, com interseções entre seus recursos.

```mermaid
flowchart LR
    A[Arquivos e aplicações] --> B[Ingestão]
    B --> C[Bronze: dados e origem]
    C --> D[Prata: contrato e qualidade]
    D --> E[Ouro: métricas de negócio]
    J[Jobs: agenda e dependências] -. coordena .-> B
    J -. coordena .-> D
    G[Unity Catalog: acesso e metadados] -. governa .-> C
    G -. governa .-> D
    G -. governa .-> E
```

Lakeflow Connect inclui conectores com diferentes níveis de automação. O material Academy agrupa os caminhos em upload, conectores standard e managed. A documentação atual também separa conectores de bancos, SaaS, arquivos, streaming, consultas e comunidade. A ideia que permanece útil é o grau de responsabilidade operacional: você escreve e opera a leitura ou configura um conector que administra mais desse trabalho. Veja os [conceitos de conectores](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/).

## Comparação dos padrões

| Padrão | O que uma execução lê | Exemplo | Pergunta operacional |
|---|---|---|---|
| Batch completo | Todo o conjunto selecionado | Recriar um retrato diário com CTAS | Cabe na janela e pode ser relido? |
| Incremental por arquivo | Arquivos ainda não processados | COPY INTO ou Auto Loader | Os arquivos são imutáveis e têm nomes estáveis? |
| Incremental por mudança | Novas versões, inserções e exclusões | Conector CDC ou MERGE preparado | Qual coluna ordena as mudanças? |
| Streaming | Fluxo em execução ou microlotes frequentes | Pipeline contínuo | Qual atraso e estado precisam ser mantidos? |

Streaming não significa necessariamente processar cada evento isoladamente. Muitos fluxos trabalham com microlotes. Um fluxo com AvailableNow processa o que está disponível e termina; ele pode usar a mesma fonte e o mesmo estado que uma ingestão recorrente. Nas práticas Python usamos essa forma finita para observar o incremental.

## Unity Catalog e Delta Lake têm papéis diferentes

Unity Catalog organiza e governa objetos. `catalogo.schema.tabela` é um nome lógico; `/Volumes/catalogo/schema/volume/pasta` é um caminho de arquivos governados. Um volume pode conter JSON, CSV, imagens ou documentos. Uma tabela oferece uma interface tabular.

Delta Lake é um formato de tabela: organiza dados e um log transacional que permite operações como MERGE, histórico e leituras consistentes. Uma tabela Delta pode ser registrada no Unity Catalog, mas governança e formato não são sinônimos. Nos labs, as tabelas de destino são Delta e ficam registradas em UC.

Uma tabela gerenciada entrega à plataforma o ciclo de vida dos dados e dos metadados. Em uma tabela externa, remover o registro não equivale a remover os arquivos externos. Para os exercícios, use os recursos do curso e consulte a configuração do destino antes de aplicar comandos de limpeza.

## Contrato mínimo da Bronze

Bronze deve permitir reconstruir o que chegou. Isso não exige manter cada byte em todas as tabelas; exige que a arquitetura tenha uma fonte recuperável e que a transformação registre suas decisões. Nosso contrato preserva valores problemáticos, arquivo de origem e instante de ingestão.

Para `pedidos`, os campos são `pedido_id BIGINT`, `cliente_id BIGINT`, `data_pedido STRING`, `total DOUBLE` e `canal STRING`. A data permanece texto na entrada para que a interpretação e os erros de conversão sejam explícitos depois. DOUBLE simplifica o exemplo; métricas financeiras de produção normalmente precisam de precisão decimal definida pelo negócio.

```python
# Em um notebook após a configuração comum.
from pyspark.sql import functions as F

pedidos = (spark.read
    .schema("pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING")
    .json(f"{volume_path}/pedidos/00.json"))

display(pedidos.select("pedido_id", "total", "canal"))
```

O resultado é um DataFrame. Ele ainda não cria uma tabela de destino nem acompanha quais arquivos foram processados. Ler novamente a mesma pasta produz novamente os mesmos registros.

## Armadilha: idempotência técnica e duplicidade de negócio

Suponha que um arquivo tenha 10 pedidos. COPY INTO o processa uma vez e ignora sua repetição. Se a origem publicar outro arquivo com os mesmos 10 pedidos, ambos podem ser ingeridos. O controle foi por arquivo, enquanto a duplicidade é por `pedido_id`.

Desenhe as duas políticas: uma evita processar a mesma unidade de entrada duas vezes; a outra define qual registro representa o negócio. Para mudanças, acrescente uma ordem confiável por chave e uma regra de desempate. Nunca conclua que uma contagem está correta apenas porque o comando não falhou.

## Exercício de decisão

Escolha uma abordagem para cada caso e escreva qual evidência a justificaria:

1. Uma planilha CSV enviada uma única vez para uma análise exploratória.
2. Cem arquivos JSON novos por hora, imutáveis, em um volume.
3. Um cadastro em banco com exclusões que precisam chegar ao lakehouse.
4. Uma consulta eventual a um sistema operacional cujo dado não deve ser copiado ainda.

Uma resposta razoável seria CTAS, Auto Loader, conector CDC e federação, respectivamente. Se as restrições mudarem, a escolha também pode mudar. Na próxima aula você implementa os caminhos batch e incremental por arquivo.
