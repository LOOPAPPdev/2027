---
description: Corrige uma redação ENEM (C1 a C5 em faixa, nota zero) e entrega o cartão de correção.
argument-hint: "[tema + ano + texto]"
allowed-tools: Read, Write, Bash(python3:*)
---
Corrija a redação em $ARGUMENTS pela skill `stuartmill-inep`.

Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`.

1. Leia `assets/enem-v2/C_project/.claude/rules/redacao.md` (pasta oculta) e `references/response_standard.md`, seção 4.1.
2. Siga a seção "Fluxo de correção" do `SKILL.md`: ficha, nota zero, C1 a C5 com corretores A e B.
3. C1 nos dois modos: (a), com ortografia, é a oficial e entra no total; (b), sem ortografia, vai numa linha de diagnóstico.
4. Faça a primeira avaliação antes de abrir a série (INV-12).
5. Salve o cartão num arquivo temporário e rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/check_style.py <arquivo>`.
6. Registre com `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py add-redacao --data AAAA-MM-DD --tema "..." --ano <ano> --c <centrais> --faixas <faixas> --c1b <C1 (b)>` e rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py mentor`.

Saída: cartão de correção (5 blocos), nota em faixa, aviso INV-01 e linha `REGISTRO`. Sem shell: aplique as regras à mão e diga isso.
