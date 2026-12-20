"""The PostToolUse hook should remind the agent to run `$wio review` after any
test file changes, and stay silent otherwise. A missed test file skips review;
a false fire on every edit teaches agents to ignore the reminder (#11).

Run from the repository root: python3 -m unittest discover tests
"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "plugins/wio/skills/wio/scripts/test-review-reminder.py"
)


def fires(tool_input) -> bool:
    out = subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=json.dumps({"tool_input": tool_input}),
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return "wio review" in out


class TestReviewReminder(unittest.TestCase):
    def test_fires_for_test_files(self):
        for path in [
            "src/FooTest.java",
            "src/TestFoo.java",
            "Foo.Tests/FooTests.cs",
            "test_foo.py",
            "pkg/test_foo.py",
            "pkg/foo_test.py",
            "server/handler_test.go",
            "web/button.test.tsx",
            "web/button.spec.ts",
            "lib/user_spec.rb",
            "tests/helpers.py",
            "src/__tests__/util.js",
            "spec/models/user.rb",
            "C:\\repo\\src\\FooTest.java",
            "C:\\repo\\tests\\helpers.py",
        ]:
            with self.subTest(path=path):
                self.assertTrue(fires({"file_path": path}))

    def test_silent_for_other_files(self):
        for path in [
            "src/latest/foo.py",
            "contest/x.py",
            "src/attestation.py",
            "src/Testimonial.java",
            "docs/testing.md",
            "src/protest.ts",
            "README.md",
        ]:
            with self.subTest(path=path):
                self.assertFalse(fires({"file_path": path}))

    def test_ignores_file_contents(self):
        # Writing a normal file whose text mentions tests is not a test change.
        self.assertFalse(
            fires({"file_path": "src/app.py", "content": "import tests/\nfoo_test.x = 1"})
        )
        self.assertFalse(
            fires({"file_path": "src/app.py", "old_string": "spec/", "new_string": "_test."})
        )

    def test_multiedit_uses_its_file_path(self):
        self.assertTrue(
            fires({"file_path": "pkg/foo_test.py", "edits": [{"old_string": "a", "new_string": "b"}]})
        )

    def test_bad_input_is_silent(self):
        for raw in ["not json", "[]", '{"tool_input": "x"}', "{}"]:
            with self.subTest(raw=raw):
                out = subprocess.run(
                    [sys.executable, str(SCRIPT)], input=raw, capture_output=True, text=True
                )
                self.assertEqual(out.returncode, 0)
                self.assertEqual(out.stdout, "")


if __name__ == "__main__":
    unittest.main()
