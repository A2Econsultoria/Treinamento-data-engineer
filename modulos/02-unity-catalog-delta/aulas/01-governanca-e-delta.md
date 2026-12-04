# Governança e formato Delta

## Objetivo

Explicar o que Unity Catalog governa e o que o formato Delta Lake acrescenta aos arquivos de dados.

Unity Catalog organiza objetos, permissões, descoberta e linhagem. Delta Lake é um formato de tabela aberto que combina arquivos de dados com um log de transações. Uma tabela governada pelo UC pode usar formatos diferentes; por isso, “tabela UC” e “tabela Delta” não são sinônimos.

Delta oferece transações ACID: uma operação atômica se conclui integralmente ou falha; regras de consistência e schema protegem a escrita; isolamento coordena concorrência; durabilidade preserva commits concluídos. Isso não verifica automaticamente que um CPF é válido ou que um total faz sentido. Regras de negócio e expectations serão adicionadas depois.

## Schema e evolução

Um schema explícito evita que o tipo mude apenas porque a amostra de hoje difere da de ontem. Schema enforcement rejeita escritas incompatíveis, sujeito às regras de conversão da operação. Schema evolution permite mudanças controladas, como acrescentar uma coluna. Não habilite evolução indiscriminadamente para encobrir uma quebra do contrato.

```sql
CREATE TABLE catalogo.schema.exemplo (
  pedido_id BIGINT,
  cliente_id BIGINT,
  total DECIMAL(12,2)
) USING DELTA;
```

Tipos decimais são úteis para valores monetários. `DOUBLE` representa números em ponto flutuante; a diferença pode aparecer em somas e comparações. Escolha precisão e escala segundo o domínio e teste conversões.

## Tabelas gerenciadas e externas

Em uma tabela gerenciada, a plataforma gerencia o armazenamento dos dados segundo as políticas do catálogo/schema. Em uma externa, a definição aponta para uma localização de armazenamento gerenciada externamente e exige permissões adequadas. Remover uma tabela externa normalmente remove o registro, preservando os arquivos; tabelas gerenciadas têm um ciclo de exclusão próprio. Sempre consulte o comportamento aplicável ao ambiente antes de limpar recursos reais.

Volumes governam arquivos. Não manipule diretamente os arquivos internos de uma tabela Delta para “corrigir” uma linha: isso pode deixar o log e os arquivos inconsistentes. Faça alterações pela API da tabela ou por SQL.

## Governança no fluxo

Bronze pode conter valores inválidos e detalhes operacionais. Prata oferece dados tratados; ouro é direcionado ao consumo. Os grupos que consultam indicadores podem receber acesso às tabelas ouro sem receber o mesmo nível de acesso às fontes. A separação por camada ajuda a organizar, mas não substitui concessões de permissão explícitas.

**Desafio:** desenhe quais grupos precisariam ler ou escrever cada camada em uma empresa. Justifique por que um analista não precisa de permissão para modificar a bronze.

Referências: [Delta Lake](https://docs.databricks.com/aws/en/delta/), [tabelas gerenciadas](https://docs.databricks.com/aws/en/tables/managed) e [tabelas externas](https://docs.databricks.com/aws/en/tables/external).
