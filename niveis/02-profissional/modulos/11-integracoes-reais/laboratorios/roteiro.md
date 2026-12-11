# Laboratório — API paginada e origem JDBC

## Preparação

Local: Python padrão; extensão JDBC exige workspace/rede/driver e segredos.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Execute a solução local com 100 pedidos em duas páginas. Mostre a ordem dos cursores e reconcilie quantidade, chaves e receita.

2. Altere o transporte de teste para repetir o mesmo cursor. A extração deve falhar em vez de entrar em loop. Reapresente a primeira página e prove a idempotência do destino por chave.

3. Extensão HTTP: use buscar_pagina de exemplos/http_cliente.py com um endpoint HTTPS de teste no contrato descrito. Leia o token de um secret/ambiente; não o passe no comando nem o registre.

4. Extensão Postgre SQL: crie pedidos_teste numa origem autorizada, prepare secrets usuario_banco/senha_banco, configure rede/driver e execute solucoes/02-jdbc.py. Compare fotografia e recorte equivalentes.

## Resultado e entrega

Local:100 pedidos e mesma receita. Integração real: URI lógica, população, evidências de acesso e reconciliação, sem valores secretos.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
