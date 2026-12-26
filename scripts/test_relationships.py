#!/usr/bin/env python3
"""Tests for relationships.py. Run: python3 scripts/test_relationships.py"""
import csv
import json
import os
import re
import tempfile
import unittest

import relationships
from test_backlinks import K, run
from test_references import good


def table(files):
    """The rows for a small site, read back from both files that the script writes."""
    with tempfile.TemporaryDirectory() as d:
        code, out, after = run(files, relationships, d)
        assert (code, after) == (0, files), out
        with open(os.path.join(d, "relationships.csv"), encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        with open(os.path.join(d, "relationships.html"), encoding="utf-8") as f:
            page = f.read()
        return rows, page


class Relationships(unittest.TestCase):
    def test_a_converted_page(self):
        rows, page = table(good())
        found = {r["To"]: r for r in rows if r["From"] == "Script"}
        self.assertEqual({to: r["Kind"] for to, r in found.items()}, {"Kerning": "Group", "Leading": "Group", "Text": "Group", "Mark": "Parent"})
        self.assertEqual([found["Kerning"][c] for c in ("Goal", "Question", "Reason", "Links back")], ["To space it", "how far apart?", "the space in one pair", "yes"])
        self.assertEqual((found["Mark"]["Parent"], found["Leading"]["Links back"], found["Leading"]["To section"]), ("yes", "", "Type"))
        inside = json.loads(re.search(r"rows = (\[.*\])$", page, re.M)[1])
        self.assertEqual([dict(zip(relationships.COLUMNS, r)) for r in inside], rows)

    def test_backlink_only_and_contrast(self):
        files = good()
        name = next(p for p in files if p.endswith("script.md"))
        files[name] = files[name].replace("child_of: mark", "child_of: mark\ncontrasts_with: [leading]").replace(
            "* [Text](../../terms/text.md): what a script is used for", "* [Mark](mark.md): what is added")
        found = {r["To"]: r for r in table(files)[0] if r["From"] == "Script"}
        self.assertEqual((found["Text"]["Kind"], found["Mark"]["Kind"], found["Mark"]["Parent"], found["Leading"]["Contrast"]), ("Backlink only", "Group", "yes", "yes"))

    def test_an_older_page(self):
        self.assertEqual([(r["To"], r["Kind"]) for r in table(good())[0] if r["From"] == "Kerning"], [("Script", "Linked, no reason yet")])

    def test_text_cannot_leave_its_cell(self):
        files = good()
        files[K] = files[K].replace("term: Kerning", "term: '=</script><b>K'")
        name = next(p for p in files if p.endswith("script.md"))
        files[name] = files[name].replace("the space in one pair", "the `space` in **one** [pair](mark.md)")
        rows, page = table(files)
        self.assertEqual(page.count("</script>"), 1)
        cell = next(r for r in rows if r["To"].startswith("'="))
        self.assertEqual(cell["Reason"], "the space in one pair")

    def test_it_says_when_it_cannot_run(self):
        self.assertIn("no folder", run(good(), relationships, "nowhere")[1])


if __name__ == "__main__":
    unittest.main()
