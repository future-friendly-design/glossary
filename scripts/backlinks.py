#!/usr/bin/env python3
"""Write or check the Backlinks block: the closed list, at the end of "Related terms and mentions", of the pages that link here.

Run from the repo root:

    python3 scripts/backlinks.py --check             check every page that has the block, and change nothing
    python3 scripts/backlinks.py --check PAGE ...    check these pages, and change nothing
    python3 scripts/backlinks.py PAGE ...            write the block on these pages
    python3 scripts/backlinks.py --all               write it again on every page that already has it

It writes only that block. The groups of terms above it are written by somebody who has read the pages,
so a page that still has one long line of terms is refused until its groups are written.

What counts as a backlink: a link from another entry's text, tables or related terms. A link inside another
page's Backlinks block does not count, or two pages could keep each other on the list when neither mentions
the other. Landing pages (README.md) do not count, because they list their section by design.
See adr-decisions/0036.

The sections, their names and their order come from SUMMARY.md, with the page's own section first.
"""
import argparse
import html
import os
import posixpath
import re
import sys

import yaml

from pages import RELATED_SECTION, links_in, list_files, printable, without_code

START = re.compile(r"<details\b[^>]*>\s*<summary>\s*Backlinks\b", re.I)
BLOCK = re.compile(r"<details\b[^>]*>\s*<summary>\s*(Backlinks\b[^<]*?)\s*</summary>(.*?)</details>", re.S | re.I)
GROUP = re.compile(r"^[ \t]*[*+-][ \t]+(?:\*\*|__)", re.M)
PARAGRAPH = re.compile(r"^\*\*([^\[\]<>*_`]+) \((\d+)\):\*\*(.*)$")  # a section's name is plain text
LINK = re.compile(r"\[((?:\\.|[^\]\\])+)\]\(([^()\s]+)\)")


def masked(text):
    """The text with code blanked out, and every other character in the same place."""
    def blank(m):
        return re.sub(r"[^\n]", " ", m[0])
    text = re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", blank, text, flags=re.S | re.M)
    return re.sub(r"(`+)(?!`).*?(?<!`)\1(?!`)", blank, text)


def shown(name):
    """A name as it is written inside a link, so that it cannot break the block."""
    name = name.replace("&", "&#38;") if html.unescape(name) != name else name
    return re.sub(r"[\\\[\]<>`*_]", lambda m: f"&#{ord(m[0])};", name)


def plain(name):
    """A name as a reader sees it."""
    return " ".join(html.unescape(re.sub(r"\\(.)", r"\1", name)).split())


def related(text):
    """(start, end) of what is under "Related terms and mentions", or None."""
    m = RELATED_SECTION.search(masked(text))
    return m and m.span(1)


def broken(part):
    """None when every closed block is whole and none is inside another, or the label of the first one that is not."""
    want, label = 0, ""
    order = ("<details", "<summary", "</summary", "</details")
    for m in re.finditer(r"(</?(?:details|summary))\b[^>]*>", masked(part), re.I):
        tag = m[1].lower()
        if tag == "<summary":
            label = " ".join(re.split(r"<|\n\s*\n", part[m.end():].lstrip(), maxsplit=1)[0].split())[:80]
        elif tag == "<details" and not want:
            label = ""
        if tag != order[want]:
            return label or "one with no label"
        want = (want + 1) % 4
    return (label or "one with no label") if want else None


def is_newer(text):
    """Whether the page has the newer shape, or the start of it: groups of terms, or a block that opens and closes."""
    span = related(text)
    part = masked(text)[slice(*span)] if span else ""
    return bool(GROUP.search(part) or re.search(r"</?(?:details|summary)\b", part, re.I))


def block_span(text):
    """(start, end) of the Backlinks block. One that is never closed runs to the end of its section."""
    span = related(text)
    if not span:
        return None
    text = masked(text)
    m = START.search(text, *span) or re.compile(r"<summary>\s*Backlinks\b", re.I).search(text, *span)
    if not m:
        return None
    end = text.find("</details>", m.end(), span[1])
    return m.start(), span[1] if end < 0 else end + len("</details>")


def own_text(text):
    """The page without its Backlinks block."""
    span = block_span(text)
    return text[:span[0]] + text[span[1]:] if span else text


def tables(text):
    """The lines of the page that are in a table."""
    html = re.findall(r"<table\b.*?</table>", text, re.S | re.I)
    return "\n".join([line for line in text.splitlines() if line.lstrip().startswith("|")] + html)


def term(path, text):
    """The name a page is listed by: `term` in the frontmatter."""
    top = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    line = re.search(r"^term:[ \t]*(.+?)[ \t]*$", top[1], re.M) if top else None
    try:
        name = yaml.safe_load(line[1]) if line else None
    except (ValueError, yaml.YAMLError):  # it does not parse, or it is a date that does not exist
        name = line[1]
    return " ".join(str(name or "").split()) or posixpath.basename(path)[:-3]


def read_sections(summary):
    """{page: its section's name}, in the order of SUMMARY.md. A page listed on its own goes by the heading above it."""
    found, heading, section = {}, "", None
    for line in summary.splitlines():
        if line.startswith("## "):
            heading, section = re.sub(r"<a\b.*", "", line[3:]).strip(), None
            continue
        m = re.match(r"(\s*)\* \[(.+?)\]\(", line)
        paths = [path for _, path in links_in("SUMMARY.md", line)]
        if not m or not paths:
            continue
        if not m[1]:
            section = m[2] if posixpath.basename(paths[0]) == "README.md" else None
        found.setdefault(paths[0], section or heading)
    return found


class Site:
    """Every entry's text, and who links to whom."""

    def __init__(self, entries, summary):
        self.text = entries
        self.section = read_sections(summary)
        self.links = {p: {path for _, path in links_in(p, without_code(own_text(t)))} for p, t in entries.items()}

    def expected(self, page):
        """[(section, [pages])] for the pages that link here."""
        order = list(dict.fromkeys(self.section.values()))
        home, groups = self.section.get(page), {}
        for p in self.links:
            if p != page and page in self.links[p]:
                groups.setdefault(self.section.get(p, "Other pages"), []).append(p)
        def place(name):
            return name != home, order.index(name) if name in order else len(order)
        return [(name, sorted(groups[name], key=lambda p: (term(p, self.text[p]).casefold(), p)))
                for name in sorted(groups, key=place)]

    def build(self, page):
        groups = self.expected(page)
        total = sum(len(pages) for _, pages in groups)
        if not total:
            return ""
        here = posixpath.dirname(page)
        lines = [f"**{name} ({len(pages)}):** " + " · ".join(
            f"[{shown(term(p, self.text[p]))}]({posixpath.relpath(p, here)})" for p in pages) for name, pages in groups]
        count = "1 page that links" if total == 1 else f"{total} pages that link"
        return (f"<details>\n\n<summary>Backlinks: {count} to {shown(term(page, self.text[page]))}</summary>\n\n"
                + "\n\n".join(lines) + "\n\n</details>")

    def problems(self, page):
        """What is wrong with this page's Backlinks. Spacing that GitBook changes when it saves a page is not a problem."""
        text, fix = self.text[page], f"run: python3 scripts/backlinks.py {page}"
        if not related(text):
            return [f"{page}: it has no \"Related terms and mentions\" section to hold its Backlinks"]
        start, end = related(text)
        part, expected = masked(text)[start:end], self.expected(page)
        # The groups of terms can be closed blocks too, each one whole and none inside another
        label = broken(text[start:end])
        if label and not label.startswith("Backlinks"):
            return [f"{page}: a closed block in \"Related terms and mentions\" is not whole: {label}. Each one needs <details>, "
                    "<summary>, </summary> and </details>, in that order, and none inside another. Repair it by hand"]
        count = len(re.findall(r"<summary>\s*Backlinks\b", part, re.I))
        if not count and not label:
            return [f"{page}: add its Backlinks; {fix}"] if expected else []
        m = BLOCK.search(part)
        if label or not m or count != 1:
            return [f"{page}: its Backlinks block is not whole. It needs one <details>, one <summary> that starts "
                    f"with \"Backlinks:\", and one </details>, in that order; {fix}"]
        if masked(text)[start:end][m.start():m.end()] != text[start:end][m.start():m.end()]:
            return [f"{page}: its Backlinks hold code, and they can only hold links; {fix}"]
        if part[m.end():].replace("&#x20;", "").strip():
            return [f"{page}: put the Backlinks block last in \"Related terms and mentions\""]
        fails, listed = [], []
        for line in m[2].replace("&#x20;", "").splitlines():
            line = line.strip()
            if not line:
                continue
            paths = [path for _, path in links_in(page, line)]
            head = PARAGRAPH.match(line)
            if not head or re.search(r"://|\w\.\w", head[1]):
                fails.append(f"{page}: a line in its Backlinks does not start with a section and a count, "
                             f"as in \"**Typography (3):**\"; {fix}")
            elif int(head[2]) != len(paths):
                fails.append(f"{page}: its Backlinks say {head[1]} ({head[2]}), and that line lists {len(paths)}; {fix}")
            rest = head[3] if head else line
            if LINK.sub("", rest).replace("·", "").strip() or len(LINK.findall(rest)) != len(paths):
                fails.append(f"{page}: a line in its Backlinks holds something that is not a link to an entry; {fix}")
            for name, link in LINK.findall(rest):
                p = next((path for _, path in links_in(page, f"[x]({link})")), None)
                if p in self.text and plain(name) != term(p, self.text[p]):
                    fails.append(f"{page}: its Backlinks call {p} {plain(name)!r}, and that page calls itself {term(p, self.text[p])!r}; {fix}")
            listed += paths
        wanted = {p for _, pages in expected for p in pages}
        for p in sorted(wanted - set(listed)):
            fails.append(f"{page}: add {p} to its Backlinks, because that page links here; {fix}")
        for p in sorted(set(listed) - wanted):
            fails.append(f"{page}: take {p} out of its Backlinks, because that page does not link here; {fix}")
        for p in sorted({p for p in listed if listed.count(p) > 1}):
            fails.append(f"{page}: its Backlinks list {p} more than once; {fix}")
        total = re.match(r"Backlinks: (\d+) pages? that links? to (.+)", m[1].replace("&#x20;", " "), re.S)
        if not total or plain(total[2]) != term(page, text):
            fails.append(f"{page}: the summary of its Backlinks should read \"Backlinks: {len(wanted)} pages that link to {term(page, text)}\"; {fix}")
        elif int(total[1]) != len(set(listed)):
            fails.append(f"{page}: its Backlinks say {total[1]} pages, and list {len(set(listed))}; {fix}")
        return fails

    def out_of_date(self, page):
        """Whether the block is right and would still be written another way, for example after a section is renamed."""
        span = block_span(self.text[page])
        def words(t):
            return re.sub(r"\s+", " ", t.replace("&#x20;", " ")).strip()
        return bool(span) and not self.problems(page) and words(self.text[page][slice(*span)]) != words(self.build(page))

    def write(self, page):
        """The page's text with its Backlinks written again, or the reason it cannot be done."""
        text = self.text[page]
        span = related(text)
        if not span:
            return None, "it has no \"Related terms and mentions\" section"
        if not is_newer(text):
            return None, "its related terms are still one line. Write the groups first; see maintainer-docs/entry-templates/every-page.md"
        old = block_span(text)
        part = masked(text)[slice(*span)]
        label = broken(text[slice(*span)])
        if label or len(re.findall(r"<summary>\s*Backlinks\b", part, re.I)) != bool(old):
            return None, f"a <details> block is not whole: {label or 'there is more than one for the Backlinks'}. Repair or delete it by hand first"
        if old and text[old[1]:span[1]].replace("&#x20;", "").strip():
            return None, "there is text after its Backlinks. Move that text above the block first"
        above = text[:old[0] if old else span[1]].rstrip()
        after = text[span[1]:]
        block = self.build(page)
        return above + "\n\n" + (block + "\n" if block else "") + ("\n" if block and after else "") + after, None


def load():
    """(the site, the pages that have the newer shape, the line ending of each page, or None when it mixes them)"""
    files = list_files()
    entries, ends = {}, {}
    for p in sorted(files):
        if p.split("/")[0].endswith("terms") and p.endswith(".md") and posixpath.basename(p) != "README.md":
            with open(p, encoding="utf-8", newline="") as f:
                text = f.read()
            windows = text.count("\r\n")
            ends[p] = "\n" if not windows else "\r\n" if windows == text.count("\n") else None
            entries[p] = text.replace("\r\n", "\n")
    if not entries or "SUMMARY.md" not in files:
        sys.exit("no entries found: run this from the repo root")
    with open("SUMMARY.md", encoding="utf-8") as f:
        site = Site(entries, f.read())
    return site, [p for p in entries if is_newer(entries[p])], ends


def main():
    parser = argparse.ArgumentParser(description="Write or check the Backlinks on glossary pages.")
    parser.add_argument("pages", nargs="*", metavar="PAGE")
    parser.add_argument("--check", action="store_true", help="say what is wrong, and change nothing")
    parser.add_argument("--all", action="store_true", help="every page that already has the newer shape")
    args = parser.parse_args()
    if args.all and args.pages:
        parser.error("give pages or --all, not both")
    if not args.pages and not args.all and not args.check:
        parser.error("name the pages to write, or use --all, or --check to change nothing")
    site, newer, ends = load()
    pages = [posixpath.normpath(p.replace(os.sep, "/")) for p in args.pages] or newer
    for p in pages:
        if p not in site.text:
            sys.exit(f"not an entry: {printable(p)}. Give its path from the repo root")
    fails, changed = [], 0
    for p in pages:
        if args.check:
            fails += site.problems(p) if is_newer(site.text[p]) else [f"{p}: it does not have the newer shape yet"]
            if site.out_of_date(p):
                print(f"note: {printable(p)}: its Backlinks are complete, but a name, a section or the order has changed "
                      f"since they were written. Writing them again is optional")
            continue
        new, why = site.write(p)
        if why:
            fails.append(f"{p}: not changed, because {why}")
        elif new != site.text[p] and not ends[p]:
            fails.append(f"{p}: not changed, because it mixes Windows and other line endings. Save it with one kind first")
        elif new != site.text[p]:
            with open(p, "w", encoding="utf-8", newline=ends[p]) as f:
                f.write(new)
            changed += 1
            print(f"{printable(p)}: Backlinks written")
    for line in fails:
        print("PROBLEM:", printable(line))
    print(f"{len(pages)} pages {'checked' if args.check else f'read, {changed} changed'}, {len(fails)} problems")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
