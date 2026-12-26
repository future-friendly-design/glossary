#!/usr/bin/env python3
"""Tests for check_records.py. Run: python3 scripts/test_check_records.py"""
import os
import sys
import tempfile

import check_records as c

GOOD = "# 0001. A thing\n\n**Status:** Accepted\n**Last updated:** 2026-12-25\n\n### Documented in:\n`kept.md`; [two](0002-two.md).\n"
TWO = "# 0002. Two\n\n**Status:** Accepted\n**Last updated:** 2026-12-25\n\nSee [one](0001-one.md).\n\n### Documented in:\nThis record.\n"
INDEX = "- [0001. A thing](0001-one.md)\n- [0002. Two](0002-two.md)\n"


def problems(one=GOOD, two=TWO, index=INDEX, extra=None):
    with tempfile.TemporaryDirectory() as d:
        os.mkdir(f"{d}/adr-decisions")
        files = {"kept.md": "", "adr-decisions/README.md": index, "adr-decisions/0001-one.md": one, "adr-decisions/0002-two.md": two}
        for path, text in {**files, **(extra or {})}.items():
            with open(f"{d}/{path}", "w", encoding="utf-8") as f:
                f.write(text)
        return "\n".join(c.check_folder(d)[0])


def desc(body):
    return "\n".join(c.check_description(body, {"0024"}))


def review(body, added=(), changed=()):
    return "\n".join(c.check_review(body, list(added), list(changed)))


def entries():
    """changed_entries() in a small repo with one new entry, one edited, one only moved, and pages that are not entries."""
    entry, here = "---\nterm: X\nstatus: drafted\n---\n\n# X\n" + "text\n" * 20, os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            def commit(files):
                for path, text in files.items():
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(text)
                c.git("add", "-A")
                done = c.git("-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", "commit", "-qm", "x")
                assert done.returncode == 0, done.stderr
            c.git("init", "-q")
            commit({"edited.md": entry, "old.md": entry + "moved\n", "notes.md": "# Notes\n"})
            os.rename("old.md", "moved.md")
            commit({"edited.md": entry + "more\n", "new.md": entry + "new\n" * 30, "notes.md": "# More\n", "README.md": entry})
            return c.changed_entries("HEAD^1")
        finally:
            os.chdir(here)


FOUND, EXPECTED = entries(), (["new.md"], ["edited.md"])
CASES = [  # what is tested, the result, words expected in it ("" means no problem)
    ("two good records", problems(), ""),
    ("not in the list", problems(index="- [0002. Two](0002-two.md)\n"), "list \"- [0001. A thing]"),
    ("listed under an old title", problems(index=INDEX.replace("A thing", "Old")), "list \"- [0001. A thing]"),
    ("number used twice", problems(extra={"adr-decisions/0002-again.md": TWO}), "already used"),
    ("heading has another number", problems(one=GOOD.replace("# 0001", "# 0003")), "start it with the heading"),
    ("no such status", problems(one=GOOD.replace("Accepted", "Done")), "give it a status"),
    ("impossible date", problems(one=GOOD.replace("12-25", "02-30")), "\"Last updated\" date"),
    ("names a file that is gone", problems(one=GOOD.replace("kept.md", "gone.md")), "gone.md, which does not exist"),
    ("no Documented in", problems(one=GOOD.replace("### Documented in:", "")), "add a \"### Documented in:\""),
    ("superseded, linked both ways", problems(one=GOOD.replace("Accepted", "Superseded by [0002](0002-two.md)").replace("kept", "gone")), ""),
    ("superseded by itself", problems(one=GOOD.replace("Accepted", "Superseded by [0001](0001-one.md)")), "link the record that supersedes it"),
    ("named in plain words", problems(one=GOOD.replace("`kept.md`", "GONE.md (\"Title\")")), "GONE.md, which does not exist"),
    ("nothing under Documented in", problems(one=GOOD.split("`kept")[0]), "add a \"### Documented in:\""),
    ("date without hyphens", problems(one=GOOD.replace("2026-12-25", "20261225")), "\"Last updated\" date"),
    ("superseded with no link", problems(one=GOOD.replace("Accepted", "Superseded")), "link the record that supersedes it"),
    ("superseded, no link back", problems(one=GOOD.replace("Accepted", "Superseded by [0002](0002-two.md)"), two=TWO.replace("0001-one.md", "x")), "link back"),
    ("both lines", "\n".join(c.check_description("Text\r\n\r\nDecisions: 0024, 0009\r\nFollow-ups: in Linear\r\n", {"0009", "0024"})), ""),
    ("both none, in bold", "\n".join(c.check_description("**Decisions:** none\n**Follow-ups:** none", set())), ""),
    ("empty description", "\n".join(c.check_description("", set())), "\"Decisions:\""),
    ("no follow-ups", "\n".join(c.check_description("Decisions: none", set())), "\"Follow-ups:\""),
    ("empty value", "\n".join(c.check_description("Decisions:\nFollow-ups: none", set())), "\"Decisions:\""),
    ("unknown record", "\n".join(c.check_description("Decisions: 0099\nFollow-ups: #12", {"0024"})), "no such record"),
    ("not in Linear yet", desc("Decisions: none\nFollow-ups: not in Linear yet"), "should say only"),
    ("none in Linear yet", desc("Decisions: none\nFollow-ups: none in Linear yet, must add"), "should say only"),
    ("Linear and an issue", desc("Decisions: none\nFollow-ups: in Linear, #12"), ""),
    ("colon after the bold", desc("**Decisions**: 0024\n**Follow-ups**: in Linear."), ""),
    ("backticks and a list", desc("1. Decisions: `none`\n2. Follow-ups: `none`"), ""),
    ("a year is not a record", desc("Decisions: 0024 (accepted 2026-12-25)\nFollow-ups: none"), ""),
    ("only in a comment", desc("<!-- Decisions: none\nFollow-ups: none -->"), "\"Decisions:\""),
    ("an example above the real lines", desc("```\nDecisions: 0099\n```\nDecisions: 0024\nFollow-ups: none"), ""),
    ("vague follow-ups", "\n".join(c.check_description("Decisions: none\nFollow-ups: later", set())), "should say only"),
    ("new entry, on the list", review("Maintainer review: in Linear", added=["a.md"]), ""),
    ("new entry, no line", review("Decisions: none", added=["a.md"]), "this adds a.md"),
    ("new entry, none", review("Maintainer review: none", added=["a.md"], changed=["b.md"]), "this adds a.md"),
    ("changed entry, none", review("**Maintainer review:** none", changed=["b.md"]), ""),
    ("changed entry, no line", review("", changed=["b.md"]), "\"Maintainer review:\""),
    ("changed entry, vague", review("Maintainer review: later", changed=["b.md"]), "\"Maintainer review:\""),
    ("no entry touched", review(""), ""),
    ("which files count as entries", "" if FOUND == EXPECTED else f"found {FOUND}", ""),
    ("a named file changed", "\n".join(c.outdated_notes({"a/0001.md": {"x.py"}}, {"x.py"})), "a/0001.md"),
    ("changed together", "\n".join(c.outdated_notes({"a/0001.md": {"x.py"}}, {"x.py", "a/0001.md"})), ""),
]
bad = [(name, want, got) for name, got, want in CASES if (got != "" if want == "" else want not in got)]
for name, want, got in bad:
    print(f"FAILED {name}: expected {want or 'no problem'!r}, got {got!r}")
print(f"{len(CASES)} cases, {len(bad)} failed")
sys.exit(bool(bad))
