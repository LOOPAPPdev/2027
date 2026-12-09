#!/usr/bin/env bash
# Confere os arquivos de instrução do ENEM Agent.
# Uso: bash scripts/check_instructions.sh <raiz-com-CLAUDE.md> [arquivo-do-system-prompt]
set -uo pipefail

ROOT="${1:-}"
DFILE="${2:-}"
[ -n "$ROOT" ] || { echo "uso: bash scripts/check_instructions.sh <raiz> [system_prompt.md]" >&2; exit 2; }

FAIL=0
ok()   { echo "OK    $1"; }
bad()  { echo "FALHA $1"; FAIL=1; }

C="$ROOT/CLAUDE.md"
[ -f "$C" ] && ok "CLAUDE.md existe" || { bad "CLAUDE.md ausente em $ROOT"; exit 1; }

# 1. tamanho
N=$(wc -l < "$C")
[ "$N" -lt 200 ] && ok "CLAUDE.md tem $N linhas (< 200)" || bad "CLAUDE.md tem $N linhas (>= 200)"

# 2. regras por caminho
RULES_DIR="$ROOT/.claude/rules"
for f in "$RULES_DIR"/*.md; do
  [ -f "$f" ] || { bad "nenhuma regra em $RULES_DIR"; break; }
  if [ "$(head -n1 "$f")" = "---" ] && sed -n '2,6p' "$f" | grep -q '^paths:'; then
    ok "$(basename "$f") tem frontmatter com paths"
  else
    bad "$(basename "$f") sem frontmatter com paths"
  fi
done

# 3. regras citadas no CLAUDE.md existem
for r in $(grep -o '\.claude/rules/[a-z_-]*\.md' "$C" | sort -u); do
  [ -f "$ROOT/$r" ] && ok "referência existe: $r" || bad "referência quebrada: $r"
done

# 4. invariantes
IDS=$(printf 'INV-%02d\n' $(seq 1 12))
for id in $IDS; do
  grep -q "^- $id " "$C" || bad "$id ausente ou fora do formato em CLAUDE.md"
done
[ "$FAIL" -eq 0 ] && ok "INV-01 a INV-12 presentes em CLAUDE.md"

# 5. paridade com o system prompt
if [ -n "$DFILE" ]; then
  if [ -f "$DFILE" ]; then
    P=0
    for id in $IDS; do
      grep -q "^$id " "$DFILE" || { bad "$id ausente no system prompt"; P=1; }
    done
    [ "$P" -eq 0 ] && ok "INV-01 a INV-12 presentes no system prompt"
  else
    bad "system prompt não encontrado: $DFILE"
  fi
fi

# 6. pendências esquecidas
if grep -rnE '\bTODO\b|\bFIXME\b' "$C" "$RULES_DIR" >/dev/null 2>&1; then
  bad "há TODO ou FIXME nos arquivos de instrução"
else
  ok "sem TODO ou FIXME"
fi

# 7. informação: placeholders [X] declarados
X=$(grep -o '\[X\]' "$C" "$RULES_DIR"/*.md 2>/dev/null | wc -l)
echo "INFO  placeholders [X] abertos: $X"

[ "$FAIL" -eq 0 ] && echo "RESULTADO: aprovado" || echo "RESULTADO: reprovado"
exit "$FAIL"
