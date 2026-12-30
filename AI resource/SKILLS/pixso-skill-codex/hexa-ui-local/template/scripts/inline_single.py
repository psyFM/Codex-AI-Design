"""Вкладывает JS и CSS из dist-single/ в один файл prototype.html (рядом с проектом)."""
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent.parent
dist = root / "dist-single"
html = (dist / "index.html").read_text(encoding="utf-8")


def css(m):
    return "<style>" + (dist / m.group(1)).read_text(encoding="utf-8") + "</style>"


def js(m):
    code = (dist / m.group(1)).read_text(encoding="utf-8").replace("</script", "<\\/script")
    # Встроенный модульный скрипт работает и с file://, внешний — нет (браузер блокирует)
    return '<script type="module">' + code + "</script>"


html = re.sub(r'<link rel="stylesheet"[^>]*href="\./([^"]+)"[^>]*>', css, html)
html = re.sub(r'<script type="module" crossorigin src="\./([^"]+)"></script>', js, html)
# Значок вкладки — тоже внутрь (data:)
fav = dist / "favicon.svg"
if fav.exists():
    import urllib.parse
    html = html.replace('href="./favicon.svg"', 'href="data:image/svg+xml,' + urllib.parse.quote(fav.read_text(encoding="utf-8")) + '"')
# Модульный скрипт в <head> выполняется после разбора документа — как и в обычной сборке
out = root / "prototype.html"
out.write_text(html, encoding="utf-8")
left = re.findall(r'(?:src|href)="\./[^"]+"', html)
print(f"{out} — {out.stat().st_size / 1e6:.1f} МБ; внешних ссылок на файлы: {len(left)} {left[:5]}")
