#!/usr/bin/env python3
"""Prove that the check of the References layout catches each mistake, and leaves a good page alone.

    python3 scripts/test_references.py

Each case that must fail is the good site below with one thing changed.
"""
import re
import unittest
import unittest.mock

import backlinks
import check_glossary
import references
from test_backlinks import K, L, M, S, T, run, site

KERNING, LEADING, TEXT = "../../design-terms/type/kerning.md", "../../design-terms/type/leading.md", "../../terms/text.md"
PAGE = f"""---
term: Script
slug: script
child_of: mark
---

# Script

## Definition

A script has a [mark](mark.md) and [kerning]({KERNING}), not [leading]({LEADING}).

***

## References

**Parent:** [Mark](mark.md)

**Also called:**

* Writing: the name in [Unicode](https://unicode.test/)
* `script`: in [CSS](https://css.test/). It has [its own page]({LEADING})

### Related terms and mentions

<details>

<summary>To space it: how far apart? (2)</summary>

* [Kerning]({KERNING}): the space in one pair
* [Leading]({LEADING}): "leading" is the space between lines

</details>

<details>

<summary>To read more: what is the bigger idea? (1)</summary>

* [Text]({TEXT}): what a script is used for

</details>

<details>

<summary>Backlinks: 3 pages that link to Script</summary>

**Scripts (1):** [Mark](mark.md)

**Type (1):** [Kerning]({KERNING})

**Browse by topic (1):** [Text]({TEXT})

</details>

### Further learning

* None

## Cited sources

1. None
"""


def good():
    files = site()
    files[S] = PAGE
    return files


def change(old, new):
    assert PAGE.count(old) == 1, (PAGE.count(old), old)
    return {**good(), S: PAGE.replace(old, new)}


FIRST = PAGE[PAGE.index("<details>"):PAGE.index("</details>") + len("</details>")]
KERN, LEAD = f"* [Kerning]({KERNING}): the space in one pair\n", f"* [Leading]({LEADING}): \"leading\" is the space between lines\n"
# (what is wrong, the files, words that the message must hold)
BAD = [
    ("the old name for Further learning", change("### Further learning", "### Further reading"), '"### Further reading" becomes'),
    ("the old name for Cited sources", change("## Cited sources", "### Sources"), '"### Sources" becomes'),
    ("the old heading for the other names", change("**Also called:**", "### Also called"), '"### Also called" becomes'),
    ("the parts in another order", change("### Further learning\n\n* None\n\n## Cited sources", "## Cited sources\n\n* None\n\n### Further learning"), "in this order"),
    ("no *** before it", change("***\n\n", ""), "put the ***"),
    ("the heading in small letters", change("## References", "## references"), 'exactly "## References"'),
    ("the heading at another level", change("## References", "### References"), 'exactly "## References"'),
    ("the heading in bold", change("## References", "**References**"), 'exactly "## References"'),
    ("the heading with code", change("## References", "## References `x`"), 'exactly "## References"'),
    ("another heading below it", change("### Further learning", "#### More\n\n### Further learning"), "and no others"),
    ("a group with no terms", {**good(), S: PAGE.replace("<summary>Backlinks", "<summary>To rest: where? (0)</summary>\n\n</details>\n\n<details>\n\n<summary>Backlinks")}, "has no terms"),
    ("nothing under Further learning", change("### Further learning\n\n* None\n", "### Further learning\n"), 'nothing under "### Further learning"'),
    ("nothing under Cited sources", change("1. None\n", ""), 'nothing under "## Cited sources"'),
    ("a group in the wrong place", change("### Further learning\n", f"### Further learning\n\n{FIRST}\n"), "move the closed block"),
    ("a second ***", change("# Script\n\n## Definition", "# Script\n\n***\n\n## Definition"), "more than one ***"),
    ("no parent", change("**Parent:** [Mark](mark.md)\n\n", ""), "should read **Parent:** [Mark](mark.md)"),
    ("another parent", change("**Parent:** [Mark](mark.md)", f"**Parent:** [Kerning]({KERNING})"), "should read **Parent:** [Mark](mark.md)"),
    ("two parents", change("**Parent:** [Mark](mark.md)", f"**Parent:** [Mark](mark.md) · [Kerning]({KERNING})"), "should read **Parent:**"),
    ("the parent by another name", change("**Parent:** [Mark]", "**Parent:** [Marks]"), "should call the page 'Mark'"),
    ("a parent and no child_of", change("child_of: mark\n", ""), "has no `child_of`"),
    ("a name with no link", change("the name in [Unicode](https://unicode.test/)", "the name in Unicode"), "somebody who uses the name: * Writing"),
    ("names in a sentence", change("**Also called:**\n", "**Also called:** Writing\n"), "write a list"),
    ("a loose line under the names", change("* Writing: the", "Writing: the"), "not in its list"),
    ("a loose line under References", change("## References\n", "## References\n\nThis page is part of Scripts.\n"), "not the Parent or a name"),
    ("text outside a group", change("### Related terms and mentions\n", "### Related terms and mentions\n\nSome terms.\n"), "outside one: Some terms."),
    ("a wrong count", change("how far apart? (2)", "how far apart? (3)"), "says (3), and it has 2"),
    ("a label with no question", change("To space it: how far apart? (2)", "Spacing (2)"), "a goal, its question and a count"),
    ("no reason", change(": the space in one pair", ""), "Kerning needs a short reason"),
    ("an empty reason", change(": the space in one pair", ":"), "Kerning needs a short reason"),
    ("not A to Z", change(KERN + LEAD, LEAD + KERN), "A to Z order: Kerning, Leading"),
    ("not A to Z, with a small letter", change(KERN + LEAD, LEAD + KERN.replace("[Kerning]", "[kerning]")), "A to Z order"),
    ("a term by another name", change(f"* [Text]({TEXT}): what", f"* [Texts]({TEXT}): what"), "should be 'Text'"),
    ("a term in two groups", change(f"* [Text]({TEXT}): what", f"* [Kerning]({KERNING}): what"), "is in two groups"),
    ("a line that is not a term", change(KERN, "* Kerning: the space in one pair\n" + KERN), "a line is not"),
    ("a landing page in a group", change(f"* [Text]({TEXT}): what", "* [Scripts](./): what"), "does not link to another entry"),
    ("no groups", change(PAGE[PAGE.index("<details>"):PAGE.index("<details>\n\n<summary>Backlinks")], ""), "has no group of terms"),
    ("a group that is never closed", change(FIRST, FIRST.replace("\n</details>", "")), "is not whole: To space it"),
    ("a term in the text and in no group", change("how far apart? (2)</summary>\n\n" + KERN + LEAD, "how far apart? (1)</summary>\n\n" + KERN), f"add {L} to a group"),
]


class References(unittest.TestCase):
    def test_good_page_passes(self):
        for module, *args in ([check_glossary], [references], [references, S], [backlinks, "--check"]):
            code, out, after = run(good(), module, *args)
            self.assertEqual((code, after), (0, good()), out)
            self.assertNotIn("PROBLEM", out)

    def test_each_mistake_fails(self):
        for name, files, words in BAD:
            with self.subTest(name):
                code, out, _ = run(files, check_glossary)
                self.assertEqual(code, 1, out)
                self.assertIn(words, out)
                fatal = [line for line in run(files, check_glossary, "--link-backs-warn")[1].splitlines() if line.startswith("PROBLEM")]
                self.assertEqual([f for f in fatal if "add the section" not in f], [], "on main the layout is a reminder")

    def test_reasons_that_start_with_a_sign(self):
        for reason in ("`@font-face`: loads it", "`{color.blue}` points here", "+4px", "“quoted” words", "كَتَبَ"):
            code, out, _ = run(change("the space in one pair", reason), check_glossary)
            self.assertEqual(code, 0, (reason, out))

    def test_a_source_that_quotes_a_tag(self):
        code, out, _ = run(change("1. None", '1. "The \\<details> element"'), check_glossary)
        self.assertEqual(code, 0, out)

    def test_a_term_that_only_a_reason_links(self):
        files = change(PAGE[PAGE.index("<details>\n\n<summary>To read"):PAGE.index("<details>\n\n<summary>Backlinks")], "")
        files[S] = files[S].replace("the space in one pair", f"as in [text]({TEXT})")
        self.assertIn("its text links Text, which is in no group", run(files, references)[1])

    def test_where_the_terms_go(self):
        files = site()
        files[M] = files[M].replace("Part of a [script](script.md).", f"With [text]({TEXT}).\n\n| A |\n| --- |\n| [Leading]({LEADING}) |").replace(
            "[Script](script.md) · ", f"[Kerning]({KERNING}) · [Leading]({LEADING}) · [Script](script.md) · [Text]({TEXT}) · ")
        files[K] = files[K].replace("[Script]", "[Mark](../../language-terms/scripts/mark.md) · [Script]")  # each only in the other's old list
        files[L] = files[L].replace("[Type]", "[Mark](../../language-terms/scripts/mark.md) · [Type]")
        code, out, _ = run(files, references, "--terms", M)
        self.assertEqual(code, 0, out)
        rows = {block.split(" (")[0]: block for block in re.split(r"\n(?=\S)", out)}
        self.assertIn("drop it and NAME IT", rows["Kerning"], "the link in its old list, and Backlinks, do not last")
        self.assertIn("here: old list", rows["Kerning"])
        self.assertIn("the Backlinks have it", rows["Script"], "Script links Mark in its text")
        self.assertIn("here: text, old list", rows["Text"])
        self.assertIn("here: table, old list", rows["Leading"])
        for name in ("Text", "Leading"):
            self.assertTrue(rows[name].endswith("goes in: a group"), rows[name])
        only = {**files, S: files[S].replace("A script has a [mark](mark.md).", "A script.").replace("[Mark](mark.md)\n\nThis page", f"[Leading]({LEADING})\n\nThis page")}
        self.assertIn(f"[Mark](mark.md)", only[S], "still in the Backlinks")
        self.assertRegex(run(only, references, "--terms", M)[1], r"Script \(.*\n.*lasts: no")

    def test_an_older_group_does_not_last(self):
        """Script has Mark only in a group of the older shape, and converting Script can take it out."""
        files = site()
        files[S] = files[S].replace("A script has a [mark](mark.md).", "A script.")
        self.assertRegex(run(files, references, "--terms", M)[1], r"Script \(.*\n.*lasts: no")
        files = good()
        files[L] = files[L].replace("[Type]", "[Script](../../language-terms/scripts/script.md) · [Type]")
        self.assertRegex(run(files, references, "--terms", L)[1], r"Script \(.*\n.*lasts: yes", "a group in the layout lasts")

    def test_an_empty_commit_is_refused(self):
        self.assertTrue(run(good(), references, "--above", "", S)[0])

    def test_the_text_above_the_line(self):
        self.assertEqual(references.above("---\nterm: X\n---\n\n# X\n\nOne.\n\n***\n\n## References\n"), "# X\n\nOne.")
        self.assertIsNone(references.above("# X\n\nOne.\n"))
        with unittest.mock.patch("references.subprocess.run") as git:
            git.return_value.returncode, git.return_value.stdout = 0, b"---\nterm: Y\n---\n# X\n\nOne.<sup>1</sup>\n\n***\nold\n"
            page = "---\nterm: X\n---\n\n# X\n\nOne.<sup>%s</sup>\n\n***\n\nnew\n"
            self.assertEqual(references.changed_above("main", ["x.md"], {"x.md": page % 1}), [])
            self.assertIn("first here: One.<sup>2</sup>", references.changed_above("main", ["x.md"], {"x.md": page % 2})[0])
            self.assertIn("first here: More.", references.changed_above("main", ["x.md"], {"x.md": (page % 1).replace("\n\n***", "\nMore.\n\n***")})[0])

    def test_accents(self):
        self.assertEqual(references.in_order(["Zebra", "Éclair", "apple", "Emphasis", "eclair"]), ["apple", "eclair", "Éclair", "Emphasis", "Zebra"])

    def test_optional_parts(self):
        """No other name is fine, and so is no parent when there is no child_of."""
        also = PAGE[PAGE.index("**Also called:**"):PAGE.index("### Related")]
        self.assertEqual(run(change(also, ""), check_glossary)[0], 0)
        files = change("child_of: mark\n", "")
        files[S] = files[S].replace("**Parent:** [Mark](mark.md)\n\n", "")
        code, out, _ = run(files, references)
        self.assertEqual(code, 0, out)
        self.assertIn("reminder: " + S + ": its text links Mark, which is in no group", out, "it is only in the Backlinks")

    def test_words_that_only_look_like_the_layout(self):
        for text in ("**References that point in a circle.** They never end.", "### References between tokens", "**Cited sources are old.** Look again."):
            files = site()
            files[M] = files[M].replace("Part of a", text + "\n\nPart of a")
            code, out, _ = run(files, check_glossary)
            self.assertEqual(code, 0, (text, out))

    def test_the_big_check_counts_the_reminders(self):
        files = change("child_of: mark\n", "")
        files[S] = files[S].replace("**Parent:** [Mark](mark.md)\n\n", "")
        self.assertIn("reminder: 1 terms that a text links", run(files, check_glossary)[1])

    def test_older_pages_are_left_alone(self):
        code, out, _ = run(site(), references)
        self.assertEqual((code, "0 pages checked" in out), (0, True), out)
        self.assertIn("does not have the layout yet", run(site(), references, M)[1])

    def test_spacing_from_gitbook_passes(self):
        files = good()
        files[S] = PAGE.replace("one pair\n", "one pair&#x20;\n").replace("## References\n", '## References <a href="#references" id="references"></a>\n').replace(
            "**Parent:** [Mark](mark.md)", "**Parent:** [Mark](mark.md)&#x20;")
        code, out, _ = run(files, check_glossary)
        self.assertEqual(code, 0, out)

    def test_a_link_back_that_waits(self):
        """Leading has the older list and does not list Script. That waits when Script is converted, and fails when it is not."""
        code, out, _ = run(good(), check_glossary)
        self.assertEqual(code, 0, out)
        self.assertIn("reminder: 1 links", out)
        files = site()
        files[M] = files[M].replace("Part of a", f"Not [leading]({LEADING}). Part of a").replace("[Script](script.md) · ", f"[Leading]({LEADING}) · [Script](script.md) · ")
        self.assertIn(f"{L}: add {M}", run(files, check_glossary)[1])

    def test_groups_are_read(self):
        self.assertEqual([(g[0], g[1], [(n, r) for n, _, r in g[3]]) for g in references.groups(S, PAGE)], [
            ("To space it", "how far apart?", [("Kerning", ": the space in one pair"), ("Leading", ': "leading" is the space between lines')]),
            ("To read more", "what is the bigger idea?", [("Text", ": what a script is used for")])])


if __name__ == "__main__":
    unittest.main()
