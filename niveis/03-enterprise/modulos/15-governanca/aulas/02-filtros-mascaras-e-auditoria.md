# Filtros, máscaras e auditoria de acesso

## Objetivo

Demonstrar que identidades diferentes veem apenas a população e os atributos autorizados.

Um row filter restringe linhas. Uma column mask transforma o valor apresentado de uma coluna. As funções aplicadas precisam estar registradas no UC e ter tipos compatíveis. Verifique os requisitos de compute/runtime e as limitações com operações de tabela antes de adotá-las como padrão.

```sql
CREATE FUNCTION catalogo.schema.mascarar_email(valor STRING)
RETURN '***';
ALTER TABLE catalogo.schema.clientes
ALTER COLUMN email SET MASK catalogo.schema.mascarar_email;
```

A solução cria funções próprias `m15_*`, uma tabela com três registros fictícios e uma política de região de teste. A máscara inicial é conservadora e mostra `***` para todos. O row filter usa uma função de grupo de conta, de forma que a identidade privilegiada possa ver regiões adicionais. Se você não fizer parte do grupo do laboratório, espere o recorte padrão.

## Verificação positiva e negativa

Execute como usuário restrito e confira linhas/valores. Depois use uma identidade de teste autorizada, em outra sessão, e registre o contexto. Consulte `current_user()` e, quando aplicável, a pertinência ao grupo. Não implemente um “teste” passando o nome de outro usuário a uma função comum e chamando isso de impersonação.

Verifique caminhos alternativos: views, compartilhamento, exportações e acesso externo. O comportamento de recursos externos e políticas finas deve ser confirmado na documentação atual. Um usuário com acesso direto ao bucket pode contornar o caminho de governança previsto se a arquitetura permitir isso.

## Auditoria

Consulte concessões, definições de políticas e as tabelas de auditoria autorizadas. Logs podem conter atributos sensíveis e ter retenção própria. A evidência deve mostrar qual identidade acessou qual objeto, quando e por qual operação, sem publicar payloads pessoais.

No caso de pipelines, identidade de refresh e identidade de consulta podem diferir. Uma função contextual deve ser avaliada de acordo com o caminho real. Testar uma função SQL isoladamente não comprova todo comportamento da tabela materializada ou do consumidor.

## Alterações e recuperação

Uma política mal configurada pode esconder linhas necessárias à conciliação ou expor dados. Versione a definição, teste em dev e tenha um procedimento de retorno. Remover uma política para “resolver um erro” sem analisar o impacto pode criar uma exposição.

**Aceite:** demonstrar resultado restrito, resultado autorizado, máscara efetiva e uma tentativa negada. A solução só automatiza os objetos no schema de laboratório. Preparação de grupos, grants a outra identidade e sua execução são etapas administradas do exercício, descritas no dossiê.

Referências: [aplicação de filtros/máscaras](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/manually-apply) e [auditoria](https://docs.databricks.com/aws/en/admin/system-tables/audit-logs).
