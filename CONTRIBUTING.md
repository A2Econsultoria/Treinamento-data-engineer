# Contribuir com o treinamento

Proponha correções com um exemplo reproduzível. Indique módulo, aula, comando, resultado esperado e resultado observado. Para mudanças de comportamento, cite a documentação oficial aplicável e informe runtime/edição quando relevante.

Mantenha o português brasileiro, explique termos novos e preserve a progressão para iniciantes. Aulas têm objetivo, explicação, exemplo, exercício e armadilha. Laboratórios têm starter e solução separada; um starter incompleto deve sinalizar o que falta em vez de aparentar sucesso.

Quizzes ficam em `quiz.json`, com quatro alternativas, índice correto de0 a3, explicação e referência relativa a uma aula. Registre novos módulos e níveis em `curso.json`; preserve IDs e caminhos existentes. Evite perguntas de memorização de telas e contagens de versões fixas. Inclua cenários de diagnóstico, limites, nulos e contratos de dados.

Antes de propor a mudança:

```bash
python3 scripts/quiz.py --gerar-markdown
python3 scripts/verificar.py
python3 -m unittest discover -s tests -v
```

Se alterar Spark/SQL/pipeline/Jobs, execute também os labs afetados em um workspace e registre evidências. Verificações locais de sintaxe não equivalem à execução no Databricks.

Preserve atribuições e as condições aplicáveis ao material adaptado. Use dados fictícios ou fontes com autorização adequada e diagramas próprios. Não inclua credenciais, exports de conta ou dados de pessoas reais.
