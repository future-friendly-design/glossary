#!/usr/bin/env python3
"""Fill in the names in CONTRIBUTORS.md from contributors.yml and the entries themselves.

Run from the repo root; it needs Python 3.10 or later and the packages in scripts/requirements.txt:

    python3 scripts/update_contributors.py

contributors.yml lists the people who agreed to be named. Each entry's `contributors` field says who
worked on it. This script joins the two, so a contributor is listed once with every entry they worked on.
It rewrites only the lists of names; the sentences in CONTRIBUTORS.md are written by hand.

With --check it changes nothing. It fails if contributors.yml is wrong, or if an entry credits someone
who is not in it, and only prints a reminder when CONTRIBUTORS.md needs a fresh run.
"""
import argparse
import os
import posixpath
import re
import sys

import yaml

from check_glossary import Loader, list_files, printable
from check_safety import check_address, hidden_characters

PAGE = "CONTRIBUTORS.md"
HEADINGS = {"maintainer": "## Maintainers", "contributor": "## Contributors", "reviewer": "## Expert reviewers"}
EMPTY = "No one is listed here yet."


def read_people(problems):
    try:
        with open("contributors.yml", encoding="utf-8") as f:
            data = yaml.load(f, Loader)
    except (OSError, ValueError, yaml.YAMLError) as e:
        sys.exit(printable(f"PROBLEM: contributors.yml cannot be read: {e}"))
    people = data.get("people") if isinstance(data, dict) else None
    if not isinstance(people, list):
        sys.exit("PROBLEM: contributors.yml needs a list called people")
    good = {}
    for person in people:
        if not isinstance(person, dict) or not all(isinstance(person.get(k), str) for k in ("id", "name", "role")):
            problems.append(f"contributors.yml: each person needs an id, a name and a role: {person!r}")
        elif not re.fullmatch(r"[^\W_A-Z]+(-[^\W_A-Z]+)*", person["id"]) or person["id"] in good:
            problems.append(f"contributors.yml: the id {person['id']!r} should be lowercase with hyphens, and used once")
        elif person["role"] not in HEADINGS:
            problems.append(f"contributors.yml: the role of {person['id']!r} should be one of {', '.join(HEADINGS)}")
        elif not re.fullmatch(r"[^\s\[\]<>{}|`*_\\](?:[^\r\n\t\[\]<>{}|`*_\\]*[^\s\[\]<>{}|`*_\\])?", person["name"]) or "://" in person["name"] or list(hidden_characters(person["name"])):
            problems.append(f"contributors.yml: the name of {person['id']!r} should be plain text")
        elif "link" in person and not re.fullmatch(r"https://[^\s()<>\[\]]+", str(person["link"])) or "link" in person and check_address(person["link"]):
            problems.append(f"contributors.yml: the link of {person['id']!r} should be one web address starting with https://")
        else:
            good[person["id"]] = person
    return good


def entries_by_person(people, problems):
    worked_on = {}
    for page in sorted(f for f in list_files() if f.split("/")[0].endswith("terms") and f.endswith(".md")):
        if posixpath.basename(page) == "README.md":
            continue
        with open(page, encoding="utf-8") as f:
            m = re.match(r"---\n(.*?)\n---(?:\n|$)", f.read(), re.S)
        try:
            data = yaml.load(m[1], Loader) if m else None
        except (yaml.YAMLError, ValueError):
            continue  # check_glossary.py reports this one
        ids = data.get("contributors") if isinstance(data, dict) else None
        for who in ids if isinstance(ids, list) else [ids] if ids else []:
            if isinstance(who, str) and who in people:
                if (str(data.get("term")), page) in worked_on.get(who, []):
                    continue
                worked_on.setdefault(who, []).append((str(data.get("term")), page))
            else:
                problems.append(f"{page}: {who!r} is not in contributors.yml; add them there if they agreed to be named, or leave them out")
    return worked_on


def fill_in(text, people, worked_on):
    for role, heading in HEADINGS.items():
        lines = []
        for person in sorted((p for p in people.values() if p["role"] == role), key=lambda p: p["name"].casefold()):
            line = f"- [{person['name']}]({person['link']})" if person.get("link") else f"- {person['name']}"
            entries = [] if role == "maintainer" else sorted(worked_on.get(person["id"], []), key=lambda e: e[0].casefold())
            lines.append(line + (": " + ", ".join(f"[{term}]({page})" for term, page in entries) if entries else ""))
        section = re.search(rf"^{heading}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not section:
            sys.exit(f"PROBLEM: {PAGE} needs the heading {heading!r}")
        kept = "\n".join(l for l in section[1].splitlines() if not l.startswith("- ") and l != EMPTY).strip()
        new = "\n\n".join(x for x in (heading, kept, "\n".join(lines) or EMPTY) if x) + "\n\n"
        text = text[:section.start()] + new + text[section.end():]
    return text.rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description="Fill in the names in CONTRIBUTORS.md.")
    parser.add_argument("--check", action="store_true", help="change nothing; report what is wrong or out of date")
    args = parser.parse_args()
    problems = []
    people = read_people(problems)
    worked_on = entries_by_person(people, problems)
    with open(PAGE, encoding="utf-8") as f:
        old = f.read()
    new = fill_in(old, people, worked_on)
    for line in problems:
        print("PROBLEM:", printable(line))
    if problems:
        sys.exit(1)
    if new == old:
        print(f"{PAGE} is up to date")
    elif args.check:
        note = f"{PAGE} needs a fresh run of: python3 scripts/update_contributors.py (a maintainer can do this after merging)"
        print(f"::warning::{note}" if os.environ.get("GITHUB_ACTIONS") else f"LOOK: {note}")
    else:
        with open(PAGE, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"{PAGE} updated")


if __name__ == "__main__":
    main()
