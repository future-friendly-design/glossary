#!/usr/bin/env python3
"""Tests for check_templates.py, on the real templates, and for display.py. Run from the repo root: python3 scripts/test_check_templates.py"""
import os
import unittest

import check_templates as c
import display as d

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAMES = ("standard-term", "one-script", "family-of-scripts", "own-subject", "typography-term", "linguistics-term")
TEMPLATES = {n: c.read_template(c.read(f"{c.FOLDER}/{n}.md")) for n in NAMES}
END = ["## References", "### Related terms and mentions", "### Further learning", "## Cited sources"]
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

    def test_older_headings(self):
        """No page has the headings from before the References layout any more, so each one gets a reminder."""
        for name, headings in GOOD.items():
            for old in ("### Also called", "### Further reading", "### Sources"):
                self.assertIn(f'has the section "{old}"', found(name, [*headings, old]), name)
        self.assertIn('has no "## References"', found("standard-term", ["## Definition", WHY, "### Further reading", "### Sources"]))

    def test_left_alone(self):
        self.assertEqual(found("standard-term", ["## Key terms"], "entry_type: overview"), "")
        self.assertEqual(found("own-subject", ["## Definition"], "summary: Entry in progress."), "")
        self.assertIn("Cited sources", found("own-subject", ["## Definition"], "status: drafted"), "a new draft is compared")
        self.assertEqual(found("standard-term", [*GOOD["standard-term"][:2], "#### A small heading", "```\n### In code\n```", *END]), "")
        self.assertEqual(found("standard-term", ["## Definition", WHY + "&#x20;", *END]), "")

    def test_wording(self):
        words = c.read_words(c.read(c.WORDS))
        def said(text):
            return "\n".join(c.wording({"x.md": f"---\nterm: X\n---\n\n{text}\n\n## Cited sources\n\n1. \"where it bites\", \"this is advice\"\n"}, words))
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

    def test_samples_in_inline_code(self):
        for s in ("क", "नमस्ते", "مرحبا", "日本語", "Москва", "ＳＡＬＥ", "한", "é", "e\u0301", "café", "José", "JosÃ©", "ế", "Kreyòl Ayisyen",
                  "ø", "Łódź", "ł", "đ", "日本語 (Japanese)", "مرحبا iPhone 2026", "٣ أبريل ٢٠٢٦"):
            self.assertEqual(c.samples(f"Look at `{s}` here."), [s], s)
        for s in ("1.5rem", "line-height", "button-neutral", "fr-CA", "U+00E9", "OFL.txt", "tnum", "Mc", "D83D", "bold", "$12.50", "–", "→",
                  '"José".normalize("NFC")', '"ja": "日本語"', 'lang="ja"', '<p lang="ja">日本語</p>', 'content: "é";', "résumé.pdf",
                  "https://example.com/é", "&#2344;é", "--größe", "width('é')", "[Šéţţîñĝš one two]", "s = 'é'", "#überschrift", '[..."दीपिका"].length'):
            self.assertEqual(c.samples(f"Look at `{s}` here."), [], s)
        for text in ("Plain é and क.", "```\né `क`\n```", "* a list\n\n  ```html\n  `é`\n  ```", "---\nterm: `é`\n---\n\ntext",
                     "````\n```\n`é`\n```\n`é`\n````", "~~~\n`é`\n~~~", "~~~~\n~~~\n`é`\n~~~~", "```\n`é`\n````", "```\n```\n\nplain",
                     "A stray ` here.\n\nThen é and ` again.", "| a ` | b |\n| é ` | c |", "* one `\n* é `", "# A `\né `", "An escaped \\` é \\`."):
            self.assertEqual(c.samples(text), [], text)
        for text in ("A stray ` here.\n\nThen `é` too.", "A line\nthat `é\nb` wraps", "```\ncode\n```\n\n`é`\n\n```\ncode\n```", "````\n```\n````\n`é`", "| a ` | b |\n| `é` | c |"):
            self.assertEqual(len(c.samples(text)), 1, text)
        self.assertEqual(c.samples("`é`, `e` and `é`, then ``क``"), ["é", "क"], "each one once")
        self.assertEqual(c.samples("## Cited sources\n\n1. Our own test: `é`"), ["é"])
        self.assertEqual(c.samples("Text\n\n    `é`"), [], "an indented code block")
        line = list(c.samples_in_code({"x.md": "`é` and `क`", "y.md": "`1.5rem`"}))
        self.assertEqual(len(line), 1)
        self.assertIn("x.md has 2 in inline code", line[0])


class Display(unittest.TestCase):
    """The first strings of each test were on a page, and were seen wrong in GitBook or in two browsers."""

    def test_a_source_number_after_right_to_left_letters(self):
        for text in ("they can come apart: ك ت ب.<sup>12</sup>", "one shape, لا.<sup>3</sup>", "| Joined | appear as كتب<sup>5</sup> |", "In Hebrew: שלום<sup>5</sup>",
                     "He writes “سلام”, <sup>5</sup>", "See [كتب](a_(b).md)<sup>5</sup>", "Type `كتب`<sup>5</sup>", "Written كَتَبَ<sup>5</sup> <sup>6</sup> here", "(in Arabic, كتب<sup>5</sup>)",
                     "From كتب (دار)<sup>5</sup>", "A word, كتب<!-- a note --><sup>5</sup>", "1. One\n\n    More: كتب<sup>5</sup>", "Text\n    goes on, كتب<sup>5</sup>",
                     "Type `<!--` and كتب<sup>5</sup> and `-->`", "* In Adlam, 𞤆𞤵𞤤𞤢𞤪<sup>3</sup>", "A line\nthat ends in كتب\n<sup>5</sup>", "كتب, one<br>two كتب<sup>5</sup>", "The word **كتب** ![a book](b.png)<sup>5</sup>"):
            self.assertEqual(len(list(d.misplaced_numbers(text))), 1, text)
        for text in ("apart and look like ك ت ب instead.<sup>12</sup>", "Readers see كتب. After it", "They write كتب.", "a word (كتب).<sup>5</sup>", "the word (book, كتب)<sup>5</sup>",
                     "| كتب | It means book<sup>5</sup> |", "| كتب<sup>5</sup> | book |", "Arabic digits ٣<sup>5</sup>", "नमस्ते<sup>5</sup>", "日本語<sup>5</sup>", "See [the page](كتب.md)<sup>5</sup>", "In كتب 3 letters join",
                     "```\nكتب<sup>5</sup>\n```", "Write `كتب<sup>5</sup>`", "Type `<b>كتب</b>`<sup>5</sup>", "Text\n\n    Code كتب<sup>5</sup>\n\n    More كتب<sup>6</sup>", "1. One\n\n       Code كتب<sup>5</sup>", "\tCode كتب<sup>5</sup>",
                     "<!-- A note: كتب<sup>5</sup> -->", "Text\n\n<!--\nA note: كتب<sup>5</sup>\n-->", "---\nsummary: كتب<sup>5</sup>\n---\n\ntext", "Ends in كتب\n\n<sup>5</sup>", "Is كتب<br><sup>5</sup>"):
            self.assertEqual(list(d.misplaced_numbers(text)), [], text)

    def test_what_counts_as_code_or_a_comment(self):
        end = "A word, كتب<sup>5</sup>"
        for text in ("{% hint style=\"info\" %}\n    " + end + "\n{% endhint %}", "{% tabs %}\n  {% tab %}\n      " + end,  # indented straight after a tag
                     "Text\n\n    <!-- code\n\n" + end + "\n\nend -->", "\t<!--\n\n" + end + "\n\n-->",  # <!-- inside indented code
                     "Text \\<!-- " + end + " -->", "<!-- a note --> \\<!-- " + end + " -->"):  # an escaped \<!--
            self.assertEqual(len(list(d.misplaced_numbers(text))), 1, text)
        for text in ("{% hint %}\n\n    " + end, "Text\n\n    {% hint %}\n    " + end, "* One\n{% endhint %}\nText\n\n    " + end, "1. One\n\n    <!-- " + end + " -->",
                     "Text\n    <!-- " + end + " -->", "Two \\\\<!-- " + end + " -->", "Text\n\n    <!-- " + end + " -->"):
            self.assertEqual(list(d.misplaced_numbers(text)), [], text)

    def test_a_cell_that_starts_right_to_left(self):
        for cell in ("ل and ا become لا", "𞤆𞤵𞤤𞤢𞤪 (Pular)", "[سلام](a.md), in the [Arabic script](b.md)", "**“كتب”** means book", "1. שלום, hello", "`كتب` in code", "English<br>كتب means book"):
            self.assertEqual(len(list(d.english_in_cells(f"| a | b |\n| --- | --- |\n| one | {cell} |"))), 1, cell)
        for text in ("| The word سلام | a |", "| ب, ت | two |", "| ٣ أبريل ٢٠٢٦ | a date |", "| [كتب](arabic.md) | book |", "| كتب<sup>5</sup> | book |", "| नमस्ते means hello | a |", "| ![كتب](a.png) book | a |",
                     "سلام means peace", "```\n| سلام means peace | a |\n```", "| `<b>` سلام | a |", "Text\n\n    | سلام means peace | a |", "<!--\n| سلام means peace | a |\n-->"):
            self.assertEqual(list(d.english_in_cells(text)), [], text)

    def test_items_in_the_wrong_order(self):
        for text in ("The Arabic letters ك, ت and ب", "| The Arabic letters ك, ت and ب | كتب |", "such as سلام, ل and ا are", "was أحمد, ياسمين, Anna, Zlatan", "(in ב, כ, and פ it", "Letters join: ب ح ث → بحث",
                     "a ك/ت b", "a ك · ت b", "a ك; ت b", "a كتب (دار) b", "a \"كتب\", \"دار\" b", "They write كتب. سلام means peace", "a [كتب](a.md), [دار](b.md) b", "a `كتب`, `دار` b", "a **كتب**, **دار** b",
                     "In كتب, 3 letters join", "a كتب, 3, دار b", "the digits ٣, ٤ and ٥", "the digits ٠–٩ here", "a كتب, ۳ b", "a كتب: دار b", "a كتب – دار b", "a كتب<sup>5</sup>, دار b", "a كتب,\nدار b"):
            self.assertEqual(len(list(d.swapped_items(text))), 1, text)
        self.assertEqual(list(d.swapped_items("Our test: كتب, دار, مرحبا and سلام, then ك, ت too")), ["كتب, دار, مرحبا", "ك, ت"])
        for text in ("ك, then ت, then ب", "In كتب, the Arabic letters ك and ت and ب", "a كتب and دار b", "(ل + ا) forms لا", "look like ك ت ب instead", "ب ح ث become بحث", "| ب, ت | two |", "a word (كتب), دار b", "a كتب (دار or book) b",
                     "a كتب (\"book\"), دار (\"house\") b", "a **كتب** b", "says \"مرحبا, كيف حالك\" here", "says مرحبا، كيف حالك؟ here", "the digits ۳, ۴ and ۵", "the digits ٠ to ٩", "gave ١٬٢٣٤٫٥ and", "is ٣ أبريل ٢٠٢٦ here",
                     "a بسعر 1,000 دولار b", "the letters a, b, 3, 4", "क, ख and ग", "```\nx ك, ت\n```", "a كتب<br>b دار", "1. a كتب.\n2. دار is b", "See ![ك, ت](b.png) b"):
            self.assertEqual(list(d.swapped_items(text)), [], text)

    def test_a_step_that_is_drawn_as_text(self):
        for text in ("1. One.\n\nLook at the order.\n3. **Three.** Ask.", "Text\n2) Two", "1. One\n\n   More on one\n   2. Two", "* A bullet\n  2. Two", "**Bold**\n  12. Twelve", "Text\nmore text\n2. Two\n3. Three"):
            self.assertEqual(len(list(d.lost_steps(text))), 1, text)
        for text in ("Text\n1. One\n2. Two\n3. Three", "Text\n\n2. Two", "1. One\n\n   More on one\n2. Two", "1. One\n   * a bullet\n2. Two", "1. One\nwraps\n2. Two", "## Heading\n2. Two", "***\n2. Two",
                     "| a | b |\n2. Two", "```\ntext\n2. Two\n```", "```\ncode\n```\n2. Two", "{% endhint %}\n2. Two", "</details>\n2. Two", "It was made in\n2026. Then it grew", "Version\n2.5 is out", "Text\n2\\. Two", "Text\n\n    code\n    2. Two", "<!--\nText\n2. Two\n-->", "Text\n<!-- a note -->\n2. Two",
                     "---\nsummary: text\n2. Two\n---\n\ntext"):
            self.assertEqual(list(d.lost_steps(text)), [], text)

    def test_the_reminders(self):
        lines = list(c.display({"x.md": "| سلام means peace |\n\na ك, ت b\n\ntext\n2. Two", "y.md": "fine"}))
        self.assertEqual(len(lines), 3)
        self.assertIn('"سلام means peace"', lines[0])
        self.assertIn('"ك, ت"', lines[1])
        self.assertIn('"2. Two"', lines[2])


if __name__ == "__main__":
    unittest.main()
