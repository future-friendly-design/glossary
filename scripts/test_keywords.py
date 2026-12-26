#!/usr/bin/env python3
"""Tests for keywords.py. Run: python3 scripts/test_keywords.py"""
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
        for none in ({}, {"aliases": []}, {"aliases": None, "tool_names": None}):
            self.assertEqual(k.wanted(none), [])

    def test_check(self):
        good = {"term": "X", "aliases": ["a", "b"], "keywords": ["b", "a"]}
        self.assertIsNone(k.problem("x.md", good))
        for bad in ({"keywords": ["a"]}, {"keywords": ["a", "b", "c"]}, {"keywords": None}, {"aliases": []}):
            self.assertIn("differ", k.problem("x.md", {**good, **bad}))
        self.assertIn("shorten", k.problem("x.md", {"aliases": [str(n) for n in range(21)]}))
        self.assertIn("shorten", k.problem("x.md", {"aliases": ["a" * 101]}))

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

    def test_write_takes_them_out(self):
        self.assertEqual(k.write(page("term: X\naliases: []\nkeywords:\n  - old\ntags: [t]\n")), page("term: X\naliases: []\ntags: [t]\n"))


if __name__ == "__main__":
    unittest.main()
