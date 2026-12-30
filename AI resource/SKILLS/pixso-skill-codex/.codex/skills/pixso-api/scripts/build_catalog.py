#!/usr/bin/env python3
"""Собирает офлайн-каталог ключей компонентов Pixso из выгрузок harvest-скрипта.

Запуск из папки скилла:
    python3 -I ~/.claude/skills/pixso-api/scripts/build_catalog.py выгрузка1.txt выгрузка2.txt [--source "Имя файла"]...

Входные файлы: результаты eval_script из references/pixso-library/harvest.md
(JSON-массив наборов; допускается текст до и после массива).
Если каталог уже есть, новые выгрузки добавляются к нему, а не заменяют его.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "references" / "pixso-library"
ICON = re.compile(r"^(8|16|24|32|48)\s*/\s*")


def load_dump(path):
    text = Path(path).read_text(encoding="utf-8")
    return json.loads(text[text.index("["): text.rindex("]") + 1])


def main(argv):
    files, sources = [], []
    it = iter(argv)
    for a in it:
        if a == "--source":
            sources.append(next(it))
        else:
            files.append(a)
    if not files:
        sys.exit("Укажи хотя бы один файл выгрузки")

    merged = {}
    catalog_path = OUT / "catalog.json"
    old_sources = []
    if catalog_path.exists():
        old = json.loads(catalog_path.read_text(encoding="utf-8"))
        old_sources = old.get("sources", [])
        for s in old["sets"]:
            sid = s["setKey"] or s["variants"][0]["key"]
            merged[sid] = {"set": s["name"], "setKey": s["setKey"], "desc": f"v {s['version']}" if s["version"] else (s["note"] or ""),
                           "variants": {v["key"]: v["name"] for v in s["variants"]}}
    for f in files:
        for s in load_dump(f):
            sid = s.get("setKey") or s["variants"][0]["k"]
            m = merged.setdefault(sid, {"set": s["set"], "setKey": s.get("setKey"), "desc": s.get("desc", ""), "variants": {}})
            if not m["desc"] and s.get("desc"):
                m["desc"] = s["desc"]
            for v in s["variants"]:
                m["variants"][v["k"]] = v["n"]

    sets = []
    for m in merged.values():
        ver = re.match(r"v\s*([\d.]+)", m["desc"] or "")
        sets.append({
            "name": m["set"],
            "kind": "icon" if ICON.match(m["set"]) else "component",
            "setKey": m["setKey"],
            "version": ver.group(1) if ver else None,
            "note": None if ver else (m["desc"] or "")[:70],
            "variants": [{"name": n, "key": k} for k, n in m["variants"].items()],
        })
    sets.sort(key=lambda x: (x["kind"], x["name"].lower()))

    OUT.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    catalog_path.write_text(json.dumps({"generated": today, "sources": old_sources + sources, "count": len(sets), "sets": sets},
                                       ensure_ascii=False, indent=0), encoding="utf-8")
    comps = [s for s in sets if s["kind"] == "component"]
    icons = [s for s in sets if s["kind"] == "icon"]
    md = ["# Каталог компонентов библиотек USE (офлайн)", "",
          f"Снят {today} скриптом из `harvest.md`. Только компоненты, уже использованные в исходных файлах. "
          "Полные ключи в `catalog.json`. Ключ набора (`setKey`) позволяет импортировать набор целиком.", "",
          f"Компонентов (наборов): {len(comps)}, иконок: {len(icons)}.", "",
          "## Компоненты", "", "| Компонент | Версия | Ключ набора | Известных вариантов |", "| --- | --- | --- | --- |"]
    for c in comps:
        md.append(f"| {c['name']} | {c['version'] or ''} | {'да' if c['setKey'] else 'нет, один компонент'} | {len(c['variants'])} |")
    md += ["", "## Иконки (имена)", "", ", ".join(i["name"] for i in icons), ""]
    (OUT / "CATALOG.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps({"sets": len(sets), "components": len(comps), "icons": len(icons)}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
