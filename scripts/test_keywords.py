#!/usr/bin/env python3
"""Tests for keywords.py. Run: python3 scripts/test_keywords.py"""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

import yaml

import keywords as k


def page(frontmatter):
    return f"---\n{frontmatter}---\n\n# Body: keywords stay\n\nkeywords:\n  - not these\n"


def data(text):
    return yaml.safe_load(k.TOP.match(text)[1])


class Keywords(unittest.TestCase):
    def test_wanted(self):
        self.assertEqual(k.wanted({"term": "Line height", "aliases": ["line spacing"], "tool_names": {"figma": "Line height", "css": "line-height"}}), ["line spacing"])
        self.assertEqual(k.wanted({"term": "Spacing", "aliases": ["space", "Space"], "tool_names": {"css": "gap, padding, spacing"}}), ["space", "gap", "padding"])
        self.assertEqual(k.wanted({"term": "X", "aliases": [False, None, 2026, "a"], "tool_names": {"figma": None, "css": ["gap", None, "b"]}}), ["2026", "a", "gap", "b"])
        for none in ({}, {"aliases": []}, {"aliases": None, "tool_names": None}):
            self.assertEqual(k.wanted(none), [])

    def test_check(self):
        good = {"term": "X", "aliases": ["a", "b"], "keywords": ["b", "a"]}
        self.assertIsNone(k.problem("x.md", good))
        for bad in ({"keywords": ["a"]}, {"keywords": ["a", "b", "c"]}, {"keywords": None}, {"aliases": []}):
            self.assertIn("differ", k.problem("x.md", {**good, **bad}))
        self.assertIn("shorten", k.problem("x.md", {"aliases": [str(n) for n in range(21)]}))
        self.assertIn("shorten", k.problem("x.md", {"aliases": ["a" * 101]}))

    def test_a_name_with_its_own_entry(self):
        line = {"term": "Line height", "aliases": ["Leading", "line spacing"]}
        taken = k.taken({"l.md": {"term": "Leading"}, "h.md": line, "p.md": {"term": "Line spacing", "entry_type": "pointer"}})
        self.assertEqual(k.wanted(line, "h.md", taken), ["line spacing"])
        self.assertIsNone(k.problem("h.md", {**line, "keywords": ["line spacing"]}, taken))
        self.assertIn("differ", k.problem("h.md", {**line, "keywords": ["Leading", "line spacing"]}, taken))
        self.assertEqual(k.wanted({"term": "Leading", "aliases": ["leading"]}, "l.md", taken), ["leading"], "its own name is not another entry's")

    def test_names_that_are_not_text(self):
        for bad in ({"aliases": [False]}, {"aliases": ["a", None]}, {"tool_names": {"css": ["gap", None]}}, {"tool_names": {"figma": False}}):
            self.assertIn("quotes", k.problem("x.md", {"term": "X", **bad}))
        for good in ({"aliases": ["no"]}, {"tool_names": {"figma": None}}):
            self.assertNotIn("quotes", k.problem("x.md", {"term": "X", **good}) or "")

    def test_write(self):
        hard = ["a: b", "it's", '"q"', "# no", "yes", "2026", "كَتَبَ", "a, b", "- x", "x" * 100]
        for start in (
            "term: X\naliases: [one, two]\ntags: [t]\n",
            "term: X\naliases:\n  - one\n  - two\ntags: [t]\n",
            "term: X\naliases:\n- one\n- two\ntags: [t]\n",
            "term: X\naliases: [one,\n  two]\ntags: [t]\n",
            "term: X\naliases: [one, two]\nkeywords: [old]\ntags: [t]\n",
            "term: X\nkeywords:\n  - old\n  - older\naliases: [one, two]\ntags: [t]\n",
            "term: X\ntags: [t]\naliases: [one, two]\n",
            yaml.safe_dump({"term": "X", "aliases": hard}, allow_unicode=True),
        ):
            with self.subTest(start):
                before, after = page(start), k.write(page(start))
                self.assertIsNone(k.problem("x.md", data(after)))
                self.assertEqual({**data(after), "keywords": 0}, {**data(before), "keywords": 0})
                self.assertEqual(after.split("\n---\n", 1)[1], before.split("\n---\n", 1)[1])
                self.assertEqual(k.write(after), after)

    def test_command(self):
        """On real files: Windows line endings are kept, and a page it cannot write safely is left alone."""
        def run(text, *args):
            here, argv, out = os.getcwd(), sys.argv, io.StringIO()
            with tempfile.TemporaryDirectory() as d:
                subprocess.run(["git", "init", "-q", d], check=True)
                os.mkdir(f"{d}/terms")
                with open(f"{d}/terms/x.md", "wb") as f:
                    f.write(text.encode())
                os.chdir(d)
                sys.argv = ["keywords.py", *args]
                try:
                    with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as end:
                        k.main()
                    with open("terms/x.md", "rb") as f:
                        return end.exception.code, out.getvalue(), f.read().decode()
                finally:
                    os.chdir(here)
                    sys.argv = argv
        good = k.write(page("term: X\naliases: [one]\n"))
        for text in (good, good.replace("\n", "\r\n")):
            self.assertEqual(run(text, "--check")[0], 0)
            self.assertEqual(run(text.replace("  - one", "  - old", 1))[2], text)
        mixed = good.replace("  - one", "  - old", 1).replace("\n", "\r\n", 2)
        self.assertEqual(run(mixed)[::2], (1, mixed))
        odd = page("term: X\naliases:\n- one\n# a comment\n- two\n")
        self.assertEqual(run(odd)[::2], (1, odd))

    def test_write_takes_them_out(self):
        self.assertEqual(k.write(page("term: X\naliases: []\nkeywords:\n  - old\ntags: [t]\n")), page("term: X\naliases: []\ntags: [t]\n"))


if __name__ == "__main__":
    unittest.main()
