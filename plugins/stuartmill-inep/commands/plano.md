---
description: Monta um plano de estudo de 7 dias intercalado, a partir da série registrada.
argument-hint: "[foco opcional: redação | LC | CH | CN | MT]"
allowed-tools: Read, Bash(python3:*)
---
1. Rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py mentor` para ter gargalos e datas de revisão.
2. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/references/mentoria.md`, seção 6 (`/plano`).
3. Monte os 7 dias: alterne redação, áreas e revisão espaçada. Foco pedido: $ARGUMENTS.
4. Cada bloco cita o dado que o justifica. Menos de 3 registros: diga "dados insuficientes" e proponha um plano de coleta.

Saída: cartão Mentor (5 blocos) com a tabela dos 7 dias e um autoteste.
