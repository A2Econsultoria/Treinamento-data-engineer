# Laboratórios de orquestração

Use os notebooks como Databricks source; importe o diretório do curso preservando caminhos. Os arquivos em tarefas/ são executáveis completos; os starters em labs/ deixam a configuração do job como exercício. solucoes/ contém o roteiro resolvido.

## Lab 01 — Loja conectada (60–90 minutos)

Execute 01_montar_job.py. Crie job com tarefas conferir → preparar → condição → For Each → validar. Os arquivos de tarefas leem os dados sintéticos comuns, mas seus resultados têm namespace jobs_*. Observe quantidade e canais nas task values. Primeiro execute manualmente; depois teste file arrival para o diretório pedidos e copie o lote 01.

Critérios: DAG respeita dependências; iterações escrevem destinos distintos; contagem final coincide com a entrada; execução repetida preserva resultado; trigger é pausado ao terminar.

## Lab 02 — Recuperação e modularidade (30–45 minutos)

Execute 02_recuperar_run.py. Adicione falha simulada antes da validação, provoque um run com falhar=true e repare somente a parte necessária com false. Depois extraia a validação para um job filho e substitua a task por Run Job. Mantenha os parâmetros do curso iguais em pai e filho.

Critérios: há um erro compreensível e uma recuperação documentada; o default permanente é corrigido; o job filho pode ser executado isoladamente com as mesmas entradas; nenhum consumidor lê uma publicação parcial.

## Resultado

Registre IDs dos runs, número de tarefas reexecutadas e duração. Execute o quiz e explique uma decisão de compute e uma decisão de trigger. Se o workspace não oferecer um trigger, faça o desenho e execute manualmente; não considere a configuração ausente como exercitada.

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.
