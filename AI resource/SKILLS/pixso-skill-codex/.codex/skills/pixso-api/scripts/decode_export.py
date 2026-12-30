#!/usr/bin/env python3
"""Превращает сохранённый ответ get_export_image или take_screenshot (base64) в файлы картинок.

    python3 -I ~/.claude/skills/pixso-api/scripts/decode_export.py <файл-ответа или номер из его имени> <куда>
<куда>: файл .jpg/.png для одной картинки или папка. В ответе take_screenshot бывает до 3 картинок:
каждая сохраняется отдельно (<куда>/shot-<id узла>.png или <имя>-1.png, -2.png …).
Нужен, когда ответ длиннее лимита и инструмент сохранил его в файл.
"""
import base64
import glob
import json
import os
import re
import sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit(__doc__)
src, dst = sys.argv[1], Path(sys.argv[2])
if not Path(src).is_file():
    # допускается номер из имени файла ответа (например, 1795082333474)
    hits = glob.glob(os.path.expanduser(f"~/.claude/projects/*/*/tool-results/*-{src}*.txt"))
    if not hits:
        sys.exit(f"Файл ответа не найден: {src}")
    src = hits[0]
text = Path(src).read_text(encoding="utf-8")
images = []  # (подпись, байты)
try:
    data = json.loads(text)
    for i, s in enumerate(data.get("screenshots", []) if isinstance(data, dict) else []):
        b64 = re.sub(r"^data:image/\w+;base64,", "", s.get("base64", ""))
        if b64:
            images.append((str(s.get("nodeId", i + 1)).replace(":", "-"), base64.b64decode(b64)))
except (json.JSONDecodeError, AttributeError):
    pass
if not images:
    images = [(str(i + 1), base64.b64decode(m)) for i, m in enumerate(re.findall(r"([A-Za-z0-9+/=]{2000,})", text))]
if not images:
    sys.exit("В файле нет base64-картинки")
if len(images) == 1 and dst.suffix.lower() in (".jpg", ".jpeg", ".png"):
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(images[0][1])
    print(dst)
else:
    folder = dst if not dst.suffix else dst.parent
    stem = "shot" if not dst.suffix else dst.stem
    folder.mkdir(parents=True, exist_ok=True)
    for label, b in images:
        ext = "png" if b[:4] == b"\x89PNG" else "jpg"
        p = folder / f"{stem}-{label}.{ext}"
        p.write_bytes(b)
        print(p)
