# Projeto profissional: vendas incrementais com contrato

## Objetivo

Construir uma solução que seja correta, mensurável e implantável. Este projeto integra os módulos09–13 e a base do nível 1.

A loja recebe pedidos e alterações de cadastro em dois lotes. Uma API fornece um atributo complementar; seu transporte de teste pode ser usado no ensaio local, e uma integração real deve ser executada para concluir o critério externo. O consumidor quer faturamento por data/canal com contrato explícito e resultado idempotente.

## Entregas

1. Contrato versionado com granularidade, chave, moeda, timezone, tipos, nulabilidade e evolução.
2. Ingestão incremental com metadados e checkpoint coerente com o destino.
3. Tratamento de repetição e eventos fora de ordem, distinguindo estado atual e histórico.
4. Ouro reconciliada com a prata, sem multiplicar receita em joins.
5. Experimento de performance com plano e pelo menos três medidas por variante.
6. Bundle com targets separados e evidência de deploy/run em dev.
7. Testes unitários e de integração que reprovem um erro introduzido deliberadamente.

O laboratório local executa o contrato e CDC sobre os arquivos reais do repositório, calcula receita decimal, comprova repetição e produz um relatório. A conclusão profissional exige complementar esse relatório com resultados do workspace, do broker/conector escolhido e da promoção de ambiente.

## Sequência

Use os 120 pedidos dos dois lotes e10 clientes ativos depois de CDC. O destino deve conservar pedidos de clientes excluídos segundo a regra de negócio: no projeto, a exclusão do cadastro não apaga vendas já realizadas. Para atributos ausentes, preserve a fato e sinalize o desconhecimento.

Uma atualização atrasada de um cliente excluído não deve ressuscitá-lo. Defina chave e sequência; conserve a informação de exclusão ou use o mecanismo CDC apropriado. Um checkpoint por arquivo, sozinho, não faz esse trabalho.

```mermaid
flowchart LR
    A[Pedidos e mudanças] --> B[Bronze rastreável]
    B --> C[Contrato e estado]
    C --> D[Prata]
    D --> E[Ouro conciliada]
    T[Testes] -. bloqueiam promoção .-> E
    R[Release por commit] -. implanta .-> B
```

## Evidências mínimas

Apresente uma primeira carga, um incremento e uma repetição sem novidade. Compare contagem, chaves e receita. Registre o momento do evento, ingestão e disponibilidade do indicador. Inclua um incidente de schema e um teste com valor inválido, sem esconder rejeições.

**Armadilha:** chamar o projeto de produção porque um Job ficou verde. O status de execução precisa ser acompanhado por verificações do conteúdo e do destino efetivo.

Releia [o contrato](../../12-modelagem-contratos-cdf/README.md) pelo índice do nível se precisar revisar os conceitos.
