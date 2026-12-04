# Workspace, notebooks e compute

## Objetivo

Encontrar um notebook, selecionar compute, executar uma célula e distinguir código, dados e recursos de execução.

O workspace reúne notebooks, arquivos, consultas, pipelines e Jobs. Uma Git folder mantém arquivos ligados a um repositório. O catálogo organiza dados e outros objetos governados. O compute executa os comandos: abrir um notebook não significa que seus dados estejam armazenados dentro dele.

Clone ou importe a pasta completa do treinamento. Encontre `notebooks/00_configurar.py`. No Databricks, um arquivo com o cabeçalho `# Databricks notebook source` e separadores `# COMMAND ----------` representa um notebook no formato source. Isso permite revisão de código no GitHub. Você pode importá-lo como notebook; não execute arquivos com magics diretamente com `python arquivo.py`.

## Primeira execução

Selecione Serverless quando disponível e preencha os widgets de catálogo e prefixo. Execute uma célula de cada vez com o botão de execução ou Shift+Enter. Em um notebook Python, uma célula iniciada por `%sql` executa SQL; `%md` formata texto e `%run` importa outro notebook para a sessão atual.

```sql
SELECT current_user() AS usuario,
       current_catalog() AS catalogo,
       current_schema() AS schema,
       current_timestamp() AS instante;
```

O resultado identifica o contexto efetivo. Um nome de tabela sem catálogo/schema depende desse contexto. Para rotinas compartilhadas, prefira nomes completos e parâmetros explícitos.

`spark.sql("SELECT 1 AS exemplo").show()` executa SQL a partir do Python. O objeto `spark` é a sessão Spark fornecida pelo ambiente. O helper `dbutils` oferece utilidades do Databricks, incluindo widgets e operações de notebook; ele não existe em um Python local comum.

## Escolha de compute

Serverless reduz a configuração de infraestrutura, mas continua sujeito a permissões, quotas e limites da edição. Compute clássico pode ser necessário para recursos específicos. SQL warehouses atendem consultas SQL e BI. Jobs e pipelines possuem sua própria configuração de execução; selecionar compute interativo não configura automaticamente a produção.

Na Free Edition, pratique os recursos disponíveis e mantenha poucos recursos ativos. Conectores que dependem de infraestrutura clássica e certos recursos administrativos são discutidos conceitualmente nesta trilha. Consulte [as limitações atuais](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations) antes de planejar um exercício enterprise.

## Desenvolvimento e diagnóstico

Leia a primeira mensagem de erro relevante. Uma tabela inexistente normalmente pede revisão do catálogo/schema e da etapa que deveria criá-la. Erro de permissão exige um catálogo autorizado; não se resolve renomeando tabelas aleatoriamente. Se uma variável sumiu, a sessão pode ter reiniciado: execute novamente a configuração necessária.

O assistente disponível no workspace pode explicar código e sugerir consultas. Confira nomes, tipos e resultados; uma sugestão gerada não substitui o contrato de dados nem o teste.

**Exercício:** execute uma consulta SQL e uma célula Python que conte suas linhas. Depois reinicie a sessão e identifique quais variáveis precisam ser recriadas.

Referências: [Notebooks](https://docs.databricks.com/aws/en/notebooks/) e [compute](https://docs.databricks.com/aws/en/compute/).
