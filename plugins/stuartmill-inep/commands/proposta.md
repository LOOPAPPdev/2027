---
description: Gera uma proposta de redação original no formato ENEM, com motivadores e recorte.
argument-hint: "[eixo, ex.: saúde]"
allowed-tools: Read
---
Gere uma proposta de redação original. Eixo: $ARGUMENTS (sem eixo, escolha um e diga qual).

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/simulado.md`, seção "Proposta de redação gerada".
2. Preencha tema, recorte, motivadores, instruções, rubrica e origem.
3. Motivador real tem fonte verificável. Sem fonte: `[SINTÉTICO]`. Dado numérico sem fonte: `[X]`.
4. Não repita tema oficial como inédito.

Saída: cartão de item (5 blocos) com o rótulo "ORIGINAL GERADO — NÃO OFICIAL INEP".
