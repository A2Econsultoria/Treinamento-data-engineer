# Laboratório — Consulta correta, join assimétrico e layout

## Preparação

Databricks: notebook com UC; liquid clustering requer suporte do runtime.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Defina a hipótese de redução de shuffle e preveja o efeito da chave frequente. Use50 mil linhas inicialmente e estabeleça um teto de custo/volume.

2. Execute a solução no Databricks e guarde os planos das duas estratégias. Registre quatro rodadas, descartando a primeira como aquecimento; explique a mediana das três restantes.

3. Confirme que os agregados são iguais. Remova uma linha do cadastro numa cópia e mostre por que a cardinalidade passa a ser um problema funcional, antes de performance.

4. Ative a extensão de clustering somente com suporte do ambiente. Compare um mesmo filtro e descreva por que a base pequena pode não demonstrar ganho.

## Resultado e entrega

Agregados iguais; nenhuma promessa de ganho percentual. Evidência: plano, medidas, compute, volume e limite do experimento.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
