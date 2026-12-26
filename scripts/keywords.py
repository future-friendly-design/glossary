#!/usr/bin/env python3
"""Write each entry's search keywords from its other names. GitBook's search reads `keywords`, and not `aliases`.

Run from the repo root:

    python3 scripts/keywords.py --check     say which entries differ, and change nothing
    python3 scripts/keywords.py             write `keywords` on every entry where they differ
    python3 scripts/keywords.py PAGE ...    only on these entries

Edit `aliases`, never `keywords`. The keywords are the aliases, then each name in `tool_names` that is
another word than the term. A name that has an entry of its own is left out, so that a search finds that entry;
a short page that only points here (entry_type: pointer) does not count.
Only the `keywords` lines of the frontmatter are written.
GitBook takes up to 20 keywords for each page, of up to 100 characters each
(https://gitbook.com/docs/docs-as-code/git-sync/frontmatter, read 2026-12-26). See adr-decisions/0022.
"""
import argparse
import posixpath
import re
import sys

import yaml

from pages import list_files, printable

MOST, LONGEST = 20, 100
TOP = re.compile(r"\A---\n(.*?\n)---(?:\n|\Z)", re.S)


def field(name):
    """A top-level field with every line that belongs to it, in any of the ways YAML writes a list."""
    return re.compile(rf"^{name}:.*\n(?:(?:[ \t]+.*|-(?:[ \t].*)?|\])\n)*", re.M)


def as_list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def same_word(name):
    return re.sub(r"[\W_]+", "", name).casefold()


def taken(entries):
    """{a term, as same_word writes it: its page} for {page: frontmatter}, without the short pages that point to another."""
    return {same_word(str(data["term"])): p for p, data in entries.items() if data.get("term") and data.get("entry_type") != "pointer"}


def not_text(data):
    """The names that YAML does not read as text, such as an unquoted `no` or an empty line in a list."""
    tools = data.get("tool_names")
    names = as_list(data.get("aliases")) + [v for value in (tools.values() if isinstance(tools, dict) else ()) if value is not None for v in as_list(value)]
    return [n for n in names if not isinstance(n, (str, int, float)) or isinstance(n, bool)]


def wanted(data, page=None, taken=None):
    """The keywords an entry should have."""
    names = [str(a) for a in as_list(data.get("aliases")) if isinstance(a, (str, int, float)) and not isinstance(a, bool)]
    tools = data.get("tool_names")
    values = [v for value in (tools.values() if isinstance(tools, dict) else ()) for v in as_list(value) if v is not None]
    for value in values:
        names += [n for n in str(value).split(", ") if same_word(n) != same_word(str(data.get("term", "")))]
    found = {}
    for n in names:
        n = " ".join(n.split())
        if n and (taken or {}).get(same_word(n), page) == page:
            found.setdefault(n.casefold(), n)
    return list(found.values())


def problem(page, data, taken=None):
    """What is wrong with an entry's keywords, or None."""
    if not_text(data):
        return f"{page}: put quotes around {not_text(data)[0]!r} in `aliases` or `tool_names`, or take it out, because it is not read as text"
    want, have = wanted(data, page, taken), [str(k) for k in as_list(data.get("keywords"))]
    if len(want) > MOST or any(len(k) > LONGEST for k in want):
        return f"{page}: GitBook takes {MOST} keywords of up to {LONGEST} characters each, so shorten `aliases`"
    if sorted(want) != sorted(have):
        return (f"{page}: its search `keywords` differ from its `aliases` and `tool_names`. "
                f"Edit those, then run: python3 scripts/keywords.py {page}")
    return None


def scalar(value):
    """One item of a YAML list, in quotes only when it needs them."""
    return yaml.safe_dump([value], allow_unicode=True, width=10 ** 6, default_flow_style=False)[2:].rstrip("\n")


def write(text, page=None, taken=None):
    """The page with its keywords written again. Nothing else in it changes."""
    top = TOP.match(text)
    block = top[1]
    want = wanted(yaml.safe_load(block), page, taken)
    lines = "keywords:\n" + "".join(f"  - {scalar(k)}\n" for k in want) if want else ""
    old = field("keywords").search(block)
    if old:
        new = block[:old.start()] + lines + block[old.end():]
    else:
        after = field("aliases").search(block) or field("term").search(block)
        new = block[:after.end()] + lines + block[after.end():]
    before, now = yaml.safe_load(block), yaml.safe_load(new)
    before.pop("keywords", None)
    if [str(k) for k in as_list(now.pop("keywords", None))] != want or now != before:
        raise ValueError("the frontmatter could not be written safely")
    return text[:top.start(1)] + new + text[top.end(1):]


def main():
    parser = argparse.ArgumentParser(description="Write search keywords from each entry's other names.")
    parser.add_argument("pages", nargs="*", metavar="PAGE")
    parser.add_argument("--check", action="store_true", help="say what differs, and change nothing")
    args = parser.parse_args()
    entries = sorted(p for p in list_files() if p.split("/")[0].endswith("terms") and p.endswith(".md")
                     and posixpath.basename(p) != "README.md")
    pages = [posixpath.normpath(p) for p in args.pages] or entries
    for p in pages:
        if p not in entries:
            sys.exit(f"not an entry: {printable(p)}. Give its path from the repo root")
    fails, changed, tops = [], 0, {}
    for p in entries:
        with open(p, encoding="utf-8") as f:
            top = TOP.match(f.read())
        try:
            data = yaml.safe_load(top[1]) if top else None
        except (yaml.YAMLError, ValueError):
            continue
        if isinstance(data, dict):
            tops[p] = data
    others = taken(tops)
    for p in pages:
        with open(p, encoding="utf-8", newline="") as f:
            text = f.read()
        windows = text.count("\r\n")
        end = "\n" if not windows else "\r\n" if windows == text.count("\n") else None
        text = text.replace("\r\n", "\n")
        top = TOP.match(text)
        try:
            data = yaml.safe_load(top[1]) if top else None
        except (yaml.YAMLError, ValueError):
            data = None
        if not isinstance(data, dict):
            fails.append(f"{p}: its frontmatter does not parse")
            continue
        found = problem(p, data, others)
        if not found:
            continue
        if args.check or "differ" not in found:
            fails.append(found)
            continue
        if end is None:
            fails.append(f"{p}: not changed, because it mixes Windows and other line endings. Save it with one kind first")
            continue
        try:
            new = write(text, p, others)
        except (ValueError, yaml.YAMLError):
            fails.append(f"{p}: not changed, because its frontmatter could not be written safely. Write `aliases` as a plain list")
            continue
        with open(p, "w", encoding="utf-8", newline=end) as f:
            f.write(new)
        changed += 1
    for line in fails:
        print("PROBLEM:", printable(line))
    print(f"{len(pages)} entries {'checked' if args.check else f'read, {changed} changed'}, {len(fails)} problems")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
