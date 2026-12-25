#!/usr/bin/env python3
"""Check that every glossary entry is well formed and joined up to the rest of the glossary.

Run from the repo root; it needs Python 3.10 or later and the packages in scripts/requirements.txt:

    python3 scripts/check_glossary.py

It exits with an error if anything fails, and each line says what to change.
GitHub runs it on every pull request and on every change to main
(.github/workflows/check-glossary.yml).

What it checks:
- Every page: relative links lead to a real file, and no [[wiki-links]] are left.
- Every entry: the frontmatter parses, with no field twice, and the slug is the filename and is used once.
- Every entry: the closing sections are there, and Definition (see UNFINISHED; a topic overview has its own sections).
- Every entry: each `related` and `tags` slug has an entry (see TAGS_WITHOUT_ENTRY).
- `child_of`, when an entry has it: one slug that has an entry, and following the parents up never comes back round.
- `contrasts_with`, when an entry has it: each slug has an entry, and that entry lists this one too.
- Every entry and landing page: listed in SUMMARY.md, once.
- Every entry in a topic folder: listed in SUMMARY.md under that folder's section.
- Every entry under a section in SUMMARY.md: linked from that section's landing page.
- Every other entry: linked from some landing page, unless it is a topic overview (entry_type: overview).
- No page from adr-decisions/ or maintainer-docs/ in SUMMARY.md, which would publish it.
- Every section in SUMMARY.md: named in README.md's list of categories, and the other way round.
- Every link between two entries: the page that is linked lists the other one under
  "Related terms and mentions". A topic overview does not have to list the pages that link to it.
  With --link-backs-warn these are printed but do not fail.
"""
import argparse
import os
import posixpath
import re
import subprocess
import sys
import urllib.parse
from collections import Counter

import yaml

# Topic tags in use that have no entry of their own yet. Remove one when its entry is written.
TAGS_WITHOUT_ENTRY = {"writing-systems-scripts", "shaping-layout", "language-linguistics", "i18n-engineering"}
# `related` slugs known to have no entry: (page, slug).
RELATED_WITHOUT_ENTRY = {("terms/reference-sources.md", "i18n-engineering")}
# Folders that stay in the repo and off the site
NOT_ON_THE_SITE = ("adr-decisions/", "maintainer-docs/")
# Placeholder pages, still to be written. Remove one when its entry is written.
UNFINISHED = {"design-terms/design-tokens/pure-alias.md"}
SECTIONS = ("## Definition", "### Related terms and mentions", "### Further reading", "### Sources")
# The section's text, up to the next heading. GitBook can leave "&#x20;" or an <a> anchor after a heading.
RELATED_SECTION = re.compile(r"^#{2,3} Related terms and mentions(?:[ \t]|&#x20;|<a\b.*?</a>)*$(.*?)(?=^#{1,6} |\Z)", re.M | re.S)


class Loader(yaml.SafeLoader):
    """A YAML loader that refuses a field written twice, which the standard one lets through."""

    def construct_mapping(self, node, deep=False):
        keys = [k.value for k, _ in node.value]
        twice = sorted({str(k) for k in keys if keys.count(k) > 1})
        if twice:
            raise yaml.YAMLError(f"{', '.join(twice)} is written twice")
        return super().construct_mapping(node, deep)


def list_files():
    """Every file in the repo, new ones included, leaving out what git ignores."""
    out = subprocess.run(["git", "ls-files", "-coz", "--exclude-standard"], capture_output=True)
    if out.returncode:
        sys.exit("git could not list the files: run this from the glossary repo root")
    return {f for f in out.stdout.decode("utf-8").split("\0") if f and os.path.isfile(f)}


def printable(line):
    """One line of output. A pull request chooses its file names and text, and GitHub obeys some printed lines."""
    return re.sub(r"[\x00-\x1f\x7f\x85\u2028\u2029]+", " ", line).replace("##[", "# #[")


def without_code(text):
    text = re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", "", text, flags=re.S | re.M)
    return re.sub(r"(`+)(?!`).*?(?<!`)\1(?!`)", "", text)


def links_in(page, text):
    """(link as written, path from the repo root) for each relative link on a page."""
    found = re.findall(r"\]\(\s*(?:<([^>\n]+)>|([^\s)]+))", text)
    found = [a or b for a, b in found]
    found += [b for _, b in re.findall(r"\b(?:href|src|url)=([\"'])(.*?)\1", text)]
    for link in found:
        if re.match(r"[a-z][a-z0-9+.-]*:|//|#", link, re.I):
            continue
        target = urllib.parse.unquote(re.split(r"[?#]", link)[0])
        path = posixpath.normpath(posixpath.join(posixpath.dirname(page), target))
        yield link, "" if path == "." else path


def as_list(value):
    return value if isinstance(value, list) else [] if value is None else [value]


def check_connections(entries, by_slug):
    """Problems with `child_of` and `contrasts_with`. Both are optional, so an entry without them passes."""
    fails, parent, contrasts = [], {}, {}
    for slug, p in by_slug.items():
        data = entries[p]
        value = data.get("child_of")
        if isinstance(value, list) and len(value) > 1:
            fails.append(f"{p}: child_of has {len(value)} parents; keep one, and put the others in related")
        elif value is not None and not isinstance(value, str):
            fails.append(f"{p}: child_of should be one slug, written as plain text, but it holds {value!r}")
        elif value is not None and value not in by_slug:
            fails.append(f"{p}: child_of names {value!r}, which has no entry")
        elif value is not None:
            parent[slug] = value

        contrasts[slug] = set()
        for other in as_list(data.get("contrasts_with")):
            if not isinstance(other, str):
                fails.append(f"{p}: contrasts_with should be a plain list of slugs, but it holds {other!r}")
            elif other not in by_slug:
                fails.append(f"{p}: contrasts_with names {other!r}, which has no entry")
            elif other == slug:
                fails.append(f"{p}: contrasts_with names the entry itself")
            else:
                contrasts[slug].add(other)

    for slug, others in contrasts.items():
        for other in sorted(others):
            if slug not in contrasts.get(other, ()):
                fails.append(f"{by_slug[other]}: add {slug!r} to contrasts_with, because {by_slug[slug]} contrasts with it")

    done = set()
    for start in sorted(parent):
        path, slug = [], start
        while slug in parent and slug not in done and slug not in path:
            path.append(slug)
            slug = parent[slug]
        if slug in path:
            loop = path[path.index(slug):] + [slug]
            fails.append(f"{by_slug[slug]}: child_of goes round in a loop: {' > '.join(loop)}")
        done.update(path)
    return fails


def check(files):
    fails, link_backs = [], []
    landing = {posixpath.dirname(f): f for f in files if posixpath.basename(f) == "README.md"}
    # skill.md is GitBook's own syntax reference, so its links are only examples
    pages = sorted(f for f in files if f.endswith(".md") and f != "skill.md")
    text, body, targets, entries = {}, {}, {}, {}

    for p in pages:
        with open(p, encoding="utf-8") as f:
            text[p] = f.read()
        body[p] = without_code(text[p])
        if "[[" in body[p]:
            fails.append(f"{p}: replace the [[wiki-link]] with a relative markdown link")
        targets[p] = set()
        for link, path in links_in(p, body[p]):
            if path not in files and path not in landing:
                fails.append(f"{p}: broken link {link}")
            targets[p].add(landing.get(path, path))

    # An entry is any page in a *-terms/ or terms/ folder that is not a landing page
    def in_terms(p):
        return p.split("/")[0].endswith("terms")

    by_slug = {}
    for p in pages:
        entry = in_terms(p) and posixpath.basename(p) != "README.md"
        if not entry and not text[p].startswith("---\n"):
            continue
        m = re.match(r"---\n(.*?)\n---(?:\n|$)", text[p], re.S)
        try:
            data = yaml.load(m.group(1), Loader) if m else None
        except (yaml.YAMLError, ValueError) as e:  # ValueError: a date that does not exist
            fails.append(f"{p}: the frontmatter does not parse: {' '.join(str(e).split())}")
            data = {}
        if not isinstance(data, dict):
            fails.append(f"{p}: no frontmatter at the top of the page")
            data = {}
        if not entry:
            continue
        entries[p] = data
        slug = posixpath.basename(p)[:-3]
        if data and data.get("slug") != slug:
            fails.append(f"{p}: slug is {data.get('slug')!r}, but the filename says {slug!r}")
        if slug in by_slug:
            fails.append(f"{p}: the slug {slug!r} is already used by {by_slug[slug]}")
        by_slug[slug] = p

    for p, data in entries.items():
        if p not in UNFINISHED and data.get("entry_type") != "overview":
            for heading in SECTIONS:
                if not re.search(rf"^{heading}(?:[ \t]|&#x20;|<a\b.*?</a>)*$", body[p], re.M):
                    fails.append(f"{p}: add the section {heading!r}")
        for field in ("related", "tags"):
            for slug in as_list(data.get(field)):
                if not isinstance(slug, str):
                    fails.append(f"{p}: {field} should be a plain list of slugs, but it holds {slug!r}")
                elif slug in by_slug or (slug in TAGS_WITHOUT_ENTRY if field == "tags" else (p, slug) in RELATED_WITHOUT_ENTRY):
                    continue
                else:
                    fails.append(f"{p}: {field} names {slug!r}, which has no entry")

    fails += check_connections(entries, by_slug)

    # The site's navigation: how often each page is listed, and under which section
    section_pages = [f for d, f in landing.items()
                     if d.count("/") == 1 and in_terms(f) and not d.startswith("browse-all-terms/")]
    listed, section_of, section = Counter(), {}, None
    for line in body.get("SUMMARY.md", "").splitlines():
        for _, path in links_in("SUMMARY.md", line):
            listed[path] += 1
            if not line.startswith(" "):
                section = path if path in section_pages else None
            elif section:
                section_of[path] = section
    for path in sorted(listed):
        if (path + "/").startswith(NOT_ON_THE_SITE):
            fails.append(f"SUMMARY.md: take out {path}, because it is for maintainers and would be published")
    for p in sorted([*entries, *section_pages]):
        if listed[p] != 1:
            fails.append(f"{p}: listed {listed[p]} times in SUMMARY.md, should be once")

    # Landing pages
    on_a_landing_page = set().union(*(targets[f] for f in section_pages))
    for p, data in entries.items():
        folder = posixpath.dirname(p)
        home = landing.get(folder) if "/" in folder else section_of.get(p)
        if "/" in folder and not home:
            fails.append(f"{p}: its folder has no README.md landing page")
        elif home:
            if p not in targets[home]:
                fails.append(f"{p}: add it to its landing page, {home}")
            if listed[p] == 1 and section_of.get(p) != home:
                fails.append(f"{p}: in SUMMARY.md, move it under the section for {home}")
        elif p not in on_a_landing_page and data.get("entry_type") != "overview":
            fails.append(f"{p}: add it to the landing page of the section it belongs to")

    # README.md's list of categories
    in_nav = {name for name, link in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body.get("SUMMARY.md", ""))
              if link in section_pages}
    categories = re.search(r"The categories in this release:\s*((?:\d+\. .*(?:\n|$))+)", text.get("README.md", ""))
    in_readme = set(re.findall(r"^\d+\. (.+?)[ \t]*$", categories[1] if categories else "", re.M))
    for name in sorted(in_nav - in_readme):
        fails.append(f"README.md: add the section {name!r} to \"The categories in this release\"")
    for name in sorted(in_readme - in_nav):
        fails.append(f"README.md: {name!r} is not a section in SUMMARY.md")

    # Links between entries go both ways
    related = {}
    for p in entries:
        m = RELATED_SECTION.search(body[p])
        if m:
            related[p] = {path for _, path in links_in(p, m[1])}
        elif entries[p].get("entry_type") == "overview":
            related[p] = targets[p]  # a topic overview is itself a list of terms, with no such section
        elif any(p in targets[q] for q in entries if q != p) or targets[p] & entries.keys():
            link_backs.append(f"{p}: add a \"Related terms and mentions\" section, because entries link to or from it")
    for p in entries:
        for q in sorted(targets[p] & entries.keys() - {p}):
            if entries[q].get("entry_type") == "overview":
                continue
            if q in related and p not in related[q]:
                link_backs.append(f"{q}: add {p} to \"Related terms and mentions\", because that page links here")
            if p in related and q not in related[p]:
                link_backs.append(f"{p}: add {q} to its own \"Related terms and mentions\", because it links there")

    return fails, sorted(set(link_backs)), len(entries), len(pages)


def main():
    parser = argparse.ArgumentParser(description="Check the glossary's entries and the pages that list them.")
    parser.add_argument("--link-backs-warn", action="store_true", help="print missing link-backs without failing")
    args = parser.parse_args()
    fails, link_backs, entries, pages = check(list_files())
    if not entries:
        sys.exit("no entries found: run this from the repo root")
    if args.link_backs_warn:
        for line in link_backs:
            print("reminder:", printable(line))
    else:
        fails += link_backs
    for line in fails:
        print("PROBLEM:", printable(line))
    print(f"{entries} entries and {pages} pages checked, {len(fails)} problems")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
