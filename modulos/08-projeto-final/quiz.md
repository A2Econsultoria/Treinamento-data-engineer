# Quiz — Avaliação final da formação

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. O conjunto tem120 pedidos e227 eventos de status. Esses valores precisam ser iguais?

- **A.** Não; um pedido pode ter vários eventos de status.
- **B.** Sim, ambos precisam representar clientes.
- **C.** Sim, qualquer diferença prova perda de dados.
- **D.** Não, porque contagens nunca podem ser verificadas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

As fontes têm granularidades distintas. Reconcilie cada uma com seu próprio contrato e acompanhe relacionamentos.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 2. Após um join de pedidos com todos os status, a receita aumentou. O que provavelmente aconteceu?

- **A.** A data UTC automaticamente converteu preços.
- **B.** O total de cada pedido foi repetido pelos seus vários eventos.
- **C.** Delta aplicou juros sem configuração.
- **D.** O catálogo duplicou somente o nome da tabela.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Joins um-para-muitos podem multiplicar valores. Agregue na granularidade correta ou selecione o evento apropriado antes.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 3. Há10 clientes iniciais e quatro eventos:2 updates,1 delete e1 new. Quantos clientes atuais se espera?

- **A.** 14.
- **B.** 12.
- **C.** 10.
- **D.** 8.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Atualizações não acrescentam entidades em SCD1; a inclusão compensa a exclusão. A bronze, porém, terá14 eventos.

[Revisar o conteúdo](aulas/01-enunciado.md)

</details>

## 4. Qual regra permite selecionar o cadastro mais recente apesar de eventos fora de ordem?

- **A.** Usar somente a posição física no arquivo.
- **B.** Escolher sempre o maior nome em ordem alfabética.
- **C.** Ignorar a chave do cliente.
- **D.** Sequenciar eventos por uma coluna definida no contrato, com desempate quando necessário.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Uma sequência de negócio explícita é essencial para aplicar CDC corretamente; chegada e ordem lógica podem diferir.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 5. Qual necessidade favorece SCD Type2?

- **A.** Consultar as versões históricas de atributos de uma entidade.
- **B.** Manter apenas o último valor sem histórico.
- **C.** Substituir todo JSON por CSV.
- **D.** Dispensar chaves em CDC.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

SCD2 preserva versões e intervalos; SCD1 mantém o estado atual por chave. A escolha depende do consumo.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 6. O checkpoint acompanha arquivos processados. Ele garante unicidade de pedido_id entre arquivos?

- **A.** Sim, para qualquer conjunto de dados.
- **B.** Não; a unicidade da chave precisa de uma regra adicional.
- **C.** Sim, desde que a tabela seja bronze.
- **D.** Sim, se o arquivo tiver extensãoJSON.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Progresso de streaming e integridade de entidade são responsabilidades diferentes.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 7. Uma linha viola expectativa configurada apenas com EXPECT, sem ação de descarte/falha. O que se espera?

- **A.** A linha sempre será excluída.
- **B.** O workspace inteiro será apagado.
- **C.** A linha pode permanecer e a violação ser registrada.
- **D.** Toda pipeline necessariamente perderá seu checkpoint.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

A ação padrão acompanha a qualidade sem descartar. DROP ROW e FAIL UPDATE expressam políticas diferentes.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 8. Uma conversão falhou e gerou NULL. Qual é a abordagem apropriada para o projeto?

- **A.** Substituir tudo por zero silenciosamente.
- **B.** Ignorar o registro sem registrar rejeição.
- **C.** Excluir todas as fontes da bronze.
- **D.** Aplicar uma política explícita de qualidade/quarentena e reconciliar as contagens.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Ausência após parsing deve ser observada. Rejeitar ou corrigir precisa de regra documentada e evidências.

[Revisar o conteúdo](aulas/01-enunciado.md)

</details>

## 9. Qual objeto declarativo é apropriado para ingestão incremental de arquivos?

- **A.** Uma streaming table com fonte configurada para processamento incremental.
- **B.** Uma view comum que só armazena texto da consulta.
- **C.** Um arquivo README sem execução.
- **D.** Uma lista de tabelas sem fonte.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

STs mantêm dados e progresso de processamento. Views comuns não materializam resultados por conta própria.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 10. Quando uma materialized view precisa manter um agregado correto sobre dados atuais, o mecanismo de refresh será sempre integral?

- **A.** Sim, qualquer MV sempre recria todo catálogo.
- **B.** Não; a plataforma pode escolher estratégia incremental ou recomputação conforme suporte e custo.
- **C.** Não, porque MVs nunca armazenam dados.
- **D.** Sim, porque SQL não suporta incrementos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A estratégia depende da consulta e do ambiente. Não confunda o resultado semântico com uma promessa de implementação fixa.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 11. Qual risco precisa ser considerado antes de full refresh?

- **A.** Ele sempre cria uma cópia do GitHub.
- **B.** Ele garante todas as fontes históricas para sempre.
- **C.** Os dados da origem necessários à reconstrução podem não estar mais disponíveis.
- **D.** Ele substitui permissões do catálogo por acesso público.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Full refresh pode reconstruir estado e reler fontes; retenção da origem e impacto downstream fazem parte da decisão.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 12. Uma tarefa Job usa uma view temporária criada em outra tarefa e falha. Qual correção é apropriada?

- **A.** Assumir que todas as tarefas compartilham a mesma sessão.
- **B.** Aumentar o texto do README.
- **C.** Renomear a view para ouro.
- **D.** Persistir o resultado em tabela ou passar um valor pequeno pelo mecanismo adequado.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Sessões podem ser distintas. Use tabelas para conjuntos de dados e parâmetros/task values para valores pequenos.

[Revisar o conteúdo](aulas/01-enunciado.md)

</details>

## 13. Quando retry automático tem maior chance de ajudar?

- **A.** Em falhas transitórias, com política e limites definidos.
- **B.** Em toda coluna escrita com nome errado.
- **C.** Em qualquer erro de regra de negócio até sumir.
- **D.** Como substituto de testes e correção.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Repetir código incorreto normalmente repete a falha. Retry trata transitoriedade, não substitui diagnóstico.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 14. Um repair com override de parâmetro funcionou. O que ainda deve ser conferido?

- **A.** Se o quiz foi renomeado.
- **B.** Se a configuração persistente também foi corrigida para as próximas execuções.
- **C.** Se todas as tabelas devem ser descartadas.
- **D.** Se Git deixa de ser necessário.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Um override pode valer apenas para aquela execução. A correção durável precisa estar no código/configuração versionados.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 15. Por que COUNT(is_large_order) pode ser inadequado para contar pedidos grandes?

- **A.** Ele conta somentetrue por definição.
- **B.** Ele sempre conta apenasNULL.
- **C.** Ele conta todos os valores não nulos, inclusivefalse.
- **D.** Ele não pode usar coluna booleana em nenhum caso.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Use um predicado ou soma condicional para contar somentetrue. Nome da coluna não altera a semântica deCOUNT.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 16. Qual teste de integração ajuda a validar a ouro comercial?

- **A.** Conferir somente se o arquivoREADME existe.
- **B.** Verificar se o nome da função contém teste.
- **C.** Executar INSERT adicional até os totais baterem.
- **D.** Comparar sua soma de receita com a receita da prata na mesma população.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Reconciliação entre camadas valida a interação e a população processada. Igualdade exige o mesmo escopo/filtros.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 17. Que teste unitário é mais útil para uma função que classifica total>=500 comoALTO?

- **A.** Testar valores abaixo, no limite, acima, nulo e entradas inválidas previstas.
- **B.** Testar apenas o nome do arquivo.
- **C.** Ler toda produção e enviar um email.
- **D.** Copiar a implementação para calcular o esperado.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Casos de fronteira e ausência ajudam a detectar erros. Esperados devem expressar o contrato, não repetir a mesma lógica.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 18. Qual fluxo de Git permite revisar uma mudança antes de integrá-la?

- **A.** Editar produção sem histórico.
- **B.** Branch de trabalho → commits → push → pull request → revisão/testes → merge.
- **C.** Apagar main a cada ajuste.
- **D.** Copiar arquivos por email como controle de versões.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Branches ePRs organizam revisão e evidências de teste antes da integração ao código compartilhado.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 19. Qual diferença caracteriza continuous delivery e continuous deployment?

- **A.** Delivery significa usar apenasCSV e deployment apenasJSON.
- **B.** Deployment dispensa todos os testes.
- **C.** Delivery mantém uma decisão de promoção para produção; deployment automatiza a promoção após verificações.
- **D.** São sinônimos de executar um notebook interativo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Ambos podem automatizar preparação/testes. O passo de promoção para produção distingue os modelos descritos.

[Revisar o conteúdo](aulas/02-avaliacao.md)

</details>

## 20. Qual entrega demonstra que a pipeline é repetível?

- **A.** Mostrar apenas um print de sucesso sem dados.
- **B.** Ocultar as contagens rejeitadas.
- **C.** Alterar manualmente a ouro até parecer correta.
- **D.** Executar lote00, acrescentar lote01 e repetir sem novos dados, reconciliando resultados.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Evidências de primeira carga, incremento e repetição mostram comportamento real; precisam ser conciliadas com as regras.

[Revisar o conteúdo](aulas/01-enunciado.md)

</details>
