# Laboratórios DevOps

## Lab 01 — Extrair e testar uma regra (60 minutos)

Abra 01_modularizar_e_testar.py e implemente as funções solicitadas no starter do notebook. Compare com o pacote em src e rode testes. Em ambiente com PySpark, rode também tests/spark; em Python simples rode tests/unit. Registre separadamente o que passou e o que não foi executado.

Critérios: cobertura das fronteiras 100 e 500; nulos e valores inválidos; teste real de schema/DataFrame; transformação sem I/O; falha de teste interrompe o processo.

## Lab 02 — Integrar, revisar e preparar promoção (90 minutos)

Abra 02_integrar_e_versionar.py. Configure pipeline com src/pipeline.py e o diretório src no Python path do pipeline. Em um workspace autenticado por você, o bundle é uma alternativa reproduzível à UI. A ferramenta local não cria recursos.

Execute unitários → atualização do pipeline → src/verificar_resultado.py. Você pode criar três tasks na UI; o exemplo de bundle oferece as duas últimas. Execute testes unitários primeiro no notebook da solução ou adicione-o como task anterior à atualização, mantendo arquivos/helpers sincronizados.

Use catálogo e schemas de teste autorizados. O bundle separa dev/stage/prod por schemas devops; quando configurar manualmente, os resultados podem ficar nos schemas compartilhados, com tabelas devops_* para não colidir com os demais módulos.

Configure linhas_esperadas conforme lote 00 (100) ou 00+01 (120). Verifique contagens, unicidade, categorias e conciliação de receita. Depois faça o exercício de Git: branch, commit, push, PR e revisão. São ações a serem feitas pelo aluno; não foram executadas automaticamente.

Critérios: integração falha ao adulterar um resultado esperado; CI local passa para a versão correta; PR explica mudança e testes; valores de catálogo/entrada/identidade de produção foram apenas planejados ou explicitamente configurados no ambiente autorizado.

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.
