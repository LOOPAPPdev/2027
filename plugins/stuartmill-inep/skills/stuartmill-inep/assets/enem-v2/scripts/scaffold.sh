#!/usr/bin/env bash
# Cria a estrutura do repositório ENEM Agent a partir desta pasta de entrega.
# Uso: bash scripts/scaffold.sh <destino>
# Não sobrescreve CLAUDE.md nem .claude/rules existentes.
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${1:-}"
[ -n "$DEST" ] || { echo "uso: bash scripts/scaffold.sh <destino>" >&2; exit 2; }

if [ -e "$DEST/CLAUDE.md" ] || [ -d "$DEST/.claude/rules" ]; then
  echo "ERRO: $DEST já tem CLAUDE.md ou .claude/rules. Mesclar à mão; nada foi alterado." >&2
  exit 1
fi

mkdir -p "$DEST"/{.claude/rules,kb,essays,simulados,reports,series,scripts,docs}
cp "$SRC/C_project/CLAUDE.md" "$DEST/CLAUDE.md"
cp "$SRC/C_project/.claude/rules/"*.md "$DEST/.claude/rules/"
cp "$SRC/A_RAG_KB_v2.md" "$DEST/kb/README.md"
cp "$SRC/D_system_prompt_v2.md" "$DEST/docs/D_system_prompt.md"
cp "$SRC/00_LEIAME_V2.md" "$DEST/docs/LEIAME.md"
cp "$SRC/scripts/"*.sh "$DEST/scripts/"

cat > "$DEST/kb/MANIFEST.yaml" <<'YAML'
# Um bloco por documento. Esquema completo em kb/README.md (seção 4).
# Documento sem sha256 não entra no índice.
documents: []
# exemplo:
# - document_id: INEP-CARTILHA-RED-2026
#   collection: INEP_ESSAY_EVALUATION
#   source_type: normative
#   authority_level: N2
#   year: 2026
#   document_version: "18/09/2026"
#   source_url: "https://download.inep.gov.br/publicacoes/institucionais/avaliacoes_e_exames_da_educacao_basica/cartilha_enem_2026.pdf"
#   retrieved_at: "[X]"
#   sha256: "[X]"
#   status: pending_verification
YAML

for d in essays simulados reports series; do : > "$DEST/$d/.gitkeep"; done
echo "OK: estrutura criada em $DEST"
