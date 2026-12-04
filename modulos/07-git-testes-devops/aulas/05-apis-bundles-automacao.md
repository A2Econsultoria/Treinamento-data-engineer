# REST, CLI, SDK e bundles

A UI permite criar o primeiro job. APIs e configuração versionada permitem repetir a criação, revisar diferenças e promover ambientes.

| Interface | Exemplo de uso |
|---|---|
| REST | Integração HTTP com um serviço |
| CLI | Operação e validação no terminal |
| SDK Python | Criar/consultar objetos com tipos Python |
| Bundle | Declarar recursos, arquivos, variáveis e targets |

As quatro interfaces não eliminam a necessidade de permissões. Evite autenticação embutida: use o mecanismo de identidade aprovado para a organização.

~~~python
# Consulta somente; exemplo para ambiente autenticado pelo aluno.
from databricks.sdk import WorkspaceClient
w = WorkspaceClient()
for job in w.jobs.list(limit=10):
    print(job.job_id, job.settings.name)
~~~

A chamada REST equivalente é uma requisição GET ao endpoint de listagem de jobs; use a referência da API para versão, paginação e formato. Na CLI, databricks jobs list serve ao mesmo diagnóstico. A SDK facilita objetos de configuração, mas scripts imperativos precisam tratar duplicatas e diferenças de estado.

## Bundle do módulo

databricks.yml define nome, variáveis e targets. resources/varejo.yml declara três schemas, pipeline e job de verificação. O pipeline recebe as cinco configurações comuns, além de ambiente e linhas_esperadas. Seu root_path inclui src para importar varejo_devops.

O target dev usa mode=development; stage e prod usam mode=production. Modo é política de implantação; target é um nome escolhido pelo projeto. Portanto, stage pode usar modo production para reproduzir comportamento operacional sem ser o ambiente final. Os defaults de desenvolvimento podem alterar nomes e agendamentos; revise o resultado resolvido.

A variável ambiente do bundle é resolvida no deploy. Um parâmetro de job pode mudar por run. Não confunda ${var.catalogo} com {{job.parameters.catalogo}}: o primeiro é substituição do bundle; o segundo é referência dinâmica do Jobs.

~~~bash
# Depois de configurar autenticação e valores pelo procedimento da organização:
databricks bundle validate -t dev --var catalogo=SEU_CATALOGO
# Etapas posteriores, que modificam o workspace:
# databricks bundle deploy -t dev --var catalogo=SEU_CATALOGO
# databricks bundle run verificar -t dev --var catalogo=SEU_CATALOGO
~~~

O arquivo é um exemplo local; a preparação do curso não executa esses comandos. Configure entrada para o caminho real do volume antes de implantar. O job do bundle roda atualização de pipeline e validação de resultado; o lab descreve onde inserir o notebook de unitários quando quiser a cadeia inteira no workspace.

## Validação em camadas

A ferramenta local verifica presença de targets, arquivos e configurações. Ela não conhece todas as regras da API. A CLI faz validação própria, podendo precisar do workspace. A execução integrada verifica dados e permissões reais. Registre cada camada separadamente.

Fontes: [recursos de bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/resources), [modos](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes).
