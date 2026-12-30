#!/usr/bin/env python3
"""Журнал состояния сборки в Pixso: что создано, каким шагом, с какими id.

Зачем: Pixso не откатывает упавший eval_script, а id между вызовами не сохраняются.
Журнал перечитывается перед каждым шагом; чистка идёт только по точным id из него.
Файл журнала: .design/state-<run>.json в папке задачи (текущая папка).

Команды:
  state.py init <run> --file <file_key> --page <page_id>      начать журнал
  state.py add <run> <step> <id> [<id> ...] [--name <имя>]    записать созданные узлы шага
  state.py done <run> <step>                                   шаг проверен (чтением или скриншотом)
  state.py show <run>                                          что сделано, что не закрыто
  state.py ids <run> [<step>]                                  id узлов (всех или шага) одной строкой JSON
  state.py cleanup-js <run> <step>                             скрипт для eval_script: удалить ТОЛЬКО узлы шага
  state.py forget <run> <step>                                 убрать шаг из журнала после чистки
  state.py page <run> <page_id>                                записать id страницы (если страница создана скриптом)
"""
import json
import sys
from datetime import datetime
from pathlib import Path


def path(run):
    return Path.cwd() / ".design" / f"state-{run}.json"


def load(run):
    p = path(run)
    if not p.exists():
        sys.exit(f"Журнала нет: {p}. Начни с: state.py init {run} --file <file_key> --page <page_id>")
    return json.loads(p.read_text(encoding="utf-8"))


def save(run, data):
    p = path(run)
    p.parent.mkdir(parents=True, exist_ok=True)
    data["updated"] = datetime.now().isoformat(timespec="seconds")
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(p)


def opt(args, name):
    if name in args:
        i = args.index(name)
        if i + 1 >= len(args):
            sys.exit(f"После {name} нужно значение")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return None


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, run, rest = argv[0], argv[1], list(argv[2:])
    if cmd == "init":
        file_key, page = opt(rest, "--file"), opt(rest, "--page")
        if not file_key or not page:
            sys.exit("Нужны --file и --page")
        if path(run).exists():
            sys.exit(f"Журнал уже есть: {path(run)}. Продолжай его, не создавай заново")
        save(run, {"run": run, "file": file_key, "page": page, "steps": {}})
        print(f"Журнал: {path(run)}")
        return 0
    data = load(run)
    steps = data["steps"]
    if cmd == "add":
        name = opt(rest, "--name")
        if len(rest) < 2:
            sys.exit("Нужны шаг и хотя бы один id")
        step, ids = rest[0], rest[1:]
        s = steps.setdefault(step, {"ids": [], "names": {}, "done": False})
        for i in ids:
            if i not in s["ids"]:
                s["ids"].append(i)
            if name:
                s["names"][i] = name
        s["done"] = False
        save(run, data)
        print(f"{step}: {len(s['ids'])} узлов")
    elif cmd == "done":
        if not rest or rest[0] not in steps:
            sys.exit("Нет такого шага")
        steps[rest[0]]["done"] = True
        save(run, data)
        print(f"{rest[0]}: проверен")
    elif cmd == "show":
        print(f"Файл {data['file']}, страница {data['page']}, обновлён {data.get('updated')}")
        for k, s in steps.items():
            print(f"  {'✔' if s['done'] else '…'} {k}: {len(s['ids'])} узлов {s['ids'][:5]}")
        open_steps = [k for k, s in steps.items() if not s["done"]]
        print("Не проверены: " + (", ".join(open_steps) if open_steps else "нет"))
    elif cmd == "ids":
        ids = steps[rest[0]]["ids"] if rest else [i for s in steps.values() for i in s["ids"]]
        print(json.dumps(ids))
    elif cmd == "cleanup-js":
        if not rest or rest[0] not in steps:
            sys.exit("Нет такого шага")
        s = steps[rest[0]]
        print("// Удаляет только узлы шага " + json.dumps(rest[0], ensure_ascii=False) + " из журнала. Имя сверяется, чужое не трогает.\n"
              f"const IDS = {json.dumps(s['ids'])};\nconst NAMES = {json.dumps(s['names'], ensure_ascii=False)};\n"
              "const removed = [], skipped = [];\n"
              "for (const id of IDS) {\n"
              "  const n = pixso.getNodeById(id);\n"
              "  if (!n) { skipped.push({ id, why: \"нет узла\" }); continue; }\n"
              "  if (NAMES[id] && n.name !== NAMES[id]) { skipped.push({ id, why: \"имя \" + n.name }); continue; }\n"
              "  n.remove(); removed.push(id);\n"
              "}\nreturn { removed, skipped };")
    elif cmd == "page":
        if not rest:
            sys.exit("Нужен id страницы")
        data["page"] = rest[0]
        save(run, data)
        print(f"Страница: {rest[0]}")
    elif cmd == "forget":
        if not rest or rest[0] not in steps:
            sys.exit("Нет такого шага")
        del steps[rest[0]]
        save(run, data)
        print(f"{rest[0]}: убран из журнала")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
