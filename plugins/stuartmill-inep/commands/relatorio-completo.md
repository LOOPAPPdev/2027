---
description: Relatório de correção em 12 seções, por pedido expresso. Libera os limites de frase.
argument-hint: "[tema + texto, ou usa a última correção]"
allowed-tools: Read, Write, Bash(python3:*)
---
O aluno pediu o relatório completo. Isso libera frases de até 20 palavras e parágrafos de até 90.

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/redacao.md`, seção "Esquema do relatório".
2. Use a última correção da conversa ou corrija $ARGUMENTS primeiro (como `/stuartmill-inep:corrigir`).
3. Escreva as 12 seções, nesta ordem.
4. Se houve pipeline ZERO-20, anexe as seções A–J da skill `enem-redacao-zero20`.
5. Rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/check_style.py <arquivo> --max-frase 20 --max-par 90`.

Saída: relatório de 12 seções e, ao fim, o cartão de correção resumido.
