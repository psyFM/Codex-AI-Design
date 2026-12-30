#!/usr/bin/env python3
"""Слежение за кнопкой «Исправить» в слое комментариев HTML-прототипа.

Запуск (из Monitor, см. references/review-comments.md):
    python3 -I ~/.claude/skills/pixso/scripts/watch_comments.py <проект>/review/comments.json

Дизайнер копит комментарии и нажимает «Исправить» — слой ставит открытым комментариям requestedAt.
Каждый такой комментарий печатается ОДНОЙ строкой (это уведомление в чат; строки в пределах
200 мс Monitor склеивает в одно уведомление). Сохранение комментария без «Исправить» сигнала не даёт.
Запросы, которые уже были в файле на старте, не печатаются: Claude читает файл сам при запуске.
Опрос раз в 2 секунды. Ошибка чтения файла (его пишут в этот момент) слежение не прерывает.
"""
import json
import sys
import time


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (OSError, ValueError):
        return None


def pair(item):
    return (str(item.get("id")), str(item.get("requestedAt")))


def requested(data):
    return {pair(i) for i in data if i.get("status") == "open" and i.get("requestedAt")}


def line(item):
    text = " ".join(str(item.get("text", "")).split())[:300]
    where = item.get("url", "")
    el = " ".join(str(item.get("elText", "")).split())[:60]
    return f"ИСПРАВИТЬ #{item.get('n', '?')} (id {item.get('id', '?')}) экран={where} элемент={el!r}: {text}"


def main():
    if len(sys.argv) != 2:
        print("usage: watch_comments.py <comments.json>", flush=True)
        return 2
    path = sys.argv[1]
    first = load(path)
    seen = requested(first or [])
    while True:
        time.sleep(2)
        data = load(path)
        if data is None:
            continue
        for item in data:
            if item.get("status") == "open" and item.get("requestedAt") and pair(item) not in seen:
                seen.add(pair(item))
                print(line(item), flush=True)


if __name__ == "__main__":
    sys.exit(main())
