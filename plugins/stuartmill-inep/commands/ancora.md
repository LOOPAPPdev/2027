---
description: Compara a última redação com a redação nota 1000 do ano, em paráfrase.
argument-hint: "[ano]"
allowed-tools: Read
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

Compare a redação corrigida nesta conversa com a âncora nota 1000 do ano em $ARGUMENTS (padrão: ano do tema).

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/redacao.md`: Pipeline, fase 4, e Esquema do relatório, item 8.
2. Recupere a âncora do KB do aluno (`kb/`), com `document_id`. A âncora A1 (ENEM 2023) está em `${CLAUDE_PLUGIN_ROOT}/skills/enem-redacao-zero20/references/calibracao.md`, seção 1.
3. Sem âncora do ano: não invente texto. Use o cartão de lacuna (`references/response_standard.md`, seção 4.5).
4. Compare em paráfrase por competência. Citação literal de terceiros: menos de 15 palavras, uma por fonte (INV-10).
5. A comparação não muda a nota sozinha. Mudança de nota exige evidência nova no texto do aluno.

Saída: cartão de correção (5 blocos), com a âncora rotulada [P] ou `[X]`.
