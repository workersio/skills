#!/usr/bin/env python3
import json
import re
import sys

# Directories that hold tests in most ecosystems.
TEST_DIRS = {"test", "tests", "__tests__", "spec", "specs"}

# File names that mark a test, matched against the base name only, so a
# directory such as `latest/` or `contest/` never counts as a test.
TEST_NAME_RES = (
    # test_foo.py, test-foo.js
    re.compile(r"^test[_-]", re.IGNORECASE),
    # foo_test.go, foo.test.ts, foo-spec.js, foo_spec.rb, foo.spec.tsx
    re.compile(r"[._-](test|spec)s?\.[^.]+$", re.IGNORECASE),
    # FooTest.java, FooTests.cs, FooSpec.scala (case-sensitive camel case)
    re.compile(r"^[A-Za-z0-9]+(Test|Tests|Spec)\.[^.]+$"),
    # TestFoo.java
    re.compile(r"^Test[A-Z0-9][A-Za-z0-9]*\.[^.]+$"),
)

# Path-carrying fields of the Edit, Write and MultiEdit tool inputs.
PATH_KEYS = ("file_path", "path", "notebook_path")


def is_test_path(path: str) -> bool:
    parts = [p for p in path.replace("\\", "/").split("/") if p]
    if not parts:
        return False
    *dirs, name = parts
    if any(d.lower() in TEST_DIRS for d in dirs):
        return True
    return any(r.search(name) for r in TEST_NAME_RES)


def changed_paths(tool_input) -> list:
    if not isinstance(tool_input, dict):
        return []
    return [tool_input[k] for k in PATH_KEYS if isinstance(tool_input.get(k), str)]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if not isinstance(payload, dict):
        return 0

    if not any(is_test_path(p) for p in changed_paths(payload.get("tool_input", {}))):
        return 0

    print(
        json.dumps(
            {
                "systemMessage": (
                    "WIO: test file changed. Before finalizing, run the smallest "
                    "relevant validation and apply `$wio review`: KEEP, REDO, or REMOVE."
                )
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
