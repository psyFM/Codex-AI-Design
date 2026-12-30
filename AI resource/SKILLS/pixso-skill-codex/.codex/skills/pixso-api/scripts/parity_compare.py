#!/usr/bin/env python3
"""Сверка снимка HTML со снимком Pixso по текстам и положению.

    python3 -I scripts/parity_compare.py <html-snapshot.json> <pixso-snapshot.json> [--map "Состояние HTML=Кадр Pixso" ...] [--tol 2]

Снимок Pixso — один объект {name, items} или список таких объектов (по кадру на состояние).
Состояния и кадры сопоставляются по порядку; если порядок другой, дай --map.
Тексты сравниваются без учёта пробелов. Положение: допуск --tol px (по умолчанию 2, как в parity.md).
Что находит: текст есть только в одной стороне (дефект), положение или ширина отличаются больше допуска (дефект).
Код выхода 1, если есть расхождения. Что не сверяется: иконки и цвета (их сверяют по имени и свойствам отдельно).
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path


def norm(t):
    return re.sub(r"\s+", " ", t).strip().lower()


def compare(html_items, px_items, tol):
    by_text = defaultdict(list)
    for it in html_items:
        by_text[norm(it["text"])].append(it)
    only_px, moved, matched = [], [], 0
    for p in px_items:
        cands = by_text.get(norm(p["text"]))
        if not cands:
            only_px.append(p)
            continue
        h = min(cands, key=lambda c: abs(c["x"] - p["x"]) + abs(c["y"] - p["y"]))
        cands.remove(h)
        matched += 1
        d = {"x": p["x"] - h["x"], "y": p["y"] - h["y"], "w": p["w"] - h["w"]}
        if any(abs(v) > tol for v in d.values()):
            moved.append((p["text"], h, p, d))
    only_html = [h for cs in by_text.values() for h in cs]
    return matched, only_html, only_px, moved


def main():
    argv = sys.argv[1:]
    if len(argv) < 2:
        sys.exit(__doc__)
    tol = float(argv[argv.index("--tol") + 1]) if "--tol" in argv else 2.0
    html = json.loads(Path(argv[0]).read_text(encoding="utf-8"))["states"]
    px = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    px = px if isinstance(px, list) else [px]
    pairs = []
    mapping = [a.split("=", 1) for i, a in enumerate(argv) if i and argv[i - 1] == "--map"]
    if mapping:
        hs, ps = {s["name"]: s for s in html}, {s["name"]: s for s in px}
        for a, b in mapping:
            if a not in hs or b not in ps:
                sys.exit(f"--map: нет «{a}» среди состояний HTML или «{b}» среди кадров Pixso")
            pairs.append((hs[a], ps[b]))
    else:
        if len(html) != len(px):
            print(f"✗ Состояний HTML: {len(html)}, кадров Pixso: {len(px)}. Число должно совпадать (parity.md, правило 3).")
        pairs = list(zip(html, px))
    bad = 0 if len(html) == len(px) or mapping else 1
    for h, p in pairs:
        matched, oh, op, moved = compare(h["items"], p["items"], tol)
        n = len(oh) + len(op) + len(moved)
        bad += n
        print(f"\n== «{h['name']}» ↔ «{p['name']}»: совпало {matched}, расхождений {n}")
        for t in op:
            print(f"  ✗ только в Pixso: «{t['text'][:50]}» x={t['x']} y={t['y']}")
        for t in oh:
            print(f"  ✗ только в HTML: «{t['text'][:50]}» x={t['x']} y={t['y']}")
        for text, a, b, d in moved:
            print(f"  ✗ «{text[:40]}»: HTML x={a['x']} y={a['y']} w={a['w']}; Pixso x={b['x']} y={b['y']} w={b['w']} (Δx={d['x']:+.1f} Δy={d['y']:+.1f} Δw={d['w']:+.1f})")
    print(f"\nИтого расхождений: {bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
