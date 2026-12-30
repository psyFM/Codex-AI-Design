#!/usr/bin/env python3
"""Выгружает компактную офлайн-копию компонентов Hexa UI из Storybook.

Запуск (нужна корпоративная сеть или VPN):
    python3 -I scripts/sync_storybook.py
Запасной публичный источник у этого скрипта отсутствует: в публичном Storybook
нет файла manifests/components.json.

Если Storybook не изменился, копия не трогается (обновляется только дата проверки);
--force переписывает всё. Список изменившихся компонентов дописывается
в references/storybook-changes.md.

Результат: references/storybook/INDEX.md, references/storybook/components/*.md,
references/storybook/_meta.json. Старые файлы копии удаляются и пишутся заново.
"""
import hashlib
import json
import re
import shutil
import sys
import subprocess
from datetime import date
from pathlib import Path

# Адрес /v6/ переадресует сюда же (проверено 26.11.2026): это одна и та же сборка внутреннего @kl/hexa-ui v6
BASE = "https://storybook.s1.ksc-web.avp.ru/hexa-ui"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "references" / "storybook"


def fetch(path):
    # curl берёт корпоративный сертификат из системного хранилища, Python-модуль ssl его не видит
    res = subprocess.run(
        ["curl", "-sSf", "-m", "90", f"{BASE}/{path}"], capture_output=True
    )
    if res.returncode != 0:
        raise RuntimeError(f"curl {path}: {res.stderr.decode('utf-8', 'replace').strip()}")
    return res.stdout


def cell(text, limit=160):
    text = re.sub(r"\s+", " ", str(text or "")).strip().replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def type_text(t):
    if not t:
        return ""
    if t.get("name") == "enum" and isinstance(t.get("value"), list):
        vals = [v.get("value", "") for v in t["value"] if isinstance(v, dict)]
        if vals and len(vals) <= 14:
            return " / ".join(v.strip('"') for v in vals)
    return t.get("raw") or t.get("name") or ""


def first_sentence(text):
    text = re.sub(r"\s+", " ", text or "").strip()
    m = re.match(r"(.+?[.!?])(\s|$)", text)
    return (m.group(1) if m else text)[:220]


def from_node_modules(prop):
    decl = prop.get("declarations") or []
    return bool(decl) and all("node_modules" in (d.get("fileName") or "") for d in decl)


def render(comp):
    d = comp.get("reactDocgenTypescript") or {}
    name = d.get("displayName") or comp.get("name") or comp["id"]
    lines = [f"# {name}", "", f"id: `{comp['id']}`"]
    if comp.get("import"):
        lines.append(f"Импорт в React: `{comp['import']}`")
    desc = (comp.get("description") or d.get("description") or "").strip()
    if desc:
        lines += ["", desc]
    props = {k: v for k, v in (d.get("props") or {}).items() if not from_node_modules(v)}
    if props:
        lines += ["", "## Свойства", "", "| Свойство | Значения | По умолчанию | Обяз. | Описание |", "| --- | --- | --- | --- | --- |"]
        for k, v in props.items():
            default = (v.get("defaultValue") or {}).get("value", "")
            lines.append(
                f"| `{k}` | {cell(type_text(v.get('type')), 120)} | {cell(default, 40)} | "
                f"{'да' if v.get('required') else ''} | {cell(v.get('description'))} |"
            )
    stories = comp.get("stories") or []
    if stories:
        lines += ["", "## Примеры (stories)", ""]
        for s in stories:
            lines.append(f"- {s.get('name')}: `?path=/story/{s.get('id')}`")
    lines += ["", f"Docs онлайн: `{BASE}/?path=/docs/{comp['id']}--docs`", ""]
    return name, desc, "\n".join(lines)


CHANGES = ROOT / "references" / "storybook-changes.md"
CHANGES_HEAD = (
    "# Изменения Storybook Hexa UI\n\n"
    "Когда читать: фаза 0. Новые записи сверху. Изменившиеся компоненты перепроверь "
    "в своих экранах и расскажи дизайнеру.\n\n"
)


def snapshot():
    comp_dir = OUT / "components"
    if not comp_dir.exists():
        return {}
    return {f.stem: hashlib.sha256(f.read_bytes()).hexdigest() for f in comp_dir.glob("*.md")}


def log_changes(before, after):
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(k for k in after if k in before and after[k] != before[k])
    if not (added or removed or changed):
        return None
    lines = [f"## {date.today().isoformat()}", ""]
    for title, items in (("Добавлены", added), ("Удалены", removed), ("Изменились свойства или примеры", changed)):
        if items:
            lines.append(f"- {title} ({len(items)}): " + ", ".join(f"`{i}`" for i in items))
    prev = ""
    if CHANGES.exists():
        text = CHANGES.read_text(encoding="utf-8")
        prev = text[len(CHANGES_HEAD):] if text.startswith(CHANGES_HEAD) else text
    CHANGES.write_text(CHANGES_HEAD + "\n".join(lines) + "\n\n" + prev, encoding="utf-8")
    return {"added": len(added), "removed": len(removed), "changed": len(changed)}


def main():
    raw = fetch("manifests/components.json")
    index = json.loads(fetch("index.json"))
    sha = hashlib.sha256(raw).hexdigest()
    meta_path = OUT / "_meta.json"
    old_meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    if old_meta.get("components_json_sha256") == sha and "--force" not in sys.argv:
        # Ничего не изменилось: отмечаем только дату проверки
        old_meta["checked"] = date.today().isoformat()
        meta_path.write_text(json.dumps(old_meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"changed": False, **old_meta}, ensure_ascii=False))
        return
    comps = json.loads(raw)["components"]
    before = snapshot()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "components").mkdir(parents=True)
    rows = []
    for cid, comp in sorted(comps.items()):
        name, desc, md = render(comp)
        (OUT / "components" / f"{cid}.md").write_text(md, encoding="utf-8")
        rows.append((name, cid, first_sentence(desc)))
    idx = ["# Компоненты Hexa UI (офлайн-копия)", "",
           f"Источник: {BASE}. Получено {date.today().isoformat()}. Это выгрузка для React API.",
           "Названия вариантов в Pixso проверяй через Pixso MCP.", "",
           "| Компонент | Файл | Назначение |", "| --- | --- | --- |"]
    for name, cid, d in rows:
        idx.append(f"| {cell(name, 60)} | `components/{cid}.md` | {cell(d, 200)} |")
    (OUT / "INDEX.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    diff = log_changes(before, snapshot()) if before else None
    meta = {
        "source": BASE,
        "synced": date.today().isoformat(),
        "checked": date.today().isoformat(),
        "components": len(comps),
        "index_entries": len(index.get("entries", {})),
        "components_json_sha256": sha,
    }
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"changed": True, "diff": diff, **meta}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # сеть или формат файла
        sys.exit(f"Не удалось обновить копию: {exc}")
