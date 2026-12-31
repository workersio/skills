"""Holds the skill wio and the folder examples/wallet to each other and to the library that is installed.

Every example on the page must stand in the folder, line for line, and `wio lint` must find the folder clean.
Run it in an active environment that has the library, or wio finds none:
`source .venv/bin/activate && python tools/check_example.py`.
"""

import importlib.metadata
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "plugins/wio/skills/wio/SKILL.md"
EXAMPLE = ROOT / "examples/wallet"
LINT_TIMEOUT_S = 60
JUDGE = """
import wio
from model.checks.accounts import never_negative
for balance in (-5, 5):
    print(balance, wio.judge(never_negative, {"accounts": [{"balance": balance}]})[0])
"""


def lines(code: str) -> list[str]:
    """The lines without their indentation, and without empty ones: the page leaves out what stands around them."""
    return [line.strip() for line in code.splitlines() if line.strip()]


def differences(page: str) -> list[str]:
    """What the page shows and the folder does not have, by file."""
    blocks = re.findall(r"```(?:python|toml)\n# ([\w/.]+)[^\n]*\n(.*?)```", page, re.S)
    if not blocks:
        return ["the page shows no example"]
    missing = []
    for name, code in blocks:
        shown, kept = lines(code), lines((EXAMPLE / name).read_text())
        if not any(kept[start : start + len(shown)] == shown for start in range(len(kept))):
            missing.append(f"{name} is not what the page shows")
    return missing


def lint(change: tuple[str, str, str] | None = None) -> tuple[bool, str, str]:
    """Whether the example is clean, what lint printed, and what `wio.judge` answered. CHANGE: a file, old, new."""
    with tempfile.TemporaryDirectory() as home:
        folder = pathlib.Path(home) / "model"
        shutil.copytree(EXAMPLE, folder, ignore=shutil.ignore_patterns(".venv", "__pycache__"))
        (pathlib.Path(home) / ".venv").symlink_to(sys.prefix)
        # Without this file, lint takes the environment that is installed here instead of making a new one.
        (folder / "pyproject.toml").unlink()
        if change:
            name, old, new = change
            before = (folder / name).read_text()
            if old not in before:
                sys.exit(f"{name} has no {old}, so this check can't break it")
            (folder / name).write_text(before.replace(old, new))
        done = subprocess.run(["wio", "lint"], cwd=folder, capture_output=True, text=True, timeout=LINT_TIMEOUT_S)
        judged = subprocess.run(
            [sys.executable, "-c", JUDGE], cwd=home, capture_output=True, text=True, timeout=LINT_TIMEOUT_S
        )
        printed = done.stdout + done.stderr
        return done.returncode == 0 and "Clean" in printed, printed, judged.stdout + judged.stderr


def main() -> None:
    page = PAGE.read_text()
    if missing := differences(page):
        sys.exit("\n".join(missing))
    counts = re.search(r"^Clean · (.+)$", (EXAMPLE / "README.md").read_text(), re.M)
    if counts is None:
        sys.exit("The example's README does not say what lint prints")
    clean, printed, judged = lint()
    if not clean or counts[1] not in printed:
        sys.exit(f"The example is not clean, or its README says something else:\n{printed}")
    if judged.split("\n")[:2] != ["-5 failed", "5 passed"]:
        sys.exit(f"The page says that the check fails at -5, and wio.judge answers:\n{judged}")

    # A promise that nobody wrote, and a page that shows something else: if either passes, this file proves nothing.
    if lint(("checks/accounts.py", '"P-AMT-1"', '"P-AMT-9"'))[0]:
        sys.exit("A broken example is clean too")
    if not differences(page.replace("<= 0 and", "< 0 and")):
        sys.exit("A page that differs from the folder passes too")
    package = importlib.metadata.packages_distributions()["wio"][0]
    print(f"Clean on {package} {importlib.metadata.version(package)}: {counts[1]}")


if __name__ == "__main__":
    main()
