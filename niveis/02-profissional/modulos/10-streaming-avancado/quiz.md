# Quiz — Streaming avançado

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. O stream ficou uma hora sem receber eventos. Uma watermark de 10 min avançou necessariamente uma hora?

- **A.** Não;ela depende do progresso do tempo de evento e da execução.
- **B.** Sim;é um relógio de parede.
- **C.** Sim;qualquer checkpoint avança sozinho.
- **D.** Não;watermark é um campo monetário.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Watermark é derivada de eventos observados e tolerância. Não equivale ao relógio de parede.

[Revisar o conteúdo](aulas/01-tempo-estado-watermark.md)

</details>

## 2. Qual operação exige manutenção de estado entre microbatches?

- **A.** Uma projeção simples de coluna.
- **B.** Deduplicação temporal de eventos.
- **C.** Renomear um arquivo README.
- **D.** Selecionar um literal sem agregação.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Deduplicação com estado precisa lembrar chaves entre lotes; projeções simples não têm essa necessidade.

[Revisar o conteúdo](aulas/01-tempo-estado-watermark.md)

</details>

## 3. Um replay reapresenta um ID depois que o estado de deduplicação expirou. O que deve proteger unicidade durável?

- **A.** Apenas o nome do checkpoint.
- **B.** Somente a extensão JSON.
- **C.** Uma regra idempotente no destino ou outro controle durável adequado.
- **D.** A ordem visual das células.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Deduplicação temporal tem janela; uma exigência durável precisa de proteção correspondente.

[Revisar o conteúdo](aulas/01-tempo-estado-watermark.md)

</details>

## 4. Um evento chega além da tolerância. Qual expectativa é correta?

- **A.** Ele sempre será aceito.
- **B.** Ele será guardado para sempre no estado.
- **C.** Ele altera automaticamente a tolerância.
- **D.** Sua aceitação não é garantida;investigue as métricas e a política.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O contrato não deve prometer aceitação de dados excessivamente atrasados.

[Revisar o conteúdo](aulas/01-tempo-estado-watermark.md)

</details>

## 5. Para outer join entre streams, por que o tempo importa?

- **A.** É necessário delimitar quando um registro pode ser considerado sem correspondência.
- **B.** Porque todas as chaves são datas.
- **C.** Porque LEFT JOIN proíbe condições.
- **D.** Porque ocatálogo exige nome UTC.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Estado e limites temporais orientam retenção e emissão de resultados não correspondidos.

[Revisar o conteúdo](aulas/01-tempo-estado-watermark.md)

</details>

## 6. Uma mudança no cadastro estático refaz automaticamente todos os pedidos históricos de um stream-static join?

- **A.** Sim;todo join mantém todas as versões.
- **B.** Não;é preciso escolher estratégia compatível com a visão histórica/atual desejada.
- **C.** Sim;um LEFT JOIN é sempre SCD2.
- **D.** Não;joins não podem usar cadastros.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Enriquecimento incremental não implica reprocessamento de todo o passado.

[Revisar o conteúdo](aulas/01-tempo-estado-watermark.md)

</details>

## 7. Após reiniciar a consulta com o mesmo checkpoint, trocar startingOffsets paraearliest garante replay completo?

- **A.** Sim;essa opção sempre apaga o progresso.
- **B.** Sim;desde que o tópico tenha duas partições.
- **C.** Não;o progresso do checkpoint rege a retomada.
- **D.** Não;porque Kafka não tem offsets.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

startingOffsets orienta a inicialização; retomar e fazer um replay independente são operações distintas.

[Revisar o conteúdo](aulas/02-kafka-replay-e-sinks.md)

</details>

## 8. foreachBatch oferece exactly-once automático para qualquer sistema externo?

- **A.** Sim;por definição dePython.
- **B.** Sim;mesmo com INSERT não idempotente.
- **C.** Sim;dispensa chave e transação.
- **D.** Não;a função pode ser repetida e o sink precisa de uma estratégia adequada.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Reexecução de microbatch é possível. A garantia depende da escrita e do contrato do destino.

[Revisar o conteúdo](aulas/02-kafka-replay-e-sinks.md)

</details>

## 9. O evento é imutável e identificado por ID. Qual estratégia do lab impede duplicação no destino?

- **A.** MERGE que insere apenasIDs ausentes, após tratar repetição no microbatch.
- **B.** Append de toda reapresentação.
- **C.** Remover aleatoriamente metade das linhas.
- **D.** Mudar o nome da coluna ID.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

A estratégia vale para eventos imutáveis. Correções por ID exigiriam sequência e atualização.

[Revisar o conteúdo](aulas/02-kafka-replay-e-sinks.md)

</details>

## 10. Um offset foi removido pela retenção do broker. failOnDataLoss=false o recupera?

- **A.** Sim;recria olog do broker.
- **B.** Não;pode permitir continuidade sem recuperar o dado perdido.
- **C.** Sim;offset é uma chave de backup.
- **D.** Não;porque offsets nunca expiram.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Retenção é uma fronteira de recuperação. Ignorar uma falha não recria registros.

[Revisar o conteúdo](aulas/02-kafka-replay-e-sinks.md)

</details>
