#!/usr/bin/env python3
"""Декодирует несколько ответов get_export_image и складывает кадры в один лист.

    python3 -I ~/.claude/skills/pixso-api/scripts/contact_sheet.py <куда.jpg> <ширина> <номер1> <номер2> ...
Номер — часть имени файла ответа (например, 1795082524161). Кадры идут друг под другом,
каждый уменьшается до заданной ширины. Нужен Pillow.
"""
import base64
import glob
import io
import os
import re
import sys
from pathlib import Path

from PIL import Image

out, width, ids = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
frames = []
for i in ids:
    hits = glob.glob(os.path.expanduser(f"~/.claude/projects/*/*/tool-results/*get_export_image-{i}.txt"))
    if not hits:
        sys.exit(f"Не найден ответ {i}")
    m = re.search(r"([A-Za-z0-9+/=]{2000,})", Path(hits[0]).read_text(encoding="utf-8"))
    im = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGB")
    frames.append(im.resize((width, int(im.height * width / im.width))))
sheet = Image.new("RGB", (width, sum(f.height for f in frames) + 8 * (len(frames) - 1)), "black")
y = 0
for f in frames:
    sheet.paste(f, (0, y))
    y += f.height + 8
sheet.save(out, quality=88)
print(out, sheet.size)
