# Laboratório — Release local e Job por target

## Preparação

Local: Python/CLI; deploy real exige OAuth e workspace autorizado.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Execute a solução local e salve o manifesto de hash/contrato; ele deve marcar deploy e run como pendentes.

2. No workspace de desenvolvimento, crie um schema próprio e m13_pedidos com campos pedido_id BIGINT, total DECIMAL(12,2), canal STRING e ao menos uma linha válida. Exemplo: INSERT com(1,10.00, APP).

3. Configure OAuth/perfil e as variáveis do bundle. Entre em bundle/; execute validate, deploy e run em dev conforme a aula. Defina Run as/permissões explícitos para o uso em equipe.

4. Insira um total negativo ou um canal inválido e execute novamente: o Job deve falhar. Corrija a fixture antes de promover o mesmo commit para stage. Configure catálogo/schema distintos em cada target.

## Resultado e entrega

Manifesto local não basta. Acrescente commit, target, IDs de deploy/run, teste positivo e falha de contrato que blo queia promoção.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
