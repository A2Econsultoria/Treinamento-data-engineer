# Release reproduzível e bundles por ambiente

## Objetivo

Empacotar um Job com configuração explícita e rastrear exatamente qual revisão foi validada, implantada e executada.

Uma release inclui código, dependências, configuração e evidências. Promover o mesmo commit reduz a chance de testar uma versão e executar outra. Dados e recursos de dev/stage/prod devem ser separados por uma fronteira definida; mudar apenas uma etiqueta no nome do Job não garante isolamento.

O bundle deste módulo contém um Job Serverless de validação de dados e um notebook de verificação. Catálogo e schema são variáveis por target. O modo development auxilia experimentação; production exige controles adicionais definidos na configuração. O nome `stage` não obriga usar development: decidimos tratá-lo com controles de produção para ensaiar a promoção.

```bash
# Dentro de bundle/, após configurar autenticação e variáveis:
databricks bundle validate -t dev --var catalogo=SEU_CATALOGO,schema=SEU_SCHEMA_DEV
databricks bundle deploy -t dev --var catalogo=SEU_CATALOGO,schema=SEU_SCHEMA_DEV
databricks bundle run -t dev validar_dados --var catalogo=SEU_CATALOGO,schema=SEU_SCHEMA_DEV
```

Os valores acima são instruções para seu ambiente. O material não implanta infraestrutura durante sua geração ou na CI principal. Crie o schema e a tabela de teste descritos no laboratório antes de executar o Job; confira permissões da identidade Run as.

## Identidade e permissões

Separe quem implanta de quem executa. O principal de CI precisa das ações de deploy; o principal Run as precisa acessar os dados e executar tarefas. Configure OAuth apropriado ao ambiente ou federação de identidade compatível. Não distribua um token pessoal pelo repositório.

A mesma definição pode ser parametrizada para três targets. Compare o resultado resolvido de cada um: host, root_path, catálogo, schema, identidade, schedules, concorrência e permissões. O modo production não concede acesso por si só nem comprova que a configuração de rede existe.

## Evidência de release

Registre commit, target, saída de validate/deploy, ID do Job, ID do run e resultado de conciliação. A validação estrutural local do YAML só prova que o arquivo pode ser interpretado e possui campos esperados; a CLI autenticada valida mais aspectos e a execução testa o comportamento real.

**Aceite:** executar em dev, provocar uma violação de contrato, demonstrar falha e impedir promoção. Só promover para stage/prod depois das verificações e permissões aplicáveis.

Referências: [bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/), [modos de deploy](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes) e [OAuth M2M](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m).
