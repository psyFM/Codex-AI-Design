#!/usr/bin/env python3
"""Прогон эталонных кейсов набора скиллов pixso (evals/cases/*).

  python3 -I ~/.claude/skills/pixso/scripts/run_evals.py                 регрессия скриптов: эталонные планы, линт, ссылки
  python3 -I ~/.claude/skills/pixso/scripts/run_evals.py --run edl=<путь к plan.json> [--run alerts=...]
                                                                         проверка плана, который составил агент по case.md

Что проверяется и как читать результат: evals/README.md. Выход 0 — всё прошло, 1 — есть провалы.
"""
import importlib.util
import json
import subprocess
import sys

sys.dont_write_bytecode = True   # не оставлять __pycache__ в папках скиллов
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT.parent
CASES = ROOT / "evals" / "cases"
VALIDATE = SKILLS / "ngfw-plan" / "scripts" / "validate_plan.py"
LINT = SKILLS / "pixso-api" / "scripts" / "lint.py"
LINKS = ROOT / "scripts" / "check_links.py"
HTML_LINT = ROOT / "scripts" / "html_lint.py"
HTML_CASE = ROOT / "evals" / "html"


def run(cmd):
    p = subprocess.run([sys.executable, "-I", *map(str, cmd)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def check_plan(plan_path, exp, label):
    fails = []
    code, out = run([VALIDATE, plan_path, "--approved"])   # перед сборкой план должен быть подтверждён
    want = exp.get("validate_exit", 0)
    if code != want:
        fails.append(f"validate_plan: выход {code}, ожидался {want}\n{out}")
    for s in exp.get("errors_contain", []):
        if s not in out:
            fails.append(f"нет ожидаемой ошибки «{s}»")
    if want == 0:
        plan = json.loads(Path(plan_path).read_text(encoding="utf-8"))
        kinds = {s.get("archetype") for s in plan.get("screens", [])}
        for a in exp.get("archetypes", []):
            if a not in kinds:
                fails.append(f"нет экрана типа «{a}»")
        states = {st.get("kind") for s in plan.get("screens", []) for st in s.get("states", [])}
        for k in exp.get("states_required", []):
            if k not in states:
                fails.append(f"нет состояния «{k}»")
        # свои состояния агент называет как хочет: ищем смысл по словам в именах кадров и Comment
        text = " ".join(f"{st.get('kind','')} {st.get('frame','')} {st.get('comment','')}" for s in plan.get("screens", []) for st in s.get("states", [])).lower()
        for alt in exp.get("keywords", []):
            if not any(w in text for w in alt.lower().split("|")):
                fails.append(f"нет кадра про «{alt}»")
        frames = sum(len(s.get("states", [])) for s in plan.get("screens", []))
        if frames < exp.get("min_frames", 0):
            fails.append(f"кадров {frames}, ожидалось не меньше {exp['min_frames']}")
        for sid, size in exp.get("sidebar", {}).items():
            got = next((s.get("sidebar") for s in plan["screens"] if s.get("id") == sid), None)
            if got != size:
                fails.append(f"сайдбар у «{sid}»: {got}, ожидался {size}")
    return [f"{label}: {f}" for f in fails]


def check_lint(case_dir, exp):
    spec = importlib.util.spec_from_file_location("lint", LINT)
    lint = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lint)
    fails = []
    for name, want in exp.get("lint", {}).items():
        args = [str(case_dir / "lint" / name)]
        if want.get("layout"):
            args += ["--layout", str(case_dir / "lint" / want["layout"])]
        code, out = run([LINT, "report", *args])
        head = out.splitlines()[0] if out else ""
        if f"Оценка: {want['score']}/100" not in head or f"Блокирующих правил: {want['blocking']}." not in head:
            fails.append(f"линт {name}: «{head}», ожидалось {want['score']}/100 и {want['blocking']} блокирующих")
        if code != (1 if want["blocking"] else 0):
            fails.append(f"линт {name}: выход {code}")
    return fails


def check_html_lint():
    """Проверка вёрстки ловит заведомо плохую страницу. Без Playwright пропускается."""
    try:
        import playwright  # noqa: F401
    except ImportError:
        return [], "html_lint пропущен: нет Playwright"
    exp = json.loads((HTML_CASE / "expected.json").read_text(encoding="utf-8"))
    out_dir = Path("/tmp") / "pixso-evals-html-lint"
    code, out = run([HTML_LINT, (HTML_CASE / exp["page"]).as_uri(), "--out", out_dir])
    fails = [f"html_lint: не нашёл «{r}» на плохой странице" for r in exp["must_find"] if f"[{r}]" not in out]
    if code != 1:
        fails.append(f"html_lint: на плохой странице выход {code}, ожидался 1")
    return fails, None


def main(argv):
    runs = {}
    it = iter(argv)
    for a in it:
        if a == "--run":
            k, _, v = next(it).partition("=")
            runs[k] = v
        else:
            print(__doc__)
            return 2
    fails, checked = [], 0
    for case in sorted(p for p in CASES.iterdir() if p.is_dir()):
        exp = json.loads((case / "expected.json").read_text(encoding="utf-8"))
        if case.name in runs:
            fails += check_plan(runs[case.name], exp, f"{case.name} (прогон агента)")
        else:
            fails += check_plan(case / "golden-plan.json", exp, f"{case.name} (эталон)")
            fails += [f"{case.name}: {f}" for f in check_lint(case, exp)]
        checked += 1
    note = None
    if not runs:
        f, note = check_html_lint()
        fails += f
        code, out = run([LINKS])
        if code:
            fails.append("ссылки: " + out)
    print(f"Кейсов: {checked}. Провалов: {len(fails)}." + (f" ({note})" if note else ""))
    for f in fails:
        print("  ✗ " + f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
