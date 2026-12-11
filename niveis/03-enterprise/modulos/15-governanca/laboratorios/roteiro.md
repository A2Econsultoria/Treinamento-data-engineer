# Laboratório — Políticas e duas identidades

## Preparação

Databricks UC; funções/policies e dois usuários de teste autorizados.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Prepare um grupo de laboratório com o administrador responsável. Execute a solução apenas num schema próprio; ela não concede privilégios a grupos automaticamente.

2. Como usuário restrito, confira o recorte PE e os emails mascarados. Como identidade autorizada, em outra sessão, confira as 3 regiões e a identidade efetiva.

3. Teste uma leitura ou escrita que a matriz exige negar. Capture a negação sem tentar contornar políticas.

4. Revise SHOW GRANTS, funções e eventual auditoria autorizada. Explique como acesso direto ao armazenamento afetaria a fronteira de governança.

## Resultado e entrega

Máscara aplicada;1 ou3 linhas conforme grupo. Duas sessões com usuários reais distintos são evidências externas obrigatórias.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
