#!/usr/bin/env python3
"""Объединяет набор скиллов pixso с копией другого дизайнера.

    python3 -I scripts/merge_skills.py <архив .tar.gz/.zip или папка> [--apply] [--name ИМЯ]

Слои:
  - ядро: правила, справочники, скрипты всех скиллов набора — чужие правки только показываются,
    решение принимает дизайнер вместе с Claude (раздел «Объединение с коллегами» в maintenance.md);
  - версии Claude Code и Codex сравниваются через общий перевод (codex_port.py);
  - общие журналы: references/designer-feedback.md и references/restructure-log.md — новые записи коллеги добавляются сами;
    evals/cases/ — новые кейсы добавляются сами;
  - личный слой: pixso/local/ (автор, личные предпочтения) — не сравнивается и не переносится;
  - машинные файлы (логи, копия Storybook, эталоны паттернов, манифест) — не сравниваются:
    у каждого обновляются сами.

Без --apply ничего не меняет: только отчёт. С --apply добавляет безопасное (записи журнала,
новые кейсы); новые файлы и расхождения в ядре всегда остаются на решение.
Отчёт и файлы разницы: pixso/merge/<дата>-<имя>/REPORT.md.
"""
import difflib
import re
import shutil
import sys
import tarfile
import tempfile
import zipfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from codex_port import to_claude, to_codex  # noqa: E402

SKILLS = ["pixso", "ngfw-plan", "pixso-api", "ngfw-mockups", "hexa-ui"]
OURS = Path(__file__).resolve().parents[2]  # ~/.claude/skills
JOURNAL = "pixso/references/designer-feedback.md"
# Журнал переносов правил между файлами: вливается так же, как журнал замечаний, и читается первым —
# по нему видно, что правило коллеги просто переехало, а не пропало
RESTRUCT = "pixso/references/restructure-log.md"
JOURNALS = (RESTRUCT, JOURNAL)
CASES = "pixso/evals/cases/"
SKIP = [
    re.compile(p) for p in (
        r"^pixso/local/", r"/merge/", r"\.log$", r"patterns-inbox/", r"/storybook/",
        r"references/sources/", r"-changes\.md$", r"manifest.*\.json$", r"catalog.*\.json$",
        r"\.DS_Store$", r"(^|/)\._", r"node_modules/", r"__pycache__/", r"/\.design/", r"\.pyc$",
    )
]
TEXT = {".md", ".py", ".js", ".sh", ".json", ".txt", ".ts", ".tsx", ".toml", ".yaml", ".yml"}


def skipped(rel):
    return any(p.search(rel) for p in SKIP)


def find_root(base, tmp):
    """Папка, в которой лежит pixso/SKILL.md (внутри архива пути бывают разные).
    Источник — сама папка скилла pixso (например, резервная копия pixso-old-<дата>) — подставляется как pixso/."""
    if (base / "SKILL.md").exists() and re.search(r"(?m)^name:\s*pixso\s*$", (base / "SKILL.md").read_text(encoding="utf-8")):
        root = Path(tmp) / "root"
        root.mkdir(exist_ok=True)
        (root / "pixso").symlink_to(base.resolve(), target_is_directory=True)
        return root
    for p in sorted(base.rglob("pixso/SKILL.md"), key=lambda x: len(x.parts)):
        return p.parent.parent
    sys.exit("Не нашёл pixso/SKILL.md в источнике: это не набор скиллов pixso.")


def unpack(src, tmp):
    src = Path(src).expanduser()
    if src.is_dir():
        return src
    out = Path(tmp) / "src"
    out.mkdir()
    if src.name.endswith((".tar.gz", ".tgz")):
        with tarfile.open(src) as t:
            safe = [m for m in t.getmembers()
                    if m.isfile() and not m.name.startswith("/") and ".." not in Path(m.name).parts
                    and "hexa-ui-local" not in m.name]
            t.extractall(out, members=safe)
    elif src.suffix == ".zip":
        with zipfile.ZipFile(src) as z:
            for n in z.namelist():
                if not n.startswith("/") and ".." not in Path(n).parts and not n.endswith("/"):
                    z.extract(n, out)
    else:
        sys.exit("Источник: папка, .tar.gz или .zip")
    return out


def files(root):
    res = {}
    for s in SKILLS:
        for p in (root / s).rglob("*") if (root / s).exists() else []:
            if p.is_file():
                rel = p.relative_to(root).as_posix()
                if not skipped(rel):
                    res[rel] = p
    return res


def entries(text):
    """Записи журнала: заголовок '## ...' → текст записи. Шапка до '---' не считается."""
    body = text.split("\n---\n", 1)[1] if "\n---\n" in text else text
    parts = re.split(r"(?m)^(?=## )", body)
    return {p.splitlines()[0].strip(): p.strip() + "\n" for p in parts if p.startswith("## ")}


def merge_journal(ours_p, theirs_p, author, apply, convert=lambda t: t):
    ours_t = ours_p.read_text(encoding="utf-8")
    mine, theirs = entries(ours_t), entries(convert(theirs_p.read_text(encoding="utf-8")))
    new = [h for h in theirs if h not in mine]
    conflicts = [h for h in theirs if h in mine and theirs[h].strip() != mine[h].strip()]
    if apply and new:
        head, _, _ = ours_t.partition("\n---\n")
        merged = dict(mine)
        for h in new:
            e = theirs[h]
            if "- Автор:" not in e:
                e = e.rstrip("\n") + f"\n- Автор: {author}\n"
            merged[h] = e
        order = sorted(merged, key=lambda h: (re.search(r"\d{4}-\d{2}-\d{2}", h) or [""])[0], reverse=True)
        ours_p.write_text(head + "\n---\n\n" + "\n".join(merged[h] for h in order), encoding="utf-8")
    return new, conflicts


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    apply = "--apply" in sys.argv
    name = sys.argv[sys.argv.index("--name") + 1] if "--name" in sys.argv else Path(args[0]).stem.replace(".tar", "")
    tmp = tempfile.mkdtemp()
    try:
        theirs_root = find_root(unpack(args[0], tmp), tmp)
        # Наборы для Claude Code и Codex различаются только переводом текста (codex_port.py).
        # Разные версии сравниваем в виде Codex, а записи журналов коллеги переводим в вид нашего набора
        mine_codex = ".codex" in OURS.as_posix()
        theirs_codex = ".codex" in theirs_root.as_posix()
        mixed = mine_codex != theirs_codex
        convert = (to_codex if mine_codex else to_claude) if mixed else (lambda t: t)
        norm = to_codex if mixed else (lambda t: t)
        mine, theirs = files(OURS), files(theirs_root)
        slug = re.sub(r"[^\w-]+", "-", name)
        out = OURS / "pixso" / "merge" / f"{date.today()}-{slug}"
        out.mkdir(parents=True, exist_ok=True)
        rep = [f"# Объединение с «{name}» — {date.today()}", "",
               f"Режим: {'применено безопасное' if apply else 'только отчёт (без --apply ничего не менялось)'}",
               f"Версии: моя — {'Codex' if mine_codex else 'Claude Code'}, коллеги — {'Codex' if theirs_codex else 'Claude Code'}"
               + (" (сравнение в виде Codex, записи журналов переведены в вид моего набора)" if mixed else ""), ""]

        new_e, conf_e = ([], [])
        for jrel, title in ((RESTRUCT, "Журнал правок ядра (прочитай первым: куда переехали правила)"), (JOURNAL, "Журнал замечаний")):
            n_e, c_e = ([], [])
            if jrel in theirs and jrel in mine:
                n_e, c_e = merge_journal(mine[jrel], theirs[jrel], name, apply, convert)
            elif jrel in theirs and apply:
                (OURS / jrel).write_text(convert(theirs[jrel].read_text(encoding="utf-8")), encoding="utf-8")
            if jrel == JOURNAL:
                new_e, conf_e = n_e, c_e
            rep += [f"## {title}", f"- Новых записей коллеги: {len(n_e)}" + (" (добавлены)" if apply else "")]
            rep += [f"  - {h[3:]}" for h in n_e]
            rep += [f"- Одинаковый заголовок, разный текст (реши вручную): {len(c_e)}"] + [f"  - {h[3:]}" for h in c_e] + [""]

        added_cases, only_theirs, differ = [], [], []
        for rel, p in sorted(theirs.items()):
            if rel in JOURNALS:
                continue
            if rel not in mine:
                if rel.startswith(CASES):
                    added_cases.append(rel)
                    if apply:
                        dst = OURS / rel
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(p, dst)
                else:
                    only_theirs.append(rel)
                continue
            a, b = mine[rel].read_bytes(), p.read_bytes()
            if mixed and rel.endswith(".md"):
                # Сравниваем обе стороны в виде Codex: перевод не считается различием
                a = norm(a.decode("utf-8", "replace")).encode("utf-8")
                b = norm(b.decode("utf-8", "replace")).encode("utf-8")
            if a == b:
                continue
            if Path(rel).suffix in TEXT:
                d = difflib.unified_diff(a.decode("utf-8", "replace").splitlines(), b.decode("utf-8", "replace").splitlines(),
                                         f"моё/{rel}", f"{name}/{rel}", lineterm="", n=2)
                (out / (rel.replace("/", "__") + ".diff")).write_text("\n".join(d) + "\n", encoding="utf-8")
            differ.append(rel)
        only_mine = sorted(r for r in mine if r not in theirs and r not in JOURNALS)

        rep += ["## Эталонные кейсы", f"- Новых кейсов коллеги: {len(added_cases)}" + (" (добавлены)" if apply else "")]
        rep += [f"  - {r}" for r in added_cases] + [""]
        rep += ["## Ядро: различия в правилах и скриптах (решает дизайнер)",
                "Для каждого файла есть .diff в этой папке. Строки «-» — моё, «+» — у коллеги.", ""]
        rep += [f"- {r}" for r in differ] or ["- нет"]
        rep += ["", "## Новые файлы у коллеги (добавить?)"] + ([f"- {r}" for r in only_theirs] or ["- нет"])
        rep += ["", "## Файлы есть только у меня (у коллеги нет — ничего не делать)"] + ([f"- {r}" for r in only_mine] or ["- нет"])
        rep += ["", "После решений: `python3 -I scripts/check_links.py` и `python3 -I scripts/run_evals.py`."]
        (out / "REPORT.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
        print(f"Журнал: +{len(new_e)} записей, конфликтов {len(conf_e)}; кейсов +{len(added_cases)}; "
              f"различий в ядре {len(differ)}; новых файлов {len(only_theirs)}")
        print(f"Отчёт: {out / 'REPORT.md'}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
