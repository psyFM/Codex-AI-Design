#!/usr/bin/env python3
"""Еженедельная проверка возраста манифеста компонентов (запускает pixso/scripts/weekly.sh, без Claude).

Pixso MCP без сессии Claude недоступен, поэтому скрипт только напоминает: манифест старше
MAX_DAYS — в manifest-changes.md появляется запись «ожидает: выгрузить заново».
В фазе 0 скилл pixso видит её и выгружает библиотеки (references/manifest.md).
"""
import json
import sys
from datetime import date
from pathlib import Path

MAX_DAYS = 7
OUT = Path(__file__).resolve().parent.parent / "references" / "manifest"


def main():
    m = OUT / "manifest.json"
    if not m.exists():
        print("Манифест: файла нет")
        return 0
    data = json.loads(m.read_text(encoding="utf-8"))
    src = data.get("libraryList") or data.get("generated")
    age = (date.today() - date.fromisoformat(src)).days
    changes = OUT / "manifest-changes.md"
    text = changes.read_text(encoding="utf-8") if changes.exists() else ""
    mark = f"## {date.today()}: ожидает: выгрузить заново"
    pending = "ожидает: выгрузить заново" in text.split("применено")[-1]
    if age > MAX_DAYS and pending:
        print(f"Манифест: {age} дн., напоминание уже записано")
    elif age > MAX_DAYS:
        with changes.open("a", encoding="utf-8") as f:
            f.write(f"\n{mark}\n\n- Список библиотек выгружен {src} ({age} дн. назад). Порядок: references/manifest.md, «Как обновить».\n")
        print(f"Манифест: {age} дн., записано напоминание")
    else:
        print(f"Манифест: {age} дн., в порядке")
    return 0


if __name__ == "__main__":
    sys.exit(main())
