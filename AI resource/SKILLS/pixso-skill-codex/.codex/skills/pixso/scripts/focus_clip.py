#!/usr/bin/env python3
"""Проверка: рамка фокуса (box-shadow/outline 2 px наружу) не обрезается контейнером с overflow.

    python3 focus_clip.py <базовый адрес> <state1> <state2> ...   (адрес вида http://localhost:5321/?state=)

Для каждого состояния проходит Tab по элементам (до 80) и для элемента в фокусе ищет предка с overflow != visible,
чья область обрезки срезает прямоугольник элемента, расширенный на 2 px. Печатает найденные случаи.
"""
import sys
from playwright.sync_api import sync_playwright

JS = """() => {
  const el = document.activeElement; if (!el || el === document.body) return null;
  const r = el.getBoundingClientRect(); if (!r.width || !r.height) return null;
  const R = {l: r.left - 2, t: r.top - 2, r: r.right + 2, b: r.bottom + 2};
  for (let p = el.parentElement; p && p !== document.documentElement; p = p.parentElement) {
    const s = getComputedStyle(p);
    if (s.overflowX === 'visible' && s.overflowY === 'visible') continue;
    const c = p.getBoundingClientRect();
    const cut = [];
    if (s.overflowY !== 'visible' && R.t < c.top - 0.5 && r.top >= c.top - 0.5) cut.push('сверху');
    if (s.overflowY !== 'visible' && R.b > c.bottom + 0.5 && r.bottom <= c.bottom + 0.5) cut.push('снизу');
    if (s.overflowX !== 'visible' && R.l < c.left - 0.5 && r.left >= c.left - 0.5) cut.push('слева');
    if (s.overflowX !== 'visible' && R.r > c.right + 0.5 && r.right <= c.right + 0.5) cut.push('справа');
    if (cut.length) return {el: el.tagName + ' ' + (el.getAttribute('placeholder') || el.textContent || '').trim().slice(0, 30),
      by: (p.className || p.tagName).toString().slice(0, 50), cut: cut.join(','), x: Math.round(r.left), y: Math.round(r.top)};
  }
  return null;
}"""

base, states = sys.argv[1], sys.argv[2:]
with sync_playwright() as p:
    b = p.chromium.launch()
    total = 0
    for st in states:
        pg = b.new_page(viewport={'width': 1920, 'height': 900})
        pg.goto(base + st); pg.wait_for_timeout(2500)
        seen = set()
        for _ in range(80):
            pg.keyboard.press('Tab')
            hit = pg.evaluate(JS)
            if hit:
                key = (hit['el'], hit['by'], hit['cut'])
                if key not in seen:
                    seen.add(key); total += 1
                    print(f"{st}: {hit['el']!r} обрезан {hit['cut']} контейнером {hit['by']!r} x={hit['x']} y={hit['y']}")
        pg.close()
    b.close()
    print('итого:', total)
