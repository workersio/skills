"""Installs the skill from this folder in the three ways of the README, each in an empty home folder.

Main is what people install, so whatever can't be installed here is broken for them at once. It also holds the
version to the skill: a plugin that is installed already gets a changed skill only with a new version.
The tools must be there: `npm install -g skills @anthropic-ai/claude-code @openai/codex`.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = "plugins/wio/skills/wio/SKILL.md"
CLAUDE, CODEX = ".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"
VERSIONS = (CLAUDE, "plugins/wio/.claude-plugin/plugin.json", "plugins/wio/.codex-plugin/plugin.json")
INSTALL_TIMEOUT_S = 120

WAYS = {
    "skills": ["skills add {source} --global --copy --yes --agent claude-code"],
    "claude": ["claude plugin marketplace add {source}", "claude plugin install wio@wio"],
    "codex": ["codex plugin marketplace add {source}", "codex plugin add wio@wio"],
}

# One mistake for each way. If it is installed all the same, this file proves nothing.
MISTAKES = {
    "skills": (PAGE, "\ndescription: ", "\ndescription: Load: "),
    "claude": (CLAUDE, "./plugins/wio", "./plugin/wio"),
    "codex": (CODEX, "./plugins/wio", "./plugin/wio"),
}


def install(way: str, source: pathlib.Path) -> str | None:
    """Why the skill of SOURCE can't be installed this way, or nothing when its page lies in the home folder."""
    with tempfile.TemporaryDirectory() as home:
        codex_home = pathlib.Path(home) / ".codex"
        codex_home.mkdir()
        world = {"PATH": os.environ["PATH"], "HOME": home, "CODEX_HOME": str(codex_home), "DO_NOT_TRACK": "1"}
        for command in WAYS[way]:
            words = [str(source) if word == "{source}" else word for word in command.split()]
            done = subprocess.run(
                words, cwd=home, env=world, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                timeout=INSTALL_TIMEOUT_S,
            )
            if done.returncode != 0:
                return f"`{command}` ended with {done.returncode}:\n{done.stdout}{done.stderr}"
        page = (source / PAGE).read_bytes()
        if not any(found.read_bytes() == page for found in pathlib.Path(home).rglob("SKILL.md")):
            return "the installer said yes, and the page is nowhere in the home folder"
        return None


def version_in(text: str) -> str:
    """The version in a plugin file, or in the one entry of a marketplace."""
    said = json.loads(text)
    return said["version"] if "version" in said else said["plugins"][0]["version"]


def git(*words: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *words], capture_output=True, text=True, check=True).stdout


def wrong_version() -> str | None:
    """Why people who have the plugin would not get this skill. HEAD^ is main before the change."""
    now = {name: version_in((ROOT / name).read_text()) for name in VERSIONS}
    if len(set(now.values())) != 1:
        return f"The versions differ: {now}"
    before = version_in(git("show", f"HEAD^:{CLAUDE}"))
    if git("diff", "--name-only", "HEAD^", "--", str(pathlib.Path(PAGE).parent)) and now[CLAUDE] == before:
        return f"The skill has changed and the version is still {before}, so an installed plugin never gets it"
    return None


def main() -> None:
    if why := wrong_version():
        sys.exit(why)
    for way in WAYS:
        if why := install(way, ROOT):
            sys.exit(f"The skill can't be installed with {way}: {why}")
        name, old, new = MISTAKES[way]
        with tempfile.TemporaryDirectory() as home:
            broken = pathlib.Path(home) / "skills"
            shutil.copytree(ROOT, broken, ignore=shutil.ignore_patterns(".git"))
            text = (broken / name).read_text()
            if old not in text:
                sys.exit(f"{name} has no {old!r}, so this check can't break it")
            (broken / name).write_text(text.replace(old, new, 1))
            if install(way, broken) is None:
                sys.exit(f"A broken skill can be installed with {way} too")
        print(f"Installed with {way}, and a broken one is refused")


if __name__ == "__main__":
    main()
