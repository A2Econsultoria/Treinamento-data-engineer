# Consumir Change Data Feed e controlar evolução

## Objetivo

Consultar mudanças de uma tabela Delta, reconhecer imagens de atualização e identificar a fronteira entre CDC de origem e CDF do lakehouse.

CDC representa mudanças produzidas por uma origem. CDF disponibiliza mudanças de uma tabela do lakehouse. São etapas diferentes: habilitar CDF em uma tabela não conecta automaticamente o banco operacional nem recupera mudanças que nunca foram ingeridas.

Há abordagens automáticas e legadas conforme runtime/formato. Para tornar o laboratório explícito e compatível com a abordagem Delta amplamente disponível, habilitamos `delta.enableChangeDataFeed=true` na criação. Em runtimes recentes, consulte os requisitos de CDF automático e row tracking; não assuma que qualquer runtime suporta a mesma combinação.

```sql
CREATE TABLE catalogo.schema.m12_clientes (cliente_id BIGINT, nome STRING)
TBLPROPERTIES ('delta.enableChangeDataFeed' = 'true');
```

Capture uma versão-base após o INSERT, aplique UPDATE/DELETE/INSERT e leia somente o intervalo desejado. A leitura traz metadados como `_change_type`, `_commit_version` e `_commit_timestamp`. Uma atualização pode trazer `update_preimage` e `update_postimage`. Contar ambas como duas inclusões altera o estado incorretamente.

```python
mudancas = (spark.read.option('readChangeFeed', 'true')
            .option('startingVersion', versao_base + 1)
            .option('endingVersion', versao_fim).table(tabela))
```

O downstream precisa decidir se mantém um log de eventos ou aplica o estado atual. Para estado atual, use imagens apropriadas, exclusões e uma sequência determinística por commit/evento. Não descarte DELETE ao selecionar apenas postimages.

## Retenção e retomada

CDF não é um arquivo de auditoria permanente por definição. Disponibilidade de versões, arquivos e schema depende das retenções e do recurso usado. Se o consumidor ficar offline além do período suportado, será necessário reconstruir a partir de uma fotografia confiável ou de um log durável separado.

O checkpoint de um consumidor CDF deve corresponder à sua consulta/destino. Apagar o destino e preservar um checkpoint que já avançou pode deixar uma tabela incompleta. Teste uma recuperação como um par: dados e estado de consumo.

## Exercício

A solução executa quatro registros iniciais, uma atualização, uma exclusão e uma inclusão. Mostre os tipos de mudanças; confira que o estado atual e a aplicação do intervalo concordam. Depois acrescente uma coluna opcional numa cópia e inspecione o comportamento de leitura no seu runtime. Registre versões reais em vez de números fixos.

**Armadilha:** habilitar o recurso depois das alterações e supor que todo passado estará disponível. Planeje a captura antes do intervalo que pretende consumir.

Referência: [Change Data Feed e requisitos atuais](https://docs.databricks.com/aws/en/tables/features/change-data-feed).
