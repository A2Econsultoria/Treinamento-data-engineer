# Laboratório — Contrato e sequência de alterações Delta

## Preparação

Databricks: tabelas Delta com CDF habilitado antes das alterações.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Leia o contrato e acrescente casos de nulo, booleano como ID, valor negativo, NaN, precisão monetária excessiva e data sem fuso. Cada caso deve ser rejeitado com motivo.

2. Execute a solução no Databricks; capture versões reais depois do lote inicial e das mudanças. Liste os quatro tipos de mudança CDF sem confundir preimage com inclusão.

3. Reconstitua o estado e compare com a tabela atual: IDs 1,2,4,5, incluindo nome atualizado do 2.

4. Extensão de modelagem: construa duas versões da dimensão com intervalos não sobrepostos e associe um pedido a cada intervalo. Provo que sobreposição e detecte fan-out antes de agregar.

## Resultado e entrega

Estado atual com 4 clientes;CDF inclui inclusão, exclusão e imagens de atualização. Matriz de contrato com falhas explicadas.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
