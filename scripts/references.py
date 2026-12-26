#!/usr/bin/env python3
"""Read and check the part of an entry below the ***: the References, in the layout of adr-decisions/0037.

Run from the repo root:

    python3 scripts/references.py             check every page that has the layout, and change nothing
    python3 scripts/references.py PAGE ...    check these pages, and change nothing
    python3 scripts/references.py --terms PAGE       before you convert a page: its terms, where each one is, and where it goes
    python3 scripts/references.py --above COMMIT PAGE ...    say where the text above the *** differs from COMMIT

scripts/check_glossary.py runs the same check, without the reminders. A page has the layout when it has any heading or line
that only the layout has, so a mistyped "## References" is a problem and does not switch the check off.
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
import subprocess
import sys
import unicodedata

import backlinks
from pages import links_in, printable, without_code

PARTS = ("## References", "### Related terms and mentions", "### Further learning", "## Cited sources")
OLDER = {"### Also called": "**Also called:**, a line under ## References", "### Further reading": "### Further learning",
         "### Sources": "## Cited sources"}
START = re.compile(r"^## References(?:[ \t]|&#x20;|<a\b[^<]*</a>)*$", re.M)
HAS_IT = re.compile(r"^(?:#{1,6} (?:References|Cited sources|Further learning):?|\*\*(?:References|Cited sources|Further learning):?\*\*:?)"
                    r"(?:[ \t]|&#x20;|<a\b[^<]*</a>)*$|^\*\*(?:Parent:|Also called:)\*\*", re.M | re.I)
GROUP = re.compile(r"<details\b[^>]*>\s*<summary>\s*(.*?)\s*</summary>(.*?)</details>", re.S | re.I)
LABEL = re.compile(r"(.+?): (.+\?) \((\d+)\)", re.S)
ITEM = re.compile(r"[*+-][ \t]+\[((?:\\.|[^\]\\])+)\]\(([^()\s]+)\)(.*)")
PARENT = re.compile(r"^\*\*Parent:\*\*(.*)$", re.M)
ALSO = re.compile(r"^\*\*Also called:\*\*(.*)$", re.M)


def has_layout(text):
    return bool(HAS_IT.search(without_code(text)))


def clean(text):
    return text.replace("&#x20;", " ")


def headings(text):
    """The headings of a page, without what GitBook can leave after one."""
    return [re.sub(r"&#x20;|<a\b[^<]*</a>", "", h).strip() for h in re.findall(r"^#{1,6} .+$", without_code(text), re.M)]


def in_order(names):
    """A to Z, ignoring capitals and accents."""
    def key(name):
        return "".join(c for c in unicodedata.normalize("NFKD", name) if not unicodedata.combining(c)).casefold(), name.casefold()
    return sorted(names, key=key)


def split(text):
    """(the teaching text, the part under ## References, the part under Related terms) of a page with the layout,
    or None when it has no heading "## References" to start from."""
    body = re.sub(r"\A---\n.*?\n---(?:\n|\Z)", "", text, count=1, flags=re.S)
    body = clean(re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", "", body, flags=re.S | re.M))
    start = START.search(body)
    if not start:
        return None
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
    for label, body in GROUP.findall((split(text) or ("", "", ""))[2]):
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
    parts, found = split(text), headings(text)
    if not parts or PARTS[0] not in found:
        return [f"{page}: it has parts of the References layout, and no heading that reads exactly \"## References\""], notes
    above, top, related = parts
    for old, new in OLDER.items():
        if old in found:
            fails.append(f"{page}: it has \"## References\", so \"{old}\" becomes \"{new}\"")
    below = found[found.index(PARTS[0]):]
    if below != list(PARTS) or any(h in found[:found.index(PARTS[0])] for h in PARTS):
        fails.append(f"{page}: below the *** it needs these headings once each, in this order, and no others: {', '.join(PARTS)}")
    if not re.search(r"^\*\*\*[ \t]*\s*\Z", above, re.M):
        fails.append(f"{page}: put the *** straight before \"## References\"")
    elif len(re.findall(r"^\*\*\*[ \t]*$", above, re.M)) > 1:
        fails.append(f"{page}: it has more than one ***. Keep the one before \"## References\"")

    end = re.split(r"^### Further learning\b.*$", clean(without_code(text)), maxsplit=1, flags=re.M)[-1]
    for name, part in zip(PARTS[2:], re.split(r"^## Cited sources\b.*$", end, maxsplit=1, flags=re.M)):
        if not part.strip():
            fails.append(f"{page}: there is nothing under \"{name}\"")
        elif re.search(r"(?<!\\)</?(?:details|summary)\b", part, re.I):
            fails.append(f"{page}: move the closed block under \"{name}\" to \"Related terms and mentions\"")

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
        elif not items:
            fails.append(f"{page}: the group \"{goal}\" has no terms")
        for line in odd:
            fails.append(f"{page}: in the group \"{goal}\", a line is not \"* [Term](path.md): reason\": {short(line)}")
        for name, path, reason in items:
            if path not in entries or path == page:
                fails.append(f"{page}: in the group \"{goal}\", {name} does not link to another entry")
                continue
            if name != backlinks.term(path, entries[path]):
                fails.append(f"{page}: in the group \"{goal}\", {name!r} should be {backlinks.term(path, entries[path])!r}, as that page calls itself")
            if not re.match(r":\s+.*\w", reason):
                fails.append(f"{page}: in the group \"{goal}\", {name} needs a short reason after a colon")
            if path in home:
                fails.append(f"{page}: {name} is in two groups, \"{home[path]}\" and \"{goal}\". Keep the one that fits best")
            home[path] = goal
        order = [name for name, _, _ in items]
        right = in_order(order)
        if order != right:
            fails.append(f"{page}: put the group \"{goal}\" in A to Z order: {', '.join(right)}")

    # What the text links. A term that is only in the Backlinks may be named just to say what this page is not about
    reasons = "\n".join(reason for group in found for _, _, reason in group[3])
    linked = {path for _, path in links_in(page, without_code("\n".join((above, top, reasons))))} & entries.keys() - {page, parent} - home.keys()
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


def lasting(page, text):
    """The pages that a page links in a way that lasts: its text and tables, and its groups once it has the layout.
    An old A to Z list goes when the page is converted, and an older group can change then."""
    own = backlinks.own_text(text)
    if not has_layout(text) and backlinks.related(own):
        start, end = backlinks.related(own)
        own = own[:start] + own[end:]
    return {path for _, path in links_in(page, without_code(own))}


def terms(page, data, entries, paths):
    """[(name, path, where it is on this page, whether the other page links here in a way that lasts, where it goes)]"""
    text = entries[page]
    body = backlinks.own_text(text)
    span = backlinks.related(body)
    listed = {path for _, path in links_in(page, without_code(body[slice(*span)]))} if span else set()
    before = body[:span[0]] if span else body
    tables = {path for _, path in links_in(page, without_code(backlinks.tables(before)))}
    places = (("text", {path for _, path in links_in(page, without_code("\n".join(
                  line for line in before.splitlines() if not line.lstrip().startswith("|"))))}),
              ("table", tables), ("old list" if not has_layout(text) else "group", listed),
              *((field, {paths[s] for s in _list(data.get(field)) if s in paths}) for field in ("related", "contrasts_with")))
    parent = paths.get(data.get("child_of")) if isinstance(data.get("child_of"), str) else None
    found = []
    for path in set().union(*(found for _, found in places), {parent}) & entries.keys() - {page}:
        where = [name for name, there in places if path in there]
        back = page in lasting(path, entries[path])
        if path == parent:
            goes = "the Parent line"
        elif {"text", "table", "contrasts_with"} & set(where):
            goes = "a group"
        elif back:
            goes = "a group, if a reader would open it next. If not, nowhere: the Backlinks have it"
        else:
            goes = "a group, if a reader would open it next. If not, drop it and NAME IT in the pull request"
        found.append((backlinks.term(path, entries[path]), path, ", ".join(where) or "child_of", back, goes))
    order = {name: i for i, name in enumerate(in_order([f[0] for f in found]))}
    return sorted(found, key=lambda f: (f[4], order[f[0]], f[1]))


def _list(value):
    return [v for v in (value if isinstance(value, list) else [value]) if isinstance(v, str)]


def above(text):
    """What comes before the ***, without the frontmatter, or None on a page that has no ***."""
    body = re.sub(r"\A---\n.*?\n---(?:\n|\Z)", "", text.replace("\r\n", "\n"), count=1, flags=re.S)
    parts = re.split(r"^\*\*\*[ \t]*$", body, maxsplit=1, flags=re.M)
    return parts[0].strip() if len(parts) == 2 else None


def changed_above(commit, pages, entries):
    fails = []
    for p in pages:
        old = subprocess.run(["git", "show", f"{commit}:{p}"], capture_output=True)
        if old.returncode:
            fails.append(f"{p}: git cannot show it at {commit}")
            continue
        was, now = above(old.stdout.decode("utf-8")), above(entries[p])
        if was is None or now is None:
            fails.append(f"{p}: it has no *** {'now' if now is None else f'at {commit}'}, so there is nothing to compare")
        elif was != now:
            line = next((i for i, (a, b) in enumerate(zip(was.split("\n") + [None], now.split("\n") + [None])) if a != b), 0)
            fails.append(f"{p}: the text above the *** changed, first here: {short((now.split(chr(10)) + ['(the end)'])[line])}")
    return fails


def main():
    parser = argparse.ArgumentParser(description="Check the References part of glossary pages that have the layout.")
    parser.add_argument("pages", nargs="*", metavar="PAGE")
    parser.add_argument("--above", metavar="COMMIT", help="only compare the text above the *** with this commit")
    parser.add_argument("--terms", action="store_true", help="only list the terms of one page, and where each one goes")
    args = parser.parse_args()
    if args.above is not None and not (args.above.strip() and args.pages):
        parser.error("--above needs a commit, and the pages to compare")
    if args.terms and (len(args.pages) != 1 or args.above is not None):
        parser.error("--terms needs one page, and nothing else")
    from check_glossary import frontmatter  # it imports this file, so not at the top
    entries = backlinks.load()[0].text
    paths = {posixpath.basename(p)[:-3]: p for p in entries}
    pages = [posixpath.normpath(p) for p in args.pages] or [p for p in entries if has_layout(entries[p])]
    fails, notes = [], []
    for p in pages:
        if p not in entries:
            sys.exit(f"not an entry: {printable(p)}. Give its path from the repo root")
    if args.terms:
        rows = terms(pages[0], frontmatter(entries[pages[0]])[0] or {}, entries, paths)
        for name, path, where, back, goes in rows:
            print(printable(f"{name} ({path})") + f"\n    here: {where}; links back in a way that lasts: {'yes' if back else 'no'}\n    goes in: {goes}")
        print(f"{len(rows)} terms")
        return
    if args.above is not None:
        fails = changed_above(args.above, pages, entries)
    for p in [] if args.above is not None else pages:
        if not has_layout(entries[p]):
            fails.append(f"{p}: it does not have the layout yet, because it has none of its headings")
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
