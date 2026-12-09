---
description: Roda o pipeline ZERO-20 (ledger, CCR, RAW schema, dashboard) numa redação e entrega a nota no cartão.
argument-hint: "[tema + redação, ou objetivo: nota | placeholders | dashboard | zero20]"
allowed-tools: Read, Write, Bash(python3:*)
---
Pedido: $ARGUMENTS. Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/enem-redacao-zero20`.

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/enem-redacao-zero20/SKILL.md` e o arquivo de referência do objetivo. Sem objetivo, use `correcao_completa`.
2. Leia `${CLAUDE_PLUGIN_ROOT}/skills/enem-redacao-zero20/references/calibracao.md` antes de dar qualquer nota.
3. Com shell, salve a redação em arquivo e rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/enem-redacao-zero20/scripts/dashboard.py <redacao.txt>` para as contagens. Sem shell, marque `ESTIMATIVA`.
4. Entregue a nota C1–C5 em faixa, no cartão da skill `stuartmill-inep`, com a C1 nos dois modos: (a) no total, (b) diagnóstico. As seções A–J vão em anexo se o aluno pedir `/stuartmill-inep:relatorio-completo`. ZERO, CCR e CPM não viram nota.
5. Registre com `/stuartmill-inep:registrar` só depois da primeira avaliação (INV-12).
