import argparse
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
from importlib.metadata import version


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "artifacts" / "static-analysis.md"
CHECK_LOGS = REPORT.parent / "checks"
TOOLS = (
    "black",
    "flake8",
    "flake8-cognitive-complexity",
    "cognitive-complexity",
    "pyrefly",
    "vulture",
    "bandit",
    "pytest",
)
CHECKS = (
    (
        "black",
        "Black",
        (
            "black",
            "--check",
            "--diff",
            "--workers",
            "1",
            "src",
            "tests",
            "scripts",
            "vulture_whitelist.py",
        ),
    ),
    ("flake8", "Flake8", ("flake8", "src", "--extend-ignore=CCR001")),
    (
        "complexity",
        "Когнитивная сложность",
        ("flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"),
    ),
    ("pyrefly", "Pyrefly", ("pyrefly", "check", "--config", "pyrefly.toml")),
    ("vulture", "Vulture", ("vulture", "src", "vulture_whitelist.py")),
    ("bandit", "Bandit", ("bandit", "-r", "src")),
    ("pytest", "Pytest", ("pytest", "-q")),
)


def code_block(output: str) -> str:
    fence_length = max((len(run) for run in re.findall(r"`+", output)), default=0) + 1
    fence = "`" * max(3, fence_length)
    return f"{fence}text\n{output.rstrip() or '(нет вывода)'}\n{fence}\n"


def run_check(title: str, args: tuple[str, ...]) -> tuple[int, str]:
    print(f"\n{title}\n$ python -m {' '.join(args)}", flush=True)
    command = [sys.executable, "-m", *args]
    if args[0] == "pyrefly":
        command.extend(["--python-interpreter-path", sys.executable])

    with subprocess.Popen(
        command,
        cwd=ROOT,
        env={**os.environ, "PYTHONUTF8": "1", "PYTHONUNBUFFERED": "1", "NO_COLOR": "1"},
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    ) as process:
        lines: list[str] = []
        assert process.stdout is not None
        for line in process.stdout:
            print(line, end="", flush=True)
            lines.append(line)
        code = process.wait()
    print(f"Код возврата: {code}", flush=True)
    return code, "".join(lines)


def write_report(results: list[tuple[str, int, str]]) -> None:
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    sha = os.environ.get("GITHUB_SHA")
    with REPORT.open("w", encoding="utf-8") as report:
        report.write("# Статический анализ и тесты\n\n")
        if sha:
            report.write(f"Коммит `{sha}`\n\n")
        report.write(f"Python {platform.python_version()}, {platform.system()}\n\n")
        report.write(", ".join(f"{tool} {version(tool)}" for tool in TOOLS) + "\n\n")
        report.write("| Проверка | Код возврата |\n| --- | ---: |\n")
        for title, code, _ in results:
            report.write(f"| {title} | {code} |\n")
        report.write("\n" + "\n".join(section for _, _, section in results))


def collect_result(title: str, args: tuple[str, ...]) -> tuple[str, int, str]:
    code, output = run_check(title, args)
    command = f"`python -m {' '.join(args)}`"
    if args[0] == "pyrefly":
        command += " с `--python-interpreter-path` текущего Python"
    return title, code, f"## {title}\n\n{command}\n\n{code_block(output)}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the static checks and tests")
    parser.add_argument(
        "step", nargs="?", choices=[key for key, _, _ in CHECKS] + ["report"]
    )
    step = parser.parse_args().step
    results: list[tuple[str, int, str]] = []

    for number, (key, name, args) in enumerate(CHECKS, start=1):
        log_path = CHECK_LOGS / f"{key}.json"
        if step == "report":
            if log_path.is_file():
                title, code, section = json.loads(log_path.read_text(encoding="utf-8"))
                results.append((title, code, section))
        elif step is None or step == key:
            result = collect_result(f"{number}. {name}", args)
            results.append(result)
            if step == key:
                CHECK_LOGS.mkdir(parents=True, exist_ok=True)
                log_path.write_text(
                    json.dumps(result, ensure_ascii=False), encoding="utf-8"
                )
                return result[1]

    write_report(results)
    if step == "report":
        return 0
    return int(any(code != 0 for _, code, _ in results))


if __name__ == "__main__":
    sys.exit(main())
