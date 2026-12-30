#!/usr/bin/env python3
"""Проверяет папку patterns-inbox/ на новые выгрузки паттернов (.docx из Confluence).

    python3 -I scripts/check_patterns.py

Для каждого .docx:
  1. Определяет документ по заголовку: UX patterns (NGFW), Паттерны B2B, Общие формулировки в GUI.
  2. Достаёт текст и сравнивает с эталоном references/sources/<doc>.txt.
  3. Есть изменения: пишет разницу в references/sources/<doc>-<дата>.diff, эталон заменяет новым
     (старый сохраняет как <doc>.prev.txt), добавляет запись «ожидает» в references/patterns-changes.md.
  4. Переносит файл в patterns-inbox/processed/.
Справочники (ngfw-ux-patterns.md и др.) скрипт не переписывает: это делает Claude в фазе 0
по записи «ожидает» (см. references/maintenance.md).
"""
import difflib
import re
import shutil
import sys
import zipfile
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
INBOX = ROOT / "patterns-inbox"
SOURCES = ROOT / "references" / "sources"
CHANGES = ROOT / "references" / "patterns-changes.md"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCS = {  # ключ: (признак в заголовке, справочник)
    "ngfw": ("UX patterns (NGFW)", "ngfw-ux-patterns.md"),
    "b2b": ("Паттерны B2B", "b2b-patterns.md"),
    "gui": ("Общие формулировки в GUI", "gui-copy.md"),
}
HEAD = ("# Изменения паттернов и формулировок\n\n"
        "Когда читать: фаза 0. Запись «ожидает» — обнови справочник по файлу разницы, "
        "затем поменяй статус на «применено» и версию в maintenance.md.\n\n")


def extract(path):
    """Текст документа: одна строка на абзац, `[стиль] текст`. Строку даты выгрузки не сравниваем."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    lines = []
    for p in root.iter(f"{W}p"):
        style = p.find(f"{W}pPr/{W}pStyle")
        name = style.get(f"{W}val") if style is not None else ""
        text = "".join(t.text or "" for t in p.iter(f"{W}t")).strip()
        if text:
            lines.append(f"[{name}] {text}")
    return lines


def comparable(lines):
    return [l for l in lines if "Exported on" not in l and not l.startswith("[TOC")]


def classify(lines):
    head = "\n".join(lines[:5])
    for key, (marker, _) in DOCS.items():
        if marker in head:
            return key
    return None


def log(entry):
    prev = CHANGES.read_text(encoding="utf-8")[len(HEAD):] if CHANGES.exists() else ""
    CHANGES.write_text(HEAD + entry + "\n" + prev, encoding="utf-8")


def main():
    INBOX.mkdir(exist_ok=True)
    (INBOX / "processed").mkdir(exist_ok=True)
    SOURCES.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    files = sorted(INBOX.glob("*.docx"))
    if not files:
        print("Новых файлов нет")
        return
    for f in files:
        try:
            lines = extract(f)
        except (zipfile.BadZipFile, KeyError, ET.ParseError) as e:
            print(f"Не прочитан {f.name}: {e}")
            continue
        key = classify(lines)
        if key is None:
            print(f"Не понял, что это за документ: {f.name} (оставлен в папке)")
            continue
        version = (re.search(r"v\s?(\d+)", f.name, re.I) or [None, "?"])[1]
        base = SOURCES / f"{key}.txt"
        old = base.read_text(encoding="utf-8").splitlines() if base.exists() else []
        diff = list(difflib.unified_diff(comparable(old), comparable(lines), "было", "стало", lineterm="", n=1))
        if diff:
            diff_path = SOURCES / f"{key}-{today}.diff"
            diff_path.write_text("\n".join(diff) + "\n", encoding="utf-8")
            if base.exists():
                shutil.copy(base, SOURCES / f"{key}.prev.txt")
            base.write_text("\n".join(lines) + "\n", encoding="utf-8")
            added = sum(1 for l in diff if l.startswith("+") and not l.startswith("+++"))
            removed = sum(1 for l in diff if l.startswith("-") and not l.startswith("---"))
            log(f"## {today} — {DOCS[key][0]} v{version} — ожидает\n\n"
                f"- Файл: `{f.name}`\n- Разница: `references/sources/{diff_path.name}` (+{added} / −{removed} строк)\n"
                f"- Обновить: `references/{DOCS[key][1]}`\n")
            print(f"{f.name}: {DOCS[key][0]}, изменений +{added}/−{removed}")
        else:
            print(f"{f.name}: {DOCS[key][0]}, без изменений")
        shutil.move(str(f), INBOX / "processed" / f"{today}-{f.name}")


if __name__ == "__main__":
    main()
    sys.exit(0)
