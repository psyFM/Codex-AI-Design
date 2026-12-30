#!/bin/bash
# Еженедельная проверка: копия Storybook, новые выгрузки паттернов в patterns-inbox/,
# локальная библиотека Hexa UI и возраст манифеста компонентов (скилл pixso-api).
# Запускается по расписанию (scripts/install_weekly_sync.sh) или вручную.
cd "$(dirname "$0")/.." || exit 1
echo "=== $(date '+%Y-%m-%d %H:%M') ==="
/usr/bin/python3 -I scripts/sync_storybook.py || echo "Storybook: проверка не удалась (нет сети или VPN)"
/usr/bin/python3 -I scripts/check_patterns.py
PATH="/opt/homebrew/bin:/usr/local/bin:$PATH" bash scripts/update_hexa_local.sh
/usr/bin/python3 -I ../pixso-api/scripts/manifest_age.py || echo "Манифест: проверка не удалась (нет скилла pixso-api?)"
