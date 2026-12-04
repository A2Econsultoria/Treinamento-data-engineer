# Como estudar

Uma formação do zero exige praticar e explicar. Comece pelos exemplos pequenos: se não conseguir prever o resultado de quatro linhas, uma pipeline de milhões de linhas será difícil de investigar.

## Roteiro

| Etapa | Resultado que você deve demonstrar |
|---|---|
|00| Consulta SQL, função Python e transformação de DataFrame |
|01–02| Arquivo governado convertido em tabela, DML e comparação de versões |
|03| Carga inicial, carga incremental e tratamento observável de erros |
|04–05| Pipeline declarativa com qualidade e aplicação correta de mudanças |
|06| Job com dependências, parâmetros, falha diagnosticada e reparo |
|07| Funções testadas, código versionado e separação de ambientes |
|08| Projeto reconciliado, operável e documentado |

As estimativas dos módulos orientam o planejamento, não são um prazo de aprovação. Reserve tempo para repetir labs, revisar erros e investigar resultados diferentes dos esperados.

## Em cada aula

1. Leia o objetivo e escreva o que espera aprender.
2. Observe o contrato dos dados e tente prever o exemplo.
3. Execute células pequenas e compare o resultado com sua previsão.
4. Resolva o starter sem abrir a solução imediatamente.
5. Faça o quiz e leia a justificativa mesmo quando acertar.
6. Registre uma decisão ou armadilha que poderia afetar um projeto real.

Você pode usar as soluções para destravar o estudo. Depois feche o arquivo e reproduza a lógica com outra regra ou conjunto de valores.

## Autoavaliação

Procure alcançar80% nos quizzes após revisar, sem decorar a ordem das alternativas. O terminal pode embaralhar as perguntas. Uma resposta só está consolidada quando você explica por que as outras opções não resolvem o cenário.

No projeto, junte evidências: comandos, contagens antes/depois, regras de qualidade, interpretação dos erros e comportamento da repetição. Os resultados esperados são referências para os arquivos deste repositório, não uma garantia para fontes alteradas.

## Caderno de decisões

Para cada escolha, responda: qual problema resolve, qual hipótese assume, que verificação comprova o resultado e o que acontece se a hipótese falhar? Exemplos: usar COPY INTO em vez deCTAS; manterSCD2; escolher um gatilho; separar catálogo de desenvolvimento; não repetir automaticamente uma falha de código.
