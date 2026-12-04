# Quiz — Pipelines declarativos

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. A bronze tem 100 pedidos. Você publica um arquivo com 20 novos e atualiza uma streaming table. Sem duplicação de negócio, qual total espera?

- **A.** 120 pedidos acumulados
- **B.** 20 pedidos acumulados
- **C.** 100 pedidos acumulados
- **D.** 220 pedidos acumulados

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

A atualização acrescenta os 20 registros ainda não processados aos 100 existentes.

[Revisar o conteúdo](aulas/01-medallion-incremental.md)

</details>

## 2. Uma loja quer guardar o resultado de uma agregação diária e atualizá-lo quando os pedidos mudarem. Qual objeto deste laboratório atende essa intenção?

- **A.** Temporary view
- **B.** Materialized view
- **C.** Arquivo de checkpoint
- **D.** View sem materialização

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A materialized view armazena o resultado da consulta e o mantém por refresh.

[Revisar o conteúdo](aulas/02-objetos-sql-python.md)

</details>

## 3. Qual afirmação sobre Auto Loader evita uma conclusão incorreta sobre duplicação?

- **A.** Ele elimina qualquer pedido_id repetido
- **B.** Ele usa o valor total como chave automática
- **C.** Ele acompanha arquivos processados, mas dois arquivos podem repetir a mesma chave de negócio
- **D.** Ele substitui a necessidade de definir uma política de chave

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Progresso de arquivo e unicidade de negócio são problemas diferentes.

[Revisar o conteúdo](aulas/01-medallion-incremental.md)

</details>

## 4. Você renomeou o arquivo de ouro para começar com 01 e o de bronze para começar com 99. O que define a dependência da execução?

- **A.** A ordem alfabética dos arquivos
- **B.** A hora de criação de cada arquivo
- **C.** A posição do arquivo no editor
- **D.** As referências entre os objetos da pipeline

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O mecanismo analisa as referências e monta o grafo de dependências.

[Revisar o conteúdo](aulas/02-objetos-sql-python.md)

</details>

## 5. A pipeline executou sem erro. O dry run anterior garante que a regra de faturamento está correta?

- **A.** Não; ele valida a definição, mas resultados e regras precisam de conferência
- **B.** Sim, porque dry run executa todos os dados reais
- **C.** Sim, porque não há erro de sintaxe
- **D.** Somente se o arquivo estiver em Python

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

É possível escrever uma consulta válida que calcule a métrica errada.

[Revisar o conteúdo](aulas/03-editor-laboratorio.md)

</details>

## 6. Uma dimensão muda depois de enriquecer pedidos em uma streaming table com stream-static join. O que acontece com os pedidos antigos já processados?

- **A.** Todos são automaticamente atualizados
- **B.** Não são recalculados apenas pela mudança da dimensão; é preciso outra estratégia ou reprocessamento
- **C.** São removidos pelo checkpoint
- **D.** Ocorre sempre uma falha em todos os fluxos

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

O enriquecimento incremental trata novos registros; uma mudança na referência não reescreve por si só as saídas anteriores.

[Revisar o conteúdo](aulas/04-joins-operacao.md)

</details>

## 7. Qual leitura é usada na MV que combina todos os pedidos e eventos de status deste módulo?

- **A.** STREAM nos dois lados, com estado ilimitado
- **B.** Somente o arquivo mais recente de cada lado
- **C.** Leituras sem STREAM, para representar o join dos conjuntos atuais
- **D.** Leitura direta dos checkpoints como tabelas

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

A MV expressa a consulta sobre os estados atuais e pode otimizar seu refresh.

[Revisar o conteúdo](aulas/04-joins-operacao.md)

</details>

## 8. Uma pessoa quer usar full refresh para corrigir qualquer problema. Qual informação precisa considerar primeiro?

- **A.** O nome do notebook do consumidor
- **B.** Se o canal tem acentos
- **C.** Se o código está em uma única pasta
- **D.** A disponibilidade do histórico na origem e o efeito sobre dados e estado da pipeline

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Reconstruir pode limpar estado e reler a fonte; sem os dados antigos, não há garantia de recuperar o mesmo conteúdo.

[Revisar o conteúdo](aulas/03-editor-laboratorio.md)

</details>

## 9. Qual função decorada é adequada como definição de dataset Python?

- **A.** Uma função que retorna um DataFrame sem chamar write, collect ou start
- **B.** Uma função que usa display e retorna None
- **C.** Uma função que inicia o stream com start e guarda o handle
- **D.** Uma função que apaga a tabela antes de cada execução

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O mecanismo controla planejamento e execução; a função fornece a consulta como DataFrame.

[Revisar o conteúdo](aulas/02-objetos-sql-python.md)

</details>

## 10. Ao agendar uma pipeline que precisa terminar após cada atualização, qual conjunto de decisões faz sentido?

- **A.** Continuous e horário sem conferir fuso
- **B.** Triggered, fuso explícito e identidade Run as com permissões adequadas
- **C.** Continuous e uma conta sem acesso à fonte
- **D.** Full refresh obrigatório em toda execução

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Triggered executa e termina; fuso e identidade de execução precisam corresponder à operação desejada.

[Revisar o conteúdo](aulas/04-joins-operacao.md)

</details>
