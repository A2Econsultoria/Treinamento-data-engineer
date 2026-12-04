# 2. Descartar não significa guardar para depois

`DROP ROW` exclui a linha do destino. Se a equipe precisa investigar o registro, ela deve manter o dado bruto e criar uma saída de **quarentena**, com a condição que o rejeitou.

```mermaid
flowchart LR
  A[Cinco pedidos didáticos] --> B[Bronze: todos os registros]
  B --> V[Prata: regras de aceitação]
  B --> Q[MV: quarentena e motivo]
  V --> O[Ouro: resumo de aceitos]
  V --> M[Métricas das expectations]
```

O laboratório gera uma fonte isolada com estes casos:

| Registro | Situação | Destino esperado |
|---|---|---|
| Pedido 9001 | Todos os campos válidos | Aceito |
| Pedido 9002 | Canal `TELEFONE` | Aceito, com aviso |
| Pedido 9003 | Total negativo | Quarentena |
| Pedido 9004 | Data que não pode ser interpretada | Quarentena |
| Pedido sem ID | Chave ausente | Quarentena |

A bronze guarda os cinco. A prata publica dois. A quarentena contém três e informa o motivo. A tabela de qualidade é uma materialized view sobre os dados brutos; o predicado precisa corresponder às condições de descarte. Se alterar uma regra de aceitação, revise também a regra da quarentena.

## Converter antes de validar

`try_cast(data_pedido AS TIMESTAMP)` retorna nulo quando a conversão não é possível. Isso permite registrar o dado original e tratar a falha de formato como qualidade. Um cast que lança erro antes da expectation impediria a regra de decidir o destino.

Na fonte SQL, a expression de data é usada na definição da prata; a expectation verifica `instante_pedido IS NOT NULL`. A quarentena verifica a mesma conversão sobre o dado bruto. O canal desconhecido não faz parte do predicado de quarentena porque sua ação é apenas aviso.

## Não somar métricas sem entender a unidade

Uma linha pode violar duas regras; duas violações não são necessariamente duas linhas distintas. O mesmo pedido também pode ser reprocessado em uma reconstrução. Registre três unidades separadamente: linhas de entrada, linhas aceitas/rejeitadas e violações por regra.

O event log permite ver qual regra falhou em qual atualização. O notebook de solução contém uma consulta com `from_json` e `explode` que transforma o array de expectations em linhas. Ela identifica eventos concluídos, mantém o identificador de atualização e evita misturar execuções na apresentação. Antes de construir um KPI permanente, valide a granularidade dos eventos da sua versão da plataforma.

```sql
SELECT timestamp, origin.update_id AS atualizacao, event_type, details
FROM seu_catalogo.seu_schema_bronze.m05_eventos
WHERE event_type = 'flow_progress'
ORDER BY timestamp DESC;
```

O grafo e as métricas por tabela ajudam na investigação imediata. O event log permite comparar execuções e criar alertas sobre tendência. Um log acessível deve seguir as mesmas decisões de controle de acesso dos demais dados do projeto.

## Corrigir e reaplicar

Uma abordagem operacional é identificar a causa, corrigir o produtor, publicar um novo evento/arquivo e aplicar a política de reprocessamento acordada. Copiar o mesmo pedido corrigido com outro nome sem controlar a chave pode duplicá-lo. Uma ST incremental não reescreve automaticamente o que já foi publicado. O próximo assunto, CDC, fornece uma forma explícita de representar essas alterações por chave.

Exercício: acrescente em sua cópia do projeto uma regra que rejeita `cliente_id` ausente. Escreva primeiro a política, depois o predicado da prata, depois o predicado correspondente de quarentena. Não altere os dados compartilhados dos outros módulos.

Referências: [padrões de qualidade](https://docs.databricks.com/aws/en/ldp/expectation-patterns), [event log](https://docs.databricks.com/aws/en/ldp/monitor-event-logs).
