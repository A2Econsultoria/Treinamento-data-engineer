# Quiz — Performance e custos

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. A consulta ficou mais rápida após mudar cluster, filtros e layout ao mesmo tempo. Que conclusão é defensável?

- **A.** Houve melhoria observada, mas o efeito de cada mudança não foi isolado.
- **B.** O clustering foi necessariamente a única causa.
- **C.** O cluster antigo estava sempre incorreto.
- **D.** A igualdade dos resultados deixou de importar.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Um experimento controlado altera uma variável e registra contexto; mudanças simultâneas impedem atribuição causal.

[Revisar o conteúdo](aulas/01-plano-e-experimento.md)

</details>

## 2. Qual ação mede melhor uma expressão de soma que pode ser eliminada se apenas contarmos linhas?

- **A.** Executar apenascount de uma projeção descartada.
- **B.** Consumir o agregado da soma e conferir seu resultado.
- **C.** Ler somente o nome da tabela.
- **D.** Medir o tempo de construção doDataFrame.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Spark é preguiçoso e pode podar expressões não necessárias. A ação precisa exigir o trabalho que se quer medir.

[Revisar o conteúdo](aulas/01-plano-e-experimento.md)

</details>

## 3. Uma chave concentra90% dos registros. Qual evidência fortalece a hipótese de skew prejudicial?

- **A.** Apenas o nome da coluna.
- **B.** Qualquer imagem do catálogo.
- **C.** Tarefas/partições muito desiguais no estágio correspondente.
- **D.** O número de questões do quiz.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Frequência é uma pista; distribuição de tarefas, shuffle e tempo demonstra o impacto operacional.

[Revisar o conteúdo](aulas/01-plano-e-experimento.md)

</details>

## 4. Quando um broadcast explícito pode ser uma escolha inadequada?

- **A.** Sempre que a dimensão tem chave única.
- **B.** Quando o resultado é um agregado pequeno.
- **C.** Quando existe uma cláusulaWHERE.
- **D.** Quando a dimensão não cabe com segurança na memória relevante.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Broadcast deve considerar tamanho e recursos. Forçá-lo indiscriminadamente pode gerar falhas ou piorar execução.

[Revisar o conteúdo](aulas/01-plano-e-experimento.md)

</details>

## 5. AQE significa que o plano inicial sempre será o executado integralmente?

- **A.** Não; a execução pode ser adaptada a estatísticas observadas.
- **B.** Sim;nenhum operador pode mudar.
- **C.** Sim;AQE é apenas outro nome para CSV.
- **D.** Não;AQE elimina a necessidade de resultado correto.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

AQE pode revisar estratégias em runtime. Compare planos e métricas efetivos, preservando semântica.

[Revisar o conteúdo](aulas/01-plano-e-experimento.md)

</details>

## 6. Qual comparação de desempenho é mais confiável?

- **A.** Só a execução mais rápida de cada ambiente.
- **B.** Mesma população e resultado, rodadas repetidas, aquecimento e contexto registrados.
- **C.** Uma consulta com filtro contra outra sem filtro.
- **D.** O tempo de abrir o notebook.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Cache, compute e ação afetam medidas; equivalência e repetição tornam o resultado interpretável.

[Revisar o conteúdo](aulas/01-plano-e-experimento.md)

</details>

## 7. Pode-se combinar livremente liquid clustering, partição estática eZORDER numa mesma tabela?

- **A.** Sim;as três estratégias sempre se somam.
- **B.** Sim;qualquer runtime aceita a combinação.
- **C.** Não;há compatibilidades e restrições de layout que devem ser verificadas.
- **D.** Não;porque nenhuma tabela pode ser otimizada.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Liquid clustering é uma estratégia alternativa com requisitos e incompatibilidades; não aplique receitas cumulativas.

[Revisar o conteúdo](aulas/02-layout-e-custos.md)

</details>

## 8. OPTIMIZE reduziu a latência de leitura, mas aumentou o consumo total do dia. Como avaliar?

- **A.** Ignorar toda manutenção no cálculo.
- **B.** Concluir que leitura rápida é sempre mais barata.
- **C.** Comparar apenas o nome do SKU.
- **D.** Incluir o custo da manutenção e a quantidade de leituras beneficiadas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O benefício depende da frequência e do padrão de consumo; manutenção também consome recursos.

[Revisar o conteúdo](aulas/02-layout-e-custos.md)

</details>

## 9. O custo foi120 e houve6000 registros aceitos. Qual custo por mil?

- **A.** 20 na mesma unidade monetária.
- **B.** 0,02 sem unidade.
- **C.** 120000 automaticamente em reais.
- **D.** 6000DBUs.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

120/6000*1000=20. A moeda/unidade não muda por causa da fórmula.

[Revisar o conteúdo](aulas/02-layout-e-custos.md)

</details>

## 10. Por que uma tabela de poucos milhares de linhas pode não demonstrar ganho de clustering?

- **A.** Porque pequenos dados dispensam correção.
- **B.** O volume e o padrão de leitura podem ser pequenos demais para evidenciar o benefício.
- **C.** Porque clustering sempre impede filtros.
- **D.** Porque o quiz não foi executado.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

O laboratório ensina método; não promete ganho em qualquer volume. Registre a limitação do experimento.

[Revisar o conteúdo](aulas/02-layout-e-custos.md)

</details>
