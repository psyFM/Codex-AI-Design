#!/usr/bin/env python3
"""Проверяет ссылки между файлами набора скиллов pixso: файл существует, якорь (#раздел) есть.

Запуск: python3 -I ~/.claude/skills/pixso/scripts/check_links.py
Проверяет скиллы pixso, pixso-api, ngfw-plan, ngfw-mockups, hexa-ui (без офлайн-копии Storybook).
Выход 0 — битых ссылок нет; 1 — список битых ссылок.
"""
import re
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent.parent
SUITE = ["pixso", "pixso-api", "ngfw-plan", "ngfw-mockups", "hexa-ui"]
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"```.*?```", re.S)


def slug(title):
    t = re.sub(r"[`*_]", "", title.strip().lower())
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        text = FENCE.sub("", path.read_text(encoding="utf-8"))
        seen, out = {}, set()
        for m in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.M):
            s = slug(m.group(1))
            n = seen.get(s, 0)
            out.add(s if n == 0 else f"{s}-{n}")
            seen[s] = n + 1
        cache[path] = out
    return cache[path]


def main():
    bad, total = [], 0
    for name in SUITE:
        root = SKILLS / name
        if not root.exists():
            bad.append(f"{name}: скилл не найден")
            continue
        for f in root.rglob("*.md"):
            if "storybook/components" in str(f) or "node_modules" in str(f):
                continue
            text = FENCE.sub("", f.read_text(encoding="utf-8"))
            for m in LINK.finditer(text):
                t = m.group(1)
                if t.startswith(("http://", "https://", "mailto:")):
                    continue
                total += 1
                path, _, anc = t.partition("#")
                tgt = (f.parent / path).resolve() if path else f
                where = f"{f.relative_to(SKILLS)}: {t}"
                if not tgt.exists():
                    bad.append(f"{where} — нет файла")
                elif anc and tgt.suffix == ".md" and anc not in anchors(tgt):
                    bad.append(f"{where} — нет раздела")
    print(f"Ссылок проверено: {total}, битых: {len(bad)}")
    for b in bad:
        print("  " + b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
