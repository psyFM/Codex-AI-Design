#!/usr/bin/env python3
"""Автопроверка вёрстки HTML-прототипа в настоящем браузере (Playwright, Chrome).

    python3 -I scripts/html_lint.py <адрес> [--steps states.json] [--src <папка src>] [--out <папка>] [--viewport 1920x900]

Что проверяется на каждом состоянии (дефекты H1–H20 из html-defects.md, правила 21–24):
  Ошибки (блокируют сдачу):
    - ошибки консоли и необработанные исключения;
    - горизонтальная прокрутка у страницы (у таблицы допустима);
    - заводские и тестовые значения в тексте: Label, Lorem, Test 1, undefined, NaN, [object;
    - заголовок столбца обрезан (th: текст шире ячейки);
    - щели или наложения между ячейками шапки таблицы, строки таблицы разной ширины (H11);
    - левые края полей формы одного сайдбара или окна расходятся больше чем на 1 px (H12);
    - интерфейс не светлый (H5);
    - в верхней панели нет меню пользователя (почта, H14);
    - кнопка, поле, таблица или ссылка не из компонентов Hexa (самописный элемент, правило 21);
    - Tab не доходит до видимого элемента или застревает (ловушка клавиатуры).
  Предупреждения:
    - интервал между соседними полями формы не 16 px (H12);
    - у кнопки, поля или ссылки нет доступного имени (часть — внутри компонентов Hexa);
    - заголовок страницы не H5;
    - обрезан текст в ячейке данных;
    - контраст текста ниже 4.5:1 (крупный текст ниже 3:1);
    - у элемента в фокусе нет видимого выделения.
  Исходники (--src): ошибки — `!important`, `.ant-`, ручные hex-цвета; предупреждение — `style={{`. Файлы .tsx/.ts/.css (H9, правило 21).

Состояния: файл --steps — список {"name": "...", "do": [действия]}, действие — один из
  {"click": "селектор или text=Текст"}, {"fill": ["селектор", "значение"]}, {"press": "Enter"}, {"wait": 500}, {"goto": "адрес"}.
Каждое состояние открывается заново с адреса. Без --steps проверяется только первый экран.

Результат: отчёт в консоль и report.json в --out (по умолчанию ./html-lint). Код выхода 1, если есть ошибки.
"""
import json
import re
import sys
from pathlib import Path

PROBE = r"""
() => {
  const R = (e) => e.getBoundingClientRect();
  const vis = (e) => { const r = R(e), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const out = {errors: [], warnings: [], info: {}};
  const E = (rule, msg) => out.errors.push({rule, msg});
  const W = (rule, msg) => out.warnings.push({rule, msg});
  const short = (e) => (e.innerText || e.getAttribute('aria-label') || e.tagName).trim().replace(/\s+/g, ' ').slice(0, 40);

  // страница не прокручивается вбок
  const de = document.documentElement;
  if (de.scrollWidth > innerWidth + 1) E('overflow-x', `страница шире окна: ${de.scrollWidth} > ${innerWidth}`);

  // светлая тема
  const cs = getComputedStyle(de).colorScheme;
  const bg = getComputedStyle(document.body).backgroundColor;
  const m = bg.match(/\d+(\.\d+)?/g);
  if (m) { const [r, g, b] = m.map(Number); if (0.2126 * r + 0.7152 * g + 0.0722 * b < 200 && (m.length < 4 || +m[3] > 0)) E('light-theme', `тёмный фон страницы: ${bg}`); }
  if (cs && !cs.includes('light')) W('light-theme', `color-scheme: ${cs}`);

  // заводские значения
  const text = document.body.innerText;
  for (const re of [/\bLabel\b/, /Lorem/i, /\bTest \d\b/, /\bundefined\b/, /\bNaN\b/, /\[object/]) {
    const f = text.match(re); if (f) E('placeholder-text', `заводское или тестовое значение: «${f[0]}»`);
  }

  // заголовки
  const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(vis).filter((h) => !h.closest('[role=dialog],aside,[class*=Modal],[class*=Sidebar],.ant-drawer-content,.ant-modal-content'));
  out.info.headings = hs.map((h) => `${h.tagName}:${short(h)}`);
  const top = hs.find((h) => R(h).y > 90);
  if (top && top.tagName !== 'H5') W('page-title', `заголовок страницы «${short(top)}» — ${top.tagName}, нужен H5`);

  // меню пользователя в верхней панели
  const mail = [...document.querySelectorAll('body *')].find((e) => e.children.length === 0 && /@/.test(e.textContent) && !/^(STYLE|SCRIPT)$/.test(e.tagName) && vis(e) && R(e).y < 48);
  if (!mail) E('user-menu', 'в верхней панели (y < 48) нет меню пользователя с почтой');

  // таблицы
  document.querySelectorAll('table').forEach((t, ti) => {
    const ths = [...t.querySelectorAll('thead th')].filter(vis);
    ths.sort((a, b) => R(a).x - R(b).x);
    const clipped = (cell) => [...cell.querySelectorAll('*')].some((x) => !(x instanceof SVGElement) && /hidden|clip/.test(getComputedStyle(x).overflowX) && x.scrollWidth > x.clientWidth + 1);
    ths.forEach((th, i) => {
      if (clipped(th)) E('th-truncated', `таблица ${ti + 1}: заголовок «${short(th)}» обрезан`);
      if (i > 0) { const gap = R(th).x - (R(ths[i - 1]).x + R(ths[i - 1]).width); if (Math.abs(gap) > 1) E('th-gap', `таблица ${ti + 1}: между «${short(ths[i - 1])}» и «${short(th)}» ${gap > 0 ? 'щель' : 'наложение'} ${gap.toFixed(1)} px`); }
    });
    const rows = [...t.querySelectorAll('tbody tr')].filter(vis);
    const widths = new Set(rows.map((r) => Math.round(R(r).width)));
    if (widths.size > 1) E('row-width', `таблица ${ti + 1}: строки разной ширины: ${[...widths].join(', ')}`);
    if (rows.length && ths.length) {
      const cells = [...rows[0].children].filter(vis);
      cells.forEach((c, i) => { if (ths[i] && Math.abs(R(c).x - R(ths[i]).x) > 1) E('col-align', `таблица ${ti + 1}: столбец ${i + 1} в строке сдвинут от заголовка на ${(R(c).x - R(ths[i]).x).toFixed(1)} px`); });
    }
    let trunc = 0;
    rows.slice(0, 50).forEach((r) => [...r.children].forEach((c) => { if (clipped(c)) trunc++; }));
    if (trunc) W('cell-truncated', `таблица ${ti + 1}: обрезан текст в ${trunc} ячейках данных (допустимо с подсказкой)`);
  });

  // поля форм: левые края в пределах одного сайдбара или окна
  const scopes = [...document.querySelectorAll('[role=dialog],aside,[class*=Sidebar],[class*=Modal],.ant-drawer-content,.ant-modal-content')].filter(vis);
  scopes.forEach((s, si) => {
    const ctrls = [...s.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=hidden]),textarea,[role=combobox],select')].filter(vis);
    if (ctrls.length < 2) return;
    // контрол — внешняя рамка: берём ближайшего предка, у которого есть рамка
    const box = (c) => { let e = c; for (let i = 0; i < 4 && e.parentElement && e.parentElement !== s; i++) { const st = getComputedStyle(e); if (parseFloat(st.borderLeftWidth) > 0 || st.boxShadow !== 'none') break; e = e.parentElement; } return R(e); };
    const xs = ctrls.map((c) => Math.round(box(c).x));
    const mode = xs.sort((a, b) => xs.filter((v) => v === b).length - xs.filter((v) => v === a).length)[0];
    // интервал между соседними полями: 16 px (H12); больше — только если между ними пояснение или счётчик, поэтому предупреждение
    const rows = ctrls.map((c) => box(c)).sort((a, b) => a.y - b.y);
    rows.slice(1).forEach((r, i) => { const gap = Math.round(r.y - (rows[i].y + rows[i].height)); if (gap >= 0 && gap !== 16 && gap < 40) W('field-gap', `панель ${si + 1}: интервал между полями ${gap} px (нужно 16; если между ними пояснение — проверь вручную), y=${Math.round(r.y)}`); });
    ctrls.forEach((c) => { const x = Math.round(box(c).x); if (Math.abs(x - mode) > 1) E('field-left', `панель ${si + 1}: поле «${short(c) || c.name || c.placeholder || c.tagName}» начинается на x=${x}, остальные на x=${mode}`); });
  });

  // только компоненты Hexa: у штатной кнопки, поля, таблицы и ссылки в предках есть класс Hexa
  const hexa = /hexa-ui|kl6|-module__|Module|ant-/;
  let native = 0;
  document.querySelectorAll('button,input:not([type=hidden]),textarea,select,table,a[href]').forEach((e) => {
    if (!vis(e) || e.closest('[data-review-ui]')) return;
    let ok = false; for (let x = e, i = 0; x && i < 4; x = x.parentElement, i++) if (hexa.test(String(x.className))) { ok = true; break; }
    if (!ok) { native++; if (native <= 5) E('native-element', `самописный элемент <${e.tagName.toLowerCase()}> «${short(e)}» без компонента Hexa (правило 21)`); }
  });
  if (native > 5) E('native-element', `и ещё ${native - 5} самописных элементов`);

  // доступные имена
  const named = (e) => e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.getAttribute('title') || (e.innerText || '').trim() || (e.id && document.querySelector(`label[for="${CSS.escape(e.id)}"]`)) || e.closest('label') || e.getAttribute('placeholder') || e.querySelector('svg title');
  let unnamed = 0;
  document.querySelectorAll('button,a[href],input:not([type=hidden]),textarea,select,[role=button],[role=checkbox],[role=switch]').forEach((e) => { if (vis(e) && !e.closest('[aria-hidden=true]') && e.tabIndex >= 0 && !named(e)) { unnamed++; if (unnamed <= 5) W('no-name', `элемент <${e.tagName.toLowerCase()}> без доступного имени (добавь aria-label, если свойство есть у компонента), x=${Math.round(R(e).x)} y=${Math.round(R(e).y)}`); } });
  if (unnamed > 5) W('no-name', `и ещё ${unnamed - 5} элементов без имени`);

  // контраст
  const parse = (s) => { const m = s.match(/[\d.]+/g); return m ? m.map(Number) : [0, 0, 0, 0]; };
  const lum = ([r, g, b]) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const bgOf = (e) => { for (let x = e; x; x = x.parentElement) { const c = parse(getComputedStyle(x).backgroundColor); if (c.length < 4 || c[3] > 0.9) return c; } return [255, 255, 255, 1]; };
  let low = 0; const seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; let count = 0;
  while ((n = walker.nextNode()) && count < 400) {
    const el = n.parentElement; if (!el || !n.textContent.trim() || !vis(el) || /^(STYLE|SCRIPT)$/.test(el.tagName) || seen.has(el)) continue;
    seen.add(el); count++;
    const st = getComputedStyle(el); if (+st.opacity < 1 || el.closest('[disabled],[aria-disabled=true],.ant-btn-disabled,[class*=disabled]')) continue;
    const fg = parse(st.color), b = bgOf(el);
    const L1 = lum(fg) + 0.05, L2 = lum(b) + 0.05, ratio = Math.max(L1, L2) / Math.min(L1, L2);
    const size = parseFloat(st.fontSize), bold = parseInt(st.fontWeight) >= 700;
    const need = size >= 24 || (size >= 18.66 && bold) ? 3 : 4.5;
    if (ratio < need) { low++; if (low <= 5) W('contrast', `контраст ${ratio.toFixed(2)}:1 у «${short(el)}» (нужно ${need}:1)`); }
  }
  if (low > 5) W('contrast', `и ещё ${low - 5} мест с низким контрастом`);

  return out;
}
"""

TAB_PROBE = r"""
() => { const e = document.activeElement; if (!e || e === document.body) return null; const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
  const ring = (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== 'none' || e.matches(':focus-visible');
  return {tag: e.tagName.toLowerCase(), text: (e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 30), x: Math.round(r.x), y: Math.round(r.y), visible: r.width > 0 && r.height > 0, ring}; }
"""

SRC_RULES = [
    ("src-important", re.compile(r"!important"), "`!important`"),
    ("src-ant", re.compile(r"\.ant-"), "стили на `.ant-*`"),
    ("src-inline-style", re.compile(r"style=\{\{"), "`style={{…}}` (проверь: токены Hexa или магические числа?)"),
    ("src-hex", re.compile(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?\b"), "ручной hex-цвет"),
    # Textbox ДС очищается только через showClearButton; allowClear уходит в antd и рисует чужой крестик
    # (замечание дизайнера 26.11.2026). У Select allowClear штатный — правило ловит только textbox
    ("src-textbox-allowclear", re.compile(r"component:\s*'textbox[^']*'[^}\n]*allowClear|<Textbox[^>]*allowClear"), "`allowClear` у Textbox — в ДС `showClearButton`"),
]


def lint_src(src):
    res = []
    for p in sorted(Path(src).rglob("*")):
        if p.suffix not in {".tsx", ".ts", ".css", ".scss"} or "review" in p.parts or "node_modules" in p.parts:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        # Файл согласованного отклонения от ДС (пометка «ОТКЛОНЕНИЕ ОТ ДС» в первых строках, html-prototype.md, «Варианты вне ДС», п. 9):
        # свои hex-цвета в нём — предупреждение, а не ошибка; отклонение должно быть в README, «Отклонения от ДС»
        deviation = "ОТКЛОНЕНИЕ ОТ ДС" in "\n".join(text.splitlines()[:3])
        for i, line in enumerate(text.splitlines(), 1):
            if line.strip().startswith(("//", "*", "/*")):
                continue
            for rule, rx, name in SRC_RULES:
                if rx.search(line):
                    warn = rule == "src-inline-style" or (rule == "src-hex" and deviation)
                    res.append({"rule": rule, "level": "warn" if warn else "error", "msg": f"{p.relative_to(src)}:{i}: {name}{' (согласованное отклонение)' if rule == 'src-hex' and deviation else ''}"})
    return res


def run_state(page, url, state, tabs=True):
    errs = []
    page.set_default_timeout(5000)
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(url, wait_until="networkidle")
    page.wait_for_timeout(1200)
    for a in state.get("do", []):
        if "goto" in a:
            page.goto(a["goto"], wait_until="networkidle")
        elif "click" in a:
            page.locator(a["click"]).first.click()
        elif "fill" in a:
            page.locator(a["fill"][0]).first.fill(a["fill"][1])
        elif "press" in a:
            page.keyboard.press(a["press"])
        elif "wait" in a:
            pass
        page.wait_for_timeout(a.get("wait", 400))
    res = page.evaluate(PROBE)
    for e in errs:
        res["errors"].append({"rule": "console", "msg": e[:200]})
    if tabs:
        seen, stuck = [], 0
        page.evaluate("() => { document.activeElement && document.activeElement.blur && document.activeElement.blur(); window.scrollTo(0, 0); }")
        for _ in range(60):
            page.keyboard.press("Tab")
            f = page.evaluate(TAB_PROBE)
            if not f:
                continue
            key = (f["tag"], f["x"], f["y"])
            if seen and key == seen[-1][0]:
                stuck += 1
                if stuck >= 3:
                    res["errors"].append({"rule": "tab-trap", "msg": f"Tab застрял на «{f['text']}» (x={f['x']} y={f['y']})"})
                    break
            else:
                stuck = 0
            if key in [s[0] for s in seen[:-1]]:
                break
            if not f["visible"]:
                res["warnings"].append({"rule": "tab-invisible", "msg": f"фокус на невидимом элементе <{f['tag']}> «{f['text']}»"})
            seen.append((key, f))
        noring = [f for _, f in seen if not f["ring"]]
        if noring:
            res["warnings"].append({"rule": "focus-ring", "msg": f"нет видимого фокуса у {len(noring)} из {len(seen)} элементов, например «{noring[0]['text']}»"})
        res["info"]["tab_stops"] = len(seen)
    return res


def main():
    argv = sys.argv[1:]
    if not argv or argv[0].startswith("--"):
        sys.exit(__doc__)
    url = argv[0]

    def opt(name, default=None):
        return argv[argv.index(name) + 1] if name in argv else default

    vw, vh = (int(x) for x in opt("--viewport", "1920x900").split("x"))
    states = json.loads(Path(opt("--steps")).read_text(encoding="utf-8")) if opt("--steps") else [{"name": "Первый экран", "do": []}]
    out = Path(opt("--out", "html-lint")).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    report = {"url": url, "viewport": f"{vw}x{vh}", "states": [], "src": []}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for st in states:
            page = b.new_page(viewport={"width": vw, "height": vh})
            try:
                r = run_state(page, url, st)
            except Exception as e:  # состояние не открылось — это тоже ошибка
                r = {"errors": [{"rule": "state-failed", "msg": str(e).splitlines()[0][:200]}], "warnings": [], "info": {}}
            r["name"] = st["name"]
            page.screenshot(path=str(out / (re.sub(r"[^\w-]+", "_", st["name"]) + ".png")))
            report["states"].append(r)
            page.close()
        b.close()
    if opt("--src"):
        report["src"] = lint_src(opt("--src"))
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    nerr = sum(len(s["errors"]) for s in report["states"]) + sum(1 for e in report["src"] if e["level"] == "error")
    nwarn = sum(len(s["warnings"]) for s in report["states"]) + sum(1 for e in report["src"] if e["level"] == "warn")
    for s in report["states"]:
        print(f"\n== {s['name']}: ошибок {len(s['errors'])}, предупреждений {len(s['warnings'])}  ({', '.join(s['info'].get('headings', [])[:2])}; Tab: {s['info'].get('tab_stops', '-')})")
        for e in s["errors"]:
            print(f"  ✗ [{e['rule']}] {e['msg']}")
        for w in s["warnings"]:
            print(f"  ! [{w['rule']}] {w['msg']}")
    if report["src"]:
        print(f"\n== Исходники: {len(report['src'])}")
        for e in report["src"][:30]:
            print(f"  {'✗' if e['level'] == 'error' else '!'} [{e['rule']}] {e['msg']}")
    print(f"\nИтого: ошибок {nerr}, предупреждений {nwarn}. Отчёт и скриншоты: {out}")
    sys.exit(1 if nerr else 0)


if __name__ == "__main__":
    main()
