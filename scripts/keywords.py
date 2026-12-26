#!/usr/bin/env python3
"""Write each entry's search keywords from its other names. GitBook's search reads `keywords`, and not `aliases`.

Run from the repo root:

    python3 scripts/keywords.py --check     say which entries differ, and change nothing
    python3 scripts/keywords.py             write `keywords` on every entry where they differ
    python3 scripts/keywords.py PAGE ...    only on these entries

Edit `aliases`, never `keywords`. The keywords are the aliases, then each name in `tool_names` that is
another word than the term. Only the `keywords` lines of the frontmatter are written.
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
# Being rewritten in a pull request of its own. Take a page out when that is merged.
WAITING = {"design-terms/typography/line-height.md"}
TOP = re.compile(r"\A---\n(.*?\n)---(?:\n|\Z)", re.S)


def field(name):
    """A top-level field with every line that belongs to it, in any of the ways YAML writes a list."""
    return re.compile(rf"^{name}:.*\n(?:(?:[ \t]+.*|-(?:[ \t].*)?|\])\n)*", re.M)


def as_list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def same_word(name):
    return re.sub(r"[\W_]+", "", name).casefold()


def wanted(data):
    """The keywords an entry should have."""
    names = [str(a) for a in as_list(data.get("aliases")) if isinstance(a, (str, int, float)) and not isinstance(a, bool)]
    tools = data.get("tool_names")
    values = [v for value in (tools.values() if isinstance(tools, dict) else ()) for v in as_list(value)]
    for value in values:
        names += [n for n in str(value).split(", ") if same_word(n) != same_word(str(data.get("term", "")))]
    found = {}
    for n in names:
        n = " ".join(n.split())
        if n:
            found.setdefault(n.casefold(), n)
    return list(found.values())


def problem(page, data):
    """What is wrong with an entry's keywords, or None."""
    if page in WAITING:
        return None
    want, have = wanted(data), [str(k) for k in as_list(data.get("keywords"))]
    if len(want) > MOST or any(len(k) > LONGEST for k in want):
        return f"{page}: GitBook takes {MOST} keywords of up to {LONGEST} characters each, so shorten `aliases`"
    if sorted(want) != sorted(have):
        return (f"{page}: its search `keywords` differ from its `aliases` and `tool_names`. "
                f"Edit those, then run: python3 scripts/keywords.py {page}")
    return None


def scalar(value):
    """One item of a YAML list, in quotes only when it needs them."""
    return yaml.safe_dump([value], allow_unicode=True, width=10 ** 6, default_flow_style=False)[2:].rstrip("\n")


def write(text):
    """The page with its keywords written again. Nothing else in it changes."""
    top = TOP.match(text)
    block = top[1]
    want = wanted(yaml.safe_load(block))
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
    fails, changed = [], 0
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
        found = problem(p, data)
        if not found:
            continue
        if args.check or "shorten" in found:
            fails.append(found)
            continue
        if end is None:
            fails.append(f"{p}: not changed, because it mixes Windows and other line endings. Save it with one kind first")
            continue
        try:
            new = write(text)
        except (ValueError, yaml.YAMLError):
            fails.append(f"{p}: not changed, because its frontmatter could not be written safely. Write `aliases` as a plain list")
            continue
        with open(p, "w", encoding="utf-8", newline=end) as f:
            f.write(new)
        changed += 1
    for p in sorted(WAITING & set(pages)):
        print(f"note: {p} is left out until its own pull request is merged; see WAITING in scripts/keywords.py")
    for line in fails:
        print("PROBLEM:", printable(line))
    print(f"{len(pages)} entries {'checked' if args.check else f'read, {changed} changed'}, {len(fails)} problems")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
