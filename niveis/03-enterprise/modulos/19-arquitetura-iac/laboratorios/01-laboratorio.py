"""Laboratório — Arquitetura e infraestrutura como código. Execute com Python a partir da raiz do repositório.
Ensaio local: não comprova execução de infraestrutura Databricks externa.
"""
from pathlib import Path
import sys
curso_root = next(p for p in Path(__file__).resolve().parents if (p / 'curso.json').is_file())
sys.path.insert(0, str(curso_root / 'niveis/comum'))

# Objetivo: Separar responsabilidades e revisar mudanças Terraform por ambiente.
# 1. Leia as duas aulas e defina entradas, hipóteses e critérios de aceite.
# 2. Implemente o experimento descrito; use recursos próprios m19_*.
# 3. Provoque uma falha de contrato, registre-a e corrija a causa.
# 4. Repita a operação e confira os invariantes documentados.
# 5. Compare com a solução somente depois de tentar; apresente evidências reais.
raise NotImplementedError('Implemente as atividades da aula antes de continuar.')
