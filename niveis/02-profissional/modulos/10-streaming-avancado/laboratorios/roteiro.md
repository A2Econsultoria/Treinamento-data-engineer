# Laboratório — Eventos normais, repetidos e atrasados

## Preparação

Databricks: Structured Streaming com foreachBatch; broker externo opcional.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Execute a solução de arquivos no Databricks. Ela cria uma pasta, checkpoint e tabela exclusivos por execução e reutiliza o checkpoint nos três lotes.

2. Observe evento 1 repetido e evento 3 com tempo mais recente. Confira os IDs 1,2,3 sem duplicação; observe métricas de watermark e estado.

3. Investigue o evento 4 muito atrasado: relate o resultado observado sem transformá-lo em garantia universal. Explique a diferença entre deduplicação temporal e MERGE do sink.

4. Extensão real: importe exemplos/kafka.py, configure broker/topico/scope de teste e aplique parsing, checkpoint e sink. Registre offset, partição, falha/restart e retenção.

## Resultado e entrega

IDs 1,2,3 presentes uma vez no destino. Evento 4 além da tolerância tem aceitação não garantida. Broker é critério externo, não satisfeito pela simulação de arquivos.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
