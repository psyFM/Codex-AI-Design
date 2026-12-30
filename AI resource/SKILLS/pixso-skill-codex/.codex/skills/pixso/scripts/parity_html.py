#!/usr/bin/env python3
"""Снимок HTML для сверки с Pixso: тексты и их положение в каждом состоянии.

    python3 -I scripts/parity_html.py <адрес> [--steps states.json] [--out html-snapshot.json] [--viewport 1920x900]

Формат --steps такой же, как у html_lint.py. Результат: {"states": [{"name", "items": [{"text","x","y","w","h"}]}]}.
Координаты — от левого верхнего угла окна (у кадра Pixso 1920×900 это его левый верхний угол).
Сравнение со снимком Pixso (pixso-api/scripts/pixso_snapshot.js): pixso-api/scripts/parity_compare.py.
"""
import json
import re
import sys
from pathlib import Path

PROBE = r"""
() => {
  const items = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    const el = n.parentElement; const t = n.textContent.replace(/\s+/g, ' ').trim();
    if (!t || !el || /^(STYLE|SCRIPT|NOSCRIPT)$/.test(el.tagName) || el.closest('[data-review-ui]')) continue;
    const st = getComputedStyle(el); if (st.visibility === 'hidden' || st.display === 'none') continue;
    const range = document.createRange(); range.selectNodeContents(n);
    const r = range.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    items.push({text: t, x: Math.round(r.x * 10) / 10, y: Math.round(r.y * 10) / 10, w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10});
  }
  return items;
}
"""


def main():
    argv = sys.argv[1:]
    if not argv or argv[0].startswith("--"):
        sys.exit(__doc__)

    def opt(name, default=None):
        return argv[argv.index(name) + 1] if name in argv else default

    vw, vh = (int(x) for x in opt("--viewport", "1920x900").split("x"))
    states = json.loads(Path(opt("--steps")).read_text(encoding="utf-8")) if opt("--steps") else [{"name": "Первый экран", "do": []}]
    from playwright.sync_api import sync_playwright
    res = {"url": argv[0], "viewport": f"{vw}x{vh}", "states": []}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for st in states:
            page = b.new_page(viewport={"width": vw, "height": vh})
            page.set_default_timeout(5000)
            page.goto(argv[0], wait_until="networkidle")
            page.wait_for_timeout(1200)
            for a in st.get("do", []):
                if "goto" in a:
                    page.goto(a["goto"], wait_until="networkidle")
                elif "click" in a:
                    page.locator(a["click"]).first.click()
                elif "fill" in a:
                    page.locator(a["fill"][0]).first.fill(a["fill"][1])
                elif "press" in a:
                    page.keyboard.press(a["press"])
                page.wait_for_timeout(a.get("wait", 400))
            res["states"].append({"name": st["name"], "items": page.evaluate(PROBE)})
            page.close()
        b.close()
    out = Path(opt("--out", "html-snapshot.json")).expanduser()
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Состояний: {len(res['states'])}, текстов: {sum(len(s['items']) for s in res['states'])}. Файл: {out}")


if __name__ == "__main__":
    main()
