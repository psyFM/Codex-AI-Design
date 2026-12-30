#!/bin/bash
# Установщик набора скиллов pixso (pixso, pixso-api, ngfw-plan, ngfw-mockups, hexa-ui) для Claude Code и Codex.
#
# Установка из архива:
#   mkdir -p ~/pixso-install && tar -xzf pixso-skill-claude.tar.gz -C ~/pixso-install
#   bash ~/pixso-install/install.sh
# Проверка уже установленного набора (ничего не меняет):
#   bash ~/.claude/skills/pixso/scripts/install.sh --check
#
# Флаги (для запуска из Claude/Codex, где нельзя отвечать на вопросы):
#   --name "Имя Фамилия"   записать автора (local/author.txt)
#   --schedule / --no-schedule   еженедельная проверка Storybook, паттернов, библиотеки (macOS)
#   --hook / --no-hook     напоминание о журнале замечаний (только Claude Code)
#   --check                только проверить установку
#
# Что делает: раскладывает скиллы и ~/hexa-ui-local по местам; прежнюю версию убирает в резерв и возвращает из неё
# личные данные (автор, журнал замечаний, журнал правок ядра, эталонные кейсы, новые выгрузки паттернов);
# спрашивает имя; проверяет зависимости; по желанию ставит расписание и хук; в конце проверяет набор.
set -uo pipefail
SUITE="pixso pixso-api ngfw-plan ngfw-mockups hexa-ui"
NAME="" SCHEDULE="" HOOK="" CHECK=0
while [ $# -gt 0 ]; do
  case "$1" in
    --name) NAME="${2:-}"; shift ;;
    --schedule) SCHEDULE=yes ;; --no-schedule) SCHEDULE=no ;;
    --hook) HOOK=yes ;; --no-hook) HOOK=no ;;
    --check) CHECK=1 ;;
    *) echo "Неизвестный флаг: $1"; exit 2 ;;
  esac
  shift
done
TTY=0; [ -t 0 ] && TTY=1
ask() { # ask "вопрос" → yes/no; без терминала — no
  [ $TTY -eq 1 ] || { echo no; return; }
  read -r -p "$1 [y/N] " a; case "$a" in [yYдД]*) echo yes ;; *) echo no ;; esac
}
ok() { echo "  ✓ $*"; }
warn() { echo "  ! $*"; }

HERE="$(cd "$(dirname "$0")" && pwd)"
# Откуда ставим: корень распакованного архива (рядом .claude/skills или .codex/skills) или уже установленный набор
if [ -d "$HERE/.claude/skills/pixso" ]; then FLAV=claude; SRC="$HERE/.claude/skills"
elif [ -d "$HERE/.codex/skills/pixso" ]; then FLAV=codex; SRC="$HERE/.codex/skills"
else
  SRC=""; case "$HERE" in *"/.codex/"*) FLAV=codex ;; *) FLAV=claude ;; esac
fi
DEST="$HOME/.$FLAV/skills"
TOOL=$([ $FLAV = claude ] && echo "Claude Code" || echo "Codex")
echo "Набор pixso для $TOOL → $DEST"

# 1. Раскладка (только из архива и только если архив распакован не прямо в ~)
if [ $CHECK -eq 0 ] && [ -n "$SRC" ] && [ "$(cd "$SRC" && pwd -P)" != "$(mkdir -p "$DEST" && cd "$DEST" && pwd -P)" ]; then
  for s in $SUITE; do
    if [ -L "$DEST/$s" ]; then
      echo "Стоп: $DEST/$s — ссылка на другую папку (это рабочая копия, например у автора набора). Установщик её не трогает."
      exit 1
    fi
  done
  BACKUP="$HOME/.$FLAV/skills-backup/$(date +%F-%H%M%S)"
  for s in $SUITE; do
    [ -d "$DEST/$s" ] && { mkdir -p "$BACKUP"; mv "$DEST/$s" "$BACKUP/"; }
    cp -R "$SRC/$s" "$DEST/"
  done
  ok "скиллы скопированы"
  if [ -d "$HERE/hexa-ui-local" ]; then
    [ -d "$HOME/hexa-ui-local" ] && { mkdir -p "$BACKUP"; mv "$HOME/hexa-ui-local" "$BACKUP/"; }
    cp -R "$HERE/hexa-ui-local" "$HOME/"
    ok "библиотека Hexa UI без сети: ~/hexa-ui-local"
  fi
  if [ -n "${BACKUP:-}" ] && [ -d "$BACKUP/pixso" ]; then
    echo "Прежняя версия убрана в резерв: $BACKUP"
    cp -R "$BACKUP/pixso/local/." "$DEST/pixso/local/" 2>/dev/null && ok "личный слой (автор, предпочтения) возвращён"
    python3 -I "$DEST/pixso/scripts/merge_skills.py" "$BACKUP/pixso" --name "прежняя версия" --apply >/dev/null 2>&1 \
      && ok "журналы и эталонные кейсы прежней версии влиты (отчёт: $DEST/pixso/merge/)" \
      || warn "журналы прежней версии не влиты: запусти merge_skills.py вручную (INSTALL.md)"
    if [ -d "$BACKUP/pixso/patterns-inbox" ]; then
      mkdir -p "$DEST/pixso/patterns-inbox"; cp -Rn "$BACKUP/pixso/patterns-inbox/." "$DEST/pixso/patterns-inbox/" 2>/dev/null
      ok "выгрузки паттернов перенесены"
    fi
  fi
  if [ $FLAV = codex ] && [ -d "$HOME/.agents/skills" ]; then
    for s in $SUITE; do ln -sfn "$DEST/$s" "$HOME/.agents/skills/$s"; done
    ok "ссылки в ~/.agents/skills"
  fi
fi
[ -f "$DEST/pixso/SKILL.md" ] || { echo "Набор не найден в $DEST"; exit 1; }

# 2. Кто работает
AUTHOR="$DEST/pixso/local/author.txt"
mkdir -p "$DEST/pixso/local"
if [ -n "$NAME" ]; then echo "$NAME" > "$AUTHOR"; fi
if [ ! -s "$AUTHOR" ] && [ $CHECK -eq 0 ] && [ $TTY -eq 1 ]; then
  read -r -p "Представься — имя и фамилия (для поля «Автор» в журналах): " n
  [ -n "$n" ] && echo "$n" > "$AUTHOR"
fi
if [ -s "$AUTHOR" ]; then ok "автор: $(cat "$AUTHOR")"; else warn "автор не указан — /pixso спросит при первом запуске"; fi

# 3. Зависимости (только проверка: ничего не ставим без спроса)
echo "Зависимости:"
if command -v node >/dev/null 2>&1; then
  v=$(node -v | sed 's/v//; s/\..*//'); [ "$v" -ge 18 ] 2>/dev/null && ok "Node.js $(node -v)" || warn "Node.js $(node -v): нужна 18+"
else warn "нет Node.js 18+ — нужен для HTML-прототипа: https://nodejs.org"; fi
if command -v python3 >/dev/null 2>&1; then
  python3 -c "import PIL" 2>/dev/null && ok "Pillow" || warn "нет Pillow: python3 -m pip install pillow"
  if python3 -c "import playwright" 2>/dev/null; then
    ok "Playwright"
    # Проверки HTML (html_lint, эвалы) открывают Chromium: без него проверка набора не пройдёт
    python3 - <<'PY' 2>/dev/null && ok "Chromium для Playwright" || warn "нет Chromium для Playwright: python3 -m playwright install chromium"
import os, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    sys.exit(0 if os.path.exists(p.chromium.executable_path) else 1)
PY
  else warn "нет Playwright: python3 -m pip install playwright && python3 -m playwright install chromium"; fi
else warn "нет Python 3"; fi
if [ $FLAV = claude ]; then
  warn "Pixso MCP подключи сам: в Claude Code команда /mcp, сервер pixso-oauth-mcp, вход с правом редактирования файлов"
else
  grep -q "mcp_servers.pixso" "$HOME/.codex/config.toml" 2>/dev/null && ok "Pixso MCP в ~/.codex/config.toml" \
    || warn "Pixso MCP не подключён: блок для ~/.codex/config.toml — в INSTALL.md, затем codex mcp login pixso"
fi

# 4. Расписание и хук
if [ $CHECK -eq 0 ]; then
  if [ "$(uname)" = Darwin ]; then
    [ -z "$SCHEDULE" ] && SCHEDULE=$(ask "Включить еженедельную проверку Storybook, паттернов и библиотеки (понедельник 10:00, без токенов)?")
    [ "$SCHEDULE" = yes ] && bash "$DEST/pixso/scripts/install_weekly_sync.sh" >/dev/null && ok "еженедельная проверка включена"
  fi
  if [ $FLAV = claude ]; then
    [ -z "$HOOK" ] && HOOK=$(ask "Включить напоминание записывать замечания в журнал (хук в ~/.claude/settings.json)?")
    [ "$HOOK" = yes ] && bash "$DEST/pixso/scripts/install_feedback_hook.sh" >/dev/null && ok "напоминание о журнале включено"
  fi
fi
[ "$(uname)" = Darwin ] && { launchctl list 2>/dev/null | grep -q pixso-skill && ok "еженедельная проверка стоит" || warn "еженедельная проверка не стоит: bash $DEST/pixso/scripts/install_weekly_sync.sh"; }

# 5. Проверка набора
echo "Проверка набора:"
if python3 -I "$DEST/pixso/scripts/run_evals.py" 2>&1 | tail -1 | grep -q "Провалов: 0"; then ok "ссылки и эталонные кейсы в порядке"
else warn "проверка не прошла (чаще всего нет Chromium для Playwright, см. «Зависимости»): python3 -I $DEST/pixso/scripts/run_evals.py"; fi

echo
if [ $FLAV = claude ]; then echo "Готово. Перезапусти Claude Code, открой новый чат во вкладке Code и набери /pixso."
else echo "Готово. Перезапусти Codex и вызови \$pixso."; fi
