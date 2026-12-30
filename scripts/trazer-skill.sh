#!/bin/bash
# Traz a versão oficial da skill sites-fiji (repositório fiji-agentes) para a pasta skill/.
# A skill se edita só no fiji-agentes. Aqui fica a cópia, para o repositório de sites ser completo.
set -e
AQUI="$(cd "$(dirname "$0")/.." && pwd)"
ORIGEM="${1:-$AQUI/../fiji-agentes/skills/sites-fiji}"
test -f "$ORIGEM/SKILL.md" || { echo "RESULTADO: SKILL NÃO ACHADA em $ORIGEM"; exit 1; }
rm -rf "$AQUI/skill/sites-fiji"
mkdir -p "$AQUI/skill"
cp -R "$ORIGEM" "$AQUI/skill/sites-fiji"
find "$AQUI/skill/sites-fiji" -name "__pycache__" -prune -exec rm -rf {} +
V=$(grep -m1 'version:' "$AQUI/skill/sites-fiji/SKILL.md" | tr -d ' "' | cut -d: -f2)
echo "RESULTADO: SKILL TRAZIDA, versão $V"
# Este repositório é público: tira nome de cliente e de site de referência.
python3 "$AQUI/scripts/limpar-para-publico.py"
