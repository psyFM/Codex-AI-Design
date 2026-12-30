"""Перевод набора скиллов pixso между Claude Code, Codex и чатом ChatGPT.

Один источник правды для сборки архивов (~/pixso-skill-dist/build.sh) и слияния наборов (merge_skills.py):
- to_codex(text): имена инструментов Pixso MCP, папка скиллов, загрузка скилла чтением SKILL.md;
- to_chatgpt(text): вид для чата ChatGPT — один скилл, внутри skills/<имя>/GUIDE.md;
- to_claude(text): обратный перевод для записей журналов, пришедших от коллеги из Codex.

Запуск: python3 -I codex_port.py <папка .codex/skills> — переписывает .md файлы набора на месте.
        python3 -I codex_port.py --chatgpt <папка skills сборки ChatGPT> — то же для чата.
"""
import pathlib
import re
import sys


def to_codex(s: str) -> str:
    t = re.sub(r"`?mcp__pixso-oauth-mcp__(\w+)`?", r"`\1` (Pixso MCP)", s)
    t = t.replace("mcp__pixso-oauth-mcp__*", "инструменты Pixso MCP")
    t = t.replace("`mcp__pixso-oauth-mcp__`", "сервера Pixso MCP")
    t = t.replace(" Схемы не загружены — загрузи через ToolSearch.", "")  # только в Claude Code
    t = t.replace("Claude Code", "Codex").replace("~/.claude/skills", "~/.codex/skills")
    # В Codex нет инструмента Skill: скилл «загружается» чтением его SKILL.md
    t = t.replace("вызови инструмент Skill с именем скилла из столбца «Загрузить» (раздел 2)",
                  "прочитай `~/.codex/skills/<имя>/SKILL.md` скилла из столбца «Загрузить» (раздел 2) и следуй ему")
    t = t.replace("Skill вернул ошибку или скилла нет в списке", "Файла SKILL.md нет")
    t = re.sub(r"Загрузи скилл `([\w-]+)` через Skill", r"Прочитай `~/.codex/skills/\1/SKILL.md`", t)
    t = re.sub(r"\(вызови его через Skill\)|через Skill", "(прочитай его SKILL.md в `~/.codex/skills`)", t)
    return t.replace("user-invocable: false\n", "")


def to_chatgpt(s: str) -> str:
    """В архиве для чата ChatGPT допускается ровно один SKILL.md: SKILL.md пяти скиллов набора
    становятся skills/<имя>/GUIDE.md, пути считаются от корня скилла."""
    t = to_codex(s)
    t = re.sub(r"~/\.codex/skills/([\w-]+)/SKILL\.md", r"skills/\1/GUIDE.md", t)
    t = t.replace("~/.codex/skills/", "skills/").replace("~/.codex/skills", "skills")
    return t.replace("SKILL.md", "GUIDE.md")


def to_claude(s: str) -> str:
    """Обратный перевод там, где он однозначен (записи журналов). Слово «Codex» не трогаем: оно бывает и по делу."""
    t = re.sub(r"`(\w+)` \(Pixso MCP\)", r"`mcp__pixso-oauth-mcp__\1`", s)
    t = t.replace("инструменты Pixso MCP", "mcp__pixso-oauth-mcp__*")
    return t.replace("~/.codex/skills", "~/.claude/skills")


def _rewrite(root: pathlib.Path, fn) -> None:
    for p in root.rglob("*.md"):
        if "storybook/components" in str(p):
            continue
        s = p.read_text(encoding="utf-8")
        t = fn(s)
        if t != s:
            p.write_text(t, encoding="utf-8")


def port_tree(root: pathlib.Path) -> None:
    _rewrite(root, to_codex)


def port_tree_chatgpt(root: pathlib.Path) -> None:
    """root — папка skills/ внутри сборки для ChatGPT."""
    for p in root.glob("*/SKILL.md"):
        p.rename(p.with_name("GUIDE.md"))
    _rewrite(root, to_chatgpt)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--chatgpt":
        port_tree_chatgpt(pathlib.Path(sys.argv[2]))
    elif len(sys.argv) == 2:
        port_tree(pathlib.Path(sys.argv[1]))
    else:
        sys.exit(__doc__)
