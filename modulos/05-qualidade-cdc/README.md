# 05 — Qualidade, CDC e histórico de clientes

Uma pipeline pode terminar sem erro e ainda produzir uma informação incorreta. Neste módulo você define o que fazer com registros inválidos e aprende a representar alterações de cadastro sem confundir eventos com clientes atuais.

**Pré-requisitos:** [módulo 04](../04-pipelines-declarativos/README.md), SQL com condições e entendimento de chave de negócio. **Tempo sugerido:** 4–6 horas. **Entrega:** regras de qualidade com quarentena, cadastro atual e histórico de versões, com consultas que comprovam o comportamento.

## Roteiro

1. [Expectations e regras de negócio](aulas/01-expectations.md).
2. [Quarentena e investigação](aulas/02-quarentena-monitoramento.md).
3. [Eventos, CDC e dimensões](aulas/03-cdc-scd.md).
4. [AUTO CDC com SQL e Python](aulas/04-auto-cdc-laboratorio.md).
5. Execute o [laboratório](laboratorios/01-qualidade-cdc.py) e consulte a [solução](solucoes/01-qualidade-cdc.py).
6. Responda ao [quiz com 10 questões](quiz.json).

## Dois experimentos independentes

| Experimento | Origem | Resultado verificável |
|---|---|---|
| Qualidade | Cinco pedidos criados pelo laboratório em `entrada/qualidade_m05/pedidos` | 5 brutos, 2 aceitos, 3 em quarentena; 1 aceito gera aviso de canal |
| Cadastro | Arquivos compartilhados em `entrada/clientes` | 10 clientes iniciais; após o lote 01, 10 atuais e 13 versões SCD2 |

Os registros problemáticos são isolados. Não acrescentamos arquivos ruins à pasta `entrada/pedidos`, utilizada por outros módulos. O exemplo de falha crítica fica em uma pipeline separada e é opcional.

## Configurar as fontes

Escolha somente [`pipelines/sql/**`](pipelines/sql) ou somente [`pipelines/python/**`](pipelines/python). SQL usa tabelas `m05_*`; Python usa `m05_py_*`. O laboratório imprime os valores `catalogo`, `schema_bronze`, `schema_prata`, `schema_ouro` e `entrada`; adicione-os no campo **Configuration / Configuração**. As fontes usam `${chave}` em SQL e `spark.conf.get` em Python, não executam `%run` e não devem ser executadas como notebooks comuns.

Use Serverless com os recursos necessários habilitados. AUTO CDC requer uma configuração de pipeline compatível; em compute clássico, confira as edições Pro/Advanced e as permissões do workspace. A configuração avançada pode publicar o event log como `<catalogo>.<schema_bronze>.m05_eventos`.

No notebook de solução, escolha `sql` ou `python` no widget `variante` para verificar os destinos da pipeline executada. Termine cada atualização antes de consultar suas saídas. Se o workspace limitar pipelines simultâneas, execute as variantes em sequência.

## O que precisa funcionar

- Diferenciar aviso, descarte e falha sem supor que um descarte preserva o registro por conta própria.
- Guardar registros rejeitados para investigação, com motivo.
- Tratar `DELETE` de cliente sem exigir endereço e email preenchidos.
- Aplicar alterações por `cliente_id` e sequência do evento.
- Distinguir quantidade de eventos, quantidade atual e quantidade de versões.
- Explicar quando usar cadastro atual ou versão válida na data do pedido.

## Origem e atualização

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.

Os arquivos originais permanecem preservados. Os diagramas desta versão são próprios e os exemplos usam os dados fictícios do curso.
