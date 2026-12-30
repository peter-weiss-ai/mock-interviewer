"""Functions from the page's own script (index.html), run as JavaScript: the bracket checker, Tab indenting in the
plain code box, how a resumed attempt is kept inside its session, how the page finds the server's key, and the limits
on the boxes' saved sizes.

There is no Python copy of these functions to drift out of date: the test cuts each one out of the page and runs it
with Node.js. Without Node.js the tests are skipped (GitHub's runners have it).
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from helpers import ROOT

CASES = [
    # (name, code, python?, expected [(position, message)])
    ("balanced sql", "SELECT a, count(*) FROM (SELECT a FROM t) x GROUP BY a", False, []),
    ("balanced python", "df.groupby(['a'])['b'].agg({'b': 'sum'})", True, []),
    ("unclosed paren", "SELECT count(* FROM t", False, [(12, "'(' was never closed")]),
    ("extra closer", "x = [1, 2]]", True, [(10, "unmatched ']'")]),
    ("crossed pair", "f([1, 2)", True, [(2, "'[' was never closed")]),
    ("closer with nothing open", ")", False, [(0, "unmatched ')'")]),
    ("brackets in sql strings and comments", "SELECT '(' AS a, \"[\" AS b -- )\n/* { */ FROM t", False, []),
    ("brackets in python strings and comments", "s = '(' + \"[\"  # )\nt = '''\n{\n'''", True, []),
    ("escaped quote in python", "s = 'it\\'s (' + x)", True, [(17, "unmatched ')'")]),
    ("hash is not a comment in sql", "SELECT '#' || (a", False, [(14, "'(' was never closed")]),
    ("dashes are not a comment in python", "x = 1 -- (2", True, [(9, "'(' was never closed")]),
    ("unterminated python string stops at the line end", "s = 'abc\nprint((1)", True, [(14, "'(' was never closed")]),
]

LINT_CASES = [
    ("SELECT 1", False, ""),
    ("SELECT (\n1,\n(2", False, "Line 1: '(' was never closed (and 1 more)"),
    ("a = 1\nb = ]", True, "Line 2: unmatched ']'"),
]

P = "    "  # one Python indent
INDENT_CASES = [
    # (name, text, selection start, selection end, outdent?, text after, selection after)
    ("tab on two selected lines keeps both", "import pandas as pd\nx = 1\ny = 2", 20, 31, False,
     "import pandas as pd\n    x = 1\n    y = 2", (20, 39)),
    ("a selection from mid-line moves with its text", "a = 1\nb = 2\nc = 3", 2, 9, False,
     "    a = 1\n    b = 2\nc = 3", (6, 17)),
    ("a selection ending at a line start leaves that line alone", "a\nb\nc", 0, 4, False, "    a\n    b\nc", (0, 12)),
    ("tab skips empty lines", "if x:\n\ny = 1", 0, 12, False, "    if x:\n\n    y = 1", (0, 20)),
    ("shift+tab outdents every selected line", "    a\n        b\nc", 0, 16, True, "a\n    b\nc", (0, 8)),
    ("shift+tab removes at most one unit", "  a\n      b", 0, 11, True, "a\n  b", (0, 5)),
    ("shift+tab on a caret outdents its line", "x = 1\n        y = 2", 14, 14, True, "x = 1\n    y = 2", (10, 10)),
    ("shift+tab with the caret inside the indent", "        y", 2, 2, True, "    y", (0, 0)),
    ("shift+tab with nothing to remove changes nothing", "a\nb", 0, 3, True, "a\nb", (0, 3)),
    ("sql indents by two spaces", "SELECT a\nFROM t", 0, 15, False, "  SELECT a\n  FROM t", (0, 19)),
]
SQL_UNIT_CASES = {"sql indents by two spaces"}

KEY_CASES = [
    # (address hash, key already stored, key the page uses)
    ("#t=abc_DEF-123", "", "abc_DEF-123"),
    ("#t=new", "old", "new"),
    ("", "old", "old"),
    ("#x=1&t=k-9", None, "k-9"),
    ("#t=", "old", "old"),
    ("#at=nope", "", ""),
    ("#t=a b", "", "a"),
]

CLAMP_SESSION = {"questions": [{"id": "q1", "parts": [{}, {}, {}]}, {"id": "q2", "parts": [{}]}]}
CLAMP_CASES = [
    # (name, saved state, expected state)
    ("a state that fits is unchanged", {"current": 1, "q": {"q1": {"revealed": 2, "active": 1}}},
     {"current": 1, "q": {"q1": {"revealed": 2, "active": 1}}}),
    ("a question that was removed", {"current": 4, "q": {}}, {"current": 1, "q": {}}),
    ("parts that were removed", {"current": 0, "q": {"q1": {"revealed": 5, "active": 4}, "q2": {"revealed": 3, "active": 2}}},
     {"current": 0, "q": {"q1": {"revealed": 3, "active": 2}, "q2": {"revealed": 1, "active": 0}}}),
    ("nonsense values", {"current": "x", "q": {"q1": {"revealed": 0, "active": -2}}},
     {"current": 0, "q": {"q1": {"revealed": 1, "active": 0}}}),
]

SIZE_CASES = [
    # (name, what the browser had stored, sizes used)
    ("nothing stored", None, {}),
    ("damaged text", "{oops", {}),
    ("not an object", "7", {}),
    ("sizes inside the limits are kept", '{"editor": 420, "ask": 33.3}', {"editor": 420, "ask": 33.3}),
    ("too small and too big are brought inside", '{"editor": 2, "said": 99999, "ask": 99}', {"editor": 44, "said": 3000, "ask": 75}),
    ("anything but a number is dropped", '{"editor": "400px", "said": null, "think": 120.6}', {"think": 121}),
]


def extract(html, name):
    """The source of one top-level `function name(...) { ... }` in the page's script."""
    m = re.search(r"^function %s\(.*?^}$" % re.escape(name), html, flags=re.M | re.S)
    if not m:
        raise AssertionError("function %s() not found in index.html" % name)
    return m.group(0)


def js_runtime():
    node = shutil.which("node")
    return [node] if node else None


@unittest.skipUnless(js_runtime(), "Node.js is not installed")
class PageScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        source = "\n".join(extract(html, name) for name in ("bracketProblems", "lintMessage", "indentBlock", "clampState", "keyFrom",
                                                               "boxSize", "readSizes"))
        calls = {
            "cases": [[code, py] for _, code, py, _ in CASES],
            "lint": [[code, py] for code, py, _ in LINT_CASES],
            "indent": [[text, a, b, "  " if name in SQL_UNIT_CASES else P, out]
                       for name, text, a, b, out, _, _ in INDENT_CASES],
            "clamp": [state for _, state, _ in CLAMP_CASES],
            "session": CLAMP_SESSION,
            "key": [[h, stored] for h, stored, _ in KEY_CASES],
            "sizes": [stored for _, stored, _ in SIZE_CASES],
        }
        script = (source + "\nconst input = %s;\n" % json.dumps(calls)
                  + "const out = JSON.stringify({cases: input.cases.map(([c, py]) => bracketProblems(c, py)),"
                  + " lint: input.lint.map(([c, py]) => lintMessage(c, bracketProblems(c, py))),"
                  + " indent: input.indent.map(([t, a, b, unit, o]) => indentBlock(t, a, b, unit, o)),"
                  + " clamp: input.clamp.map((st) => clampState(st, input.session)),"
                  + " key: input.key.map(([h, stored]) => keyFrom(h, stored)),"
                  + " sizes: input.sizes.map((stored) => readSizes(stored))});\n"
                  + "process.stdout.write(out + '\\n');\n")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.js"
            path.write_text(script, encoding="utf-8")
            p = subprocess.run(js_runtime() + [str(path)], capture_output=True, text=True, timeout=60)
        if p.returncode:
            raise AssertionError("the JavaScript runtime failed: %s" % p.stderr)
        cls.result = json.loads(p.stdout.strip().splitlines()[-1])

    def test_bracket_problems(self):
        for (name, code, _, expected), got in zip(CASES, self.result["cases"]):
            with self.subTest(name):
                self.assertEqual([(x["at"], x["msg"]) for x in got], expected)

    def test_messages_name_the_line(self):
        for (code, _, expected), got in zip(LINT_CASES, self.result["lint"]):
            with self.subTest(code=code):
                self.assertEqual(got, expected)

    def test_tab_and_shift_tab_on_a_selection(self):
        for (name, text, _, _, _, after, selection), got in zip(INDENT_CASES, self.result["indent"]):
            with self.subTest(name):
                self.assertEqual(text[: got["from"]] + got["block"] + text[got["to"]:], after)
                self.assertEqual((got["start"], got["end"]), selection)

    def test_the_key_comes_from_the_address_or_from_storage(self):
        for (hash_, stored, expected), got in zip(KEY_CASES, self.result["key"]):
            with self.subTest(hash=hash_, stored=stored):
                self.assertEqual(got, expected)

    def test_a_resumed_attempt_stays_inside_its_session(self):
        for (name, _, expected), got in zip(CLAMP_CASES, self.result["clamp"]):
            with self.subTest(name):
                self.assertEqual(got, expected)

    def test_saved_box_sizes_stay_inside_their_limits(self):
        for (name, _, expected), got in zip(SIZE_CASES, self.result["sizes"]):
            with self.subTest(name):
                self.assertEqual(got, expected)


if __name__ == "__main__":
    unittest.main()
