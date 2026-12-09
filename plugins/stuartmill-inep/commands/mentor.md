---
description: Mostra evolução, platô, padrões e plano, a partir da série registrada.
argument-hint: "[só redação | só simulado | área LC, CH, CN ou MT]"
allowed-tools: Read, Bash(python3:*)
---
Escopo pedido: $ARGUMENTS.

1. Rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py mentor`. Escopo: `--so redacao` ou `--so simulado`; `--area CH` para uma área; `--modo a` para um modo da C1. Para a tabela, use `/stuartmill-inep:serie`.
   O script acha a pasta da série (variável `ENEM_WORKSPACE`; senão `./meu-enem/series`, se existir, ou `./series`).
2. Siga `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/references/mentoria.md`: menos de 3 registros é "dados insuficientes"; variação até 40 é ruído; platô descreve o dado, a causa é hipótese com teste curto.
3. Entregue no cartão Mentor (5 blocos), até 2 frases de contexto, de 1 a 3 ações e um autoteste. Para o plano de 7 dias, use `/stuartmill-inep:plano`.
