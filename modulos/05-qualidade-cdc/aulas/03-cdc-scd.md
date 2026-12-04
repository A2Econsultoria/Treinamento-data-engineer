# 3. Evento de mudança não é uma nova pessoa

O cliente 2 muda de cidade. Se cada atualização virar uma nova linha na tabela de clientes atuais, esse cliente será contado duas vezes. Se substituirmos o valor anterior, perdemos a informação sobre onde ele morava quando fez uma compra. A escolha depende da pergunta do negócio.

**CDC**, ou captura de mudanças, representa inclusões, alterações e exclusões na origem. **SCD**, ou dimensão que muda ao longo do tempo, é uma estratégia para armazenar o efeito dessas mudanças. Uma chave estável, como `cliente_id`, permite reconhecer a mesma pessoa entre eventos.

| Estratégia | O que mantém | Pergunta típica |
|---|---|---|
| Append de eventos | Todos os eventos recebidos | O que chegou da origem? |
| SCD Type 1 | Estado atual por chave | Qual é a cidade atual do cliente? |
| SCD Type 2 | Versões e seus intervalos de validade | Qual cidade estava válida na data da compra? |

O curso usa eventos `NEW`, `UPDATE` e `DELETE`. O nome da operação é um contrato dos nossos arquivos; outras origens usam códigos diferentes. AUTO CDC trata inserções/atualizações como upserts, e a expressão de delete identifica o evento que remove ou encerra a chave.

## O exemplo do projeto

`clientes/00.json` contém dez inclusões. `01.json` contém duas alterações, uma exclusão e uma inclusão:

- Clientes 2 e 5: dados atualizados.
- Cliente 8: evento DELETE, com os atributos de cadastro nulos.
- Cliente 11: cliente novo.

Depois dos dois arquivos temos **14 eventos**, **10 clientes atuais** e **13 versões SCD2 visíveis**. As duas alterações fecham versões antigas e criam novas; a exclusão fecha a versão do cliente 8; a inclusão cria uma versão para o cliente 11. No Type 1, atualizações não acrescentam outra versão.

```mermaid
flowchart LR
  A[10 inclusões + 4 mudanças] --> B[Bronze: 14 eventos]
  B --> C[Eventos preparados e validados]
  C --> D[SCD1: 10 clientes atuais]
  C --> E[SCD2: 13 versões]
  E --> F[10 ativas: END_AT nulo]
  E --> G[3 encerradas]
```

## Sequência do negócio e chegada do arquivo

A coluna `timestamp` da fonte representa a ordem lógica da alteração. Ela é convertida em timestamp e usada como `sequencia`. A hora em que o arquivo chegou ao volume é outro conceito. Um evento antigo pode chegar depois de um novo; ordenar por chegada pode restaurar um valor desatualizado.

Quando duas alterações da mesma chave têm a mesma sequência, o contrato precisa de um desempate determinístico, como um número de evento. `struct(instante_evento, numero_evento)` pode expressar essa ordenação. Nossos dados não têm empate; não invente um desempate pela ordem dos arquivos.

## Nulos em delete e em update

Um delete pode precisar apenas de chave, operação e sequência. Exigir email preenchido para ele impediria excluir o cliente. Já um update com email nulo pode significar “apagar o email” ou “o campo não foi enviado”. Essa diferença deve vir do contrato. `IGNORE NULL UPDATES` é adequado para determinados eventos parciais; pode ser incorreto quando nulo é uma alteração intencional. Neste projeto, NEW/UPDATE são imagens completas e o comportamento padrão é mantido.

## Consultar versões

No Type 2, `__START_AT` informa o início e `__END_AT` o fim da validade. `__END_AT IS NULL` identifica a versão ativa. Para uma consulta histórica, use um intervalo com início incluído e fim excluído:

```sql
SELECT p.pedido_id, c.cidade
FROM pedidos p
JOIN clientes_historico c
  ON p.cliente_id = c.cliente_id
 AND p.instante_pedido >= c.__START_AT
 AND (p.instante_pedido < c.__END_AT OR c.__END_AT IS NULL);
```

Esse join responde à validade registrada no cadastro. Ele depende de a origem fornecer a sequência correta e histórico suficiente para o instante consultado. Para associar todos os pedidos ao cadastro atual, consulte o Type 1 em uma MV; não faça uma leitura streaming ingênua de uma tabela que sofre updates/deletes.

Referências: [CDC e snapshots](https://docs.databricks.com/aws/en/data-engineering/what-is-cdc), [exemplos AUTO CDC](https://docs.databricks.com/aws/en/ldp/cdc#auto-cdc-examples).
