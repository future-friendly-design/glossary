#!/usr/bin/env python3
"""Tests for check_templates.py, on the real templates. Run from the repo root: python3 scripts/test_check_templates.py"""
import os
import unittest

import check_templates as c

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAMES = ("standard-term", "one-script", "family-of-scripts", "own-subject", "typography-term", "linguistics-term")
TEMPLATES = {n: c.read_template(c.read(f"{c.FOLDER}/{n}.md")) for n in NAMES}
END = ["## References", "### Related terms and mentions", "### Further learning", "## Cited sources"]
OLD = ["### Related terms and mentions", "### Further reading", "### Sources"]
WHY = "### Why it matters in design systems"
SCRIPT = ["## Definition", "### Thai script profile", "### Thai script rules and digital use considerations", "### In practice", *END]
FOLDERS = {"standard-term": "programming-terms/fonts", "own-subject": "design-terms/design-tokens", "typography-term": "design-terms/typography",
           "linguistics-term": "language-terms/linguistics", "one-script": "language-terms/writing-systems-and-scripts",
           "family-of-scripts": "language-terms/writing-systems-and-scripts"}
GOOD = {
    "standard-term": ["## Definition", WHY, "### Examples", "### Common mistake", "### In practice", "***", *END],
    "own-subject": ["## Definition", WHY, "### How teams do it", "### Future friendly approach to names", "***", *END],
    "typography-term": ["## Definition", WHY, *END],
    "linguistics-term": ["## Definition", WHY, "### Do and don't", "### Future friendly approach to dialects", *END],
    "one-script": SCRIPT,
    "family-of-scripts": ["## Definition", "### What unites the members", "### Members", "### In practice", *END],
}


def found(name, headings, top="term: X\nstatus: voice-passed"):
    page = f"---\n{top}\n---\n\n# X\n\n" + "\n\ntext\n\n".join(headings) + "\n"
    return "\n".join(c.reminders({f"{FOLDERS[name]}/x.md": page}, TEMPLATES))


class Templates(unittest.TestCase):
    def test_every_template_has_its_headings(self):
        for name in NAMES:
            self.assertGreaterEqual(sum(every for _, _, every in TEMPLATES[name]), 5, name)

    def test_good_pages_are_quiet(self):
        for name, headings in GOOD.items():
            self.assertEqual(found(name, headings), "", name)

    def test_a_section_the_template_does_not_list(self):
        for name, headings in GOOD.items():
            self.assertIn('has the section "### Tips"', found(name, [*headings, "### Tips"]), name)
        self.assertIn("In practice", found("linguistics-term", [*GOOD["linguistics-term"], "### In practice"]))

    def test_a_section_every_page_needs(self):
        for name, headings in GOOD.items():
            self.assertIn('has no "## Cited sources"', found(name, headings[:-1]), name)
        self.assertIn("Future friendly approach", found("own-subject", ["## Definition", WHY, *END]))
        self.assertIn("{Script} profile", found("one-script", [h for h in SCRIPT if "profile" not in h]))

    def test_also_called_too_high(self):
        page = ["## Definition", WHY, "### Also called", "***", *OLD]
        self.assertIn("too high", found("standard-term", page))
        self.assertEqual(found("standard-term", ["## Definition", WHY, "***", "### Also called", *OLD]), "")

    def test_older_references(self):
        """A page that is not converted is compared only above the ***. One that is converted has no older heading."""
        for name in NAMES:
            above = [h for h in GOOD[name] if h not in END]
            self.assertEqual(found(name, [*above, *OLD]), "", name)
            self.assertIn('no "## Cited sources"', found(name, [*above, *OLD[:-1]]), name)
            self.assertNotIn("Also called", found(name, [*above, "### Also called", *OLD]), name)
        for old in ("### Also called", "### Further reading", "### Sources"):
            self.assertIn(f'has the section "{old}"', found("typography-term", ["## Definition", WHY, *END, old]))

    def test_left_alone(self):
        self.assertEqual(found("standard-term", ["## Key terms"], "entry_type: overview"), "")
        self.assertEqual(found("own-subject", ["## Definition"], "summary: Entry in progress."), "")
        self.assertIn("Cited sources", found("own-subject", ["## Definition"], "status: drafted"), "a new draft is compared")
        self.assertEqual(found("standard-term", [*GOOD["standard-term"][:2], "#### A small heading", "```\n### In code\n```", *END]), "")
        self.assertEqual(found("standard-term", ["## Definition", WHY + "&#x20;", *END]), "")

    def test_wording(self):
        words = c.read_words(c.read(c.WORDS))
        def said(text):
            return "\n".join(c.wording({"x.md": f"---\nterm: X\n---\n\n{text}\n\n### Sources\n\n1. \"where it bites\", \"this is advice\"\n"}, words))
        self.assertIn('says "Where it bites"', said("Where it\nbites is here."))
        self.assertIn("gotchas", said("Two gotchas."))
        self.assertIn("is advice", said("This table is advice, not a requirement."))
        self.assertIn("are advice", said("The WCAG row is a requirement. The other rows are advice."))
        self.assertIn("is only advice", said("This is only advice."))
        self.assertIn("are only advice", said("The other rows are only advice."))
        quote = '---\nterm: X\n---\n\ntext\n\n## Cited sources\n\n1. "this is advice"\n'
        self.assertEqual(list(c.wording({"x.md": quote}, words)), [])
        self.assertEqual(len(list(c.wording({"x.md": quote.replace("## Cited sources", "### Example")}, words))), 1)
        for fine in ("WCAG 2.2 requires this at Level A.", "Her advice is short.", "A dog bites.", "`where it bites`", "The trapdoor is quiet.", "[a page](the trap.md)"):
            self.assertEqual(said(fine), "", fine)


if __name__ == "__main__":
    unittest.main()
