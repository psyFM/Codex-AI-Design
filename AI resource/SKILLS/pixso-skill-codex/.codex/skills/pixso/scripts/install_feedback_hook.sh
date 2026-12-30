#!/bin/bash
# Ставит хук-напоминание о журнале замечаний (scripts/feedback_hook.py) в ~/.claude/settings.json.
# Повторный запуск безопасен: второй копии хука не будет. Перед правкой делается копия settings.json.
set -euo pipefail
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SETTINGS="$HOME/.claude/settings.json"
[ -f "$SETTINGS" ] || echo '{}' > "$SETTINGS"
cp "$SETTINGS" "$SETTINGS.bak-$(date +%Y%m%d%H%M%S)"
/usr/bin/python3 -I - "$SETTINGS" "$SKILL_DIR/scripts/feedback_hook.py" <<'PY'
import json, sys
path, hook = sys.argv[1], sys.argv[2]
s = json.load(open(path, encoding="utf-8"))
cmd = f"/usr/bin/python3 -I {hook}"
groups = s.setdefault("hooks", {}).setdefault("UserPromptSubmit", [])
if any(h.get("command") == cmd for g in groups for h in g.get("hooks", [])):
    print("Хук уже стоит"); sys.exit(0)
groups.append({"hooks": [{"type": "command", "command": cmd, "timeout": 5}]})
json.dump(s, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Хук поставлен. Перезапусти Claude Code, чтобы он заработал.")
PY
