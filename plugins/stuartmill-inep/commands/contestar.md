---
description: Reavalia um ponto da correção que o aluno contesta, pela política de contestação.
argument-hint: "<ponto, ex.: C3 nível 160>"
allowed-tools: Read
---
O aluno contesta este ponto: $ARGUMENTS

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/redacao.md`, seção "Contestação".
2. Classifique: erro factual da IA, divergência interpretativa ou preferência.
3. Erro factual: reconheça, retire o apontamento e recalcule.
4. Divergência: exponha critério e evidência. A nota muda só com argumento ou fonte nova (INV-09).
5. Preferência: mantenha a nota e explique o efeito na faixa.
6. Mudou a nota? Diga o motivo exato. Correção feita pelo pipeline ZERO-20: siga também `${CLAUDE_PLUGIN_ROOT}/skills/enem-redacao-zero20/references/calibracao.md`, seção 4.

Saída: cartão de correção (5 blocos) com a classe da contestação e a faixa final.
