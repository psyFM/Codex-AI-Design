#!/usr/bin/env python3
"""Хук UserPromptSubmit: дизайнер указал на ошибку — напомнить Claude записать замечание в журнал.

Ставится скриптом scripts/install_feedback_hook.sh в ~/.claude/settings.json.
Срабатывает только на слова-признаки замечания; иначе молчит. Ничего не пишет сам:
запись делает Claude по правилу 25 скилла pixso.
"""
import json
import re
import sys

SIGNS = re.compile(
    r"(поправ|исправ|поч[иі]н|косяк|опять|снова|не так|неправильн|неверн|криво|съехал|сломал|"
    r"верни|пропал|должн[оаы]? быть|всегда (следи|делай|используй)|не забывай|запиши в скилл|"
    r"\bfix\b|wrong|broken)",
    re.I,
)

try:
    data = json.load(sys.stdin)
except (json.JSONDecodeError, ValueError):
    sys.exit(0)
prompt = str(data.get("prompt", ""))
if not SIGNS.search(prompt):
    sys.exit(0)
print(json.dumps({"hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": (
        "Похоже на замечание дизайнера. Если оно про макет, HTML-прототип или работу скилла pixso: "
        "исправь, затем запиши по правилу 25 в ~/.claude/skills/pixso/references/designer-feedback.md "
        "(дата, было, правильно, почему, где, закреплено, автор из local/author.txt; повтор — в поле «Повторы»). "
        "Общее правило внеси в нужный справочник, автоматическую проверку — в линт или эвалы. "
        "Не про pixso — игнорируй это напоминание."
    ),
}}, ensure_ascii=False))
