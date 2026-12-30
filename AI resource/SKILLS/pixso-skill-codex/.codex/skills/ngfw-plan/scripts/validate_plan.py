#!/usr/bin/env python3
"""Проверяет plan.json до отрисовки: по каталогу экранов, правилам дизайнера и манифесту компонентов.

Запуск: python3 -I ~/.claude/skills/ngfw-plan/scripts/validate_plan.py <plan.json> [--approved]
  --approved  дополнительно требует "approved": true (план подтверждён дизайнером) — перед HTML и Pixso.
Выход 0 — ошибок нет (предупреждения можно показать дизайнеру), 1 — есть ошибки, 2 — файл не читается.
Формат плана и почему каждое правило: ~/.claude/skills/ngfw-plan/references/plan-format.md
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent.parent
PLAYBOOK = HERE.parent / "references" / "screen-playbook.md"
MANIFEST = SKILLS / "pixso-api" / "references" / "manifest" / "manifest.json"

# Решение дизайнера 1 (screen-playbook.md): состояния по умолчанию на любом экране
DEFAULT_STATES = {
    "empty": "пусто (нет записей)",
    "no-results": "поиск без совпадений",
    "loading": "загрузка",
    "error": "ошибка загрузки",
    "no-rights": "нет прав",
    "view-only": "только просмотр",
    "select-one": "выбрана одна строка",
    "select-many": "выбрано несколько строк",
}
SIDEBAR_SIZES = {640, 800, 1200, "flex"}       # решение дизайнера 3
FRAME_NAME = re.compile(r"^(?P<sec>.+) — (?P<nn>\d{2})\. (?P<state>.+)$")  # правило 15
SERVICE = re.compile(r"^(Frame|Group|Auto Layout)\b", re.I)


def archetypes():
    text = PLAYBOOK.read_text(encoding="utf-8")
    block = text.split("## Типы экранов", 1)[1].split("## Общие закономерности", 1)[0]
    return [m.group(1).strip() for m in re.finditer(r"^### (.+)$", block, re.M)]


def ver_key(c):
    v = re.findall(r"\d+", str(c.get("version") or ""))
    return tuple(int(x) for x in v) if v else (-1,)


def manifest_index():
    if not MANIFEST.exists():
        return None
    idx = {}
    for c in json.loads(MANIFEST.read_text(encoding="utf-8"))["components"]:
        idx.setdefault(c["name"].strip().lower(), []).append(c)
    return idx


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    need_approved = "--approved" in argv
    path = Path([a for a in argv if not a.startswith("--")][0])
    try:
        plan = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Не читается {path}: {e}")
        return 2
    err, warn = [], []
    E, W = err.append, warn.append
    kinds = archetypes()
    man = manifest_index()
    if man is None:
        W("Манифеста нет: компоненты не проверены (собери: pixso-api/scripts/build_manifest.py)")

    for k in ("run", "task", "screens"):
        if k not in plan:
            E(f"Нет поля «{k}»")
    out = plan.get("output")
    if out is None:
        W("Нет поля «output»: спроси дизайнера первым вопросом — html, pixso или html+pixso (pixso/SKILL.md, раздел 2)")
    elif out not in ("html", "pixso", "html+pixso"):
        E(f"output = «{out}»: допустимо html, pixso или html+pixso")
    task = plan.get("task", {})
    key = str((plan.get("pixso") or {}).get("file_key") or "").strip(" ….")
    if out in ("pixso", "html+pixso") and not key:
        msg = "pixso.file_key пусто: попроси у дизайнера ссылку на файл Pixso, куда рисовать (pixso/SKILL.md, «Ссылки — спрашивай, не ищи»)"
        E(msg) if need_approved else W(msg)
    if not task.get("tz"):
        E("task.tz пусто: без ТЗ не начинаем (правило 1). Разрешили без ТЗ — запиши это в assumptions и укажи tz: \"нет, разрешено дизайнером\"")
    if need_approved and plan.get("approved") is not True:
        E("План не подтверждён дизайнером (approved ≠ true): HTML и Pixso не начинаем")
    if plan.get("questions") and need_approved:
        open_q = [q for q in plan["questions"] if isinstance(q, dict) and not q.get("answer")]
        if open_q:
            E(f"Открытые вопросы без ответа: {len(open_q)}. Закрой или перенеси в assumptions")

    frames_seen = {}
    for i, s in enumerate(plan.get("screens", []), 1):
        where = f"Экран {i} «{s.get('id', '?')}»"
        a = s.get("archetype")
        if a not in kinds:
            E(f"{where}: тип «{a}» не из каталога экранов. Не придумывай — спроси дизайнера (допустимо: {', '.join(kinds)})")
        if not s.get("section"):
            E(f"{where}: нет section (сценарий = секция, правило 16)")
        if not s.get("local_component"):
            E(f"{where}: нет local_component — содержимое экрана строится на локальном компоненте (правило 22)")
        fr = s.get("frame", {"width": 1920, "height": 900})
        if not fr.get("fragment") and (fr.get("width", 1920) < 1920 or fr.get("height", 900) < 900):   # фрагмент — кадр по содержимому
            E(f"{where}: кадр {fr.get('width')}×{fr.get('height')} меньше 1920×900 (правило 10; много столбцов — шире, правило 24)")
        if fr.get("height", 900) > 900 and not fr.get("why"):
            W(f"{where}: высота {fr['height']} > 900 — напиши причину в frame.why для отчёта (правило 10)")
        sb = s.get("sidebar")
        if a in ("Форма в сайдбаре",) and sb is None:
            E(f"{where}: форма в сайдбаре без размера sidebar (640 по умолчанию, решение 3)")
        if sb is not None and sb not in SIDEBAR_SIZES:
            E(f"{where}: сайдбар {sb} — допустимо 640, 800, 1200, flex (решение 3)")
        if sb in (800, 1200) and not s.get("sidebar_why"):
            W(f"{where}: сайдбар {sb} больше 640 — укажи sidebar_why (много полей, вкладки, таблица, подменю)")

        states = s.get("states", [])
        if not states:
            E(f"{where}: нет состояний")
        kinds_here = {st.get("kind") for st in states}
        skip = s.get("skip", {})
        for k, title in DEFAULT_STATES.items():
            if k not in kinds_here and k not in skip:
                E(f"{where}: нет состояния по умолчанию «{title}» ({k}) и нет причины в skip (решение дизайнера 1, правило 18)")
            if k in skip and not str(skip[k]).strip():
                E(f"{where}: skip.{k} без причины")
        pats = s.get("patterns")
        if not pats:
            E(f"{where}: нет patterns — для экрана выпиши применённые паттерны NGFW/B2B/GUI и правила ДС (правило 4)")
        else:
            for j, pt in enumerate(pats, 1):
                if not isinstance(pt, dict) or pt.get("source") not in ("ngfw", "b2b", "gui", "ds") or not pt.get("topic") or not pt.get("applied"):
                    E(f"{where}: patterns[{j}] — нужны source (ngfw|b2b|gui|ds), topic и applied")
                elif pt.get("deviation"):
                    W(f"{where}: отступление от паттерна «{pt['topic']}»: {pt['deviation']} — покажи дизайнеру (правило 4)")
        if not s.get("corner_cases"):
            E(f"{where}: нет corner_cases — корнер-кейсы рисуются всегда (правило 7)")
        for st in states:
            name = st.get("frame", "")
            m = FRAME_NAME.match(name)
            if not m:
                E(f"{where}: имя кадра «{name}» не по шаблону «Раздел — NN. Состояние» (правило 15)")
            elif SERVICE.match(m.group("state")):
                E(f"{where}: служебное имя кадра «{name}»")
            if name in frames_seen:
                E(f"{where}: кадр «{name}» уже есть в «{frames_seen[name]}»")
            frames_seen[name] = s.get("id")
            if not st.get("comment"):
                E(f"{where}: у кадра «{name}» нет comment — Comment под каждым экраном (правило 9)")

        for c in s.get("components", []):
            cname = (c.get("name") if isinstance(c, dict) else str(c)).strip()
            if man is None:
                break
            found = man.get(cname.lower())
            if not found:
                E(f"{where}: компонент «{cname}» не найден в манифесте. Найди по цепочке (pixso-api, component-search.md) или спроси (правило 5)")
                continue
            ok = sorted((x for x in found if not x["deprecated"]), key=ver_key, reverse=True)   # самая свежая версия первой
            if not ok:
                why = "; ".join(found[0]["deprecatedWhy"])
                E(f"{where}: «{cname}» устарел ({why}) — замени на версию 6+ (правило 17)")
                continue
            if c.get("key") and c["key"] not in {x["key"] for x in found}:
                E(f"{where}: ключ {c['key']} не принадлежит «{cname}» в манифесте")
            elif c.get("key") and c["key"] not in {x["key"] for x in ok}:
                E(f"{where}: ключ {c['key']} — устаревшая версия «{cname}», возьми {ok[0]['key']} (v{ok[0].get('version')})")
            elif not c.get("key") and len(ok) > 1:
                W(f"{where}: у «{cname}» в манифесте {len(ok)} актуальных записей — укажи key актуальной: {ok[0]['key']} (v{ok[0].get('version')})")
            props = next((x.get("props") for x in ok if x.get("props")), None)
            for pk, pv in (c.get("props") or {}).items():
                if props is None:
                    break
                d = next((v for k, v in props.items() if k == pk or k.split("#")[0] == pk), None)
                if d is None:
                    E(f"{where}: у «{cname}» нет свойства «{pk}»")
                elif d.get("options") and str(pv) not in d["options"]:
                    E(f"{where}: «{cname}».{pk} = {pv}: допустимо {d['options']}")

    print(f"План {path.name}: экранов {len(plan.get('screens', []))}, кадров {len(frames_seen)}. Ошибок {len(err)}, предупреждений {len(warn)}.")
    for e in err:
        print("  ОШИБКА  " + e)
    for w in warn:
        print("  ВНИМАНИЕ " + w)
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
