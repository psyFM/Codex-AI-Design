#!/bin/bash
# Создаёт новый прототип на Hexa UI из локального шаблона, без сети.
# Запуск: bash ~/hexa-ui-local/new-prototype.sh <папка-нового-проекта>
set -euo pipefail
[ $# -eq 1 ] || { echo "Укажи папку нового проекта"; exit 1; }
[ -e "$1" ] && { echo "Папка уже существует: $1"; exit 1; }
# cp -c: мгновенная копия на APFS, место на диске почти не тратится
cp -Rc "$(cd "$(dirname "$0")" && pwd)/template" "$1" 2>/dev/null || cp -R "$(cd "$(dirname "$0")" && pwd)/template" "$1"
rm -rf "$1/dist" "$1/node_modules/.vite"
echo "Готово: $1. Запуск: cd \"$1\" && npm run dev"
