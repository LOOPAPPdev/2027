---
description: Mostra evolução, platô, padrões e plano, a partir da série registrada.
argument-hint: "[só redação | só simulado | área LC, CH, CN ou MT]"
---
1. Rode `python3 <SKILL>/scripts/series.py mentor`. Escopo: `--so redacao` ou `--so simulado`; `--area CH` para uma área; `--modo a` para um modo da C1. Para a tabela, rode `series.py show`.
2. Siga `references/mentoria.md`: menos de 3 registros é "dados insuficientes"; variação até 40 é ruído; platô descreve o dado, a causa é hipótese com teste curto.
3. Entregue no cartão Mentor (5 blocos), até 2 frases de contexto, de 1 a 3 ações e um autoteste. Se o aluno pedir `/plano`, monte os 7 dias.

`<SKILL>` é `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Se a variável estiver vazia, descubra com `find / -type d -name stuartmill-inep -path "*skills*" 2>/dev/null | head -1`.
