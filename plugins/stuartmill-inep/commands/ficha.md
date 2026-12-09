---
description: Mostra a ficha de entrada da redação e aponta os campos que faltam.
argument-hint: "[tema + texto, opcional]"
allowed-tools: Read
---
Mostre a ficha de entrada antes de qualquer correção.

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/redacao.md`, seção "Fase 0 — ficha de entrada".
2. Liste os campos: tema literal e ano, texto íntegro, autoria e versão, modo da C1, formato.
3. Se $ARGUMENTS trouxer tema ou texto, marque o que já veio e o que falta.
4. Não dê nota aqui. A correção é `/stuartmill-inep:corrigir`.

Saída: lista curta dos campos, sem cartão. Frases de até 12 palavras.
