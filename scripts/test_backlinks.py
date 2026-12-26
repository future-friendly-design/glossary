#!/usr/bin/env python3
"""Prove that the Backlinks checks catch each mistake, and leave a good page alone.

    python3 scripts/test_backlinks.py

Each case that must fail has a partner that must pass: the same small site before the mistake was made.
"""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

import backlinks
import check_glossary

SUMMARY = """# Table of contents

* [Introduction](README.md)

## Language

* [Scripts](language-terms/scripts/README.md)
  * [Script](language-terms/scripts/script.md)
  * [Mark](language-terms/scripts/mark.md)

## Design

* [Type](design-terms/type/README.md)
  * [Kerning](design-terms/type/kerning.md)
  * [Leading](design-terms/type/leading.md)

## Browse by topic

* [Text](terms/text.md)
"""
S, M = "language-terms/scripts/script.md", "language-terms/scripts/mark.md"
K, L, T = "design-terms/type/kerning.md", "design-terms/type/leading.md", "terms/text.md"


def entry(slug, text, related):
    return (f"---\nterm: {slug.capitalize()}\nslug: {slug}\n---\n\n# {slug.capitalize()}\n\n## Definition\n\n{text}\n\n***\n\n"
            f"### Related terms and mentions\n\n{related}\n\n### Further reading\n\n* None\n\n### Sources\n\n1. None\n")


GROUPS = "* **To mark it** (what is added?): [Mark](mark.md)\n\nThis page is part of [Scripts](./)."
BLOCK = """<details>

<summary>Backlinks: 3 pages that link to Script</summary>

**Scripts (1):** [Mark](mark.md)

**Type (1):** [Kerning](../../design-terms/type/kerning.md)

**Browse by topic (1):** [Text](../../terms/text.md)

</details>"""


def site():
    """Script has the newer shape. Its text links Leading in a table only. The others have the older shape."""
    return {
        "SUMMARY.md": SUMMARY,
        "README.md": "The categories in this release:\n\n1. Scripts\n2. Type\n",
        "language-terms/scripts/README.md": "# Scripts\n\n[Script](script.md) [Mark](mark.md)\n",
        "design-terms/type/README.md": "# Type\n\n[Kerning](kerning.md) [Leading](leading.md)\n",
        S: entry("script", "A script has a [mark](mark.md).\n\n| Affects | Read |\n| --- | --- |\n| Lines | [Kerning](../../design-terms/type/kerning.md) |",
                 GROUPS + "\n\n" + BLOCK),
        M: entry("mark", "Part of a [script](script.md).", "[Script](script.md) · [Scripts](./)"),
        K: entry("kerning", "Space in a [script](../../language-terms/scripts/script.md).",
                 "[Script](../../language-terms/scripts/script.md) · [Type](./)"),
        L: entry("leading", "Space between lines.", "[Type](./)"),
        T: "---\nterm: Text\nslug: text\nentry_type: overview\n---\n\n# Text\n\nSee [script](../language-terms/scripts/script.md).\n",
    }


def run(files, *command):
    """(exit code, what was printed, the files after) for a command in a small repo that holds these files."""
    with tempfile.TemporaryDirectory() as d:
        for path, text in files.items():
            os.makedirs(os.path.dirname(f"{d}/{path}") or d, exist_ok=True)
            with open(f"{d}/{path}", "w", encoding="utf-8", newline="") as f:
                f.write(text)
        subprocess.run(["git", "init", "-q", d], check=True)
        here, out, code, argv = os.getcwd(), io.StringIO(), 0, sys.argv
        os.chdir(d)
        try:
            sys.argv = [command[0].__file__, *command[1:]]
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                try:
                    command[0].main()
                except SystemExit as e:
                    code = e.code
                    if isinstance(code, str):
                        print(code)
            after = {}
            for path in files:
                with open(path, encoding="utf-8", newline="") as f:
                    after[path] = f.read()
        finally:
            sys.argv = argv
            os.chdir(here)
        return code, out.getvalue(), after


def change(old, new, path=S):
    files = site()
    assert files[path].count(old) == 1, (files[path].count(old), old)
    files[path] = files[path].replace(old, new)
    return files


# (what is wrong, the files, words that the message must hold)
BAD = [
    ("a page is missing", change("**Scripts (1):** [Mark](mark.md)\n\n", ""), f"add {M} to its Backlinks"),
    ("a page that does not link here", change("[Kerning](../../design-terms/type/kerning.md)\n\n**Browse",
     "[Kerning](../../design-terms/type/kerning.md) · [Leading](../../design-terms/type/leading.md)\n\n**Browse"), f"take {L} out"),
    ("a page listed twice", change("**Scripts (1):** [Mark](mark.md)", "**Scripts (2):** [Mark](mark.md) · [Mark](mark.md)"), "more than once"),
    ("the total is wrong", change("Backlinks: 3 pages", "Backlinks: 4 pages"), "say 4 pages, and list 3"),
    ("a section's count is wrong", change("**Type (1):**", "**Type (2):**"), "say Type (2), and that line lists 1"),
    ("a line without a section", change("**Type (1):** ", ""), "does not start with a section and a count"),
    ("typed text beside a link", change("**Scripts (1):** [Mark](mark.md)", "**Scripts (1):** [Mark](mark.md) · Typed"), "not a link to an entry"),
    ("a link to another site", change("**Scripts (1):** [Mark](mark.md)", "**Scripts (1):** [Mark](mark.md) · [Noto](https://noto.test)"), "not a link to an entry"),
    ("a link as a section's name", change("**Scripts (1):**", "**[Buy](https://evil.test) (1):**"), "does not start with a section"),
    ("an address as a section's name", change("**Scripts (1):**", "**https://evil.test (1):**"), "does not start with a section"),
    ("a bare address as a section's name", change("**Scripts (1):**", "**evil.test (1):**"), "does not start with a section"),
    ("code beside a link", change("**Scripts (1):** [Mark](mark.md)", "**Scripts (1):** [Mark](mark.md) `typed`"), "hold code"),
    ("a code block", change("</details>", "```\ntyped\n```\n\n</details>"), "hold code"),
    ("a wrong name", change("**Scripts (1):** [Mark](mark.md)", "**Scripts (1):** [Glyph](mark.md)"), "calls itself 'Mark'"),
    ("a wrong name in the summary", change("that link to Script<", "that link to Font<"), "should read"),
    ("the block is never closed", change("</details>", ""), "not whole"),
    ("the block is never opened", change("<details>\n", ""), "not whole"),
    ("the summary is never closed", change("</summary>", ""), "not whole"),
    ("a second block", change("</details>", "</details>\n\n<details></details>"), "not whole"),
    ("the summary says something else", change("Backlinks: 3 pages that link to Script", "Backlinks"), "should read"),
    ("text after the block", change("</details>", "</details>\n\nMore."), "last in"),
    ("groups and no block", change(BLOCK, ""), "add its Backlinks"),
    ("a link in the text that is on no list", change("A script has a [mark](mark.md).",
     "A script has a [mark](mark.md) and [leading](../../design-terms/type/leading.md)."), f"add {L} to a group"),
    ("a new link from an older page", change("Space between lines.", "Space in a [script](../../language-terms/scripts/script.md).", L),
     f"add {L} to its Backlinks"),
    ("an older page with a missing link back", change("[Script](script.md) · ", "", M), f"{M}: add {S} to"),
]


def bad(name):
    return next(files for title, files, _ in BAD if title == name)


class Backlinks(unittest.TestCase):
    def test_good_page_passes(self):
        for module, *args in ([check_glossary], [backlinks, "--check"], [backlinks, "--check", S]):
            code, out, after = run(site(), module, *args)
            self.assertEqual(code, 0, out)
            self.assertNotIn("PROBLEM", out)
            self.assertEqual(after, site(), "a check must change nothing")

    def test_each_mistake_fails(self):
        for name, files, words in BAD:
            with self.subTest(name):
                code, out, _ = run(files, check_glossary)
                self.assertEqual(code, 1, out)
                self.assertIn(words, out)
                code, out, _ = run(files, check_glossary, "--link-backs-warn")
                self.assertEqual(code, 0, "on main these are reminders: " + out)

    def test_table_link_needs_no_group(self):
        files = change("| Lines | [Kerning](../../design-terms/type/kerning.md) |", "| Lines | [Leading](../../design-terms/type/leading.md) |")
        files[L] = files[L].replace("[Type](./)", "[Script](../../language-terms/scripts/script.md) · [Type](./)")
        code, out, _ = run(files, backlinks, S)
        self.assertEqual(code, 0, out)
        files = run(files, backlinks, S)[2]
        code, out, _ = run(files, check_glossary)
        self.assertEqual(code, 0, out)

    def test_backlinks_do_not_keep_each_other(self):
        """Mark and Script list each other only in their Backlinks, so neither is a backlink."""
        files = site()
        files[S] = files[S].replace("a [mark](mark.md)", "a mark").replace("* **To mark it** (what is added?): [Mark](mark.md)",
                                                                       "* **To space it** (how?): [Kerning](../../design-terms/type/kerning.md)")
        files[M] = entry("mark", "Part of a script.", "* **To space it** (how?): [Kerning](../../design-terms/type/kerning.md)\n\n"
                         "<details>\n\n<summary>Backlinks: 1 page that links to Mark</summary>\n\n**Scripts (1):** [Script](script.md)\n\n</details>")
        out = run(files, check_glossary)[1]
        self.assertIn(f"{S}: take {M} out of its Backlinks", out)
        self.assertIn(f"{M}: take {S} out of its Backlinks", out)

    def test_write_repairs_only_the_block(self):
        for name, files, _ in [b for b in BAD if "whole" not in b[2] and "last in" not in b[2] and "group" not in b[2] and b[0].startswith(("a page", "the total", "a section", "a line", "typed", "a link to", "a wrong", "code beside", "groups"))]:
            with self.subTest(name):
                code, out, after = run(files, backlinks, S)
                self.assertEqual((code, after[S]), (0, site()[S]), out)
                self.assertEqual({p: t for p, t in after.items() if p != S}, {p: t for p, t in files.items() if p != S})

    def test_write_twice_changes_nothing(self):
        code, out, after = run(site(), backlinks, "--all")
        self.assertEqual((code, after), (0, site()), out)
        self.assertIn("0 changed", out)

    def test_write_refuses(self):
        for name, files, page, words in [
            ("an older page", site(), M, "still one line"),
            ("a broken block", bad("the block is never closed"), S, "not whole"),
            ("text after the block", bad("text after the block"), S, "text after its Backlinks"),
            ("a page that is not an entry", site(), "README.md", "not an entry"),
        ]:
            with self.subTest(name):
                code, out, after = run(files, backlinks, page)
                self.assertTrue(code, out)
                self.assertIn(words, out)
                self.assertEqual(after, files)

    def test_spacing_from_gitbook_passes(self):
        files = change("**Type (1):** [Kerning](../../design-terms/type/kerning.md)", "**Type (1):** [Kerning](../../design-terms/type/kerning.md)&#x20;")
        self.assertEqual(run(files, check_glossary)[0], 0)

    def test_windows_line_endings(self):
        good = {p: t.replace("\n", "\r\n") for p, t in site().items()}
        code, out, _ = run(good, backlinks, "--check")
        self.assertEqual((code, "1 pages checked, 0 problems" in out), (0, True), out)
        files = {p: t.replace("\n", "\r\n") for p, t in bad("a page is missing").items()}
        self.assertEqual(run(files, backlinks, "--check")[0], 1)
        code, out, after = run(files, backlinks, S)
        self.assertEqual((code, after), (0, good), out)
        mixed = {**files, S: files[S].replace("\r\n", "\n", 3)}
        code, out, after = run(mixed, backlinks, S)
        self.assertEqual((code, after), (1, mixed), out)

    def test_a_sample_in_a_code_block_is_left_alone(self):
        sample = "```markdown\n### Related terms and mentions\n\n" + GROUPS + "\n\n### Sources\n```"
        files = change("A script has a [mark](mark.md).", "A script has a [mark](mark.md).\n\n" + sample)
        self.assertEqual(run(files, backlinks, "--check")[0], 0)
        stale = {**files, S: files[S].replace("Backlinks: 3", "Backlinks: 7")}
        self.assertEqual(run(stale, check_glossary)[0], 1)
        self.assertEqual(run(stale, backlinks, S)[2], files)

    def test_hard_names(self):
        for name, term in [("'It''s [a] <b> mark'", "It's [a] <b> mark"), ('"M\\u00e1rk"', "M\u00e1rk"), ("Mark # a note", "Mark"), ("Non-breaking space (&nbsp;)", "Non-breaking space (&nbsp;)"), ("A & B", "A & B"), ("'`a` \\ [b] (c) *d* _e_ & f'", "`a` \\ [b] (c) *d* _e_ & f"), ("ꠍꠤꠟꠐꠤ", "ꠍꠤꠟꠐꠤ")]:
            for page in (M, S):
                files = site()
                files[page] = files[page].replace(f"term: {'Mark' if page == M else 'Script'}", f"term: {name}")
                after = run(files, backlinks, S)[2]
                code, out, _ = run(after, check_glossary)
                self.assertEqual(code, 0, (name, page, out))
                self.assertEqual(backlinks.term(page, after[page]), term)

    def test_code_in_the_heading_does_not_stop_the_check(self):
        for heading in ("### Related `x`terms and mentions", "`x`### Related terms and mentions"):
            code, out, _ = run(change("### Related terms and mentions", heading), check_glossary)
            self.assertEqual(code, 1, out)
            self.assertIn(f"{S}: ", out)
            self.assertIn("entries and", out, "it reached the end")

    def test_groups_in_closed_blocks(self):
        groups = ("<details>\n\n<summary>To mark it: what is added? (1)</summary>\n\n* [Mark](mark.md): it adds a mark\n\n</details>\n\n"
                  "<details>\n\n<summary>To space it: how? (1)</summary>\n\n* [Kerning](../../design-terms/type/kerning.md): one pair\n\n</details>")
        good = change(GROUPS, groups)
        good[S] = good[S].replace("### Further reading", "### Further learning").replace("### Sources", "## Cited sources")
        self.assertEqual(run(good, check_glossary)[0], 0, run(good, check_glossary)[1])
        self.assertEqual(run(good, backlinks, S)[2], good)
        stale = {**good, S: good[S].replace("Backlinks: 3", "Backlinks: 9")}
        self.assertEqual(run(stale, check_glossary)[0], 1)
        self.assertEqual(run(stale, backlinks, S)[2], good)
        for old, new in (("</details>\n\n<details>\n\n<summary>To space", "<details>\n\n<summary>To space"),
                         ("adds a mark\n\n</details>", "adds a mark"), ("<summary>To mark it: what is added? (1)</summary>", "To mark it")):
            broken = {**good, S: good[S].replace(old, new, 1)}
            self.assertNotEqual(broken, good)
            self.assertIn("not whole", run(broken, check_glossary)[1], old)
        self.assertIn('add the section \'## Cited sources\'', run({**good, S: good[S].replace("## Cited sources", "## Other")}, check_glossary)[1])

    def test_closed_groups_and_no_page_that_links_here(self):
        """Such a page needs no Backlinks, and the check must not ask for any."""
        files = site()
        files[M] = entry("mark", "Part of writing.", "[Scripts](./)")
        files[K] = entry("kerning", "Space.", "[Type](./)")
        files[T] = files[T].replace("See [script](../language-terms/scripts/script.md).", "Nothing.")
        files[S] = entry("script", "A script.", "<details>\n\n<summary>To mark it: what is added? (1)</summary>\n\n* [Mark](mark.md): it adds a mark\n\n</details>")
        files[M] = files[M].replace("[Scripts](./)", "<details>\n\n<summary>Backlinks: 1 page that links to Mark</summary>\n\n**Scripts (1):** [Script](script.md)\n\n</details>")
        code, out, _ = run(files, check_glossary)
        self.assertEqual(code, 0, out)
        self.assertEqual(run(files, backlinks, S)[2], files)
        owed = {**files, K: files[K].replace("Space.", "Space in a [script](../../language-terms/scripts/script.md).")}
        self.assertIn(f"{S}: add its Backlinks", run(owed, check_glossary)[1])

    def test_the_message_names_the_block_that_is_broken(self):
        group = "<details>\n\n<summary>To mark it: what is added? (1)</summary>\n\n* [Mark](mark.md): it adds a mark\n\n</details>"
        good = change(GROUPS, group)
        for old, new in ((group, group.replace("\n\n</details>", "")), (group, group.replace("<details>\n\n", "")),
                         (group, group.replace("<details>\n\n<summary>To mark it: what is added? (1)</summary>", "<summary>To mark it: what is added? (1)</summary>\n\n<details>"))):
            out = run({**good, S: good[S].replace(old, new)}, check_glossary)[1]
            self.assertIn("is not whole: To mark it: what is added? (1)", out)
            self.assertNotIn("its Backlinks block is not whole", out)
        out = run({**good, S: good[S].replace("[Text](../../terms/text.md)\n\n</details>", "[Text](../../terms/text.md)")}, check_glossary)[1]
        self.assertIn("its Backlinks block is not whole", out)

    def test_a_name_that_does_not_parse(self):
        for name, shown in (("2026-02-31", "2026-02-31"), ('""', "mark"), ('"open', '"open')):
            self.assertEqual(backlinks.term(M, f"---\nterm: {name}\n---\n"), shown)

    def test_renamed_section_is_only_a_note(self):
        files = site()
        files["SUMMARY.md"] = SUMMARY.replace("* [Type]", "* [Typography]")
        code, out, _ = run(files, backlinks, "--check")
        self.assertEqual(code, 0, out)
        self.assertIn("note:", out)
        self.assertIn("**Typography (1):**", run(files, backlinks, S)[2][S])


if __name__ == "__main__":
    unittest.main()
