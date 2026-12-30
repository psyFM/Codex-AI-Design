#!/usr/bin/env python3
"""Собирает манифест компонентов: references/manifest/manifest.json и MANIFEST.md.

Манифест — один список компонентов, по которому проверяются план (ngfw-plan) и макет (линт):
ключ Pixso, набор, варианты, свойства и допустимые значения, версия, пометка устаревших,
соответствие компоненту Hexa UI React.

Запуск:
  python3 -I ~/.claude/skills/pixso-api/scripts/build_manifest.py [--list list.json ...] [--props props.json ...]
  --list   ответ export_manifest.js в режиме list (все компоненты библиотек, источник правды)
  --props  ответы export_manifest.js в режиме props (свойства наборов)
Без аргументов — пересборка из каталога ключей (pixso-library/catalog.json) и прежнего манифеста.
Что изменилось с прошлой сборки, дописывается в references/manifest/manifest-changes.md (отслеживание дрейфа).
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "references" / "manifest"
CATALOG = ROOT / "references" / "pixso-library" / "catalog.json"
STORYBOOK = ROOT.parent / "pixso" / "references" / "storybook" / "INDEX.md"
OVERRIDES = OUT / "overrides.json"   # ручные решения: {"react": {имя Pixso: имя React}, "deprecated": {имя Pixso: почему}}

BAD_PAGE = re.compile(r"🟨|⚪️|⚪|❌|under construction", re.I)
BAD_NAME = re.compile(r"^\s*(❌|_|\.)|deprecated|obsolete|⚠️", re.I)
ICON = re.compile(r"^(8|12|16|24|32|48)\s*/\s*")


def load(path):
    text = Path(path).read_text(encoding="utf-8")
    return json.loads(text[text.index("{"): text.rindex("}") + 1])


def norm(name):
    base = name.split("/")[-1]
    return re.sub(r"[^a-z0-9]", "", base.lower())


def react_index():
    idx = {}
    if STORYBOOK.exists():
        for m in re.finditer(r"^\| (\w+) \| `components/([^`]+)` \|", STORYBOOK.read_text(encoding="utf-8"), re.M):
            name, file = m.group(1), m.group(2)
            key = norm(name)
            if file.startswith("deprecated-"):
                idx.setdefault(key, {"name": name, "file": file, "deprecated": True})
            elif key not in idx or idx[key].get("deprecated"):
                idx[key] = {"name": name, "file": file, "deprecated": False}
    return idx


ALLOWED_LIB = re.compile(r"\[USE\]|^\[NGFW\] Local components$")   # правило 3: только библиотеки со словом USE и локальные NGFW
VERSIONED_LIB = re.compile(r"^\[B2B\]\[USE\] Hexa-UI$")              # у компонентов основной библиотеки версия обязательна (правило 17)


def deprecated_reason(c, have_list):
    why = []
    v = c.get("version")
    if not v and re.match(r"^\s*v?\d+(\.\d+)+\s*$", c.get("desc") or ""):
        v = c["version"] = c["desc"].strip()          # в части наборов версия записана только в описании
    m = re.match(r"\s*v?\s*(\d+)", str(v or ""))
    if m and int(m.group(1)) < 6:
        why.append(f"версия {v} < 6")
    # Почему: каталог ключей собран по файлам дизайнеров и тянет компоненты легаси-библиотек (например [KSC] Menu & Hierarchy).
    # Разрешено только то, что есть в выгрузке библиотек USE (решение дизайнера 20.11.2026).
    if have_list and not c.get("lib"):
        why.append("нет в библиотеках USE")
    elif c.get("lib") and not ALLOWED_LIB.search(c["lib"]):
        why.append(f"библиотека «{c['lib']}» без USE")
    if have_list and c.get("lib") and VERSIONED_LIB.match(c["lib"]) and not m:
        why.append("версия не указана: только 6+, спроси дизайнера")
    if BAD_NAME.search(c["name"]):
        why.append("служебное или устаревшее имя")
    if c.get("page") and BAD_PAGE.search(c["page"]):
        why.append(f"страница «{c['page']}»")
    if re.search(r"deprecated|obsolete|устарел", c.get("desc") or "", re.I):
        why.append("пометка в описании")
    return why


def main(argv):
    lists, props = [], []
    it = iter(argv)
    for a in it:
        if a == "--list":
            lists.append(load(next(it)))
        elif a == "--props":
            props.append(load(next(it)))
        else:
            sys.exit(f"Неизвестный аргумент: {a}\n{__doc__}")
    OUT.mkdir(parents=True, exist_ok=True)
    prev_path = OUT / "manifest.json"
    prev = json.loads(prev_path.read_text(encoding="utf-8")) if prev_path.exists() else {"components": []}

    comps = {}  # ключ набора или компонента -> запись
    # 1. Каталог ключей (снят с рабочих файлов): известные варианты и их ключи
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    for s in cat["sets"]:
        if s["kind"] == "icon":
            continue
        key = s["setKey"] or s["variants"][0]["key"]
        comps[key] = {"name": s["name"].strip(), "key": key, "kind": "set" if s["setKey"] else "component",
                      "lib": None, "page": None, "version": s["version"], "desc": s.get("note") or "",
                      "variants": s["variants"], "props": None, "source": "catalog"}
    # 2. Прежний манифест: свойства, снятые раньше, не теряются
    for c in prev.get("components", []):
        if c["key"] in comps and c.get("props"):
            comps[c["key"]]["props"] = c["props"]
        elif c["key"] not in comps and c.get("source") == "library":
            comps[c["key"]] = c
    # 3. Список библиотек — источник правды по составу, версии и странице
    list_date = None
    for L in lists:
        list_date = L.get("date") or str(date.today())
        for x in L["components"]:
            if ICON.match(x["name"]) or re.search(r"Icons|Illustrations", x.get("lib") or ""):
                continue
            rec = comps.get(x["key"], {"variants": [], "props": None})
            rec.update({"name": x["name"].strip(), "key": x["key"], "kind": "set" if x["type"] == "COMPONENT_SET" else "component",
                        "lib": x["lib"], "page": x.get("page"), "version": x.get("version") or rec.get("version"),
                        "desc": x.get("desc") or rec.get("desc", ""), "source": "library"})
            comps[x["key"]] = rec
    # 4. Свойства и варианты наборов
    for P in props:
        for x in P["components"]:
            rec = comps.setdefault(x["key"], {"name": x["name"], "key": x["key"], "kind": "set", "lib": None, "page": None,
                                              "version": None, "desc": "", "source": "props"})
            if x.get("variants"):
                rec["variants"] = x["variants"]
            rec["variantCount"] = x.get("variantCount", len(rec.get("variants") or []))
            rec["props"] = x["props"]
    # 5. Соответствие React и пометка устаревших
    rindex = react_index()
    ov = json.loads(OVERRIDES.read_text(encoding="utf-8")) if OVERRIDES.exists() else {}
    for c in comps.values():
        service = bool(re.match(r"^\s*[._🛠]", c["name"]))
        r = ov.get("react", {}).get(c["name"]) or (None if service else rindex.get(norm(c["name"])))
        c["react"] = r if isinstance(r, dict) else ({"name": r} if r else None)
        why = deprecated_reason(c, bool(list_date))
        if c["name"] in ov.get("deprecated", {}):
            why.append(ov["deprecated"][c["name"]])
        if c["react"] and c["react"].get("deprecated"):
            why.append("устарел в Storybook")
        c["deprecated"] = bool(why)
        c["deprecatedWhy"] = why
    items = sorted(comps.values(), key=lambda c: c["name"].lower())
    manifest = {"generated": str(date.today()), "libraryList": list_date, "catalog": cat.get("generated"),
                "count": len(items), "components": items}
    prev_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

    # Дрейф: что изменилось с прошлой сборки
    old = {c["key"]: c for c in prev.get("components", [])}
    added = [c["name"] for k, c in comps.items() if k not in old]
    removed = [c["name"] for k, c in old.items() if k not in comps]
    changed = [f"{c['name']}: {old[k].get('version')} → {c.get('version')}" for k, c in comps.items()
               if k in old and old[k].get("version") != c.get("version")]
    if old and (added or removed or changed):
        with (OUT / "manifest-changes.md").open("a", encoding="utf-8") as f:
            f.write(f"\n## {date.today()}: ожидает\n\n- Добавлено: {len(added)} {added[:15]}\n- Удалено: {len(removed)} {removed[:15]}\n"
                    f"- Версия изменилась: {len(changed)} {changed[:15]}\n")

    dep = [c for c in items if c["deprecated"] and not re.match(r"^[._]", c["name"])]
    with_props = sum(1 for c in items if c.get("props"))
    lines = ["# Манифест компонентов", "",
             f"Собран {manifest['generated']}. Список библиотек: {list_date or 'не выгружался (только каталог ключей)'}. Каталог ключей: {manifest['catalog']}.",
             f"Компонентов: {len(items)}, со свойствами: {with_props}, устаревших: {sum(c['deprecated'] for c in items)}, с соответствием React: {sum(1 for c in items if c['react'])}.",
             "", "Искать: `grep -i \"<имя>\" manifest.json` или `python3 -I -c` с `json.load`. Целиком не читай.",
             "Как обновить: [манифест](../manifest.md).", "", "## Устаревшие (не использовать)", "",
             "| Компонент | Версия | Почему |", "| --- | --- | --- |"]
    lines += [f"| {c['name']} | {c.get('version') or '—'} | {'; '.join(c['deprecatedWhy'])} |" for c in dep]
    (OUT / "MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"manifest.json: {len(items)} компонентов, со свойствами {with_props}, устаревших {sum(c['deprecated'] for c in items)}; "
          f"добавлено {len(added)}, удалено {len(removed)}, версия изменилась {len(changed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
