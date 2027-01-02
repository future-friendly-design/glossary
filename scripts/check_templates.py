#!/usr/bin/env python3
"""Remind us when a page and its template differ, or a page has wording we avoid. It never fails, so nobody gets an email about it.

Run from the repo root:

    python3 scripts/check_templates.py                    every entry
    python3 scripts/check_templates.py --compare COMMIT   only the entries changed since COMMIT (GitHub does this)

It reads the table "Headings, in order" in each file of maintainer-docs/entry-templates/, so the templates are
the only list of sections there is. In that table, a heading is in backticks, "Every one" marks a section
that every page needs, {Script} stands for a name, and "..." stands for any ending.

It prints a reminder when a page has a section that its template does not list, or lacks one that every page needs.
It does not look at the order, or at the smaller #### headings. scripts/references.py checks the part below the ***.

The wording is in scripts/words-to-avoid.txt. There, code and the quotes under Cited sources are left out.

It also lists the inline code that holds a letter of another script, or a Latin letter with a mark, because what a
reader is meant to see is plain text. It cannot judge English words. Strings that look like code are left out.

And it lists three things that GitBook can draw wrongly, on landing pages too: a table cell that starts with a right-to-left
letter and also holds English, a list of Arabic or Hebrew items that is drawn in the wrong order, and a numbered step that is
drawn as part of the text before it. See scripts/display.py.
"""
import argparse
import os
import posixpath
import re
import subprocess
import unicodedata

from display import english_in_cells, lost_steps, swapped_items, text_blocks, without_frontmatter
from pages import list_files, printable, without_code

FOLDER = "maintainer-docs/entry-templates"
WORDS = "scripts/words-to-avoid.txt"
OWN_SUBJECTS = ("design-terms/design-tokens", "design-terms/design-systems", "design-terms/systems-thinking", "design-terms")


def kind(path, text):
    """The template for a page, or None for one that has no list of headings to compare with."""
    top = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    top = top[1] if top else ""
    if re.search(r"^entry_type:", top, re.M) or re.search(r"^summary: *[\"']?Entry in progress\b", top, re.M):
        return None  # a topic page, a pointer or a placeholder
    folder = posixpath.dirname(path)
    if folder == "design-terms/typography":
        return "typography-term"
    if folder == "language-terms/linguistics":
        return "linguistics-term"
    if folder in OWN_SUBJECTS:
        return "own-subject"
    if folder == "language-terms/writing-systems-and-scripts":
        if re.search(r"^### .+ (?:profile|rules and digital use considerations)\b", text, re.M):
            return "one-script"
        if re.search(r"^### (?:What unites the members|Members)\b", text, re.M):
            return "family-of-scripts"
    return "standard-term"


def read_template(text):
    """[(pattern, the heading as written, whether every page needs it)] from the table of headings."""
    section = re.search(r"^## Headings, in order\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    found = []
    for line in section[1].splitlines() if section else []:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 2:
            continue
        headings = [h for h in re.findall(r"`([^`]+)`", cells[0]) if h.startswith("#")]
        every = cells[1].startswith("Every one") and len(headings) == 1
        for h in headings:
            pattern = re.sub(r"\\\{.*?\\\}", ".+", re.escape(h)).replace(r"\.\.\.", ".+")
            found.append((re.compile(pattern + r"\Z"), h, every))
    return found


def headings(text):
    """The ## and ### headings of a page, without what GitBook can leave after one."""
    found = re.findall(r"^(#{2,3} .+)$", without_code(text), re.M)
    return [re.sub(r"&#x20;|<a\b.*?</a>", "", h).strip() for h in found]


def differences(page_headings, template):
    extra = [h for h in page_headings if not any(p.match(h) for p, _, _ in template)]
    missing = [name for p, name, every in template if every and not any(p.match(h) for h in page_headings)]
    return extra, missing


def reminders(texts, templates):
    for path, text in sorted(texts.items()):
        name = kind(path, text)
        if name is None:
            continue
        if not templates.get(name):
            yield f"{FOLDER}/{name}.md has no table \"Headings, in order\" to compare {path} with"
            continue
        extra, missing = differences(headings(text), templates[name])
        for h in extra:
            yield f"{path} has the section \"{h}\", which {FOLDER}/{name}.md does not list. Rename it, or update the template"
        for h in missing:
            yield f"{path} has no \"{h}\", which {FOLDER}/{name}.md says every page has"


def read_words(text):
    """A pattern for each phrase in the list."""
    phrases = [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]
    return [re.compile(r"(?<!\w)" + re.escape(p).replace(r"\*", r"\w*").replace(r"\ ", r"\s+") + r"(?!\w)", re.I) for p in phrases]


def wording(texts, words):
    for path, text in sorted(texts.items()):
        body = without_frontmatter(text)
        body = without_code(re.split(r"^## Cited sources\b", body, maxsplit=1, flags=re.M)[0])
        body = re.sub(r"\]\([^)]*\)", "]", body)
        for m in sorted((m for w in words for m in w.finditer(body)), key=lambda m: m.start()):
            yield f"{path} says \"{' '.join(m[0].split())}\", which {WORDS} asks us to avoid. Leave it out, or say what happens in plain words"


# What only code has: quotes around a value, a call, a tag, an entity, an escape, an address, braces or a semicolon,
# a file ending, a custom property, or square brackets around the whole string or a list
LOOKS_LIKE_CODE = re.compile(r"""[{}<>;=\\]|&\#|://|["'] *[:,)]|["']\.|\w\(|\w\.[A-Za-z][A-Za-z0-9]{1,4}\Z|\A(?:--|[.#@:/])\w|\A\[.*\]\Z|\]\.\w""", re.S)


def is_sample(string):
    """Whether it has a letter of a script other than Latin, or a mark, and does not look like code."""
    def foreign(c):
        name = unicodedata.name(c, "")
        # A letter such as ø or ł has its stroke in its name, and no separate mark
        return unicodedata.category(c).startswith("M") or c.isalpha() and (not name.startswith("LATIN ") or " WITH " in name)
    return any(map(foreign, unicodedata.normalize("NFD", string))) and not LOOKS_LIKE_CODE.search(string)


def samples(text):
    """The strings in inline code that a reader is probably meant to see, each once. Cited sources count, because our own tests and notes are there."""
    body = without_frontmatter(text)
    found = (m[2].strip() for b in text_blocks(body) for m in re.finditer(r"(?<![`\\])(`+)(?!`)(.*?)(?<!`)\1(?!`)", b, re.S))
    return list(dict.fromkeys(s for s in found if is_sample(s)))


def samples_in_code(texts):
    for path, text in sorted(texts.items()):
        found = samples(text)
        if found:
            yield (f"{path} has {len(found)} in inline code that a reader may be meant to see: {' | '.join(found)}. "
                   f"Write a sample as plain text, and leave it when somebody types it as code; see {FOLDER}/every-page.md, \"Inline code\"")


def display(texts):
    for path, text in sorted(texts.items()):
        for cell in english_in_cells(text):
            yield (f"{path} has a table cell that starts with a right-to-left letter and also holds English: \"{cell}\". GitBook draws the "
                   "whole cell from right to left. Start it with an English word, unless the whole cell is a sample in that language")
        for items in swapped_items(text):
            yield (f"{path} has right-to-left items with no English word between them: \"{items}\". In an English sentence they are drawn in the "
                   "opposite order. Write \"and\" or \"then\" between them, unless it is one sample in that language")
        for step in lost_steps(text):
            yield f"{path} has \"{step}\" straight after a line of text. If it is a numbered step, put an empty line before it, or it is drawn as part of that text"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description="Remind us when a page and its template differ. It never fails.")
    parser.add_argument("--compare", metavar="COMMIT", help="only the entries changed since COMMIT")
    args = parser.parse_args()
    pages = {p for p in list_files() if p.split("/")[0].endswith("terms") and p.endswith(".md")}
    if args.compare:
        diff = subprocess.run(["git", "-c", "core.quotepath=off", "diff", "--name-only", args.compare], capture_output=True, text=True)
        if diff.returncode:
            print(f"reminder: git could not compare with {printable(args.compare)}, so no page was read")
            return
        pages &= set(diff.stdout.splitlines())
    landing = {p for p in pages if posixpath.basename(p) == "README.md"}  # read only for how they are drawn
    pages -= landing
    templates = {f[:-3]: read_template(read(f"{FOLDER}/{f}")) for f in (os.listdir(FOLDER) if os.path.isdir(FOLDER) else []) if f.endswith(".md")}
    texts = {p: read(p) for p in pages}
    found = list(reminders(texts, templates))
    if os.path.isfile(WORDS):
        found += wording(texts, read_words(read(WORDS)))
    found += samples_in_code(texts)
    texts |= {p: read(p) for p in landing}
    found += display(texts)
    for line in found:
        print(("::notice::" if os.environ.get("GITHUB_ACTIONS") else "reminder: ") + printable(line))
    print(f"{len(pages)} entries compared with their templates, {len(found)} reminders")


if __name__ == "__main__":
    main()
