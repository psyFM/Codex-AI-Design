#!/bin/bash
# Ставит еженедельную проверку Storybook и папки паттернов patterns-inbox/ (macOS, launchd): понедельник 10:00.
# Запуск: bash scripts/install_weekly_sync.sh     Удаление: bash scripts/install_weekly_sync.sh --remove
# Работает без Claude и не тратит токены. Нужна корпоративная сеть или VPN; без сети копия остаётся прежней.
set -euo pipefail
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
LABEL="com.hexa.pixso-skill.storybook-sync"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
launchctl unload "$PLIST" 2>/dev/null || true
if [ "${1:-}" = "--remove" ]; then rm -f "$PLIST"; echo "Удалено: $PLIST"; exit 0; fi
mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<PLIST_END
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array>
    <string>/bin/bash</string><string>$SKILL_DIR/scripts/weekly.sh</string>
  </array>
  <key>StartCalendarInterval</key><dict><key>Weekday</key><integer>1</integer><key>Hour</key><integer>10</integer><key>Minute</key><integer>0</integer></dict>
  <key>StandardOutPath</key><string>$SKILL_DIR/references/weekly.log</string>
  <key>StandardErrorPath</key><string>$SKILL_DIR/references/weekly.log</string>
</dict></plist>
PLIST_END
launchctl load "$PLIST"
echo "Установлено: $PLIST (понедельник 10:00). Журнал: $SKILL_DIR/references/weekly.log"
