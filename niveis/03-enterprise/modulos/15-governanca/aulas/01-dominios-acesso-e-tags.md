# Domínios, acesso e classificação

## Objetivo

Transformar responsabilidades de um produto de dados em objetos, permissões e evidências de governança.

Organizar schemas por camada ajuda, mas não define quem pode ler, gravar ou administrar. Comece por domínios e responsabilidades: quem mantém a origem, quem produz a prata, quem consome a ouro e quem pode alterar políticas. Um catálogo pode representar uma fronteira de domínio ou ambiente; a escolha deve considerar isolamento, administração e descoberta.

Monte uma matriz com identidade/grupo, ação, recurso, justificativa, aprovador e revisão. Prefira grupos para acesso humano e identidades não humanas para workloads. Acesso ao workspace, ao compute e ao dado são verificações distintas; um usuário pode abrir o notebook e ainda não poder consultar a tabela.

## Privilégios e herança

No UC, permissões no catálogo, schema e objeto precisam formar um caminho válido para a operação. Uma concessão ampla no nível superior pode alcançar novos objetos e ampliar o acesso além do esperado. Revise herança e ownership em vez de olhar apenas o último GRANT.

```sql
SHOW GRANTS ON TABLE catalogo.schema.tabela;
```

O laboratório cria apenas uma tabela fictícia no schema do aluno e aplica filtros/máscaras a ela. Não concede privilégios a grupos reais automaticamente. Para validar com outra identidade, o responsável pelo laboratório deve preparar um grupo restrito e os acessos necessários. O teste de negação é tão importante quanto o teste de permissão.

## Classificação e tags

Classifique dados por sensibilidade, domínio, dono e política de retenção. Tags ajudam a descobrir e administrar; uma tag descritiva, sozinha, não transforma uma tabela em um recurso protegido. Políticas ABAC governadas podem usar atributos/tags em recursos compatíveis, mas dependem de configuração, privilégios e avaliação de política.

Uma classificação útil inclui o significado do campo e o uso permitido. Hash de email não torna automaticamente um conjunto anônimo; é possível correlacionar valores ou reidentificar pessoas dependendo do contexto. Nesta formação, os dados são fictícios, e o objetivo é testar o mecanismo de acesso sem expor pessoas.

## Linhagem e responsabilidades

Linhagem permite investigar quais tabelas e consumidores são afetados por uma mudança. Ela não substitui o catálogo de responsáveis nem um contrato de evolução. Registre um dono operacional e um canal de incidente; “o time de dados” sem responsabilidade concreta pode atrasar a correção.

**Entrega:** matriz de acesso, classificação de campos, dono e duas verificações de identidade. Explique que concessão permite cada ação e qual deveria ser negada. Não marque um teste com duas identidades como concluído ao executar duas consultas com o mesmo usuário.

Referências: [privilégios UC](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/privileges), [tags](https://docs.databricks.com/aws/en/database-objects/tags) e [ABAC](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/).
