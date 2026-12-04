# Modificar dados com SQL

## Objetivo

Inserir, atualizar e excluir linhas conscientemente, verificando a condição e o resultado de cada operação.

Considere uma tabela de teste com `funcionario_id`, `nome` e `cargo`. `INSERT INTO` acrescenta dados; `UPDATE` altera linhas existentes; `DELETE` remove linhas do estado atual. São operações DML e geram commits quando aplicáveis.

```sql
INSERT INTO catalogo.schema.funcionarios (funcionario_id, nome, cargo)
VALUES (5, 'Pessoa Cinco', 'Engenheiro de Dados');

UPDATE catalogo.schema.funcionarios
SET cargo = 'Engenheiro de Dados Sênior'
WHERE funcionario_id = 5;

DELETE FROM catalogo.schema.funcionarios
WHERE funcionario_id = 5;
```

Informe colunas na inserção e use uma chave estável para localizar uma entidade. Nome de pessoa pode se repetir ou mudar. Antes de uma atualização ou exclusão, execute um `SELECT` com o mesmo `WHERE` e confirme quais linhas serão atingidas. A ausência de `WHERE` pode atingir a tabela inteira.

## Atomicidade e limites

Uma operação Delta é atômica no escopo da transação correspondente. Isso não significa que uma sequência arbitrária de comandos em notebooks diferentes seja uma única transação. Se bronze foi atualizada e uma tarefa prata falhou, você precisa de uma estratégia de reexecução e monitoramento.

Repetir `INSERT` pode inserir duplicações. `CREATE TABLE IF NOT EXISTS` não protege inserções subsequentes. No módulo de ingestão, `COPY INTO` acompanha arquivos; no de CDC, `MERGE` e `AUTO CDC` aplicam mudanças por chave e sequência. Escolha o mecanismo segundo o contrato da origem.

## Sobrescrever resultados

Para um pequeno agregado recalculado integralmente, `INSERT OVERWRITE` pode substituir o conteúdo da tabela de destino. `CREATE OR REPLACE TABLE ... AS SELECT` também é comum em exercícios batch. Nenhum deles deve ser adotado como estratégia incremental sem considerar o custo de recomputação e o efeito sobre consumidores.

Uma chave primária declarada pode ter caráter informativo dependendo do recurso e da plataforma; não suponha que ela garante unicidade. Verifique duplicações explicitamente no seu contrato de qualidade.

**Exercício:** acrescente dois funcionários, altere somente um deles e exclua o outro. Confira contagens e conteúdo após cada passo. Se uma contagem permanecer igual, isso prova que os dados não mudaram? Explique por que não.

Referências: [INSERT](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-dml-insert-into), [UPDATE](https://docs.databricks.com/aws/en/sql/language-manual/delta-update) e [DELETE](https://docs.databricks.com/aws/en/sql/language-manual/delta-delete-from).
