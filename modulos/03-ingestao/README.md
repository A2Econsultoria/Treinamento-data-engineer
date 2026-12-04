# Módulo 03 — Ingestão de dados com Lakeflow Connect

Uma equipe recebe pedidos em arquivos, eventos de navegação e alterações no cadastro de clientes. Sua primeira responsabilidade é transformar essas entradas em dados governados, preservando informação suficiente para explicar qualquer problema depois. Neste módulo você constrói essa camada de entrada e aprende a escolher uma estratégia para outras origens.

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.

## Resultado de aprendizagem

Ao concluir, você conseguirá justificar a escolha entre CTAS, COPY INTO, Auto Loader e um conector gerenciado; criar tabelas Bronze com rastreabilidade; resgatar valores incompatíveis com o contrato; tratar JSON, arrays e XML; aplicar alterações de cadastro com MERGE; e distinguir ingestão, federação e compartilhamento.

## Roteiro sugerido

Reserve de 5 a 7 horas, incluindo os exercícios. As durações são estimativas de estudo, sem contar provisionamento do workspace.

| Ordem | Aula | Prática | Tempo |
|---|---|---|---|
| 1 | [Fundamentos e escolha da estratégia](aulas/01-fundamentos-e-estrategia.md) | Inspecionar o contrato dos arquivos | 35 min |
| 2 | [Batch com CTAS e COPY INTO](aulas/02-batch-ctas-copy-into.md) | [Laboratório 01](laboratorios/01_batch_e_copy_into.py) | 60 min |
| 3 | [Auto Loader em Python e SQL](aulas/03-incrementais-com-auto-loader.md) | [Laboratório 03](laboratorios/03_auto_loader.py) | 65 min |
| 4 | [Metadados, CSV e dados resgatados](aulas/04-metadados-csv-e-resgate.md) | [Laboratório 02](laboratorios/02_csv_e_resgate.py) | 65 min |
| 5 | [JSON, VARIANT, arrays e XML](aulas/05-json-arrays-e-xml.md) | [Laboratório 04](laboratorios/04_json_e_xml.py) | 90 min |
| 6 | [Fontes enterprise e MERGE](aulas/06-enterprise-e-merge.md) | [Laboratório 05](laboratorios/05_merge_de_clientes.py) | 75 min |

O laboratório 02 pode ser feito antes do 03. Cada prática prepara seus próprios recursos em `schema_labs` e pode ser executada de forma independente após a configuração comum.

## Ambiente e dados

1. Importe a árvore do curso preservando os diretórios.
2. Execute [a configuração comum](../../notebooks/00_configurar.py), escolhendo um catálogo existente em que você possa criar schemas, tabelas e volumes. Os laboratórios também a incluem com `%run`.
3. Use compute de notebook compatível com Unity Catalog; para os exemplos Python, prefira Serverless com ambiente atual. Os comandos de streaming table na aula 03 devem ser executados em **SQL Warehouse com suporte a streaming tables** ou no contexto de um pipeline compatível.
4. O setup disponibiliza `my_catalog`, `schema_bronze`, `schema_prata`, `schema_ouro`, `schema_labs`, `volume_path`, `curso_root`, `copiar_lote` e `listar_arquivos`. O prefixo padrão é `de_curso`.

Os dados são sintéticos de varejo brasileiro, estão em `dados/lotes` e dispensam conta em serviços externos. O setup publica o lote `00` e o XML no volume. Para simular novas chegadas, os labs usam, por exemplo, `copiar_lote(1, grupos=['pedidos'])`. Isso acrescenta `01.json`, preservando os arquivos já publicados. Se outros módulos já publicaram o lote 01, os exercícios usam diretórios próprios para controlar a sequência.

| Grupo | Conteúdo | Conceito praticado |
|---|---|---|
| `pedidos` | Identificadores, data, total e canal | Batch e ingestão incremental |
| `csv` | Pedidos em CSV, com valores problemáticos no lote 01 | Contrato, resgate e quarentena |
| `eventos` | `key`/`value` em base64 e timestamp externo | Decodificação, estruturas e arrays |
| `clientes` | Cadastro com operação e timestamp de alteração | MERGE e estado atual |
| `xml` | Livros com atributo `id`, autor e título | `rowTag` e schema XML |

Os nomes das tabelas deste módulo começam com `m03_`. Tabelas e checkpoints usados por uma solução são exclusivos da prática. Recriar o destino e conservar o checkpoint anterior não constitui um reinício válido de streaming; o lab 03 usa uma nova execução identificada para manter os dois coerentes.

## Como estudar com os laboratórios

Abra primeiro o arquivo em `laboratorios`. Leia o cenário, implemente os `TODO` e use as verificações propostas para explicar os resultados. As células incompletas interrompem a execução com uma mensagem clara; substitua-as pela sua implementação. Depois compare com a [solução correspondente](solucoes). Uma solução possível não elimina outras respostas corretas.

Ao terminar cada lab, registre: quantidade lida, quantidade aceita, quantidade pendente, chave de negócio, unidade de idempotência e o que aconteceria em uma reexecução. Essa explicação vale mais que apenas obter uma tabela.

O [quiz](quiz.json) contém 12 questões originais com casos e código. As respostas comentadas apontam para as aulas que explicam cada decisão.

## Critérios para considerar o módulo concluído

- Você demonstra que repetir COPY INTO sem arquivos novos não acrescenta linhas.
- Você explica por que arquivos diferentes podem conter o mesmo pedido, mesmo em uma ingestão idempotente.
- Você preserva o preço com símbolo monetário e o identificador inválido para investigação, sem inventar uma chave substituta.
- Você diferencia STRING JSON, STRUCT e VARIANT e prevê o efeito de explodir um array vazio.
- Você executa uma carga incremental com checkpoint estável e descreve por que não deve apagá-lo rotineiramente.
- Você aplica um lote de alterações de clientes de modo determinístico, mantendo a versão mais recente por chave.

## Atualização e limites desta adaptação

As aulas foram confrontadas com documentação oficial em **3 de dezembro de 2026**. A terminologia do curso original distingue conectores standard/managed; as páginas atuais também organizam conectores por tipo de origem. VARIANT é apresentado como recurso disponível em runtimes compatíveis, e Zerobus Ingest como API de ingestão direta, sem repetir estados antigos de preview ou promessas fixas de throughput.

As práticas locais não provisionam conectores SaaS, bancos, serviços de nuvem ou produtores Zerobus. A aula 06 fornece um roteiro de desenho e validação para essas integrações. A validação desta entrega cobre estrutura dos arquivos, sintaxe Python e consistência dos exercícios; os resultados Databricks precisam ser confirmados no seu workspace.

Referências de entrada: [Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/), [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) e [limitações de Serverless](https://docs.databricks.com/aws/en/compute/serverless/limitations).
