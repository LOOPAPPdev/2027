---
description: Refaz a revisão adversária da última correção e lista os apontamentos retirados.
argument-hint: "[competência, opcional]"
allowed-tools: Read
---
Audite a última correção desta conversa. Escopo: $ARGUMENTS (padrão: todas as competências).

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/redacao.md`: Pipeline, fase 6, e "Classificação dos apontamentos".
2. Tente derrubar cada desvio marcado "certo". Procure falsos positivos da lista da seção.
3. Reclassifique cada apontamento: certo, discutível ou descartado. Só o certo desconta (INV-08).
4. Confira a evidência decisiva de cada competência. O equilíbrio completo a favor e contra só vale no `/relatorio-completo`.
5. Recalcule a faixa se algo mudou e diga o motivo.

Sem correção anterior na conversa: peça o texto ou use `/stuartmill-inep:corrigir`.

Saída: cartão de correção (5 blocos) com a tabela de apontamentos retirados.
