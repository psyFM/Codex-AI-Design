#!/bin/bash
# Обновляет локальную библиотеку Hexa UI (~/hexa-ui-local) до последней версии из npm.
# Запуск: bash scripts/update_hexa_local.sh   (входит в scripts/weekly.sh)
# Новая версия ставится в шаблон и проверяется сборкой; сборка упала — шаблон возвращается к прежней версии.
# Уже созданные прототипы не меняются: они копии шаблона на момент создания.
set -uo pipefail
LOCAL="${HEXA_LOCAL:-$HOME/hexa-ui-local}"
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$SKILL_DIR/references/hexa-local-changes.md"
[ -d "$LOCAL/template" ] || { echo "Hexa UI: нет $LOCAL/template, пропускаю"; exit 0; }
cd "$LOCAL/template" || exit 0

changed=0
for pkg in @kaspersky/hexa-ui @kaspersky/hexa-ui-icons; do
  cur=$(node -p "JSON.parse(require('fs').readFileSync('node_modules/$pkg/package.json','utf8')).version" 2>/dev/null || echo "")
  new=$(npm view "$pkg" version 2>/dev/null || echo "")
  if [ -z "$new" ]; then echo "Hexa UI: npm недоступен, $pkg остаётся $cur"; continue; fi
  if [ "$cur" = "$new" ]; then echo "Hexa UI: $pkg $cur — актуально"; continue; fi
  echo "Hexa UI: $pkg $cur → $new"
  cp package.json package.json.bak; cp package-lock.json package-lock.json.bak 2>/dev/null || true
  if npm install --no-audit --no-fund --save-exact "$pkg@$new" >/dev/null 2>&1 && npm run build >/dev/null 2>&1; then
    (cd "$LOCAL/packages" && rm -f "$(echo "${pkg#@}" | tr '/' '-')"-[0-9]*.tgz && npm pack "$pkg@$new" >/dev/null 2>&1)
    rm -f package.json.bak package-lock.json.bak
    [ -f "$LOG" ] || printf '# Обновления локальной библиотеки Hexa UI\n\nКогда читать: фаза 0. Новые версии сверху; изменившиеся компоненты сверь с офлайн-копией Storybook.\n\n' > "$LOG"
    tmp=$(mktemp); { head -4 "$LOG"; echo "- $(date +%F): \`$pkg\` $cur → $new (сборка шаблона прошла)"; tail -n +5 "$LOG"; } > "$tmp" && mv "$tmp" "$LOG"
    changed=1
  else
    echo "Hexa UI: $pkg $new не собрался, возвращаю $cur"
    mv package.json.bak package.json; [ -f package-lock.json.bak ] && mv package-lock.json.bak package-lock.json
    npm install --no-audit --no-fund >/dev/null 2>&1
    [ -f "$LOG" ] && echo "- $(date +%F): \`$pkg\` $new не собрался, оставлена $cur" >> "$LOG"
  fi
done
[ "$changed" = 1 ] && sed -i '' "s/^- \`packages\/\`.*/- \`packages\/\` — архивы пакетов последних проверенных версий (обновляются еженедельно)./" "$LOCAL/README.md" 2>/dev/null
exit 0
