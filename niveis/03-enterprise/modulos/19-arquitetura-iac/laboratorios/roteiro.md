# Laboratório — Schema declarado, plano e drift

## Preparação

Local: Python; Terraform CLI/provider e OAuth para validação externa.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Execute o inventário local e confirme destinos únicos para dev, stage, prod. Provo que uma colisão de schema e detecte-a.

2. Na pasta terraform/, comCLI disponível, rode fmt -check, init -backend=false evalidate. Resolva/revise o provider e o lockfile no seu ambiente.

3. Configure backend seguro, host e variáveis autorizadas. Faça plan e revise o schema exclusivo de_iac_ antes de qualquer apply. Otemplate usa prevent_destroy.

4. Após um apply de teste autorizado, altere apenas o comentário do recurso e faça novo plan para observar drift. Decida reconciliar código ourecurso e registre um ADR.

## Resultado e entrega

Teste Python de inventário não substitui validate/plan/apply. Não publicar tfstate, tfvars privados nemplan.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
