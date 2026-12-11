# Quiz — Integrações e reconciliação

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual sequência evita avançar um cursor antes de preservar a página?

- **A.** Persistir a página e depois registrar o próximo cursor.
- **B.** Registrar o cursor e descartar o corpo.
- **C.** Avançar dez páginas antes de escrever.
- **D.** Usar apenas o número de linhas do README.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Uma falha antes da escrita não pode deixar o checkpoint dizendo que a página já foi preservada.

[Revisar o conteúdo](aulas/01-api-e-jdbc.md)

</details>

## 2. O mesmo cursor é retornado repetidamente. Como o cliente deve reagir?

- **A.** Repetir sem limite.
- **B.** Detectar ausência de progresso e interromper com erro.
- **C.** Considerar todas as páginas comonovas.
- **D.** Apagar o catálogo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Detecção de cursor repetido e limite de páginas evitam loops e consumo indevido.

[Revisar o conteúdo](aulas/01-api-e-jdbc.md)

</details>

## 3. Uma falha ocorre depois de escrever a página, antes de salvar o cursor. Qual risco existe?

- **A.** Nenhum;HTTP sempre é transacional comDelta.
- **B.** O banco automaticamente volta deversão.
- **C.** A página pode ser reapresentada;é necessária idempotência no tratamento.
- **D.** O token muda o conteúdo já escrito.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

A escrita e o checkpoint podem não ser uma transação única. Planeje repetição.

[Revisar o conteúdo](aulas/01-api-e-jdbc.md)

</details>

## 4. Ao receber uma URLnext de outro host, o cliente deve encaminhar seuBearer token automaticamente?

- **A.** Sim;qualquer resposta pode escolher o destino.
- **B.** Sim;HTTPS dispensa validação dehost.
- **C.** Não;tokens só servem em CSV.
- **D.** Não;deve validar o destino e preservar a fronteira de autorização.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Paginação não deve permitir envio de credenciais a um host arbitrário.

[Revisar o conteúdo](aulas/01-api-e-jdbc.md)

</details>

## 5. O banco roda nolocalhost do laptop. Ocompute Databricks usará esse endereço como o mesmo banco?

- **A.** Não;localhost refere-se ao ambiente em que a conexão é executada.
- **B.** Sim;todo computador compartilha localhost.
- **C.** Sim;se a senha estiver correta.
- **D.** Não;JDBC não aceita rede.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

É necessária uma rota/endpoint acessível ao compute com as regras adequadas.

[Revisar o conteúdo](aulas/01-api-e-jdbc.md)

</details>

## 6. Num JDBC particionado, lowerBound eupperBound substituem o filtro de negócio?

- **A.** Sim;sempre removem os registros fora da faixa.
- **B.** Não;orientam particionamento e o recorte deve ser definido pela consulta.
- **C.** Sim;dispensam conferir a origem.
- **D.** Não;porque todos os tipos sãoBOOLEAN.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Não confunda limites de distribuição com a seleção lógica da população.

[Revisar o conteúdo](aulas/01-api-e-jdbc.md)

</details>

## 7. Um conector gerenciado está configurado e verde. O que ainda precisa ser demonstrado?

- **A.** Somente o nome do Job.
- **B.** Nada;configuração prova todos os cenários.
- **C.** Conciliação, atraso e comportamento de inclusão/alteração/exclusão.
- **D.** Que o quiz tem dez questões.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Provisionamento reduz código, mas não comprova conteúdo correto nem retomada.

[Revisar o conteúdo](aulas/02-conectores-cdc-e-reconciliacao.md)

</details>

## 8. Uma extração JDBC agendada lê a tabela completa. Ela é necessariamente CDC?

- **A.** Sim;qualquer agendamento é CDC.
- **B.** Sim;desde que a tabela tenha ID.
- **C.** Não;porque JDBC não lê tabelas.
- **D.** Não;agendamento de batch não produz automaticamente eventos de mudança.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

CDC exige um mecanismo que represente mudanças e sua aplicação coerente.

[Revisar o conteúdo](aulas/02-conectores-cdc-e-reconciliacao.md)

</details>

## 9. Origem e destino têm a mesma contagem, mas preços foram alterados incorretamente. Qual controle faltou?

- **A.** Comparar valores/chaves e a mesma população/fotografia.
- **B.** Apenas repetir COUNT mais vezes.
- **C.** Aumentar o número de conexões.
- **D.** Trocar o nome do schema.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Contagem não detecta toda alteração. Reconciliação precisa refletir as regras e o instante de observação.

[Revisar o conteúdo](aulas/02-conectores-cdc-e-reconciliacao.md)

</details>

## 10. Qual diferença central entre federação e ingestão copiada?

- **A.** Federação sempre faz uma cópia independente completa.
- **B.** Federação consulta a origem e mantém dependência operacional dela.
- **C.** Ingestão nunca grava dados.
- **D.** Ambas dispensam rede e autorização.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A escolha afeta disponibilidade, carga de origem, latência e estratégia de recuperação.

[Revisar o conteúdo](aulas/02-conectores-cdc-e-reconciliacao.md)

</details>
