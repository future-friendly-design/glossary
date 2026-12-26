#!/usr/bin/env python3
"""Read and check the part of an entry below the ***: the References, in the layout of adr-decisions/0037.

Run from the repo root:

    python3 scripts/references.py             check every page that has the layout, and change nothing
    python3 scripts/references.py PAGE ...    check these pages, and change nothing

scripts/check_glossary.py runs the same check, without the reminders. A page has the layout when it has the heading "## References".
What each part holds is in maintainer-docs/entry-templates/every-page.md. In short, in this order:

    ***
    ## References
    **Parent:** [Name](path.md)                        only when the page has `child_of`, and the same term
    **Also called:** and a list                        only when there is another name; each line links who uses it
    ### Related terms and mentions
    <details> <summary>Goal: question? (2)</summary>   one closed block for each group of terms
    * [Name](path.md): the reason                      A to Z by the name shown, ignoring capitals
    </details>
    the Backlinks block                                scripts/backlinks.py writes and checks it
    ### Further learning
    ## Cited sources

What it cannot see: whether a reason is true, and whether a goal fits its terms. Somebody has to read the pages for that.
"""
import argparse
import posixpath
import re
import sys

import backlinks
from pages import links_in, printable, without_code

PARTS = ("## References", "### Related terms and mentions", "### Further learning", "## Cited sources")
OLDER = {"### Also called": "**Also called:**, a line under ## References", "### Further reading": "### Further learning",
         "### Sources": "## Cited sources"}
HEADING = re.compile(r"^(#{1,6} .+?)(?:[ \t]|&#x20;|<a\b.*?</a>)*$", re.M)
HAS_IT = re.compile(r"^## References(?:[ \t]|&#x20;|<a\b.*?</a>)*$", re.M)
GROUP = re.compile(r"<details\b[^>]*>\s*<summary>\s*(.*?)\s*</summary>(.*?)</details>", re.S | re.I)
LABEL = re.compile(r"(.+?): (.+\?) \((\d+)\)", re.S)
ITEM = re.compile(r"[*+-][ \t]+\[((?:\\.|[^\]\\])+)\]\(([^()\s]+)\)(.*)")
PARENT = re.compile(r"^\*\*Parent:\*\*(.*)$", re.M)
ALSO = re.compile(r"^\*\*Also called:\*\*(.*)$", re.M)


def has_layout(text):
    return bool(HAS_IT.search(without_code(text)))


def clean(text):
    return text.replace("&#x20;", " ")


def split(text):
    """(the teaching text, the part under ## References, the part under Related terms) of a page with the layout."""
    body = re.sub(r"\A---\n.*?\n---(?:\n|\Z)", "", text, count=1, flags=re.S)
    body = clean(re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", "", body, flags=re.S | re.M))
    start = HAS_IT.search(body)
    above, below = body[:start.start()], body[start.end():]
    related = re.search(r"^### Related terms and mentions[ \t]*(?:<a\b.*?</a>)?[ \t]*$", below, re.M)
    top = below[:related.start()] if related else re.split(r"^#{2,6} ", below, maxsplit=1, flags=re.M)[0]
    rest = re.split(r"^#{1,6} ", below[related.end():], maxsplit=1, flags=re.M)[0] if related else ""
    return above, top, rest


def target(page, link):
    """The path a link leads to, from the repo root, or None for a link to another site."""
    return next((path for _, path in links_in(page, f"[x]({link})")), None)


def groups(page, text):
    """[(goal, question, count, [(name, path, reason)], [lines that are not a term])] for each group. Not the Backlinks."""
    found = []
    for label, body in GROUP.findall(split(text)[2]):
        if label.startswith("Backlinks"):
            continue
        m = LABEL.fullmatch(" ".join(label.split()))
        items, odd = [], []
        for line in filter(None, (line.strip() for line in body.splitlines())):
            item = ITEM.fullmatch(line)
            if item:
                items.append((backlinks.plain(item[1]), target(page, item[2]), item[3]))
            else:
                odd.append(line)
        found.append((*(m.groups() if m else (" ".join(label.split()), None, None)), items, odd))
    return found


def short(line):
    return line if len(line) < 60 else line[:57] + "..."


def problems(page, data, entries, paths):
    """(what is wrong, what is worth a look) for a page with the layout.

    `data` is its frontmatter, `entries` {path: text} for every entry, and `paths` {slug: path}."""
    text = entries[page]
    fails, notes = [], []
    above, top, related = split(text)
    headings = HEADING.findall(without_code(text))

    for old, new in OLDER.items():
        if old in headings:
            fails.append(f"{page}: it has \"## References\", so \"{old}\" becomes \"{new}\"")
    if [h for h in headings if h in PARTS] != list(PARTS):
        fails.append(f"{page}: below the *** it needs these headings once each, in this order: {', '.join(PARTS)}")
    if not re.search(r"^\*\*\*[ \t]*\s*\Z", above, re.M):
        fails.append(f"{page}: put the *** straight before \"## References\"")
    elif len(re.findall(r"^\*\*\*[ \t]*$", above, re.M)) > 1:
        fails.append(f"{page}: it has more than one ***. Keep the one before \"## References\"")

    # Parent
    parent = data.get("child_of")
    parent = paths.get(parent) if isinstance(parent, str) else None  # check_glossary.py reports a parent with no entry
    lines = PARENT.findall(top)
    shown = [target(page, link) for line in lines for _, link in backlinks.LINK.findall(line)]
    if parent and (len(lines) != 1 or shown != [parent] or not re.fullmatch(r"\s*\[(?:\\.|[^\]\\])+\]\([^()\s]+\)\s*", lines[0])):
        name = backlinks.term(parent, entries[parent])
        fails.append(f"{page}: its `child_of` is {data['child_of']!r}, so the first line under \"## References\" should read "
                     f"**Parent:** [{name}]({posixpath.relpath(parent, posixpath.dirname(page))})")
    elif parent and backlinks.plain(backlinks.LINK.search(lines[0])[1]) != backlinks.term(parent, entries[parent]):
        fails.append(f"{page}: its Parent line should call the page {backlinks.term(parent, entries[parent])!r}, as it calls itself")
    elif lines and not data.get("child_of"):
        fails.append(f"{page}: it shows a Parent and has no `child_of`. Add the field, or take the line out")

    # Also called
    also = ALSO.search(top)
    names = [line.strip() for line in top[also.end():].splitlines() if line.strip()] if also else []
    if also and lines and top.index("**Parent:**") > also.start():
        fails.append(f"{page}: put **Parent:** before **Also called:**")
        names = [n for n in names if not n.startswith("**Parent:**")]
    if also and (also[1].strip() or not names):
        fails.append(f"{page}: under **Also called:**, write a list with one line for each name")
    for line in names:
        if not re.match(r"[*+-][ \t]+\S", line):
            fails.append(f"{page}: a line under **Also called:** is not in its list: {short(line)}")
        elif not re.search(r"\]\(https?://", line):
            fails.append(f"{page}: under **Also called:**, link a page of somebody who uses the name: {short(line)}")
    before = top[:also.start()] if also else top
    for line in PARENT.sub("", before).splitlines():
        if line.strip():
            fails.append(f"{page}: under \"## References\" there is a line that is not the Parent or a name: {short(line.strip())}")

    # The groups. backlinks.py says so when a block is not whole, and then nothing here can be read
    if backlinks.broken(related):
        return fails, notes
    if GROUP.sub("", related).strip():
        outside = next(line.strip() for line in GROUP.sub("", related).splitlines() if line.strip())
        fails.append(f"{page}: in \"Related terms and mentions\", every term goes in a closed group. This is outside one: {short(outside)}")
    found, home = groups(page, text), {}
    if not found:
        fails.append(f"{page}: \"Related terms and mentions\" has no group of terms")
    for goal, question, count, items, odd in found:
        if question is None:
            fails.append(f"{page}: a group's label should be a goal, its question and a count, as in "
                         f"\"To choose a font: will it fit? (3)\", and it is: {short(goal)}")
        elif int(count) != len(items):
            fails.append(f"{page}: the group \"{goal}\" says ({count}), and it has {len(items)} terms")
        for line in odd:
            fails.append(f"{page}: in the group \"{goal}\", a line is not \"* [Term](path.md): reason\": {short(line)}")
        for name, path, reason in items:
            if path not in entries or path == page:
                fails.append(f"{page}: in the group \"{goal}\", {name} does not link to another entry")
                continue
            if name != backlinks.term(path, entries[path]):
                fails.append(f"{page}: in the group \"{goal}\", {name!r} should be {backlinks.term(path, entries[path])!r}, as that page calls itself")
            if not re.match(r": +\w", re.sub(r"[`*_\"“‘'(\[]", "", reason)):
                fails.append(f"{page}: in the group \"{goal}\", {name} needs a short reason after a colon")
            if path in home:
                fails.append(f"{page}: {name} is in two groups, \"{home[path]}\" and \"{goal}\". Keep the one that fits best")
            home[path] = goal
        order = [name for name, _, _ in items]
        right = sorted(order, key=str.casefold)
        if [n.casefold() for n in order] != [n.casefold() for n in right]:
            fails.append(f"{page}: put the group \"{goal}\" in A to Z order: {', '.join(right)}")

    # What the text links. A term that is only in the Backlinks may be named just to say what this page is not about
    linked = {path for _, path in links_in(page, without_code(above + top))} & entries.keys() - {page, parent} - home.keys()
    span = backlinks.block_span(text)
    in_backlinks = {path for _, path in links_in(page, text[slice(*span)])} if span else set()
    for path in sorted(linked):
        name = backlinks.term(path, entries[path])
        if path in in_backlinks:
            notes.append(f"{page}: its text links {name}, which is in no group. Add it with a reason, unless the page names it only "
                         "to say that it means something else")
        else:
            fails.append(f"{page}: add {path} to a group in its own \"Related terms and mentions\", because its text links there")
    return fails, notes


def main():
    parser = argparse.ArgumentParser(description="Check the References part of glossary pages that have the layout.")
    parser.add_argument("pages", nargs="*", metavar="PAGE")
    args = parser.parse_args()
    from check_glossary import frontmatter  # it imports this file, so not at the top
    entries = backlinks.load()[0].text
    paths = {posixpath.basename(p)[:-3]: p for p in entries}
    pages = [posixpath.normpath(p) for p in args.pages] or [p for p in entries if has_layout(entries[p])]
    fails, notes = [], []
    for p in pages:
        if p not in entries:
            sys.exit(f"not an entry: {printable(p)}. Give its path from the repo root")
        if not has_layout(entries[p]):
            fails.append(f"{p}: it does not have the layout yet, because it has no heading \"## References\"")
            continue
        more, look = problems(p, frontmatter(entries[p])[0] or {}, entries, paths)
        fails += more
        notes += look
    for line in notes:
        print("reminder:", printable(line))
    for line in fails:
        print("PROBLEM:", printable(line))
    print(f"{len(pages)} pages checked, {len(fails)} problems, {len(notes)} reminders")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
