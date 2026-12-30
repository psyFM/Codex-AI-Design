#!/usr/bin/env python3
"""Линт макета Pixso: готовит скрипт для eval_script и сводит результаты в отчёт.

Команды (запуск из любой папки):
  python3 -I ~/.claude/skills/pixso-api/scripts/lint.py js <id кадра> [--release 2.1]  > lint.js
      Печатает pixso_lint.js с подставленным id и именами наборов из манифеста.
      Текст целиком передай в mcp__pixso-oauth-mcp__eval_script. Один кадр за вызов.
  python3 -I ~/.claude/skills/pixso-api/scripts/lint.py page-js <id страницы>  > page.js
      Печатает pixso_page_check.js: секции, Comment, оверлеи вне кадра, скриншоты, копии компонентов.
  python3 -I ~/.claude/skills/pixso-api/scripts/lint.py report <lint1.json> [<lint2.json> ...]
          [--layout <check_layout.json>] [--props <query_all_unique_props.json>] [--md <отчёт.md>]
      Сводит ответы eval_script (pixso_lint.js), mcp__pixso-oauth-mcp__check_layout
      и mcp__pixso-oauth-mcp__query_all_unique_props. Печатает таблицу и оценку 0–100.
      Выход 1 — есть «блокирует», 0 — нет.

Правила, серьёзность и почему: ~/.claude/skills/pixso-api/references/lint.md
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = HERE.parent / "references" / "manifest" / "manifest.json"

# правило: (серьёзность, правило скилла pixso, что сделать)
RULES = {
    "notAllowed": ("блокирует", 3, "Компонент из библиотеки без USE (легаси): замени на компонент из библиотеки USE; замены нет — спроси дизайнера"),
    "releaseAbove": ("блокирует", 3, "Компонент из библиотеки релиза выше релиза сценария: возьми версию этого или более раннего релиза"),
    "releaseUnknown": ("вопрос", 3, "Библиотека релиза продукта без USE: номера релиза нет в названии файла Pixso: спроси дизайнера и запусти линт с --release"),
    "inLibrary": ("инфо", 3, "Легаси или версия ниже 6 внутри библиотечного компонента: в кадре не исправить, передай дизайнеру библиотеки"),
    "oldVersion": ("блокирует", 17, "Замени экземпляр на компонент версии 6+ того же назначения"),
    "detached": ("блокирует", 12, "Верни экземпляр компонента вместо разъединённого кадра (detachedInfo); по имени — проверь глазами"),
    "toolbarOverflow": ("важно", 12, "Кнопки тулбара не влезают: в 🛠️ toolbar left items поставь numberOfButtons по ширине и showMore = true, остальные действия — в «⋮»"),
    "hex": ("важно", 13, "Привяжи заливку или обводку к переменной product_colors"),
    "textNoStyle": ("важно", 13, "Привяжи текст к текстовому стилю или замени на свойство компонента"),
    "noAutoLayout": ("важно", 21, "Включи auto layout: ровность держит раскладка, а не координаты"),
    "serviceName": ("важно", 15, "Дай имя по смыслу (английское, как в продукте)"),
    "rootName": ("важно", 15, "Назови экран «Раздел — NN. Состояние»"),
    "hiddenOwn": ("важно", 17, "Удали скрытый слой (фрагмент 7) или сделай его свойством компонента"),
    "unknownVersion": ("важно", 17, "У компонента Hexa-UI нет версии в свойствах: не бери, пока дизайнер не подтвердит"),
    "hiddenInInstance": ("инфо", 17, "Удалить нельзя без разъединения: число в отчёт, предложи улучшить компонент"),
    "hiddenByProp": ("норма", 17, "Скрыто свойством компонента — это состояние, не мусор"),
    "layout": ("важно", 20, "Проблема раскладки от check_layout: смотри кадр в натуральную величину"),
    # проверка страницы (pixso_page_check.js): ошибки образцов дизайнеров, которые не повторяем
    "noCard": ("блокирует", 11, "Поставь библиотечную «Карточку задачи» над секциями: она нужна на каждой странице с макетами, без исключений"),
    "outsideSection": ("важно", 16, "Перенеси в секцию сценария; вне секций только карточка задачи"),
    "noComment": ("важно", 9, "Добавь Comment под кадром: что за состояние и по какому правилу"),
    "commentName": ("важно", 15, "Назови подпись под кадром «Comment»"),
    "commentNotComponent": ("важно", 9, "Замени подпись на экземпляр Flow bar / Annotation из [B2B][USE] Hexa-UI Tools"),
    "cardNotLibrary": ("важно", 11, "Поставь библиотечную «Карточка задачи» из [B2B][USE] Hexa-UI Tools"),
    "overlayOutsideFrame": ("важно", 9, "Окно, поповер, тултип клади внутрь кадра с абсолютной позицией (схема файла)"),
    "raster": ("важно", 13, "Замени картинку-скриншот живым экраном из компонентов"),
    "stateCopies": ("важно", 22, "Сведи копии в один локальный компонент, состояние — свойством"),
    "lorem": ("важно", 8, "Замени заглушку реалистичными данными"),
    "widthMismatch": ("вопрос", 10, "Кадры одного ряда разной ширины: проверь, что так задумано (много столбцов — правило 24)"),
}
WEIGHT = {"блокирует": 15, "важно": 3, "вопрос": 1}


GENERIC = {"group", "title", "label", "actions", "footer", "cursor", "measure", "statuses", "textarea", "divider"}


def known_names():
    if not MANIFEST.exists():
        return []
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    names = set()
    for c in data.get("components", []):
        n = c.get("name", "")
        # короткие и служебные имена дают ложные срабатывания
        # «(Detach me)» и «✂️» разъединять разрешено (метки библиотеки); общие слова дают ложные срабатывания
        if (len(n) >= 5 and not re.match(r"^[._🛠️\d❌]", n) and " / " not in n and n.lower() not in GENERIC
                and not re.search(r"Detach me|✂️|example", n, re.I)):
            names.add(n)
    return sorted(names)


def cmd_page_js(page_id):
    sys.stdout.write((HERE / "pixso_page_check.js").read_text(encoding="utf-8").replace("__PAGE_ID__", page_id))


def cmd_js(frame_id, release=""):
    src = (HERE / "pixso_lint.js").read_text(encoding="utf-8")
    src = src.replace("__RELEASE__", release).replace("__FRAME_ID__", frame_id).replace("__KNOWN__", json.dumps(known_names(), ensure_ascii=False))
    sys.stdout.write(src)


def describe(e):
    if not isinstance(e, dict):
        return str(e)
    label = e.get("name") or e.get("n") or e.get("t") or e.get("base") or e.get("section") or ""
    extra = f" ({e['why']})" if e.get("why") else f" v{e['ver']}" if e.get("ver") else (f" {e['hex']}" if e.get("hex") else "")
    if e.get("copies"):
        extra = " → " + ", ".join(e["copies"][:3])
    elif e.get("widths"):
        extra = " " + "/".join(map(str, e["widths"]))
    return f"{e.get('id', '')} {label}{extra}".strip()


def load(path):
    text = Path(path).read_text(encoding="utf-8")
    start = min([i for i in (text.find("{"), text.find("[")) if i >= 0], default=0)
    try:
        return json.loads(text[start:])
    except json.JSONDecodeError:
        end = max(text.rfind("}"), text.rfind("]")) + 1
        return json.loads(text[start:end])


def layout_problems(data):
    """check_layout отвечает списком проблем; формат ответа не документирован — считаем гибко."""
    if isinstance(data, dict):
        for k in ("problems", "issues", "results", "data"):
            if isinstance(data.get(k), list):
                return data[k]
        return [data] if data else []
    return data if isinstance(data, list) else []


def cmd_report(args):
    NOT_GIVEN = object()
    lints, layout, props, md = [], NOT_GIVEN, NOT_GIVEN, None
    it = iter(args)
    for a in it:
        if a == "--layout":   # можно несколько: по одному на кадр
            data = load(next(it))
            layout = (layout if isinstance(layout, list) else []) + layout_problems(data)
        elif a == "--props":
            props = load(next(it))
        elif a == "--md":
            md = next(it)
        else:
            lints.append(load(a))
    rows, score, blocking = [], 100, 0
    for L in lints:
        if "error" in L:
            rows.append(("блокирует", "—", "lint", L["error"], "", "Проверь id кадра и запусти линт заново"))
            blocking += 1
            score -= WEIGHT["блокирует"]
            continue
        fr = L.get("frame") or {"name": "страница «" + L["page"]["name"] + "»"}
        if L.get("partial"):
            rows.append(("вопрос", "—", "partial", f"{fr['name']}: обход остановлен по времени ({L['visited']} узлов)", "", "Линтуй вложенные кадры по отдельности"))
        for rule, n in L["counts"].items():
            if not n or rule not in RULES:
                continue
            sev, num, todo = RULES[rule]
            ex = L.get("examples", {}).get(rule, [])
            if rule == "detached" and ex and all(e.get("how") == "имя" for e in ex):
                sev = "вопрос"
            sample = ", ".join(describe(e) for e in ex[:3])
            rows.append((sev, num, rule, f"{fr['name']}: {n}", sample, todo))
            score -= WEIGHT.get(sev, 0) * min(n, 5)
            blocking += sev == "блокирует"
    if layout is not NOT_GIVEN:
        probs = layout_problems(layout)   # check_layout отвечает null, когда проблем нет (проверено 20.11.2026)
        if not probs:
            rows.append(("норма", 20, "layout", "check_layout: 0", "", "—"))
        else:
            sample = "; ".join(json.dumps(p, ensure_ascii=False)[:80] for p in probs[:3])
            sev, num, todo = RULES["layout"]
            rows.append((sev, num, "layout", f"check_layout: {len(probs)}", sample, todo))
            score -= WEIGHT[sev] * min(len(probs), 5)
    if props is not NOT_GIVEN and props is not None:
        txt = json.dumps(props, ensure_ascii=False)
        hexes = sorted(set(re.findall(r"#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?\b", txt)))
        rows.append(("инфо", 13, "props", f"query_all_unique_props: {len(hexes)} цветов (вместе с цветами внутри экземпляров)", ", ".join(hexes[:8]), "Свои узлы с цветом вне переменных показывает проверка hex"))
    score = max(0, score)
    order = {"блокирует": 0, "важно": 1, "вопрос": 2, "инфо": 3, "норма": 4}
    rows.sort(key=lambda r: order.get(r[0], 9))
    lines = [f"Оценка: {score}/100. Блокирующих правил: {blocking}.", "",
             "| Серьёзность | Правило | Проверка | Сколько | Примеры (id) | Что сделать |", "| --- | --- | --- | --- | --- | --- |"]
    lines += [f"| {r[0]} | {r[1]} | `{r[2]}` | {r[3]} | {r[4]} | {r[5]} |" for r in rows]
    for L in lints:
        if "api" in L and not L["api"].get("componentPropertyReferences"):
            lines.append("\nВнимание: Pixso не отдал componentPropertyReferences — скрытые слои «от свойства» не отличить от мусора, проверь глазами.")
            break
    out = "\n".join(lines) + "\n"
    print(out)
    if md:
        Path(md).write_text(out, encoding="utf-8")
    return 1 if blocking else 0


def main(argv):
    if len(argv) >= 2 and argv[0] == "js":
        rel = argv[argv.index("--release") + 1] if "--release" in argv else ""
        cmd_js(argv[1], rel)
        return 0
    if len(argv) >= 2 and argv[0] == "page-js":
        cmd_page_js(argv[1])
        return 0
    if len(argv) >= 2 and argv[0] == "report":
        return cmd_report(argv[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
