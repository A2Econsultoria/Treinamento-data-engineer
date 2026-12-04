# Aula 06 — Fontes enterprise e alterações com MERGE

## Objetivos

- Explicar as arquiteturas de ingestão SaaS e CDC de bancos.
- Distinguir replicação, federação, compartilhamento e escrita direta de eventos.
- Preparar um lote de mudanças determinístico por chave.
- Aplicar inserções, atualizações e exclusões com MERGE.

## A origem não entrega apenas arquivos

Um ERP ou CRM tem regras de autenticação, paginação, limites de leitura, retenção de mudanças e disponibilidade. Um conector gerenciado reduz parte da implementação repetitiva, mas a equipe ainda decide tabelas, frequência, permissões, qualidade e como reconhecer uma sincronização completa.

Em SaaS, uma conexão governada armazena as informações de acesso. Um pipeline consulta a API e escreve o destino. Em conectores CDC de bancos, o desenho acrescenta um gateway de ingestão e armazenamento intermediário para capturar e transportar mudanças. A composição exata depende da origem e do tipo do conector. Consulte [SaaS gerenciado](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/saas-overview) e [bancos com CDC](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview).

```mermaid
flowchart LR
    S[SaaS e API] --> P[Pipeline de ingestão]
    C[Conexão governada] -. acesso .-> P
    P --> T[Tabela de destino]
    B[Banco operacional] --> G[Gateway CDC]
    G --> V[Staging e estado]
    V --> Q[Pipeline de aplicação]
    Q --> U[Tabela de destino]
```

O gateway ajuda a desacoplar captura contínua e aplicação das mudanças. Uma pausa no pipeline não elimina a necessidade de acompanhar retenção da origem e espaço do staging. Se os logs necessários expirarem, talvez seja preciso refazer um snapshot; por isso, uma arquitetura de CDC exige monitorar atraso e capacidade de recuperação.

## Um roteiro de integração que pode ser revisado

Sem provisionar uma conexão real, documente uma fonte de exemplo:

1. Escolha o objeto e sua chave de negócio. Confirme como a fonte representa exclusões.
2. Liste o snapshot inicial e o mecanismo incremental: cursor, change tracking, log CDC ou consulta periódica.
3. Identifique quem administra a credencial e quais objetos podem ser lidos.
4. Desenhe o caminho de rede e a infraestrutura exigida pelo conector escolhido.
5. Defina destino, agenda, monitoramento de atraso e teste de reconciliação.
6. Simule uma inserção, uma atualização, uma exclusão e uma interrupção seguida de retomada.

A aprovação técnica deve ser baseada nessas evidências, não apenas em um status verde na interface. Uma integração pode executar sem erro e ainda deixar uma tabela de fora ou usar uma janela incompleta.

## Outras formas de obter acesso ao dado

| Necessidade | Caminho | O que avaliar |
|---|---|---|
| Replicar dados de aplicação ou banco | Lakeflow Connect | Contrato incremental, exclusões e frescor |
| Consultar uma fonte externa sem migração inicial | Lakehouse Federation | Carga na origem, conectividade e latência da consulta |
| Receber um produto de dados de outra organização | OpenSharing e Marketplace | Licença, atualização, schema e acesso |
| Usar um integrador com suporte à origem | Partner Connect | Recursos criados e responsabilidades do parceiro |
| Aplicação enviar eventos ao destino Delta | Zerobus Ingest | Contrato do produtor, confirmação e repetição |

Federação fornece acesso governado a fontes externas; parte do trabalho pode ocorrer na fonte. Ela não cria, por si só, uma réplica histórica independente. Veja [federação](https://docs.databricks.com/aws/en/query-federation/). OpenSharing permite troca governada de dados e ativos; Marketplace organiza ofertas para descoberta e acesso. Veja [OpenSharing](https://docs.databricks.com/aws/en/opensharing) e [Marketplace](https://docs.databricks.com/aws/en/marketplace/).

Zerobus Ingest recebe eventos de produtores e os escreve em tabelas Delta no Unity Catalog. Esse padrão push atende eventos de aplicações e telemetria sem exigir que este exercício monte um barramento. A semântica de confirmação e a política de repetição precisam fazer parte do desenho do produtor; consulte a [visão geral de Zerobus Ingest](https://docs.databricks.com/aws/en/ingestion/zerobus-overview). Não há cliente Zerobus executável neste módulo porque faltam endpoint e credenciais de uma integração real.

## O problema que MERGE resolve

Nosso arquivo de clientes contém `cliente_id`, `nome`, `email`, `cidade`, `uf`, `operacao` e `timestamp`. O primeiro lote inicializa o cadastro e o segundo traz alterações. O objetivo da tabela de estado atual é manter no máximo uma linha por cliente, refletindo a mudança mais recente conhecida.

Antes de executar MERGE, prepare uma fonte com uma linha por chave. Se duas mudanças do mesmo cliente aparecem no lote, escolha a mais recente pela sequência da origem. Um empate com conteúdos diferentes é uma ambiguidade que exige uma regra; selecionar arbitrariamente “qualquer uma” torna reexecuções difíceis de explicar.

```sql
MERGE INTO clientes_atual AS t
USING alteracoes_preparadas AS s
ON t.cliente_id = s.cliente_id
WHEN MATCHED AND s.operacao = 'DELETE'
  AND s.atualizado_em >= t.atualizado_em THEN DELETE
WHEN MATCHED AND s.operacao <> 'DELETE'
  AND s.atualizado_em >= t.atualizado_em THEN UPDATE SET
  t.nome = s.nome,
  t.email = s.email,
  t.cidade = s.cidade,
  t.uf = s.uf,
  t.atualizado_em = s.atualizado_em
WHEN NOT MATCHED AND s.operacao <> 'DELETE' THEN INSERT
  (cliente_id, nome, email, cidade, uf, atualizado_em)
VALUES
  (s.cliente_id, s.nome, s.email, s.cidade, s.uf, s.atualizado_em);
```

O MERGE é uma operação transacional sobre a tabela de destino. Isso não significa que uma série de três MERGEs em tabelas diferentes vire uma única transação. A fonte também precisa estar correta: múltiplas linhas concorrentes para a mesma chave podem tornar a atualização ambígua. A [documentação de MERGE](https://docs.databricks.com/aws/en/delta/merge) detalha o comportamento.

No [laboratório 05](../laboratorios/05_merge_de_clientes.py), usamos soft delete: uma coluna `excluido` mantém a evidência da exclusão e seu timestamp. A visão de ativos filtra `excluido = false`. Esse desenho evita que um evento antigo ressuscite um cliente fisicamente removido por uma exclusão mais recente. Hard delete, ilustrado acima para explicar a cláusula, exige outra política de retenção de tombstones/ordenação quando há eventos atrasados.

## Evolução de schema

Se a origem passa a enviar `segmento`, a equipe decide se o destino deve receber o campo. A evolução habilitada em um MERGE pode permitir mudanças compatíveis, mas não corrige sozinha dados malformados nem fornece significado para o novo atributo.

```sql
MERGE WITH SCHEMA EVOLUTION INTO destino t
USING fonte s
ON t.cliente_id = s.cliente_id
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;
```

Esse fragmento ilustra a sintaxe; ele não substitui o MERGE de CDC com exclusões, ordenação e lista explícita de colunas do exercício. Avalie suporte do runtime e o contrato de schema antes de trocar a versão controlada por `*`.

## Armadilha: interpretar ausência como exclusão

Um lote incremental com dois clientes alterados não afirma que todos os demais desapareceram. Aplicar `WHEN NOT MATCHED BY SOURCE THEN DELETE` nesse lote apagaria clientes válidos. Essa cláusula só faz sentido quando a fonte representa o conjunto completo relevante, ou quando existe um recorte bem definido e testado.

Ao concluir, prove unicidade da chave, reconcilie o conjunto esperado de ativos, reaplique o mesmo lote e compare o estado. Depois injete uma alteração mais antiga para um cliente atualizado e confirme que o timestamp protege a versão recente. Essas evidências fecham a diferença entre executar um comando e operar uma carga confiável.
