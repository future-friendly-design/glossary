#!/usr/bin/env python3
"""Check that the decision records (ADRs) are in order, and that decisions and follow-ups are not lost.

Run from the repo root:

    python3 scripts/check_records.py

It exits with an error if anything fails, and each line says what to change.

What it checks in adr-decisions/:
- Each record is named NNNN-title.md, no number is used twice, and its heading starts with that number.
- It has a status (Proposed, Accepted or Superseded) and a real "Last updated" date.
- It is listed in adr-decisions/README.md under its own title.
- A superseded record links to the one that replaced it, and that one links back.
- Every file or folder named under "Documented in" still exists. Superseded records are left out.

With --compare COMMIT (GitHub does this for a pull request) it also prints a note for each file
that has changed, when a record names that file and has not changed too. A note does not fail.
Files that change with almost every entry, SUMMARY.md and README.md, get no note.

With --pull-request it reads the pull request's description from the PR_BODY environment variable
and fails if one of these two lines is missing. GitHub asks this only of maintainers' own branches:

    Decisions: 0024                 (the records added or changed, or "none")
    Follow-ups: in Linear           (or issue numbers such as #12, or "none")

With --compare as well, it prints a reminder when a pull request adds or changes an entry and has no
third line. It never fails for this. "none" is only for a change that leaves the wording alone:

    Maintainer review: in Linear    (or "none")
"""
import argparse
import datetime
import glob
import os
import posixpath
import re
import subprocess
import sys

FOLDER = "adr-decisions"
# Files that change with almost every entry, so a note about them would only be noise
FILE_NAME = re.compile(r"[\w./-]+\.(?:md|yml|yaml|py|txt)|LICENSE|\.gitignore")
CHANGE_OFTEN = {"SUMMARY.md", "README.md", f"{FOLDER}/README.md"}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def named_paths(text):
    """The files and folders named under "Documented in", in backticks, in a link or as plain words."""
    section = re.search(r"^### Documented in:?[ \t]*$(.*?)(?=^#{1,3} |\Z)", text, re.M | re.S)
    if not section or not section[1].strip():
        return None
    links = [t for t in re.findall(r"\]\(([^)#\s]+)", section[1]) if not re.match(r"[a-z]+:", t)]
    words = re.sub(r"\[([^\]]*)\]\([^)]*\)", " ", section[1])
    # A path in backticks, or a file name in plain text; "and/or" in plain text is not a path
    found = {t for t in re.findall(r"`([^`\s]+)`", words) if "/" in t or FILE_NAME.fullmatch(t)}
    found |= {t for t in re.split(r"[\s`;,()\"]+", words) if FILE_NAME.fullmatch(t.rstrip(".:"))}
    found = {t.rstrip(".:") for t in found}
    found |= {posixpath.normpath(posixpath.join(FOLDER, t)) for t in links}
    return {t for t in found if not re.search(r"[{}*]|\.\.\.", t)}


def check_folder(root="."):
    """(problems, {record: files it names}) for the records in root/adr-decisions."""
    fails, names, numbers = [], {}, {}

    def here(p):
        return os.path.join(root, p)

    with open(here(f"{FOLDER}/README.md"), encoding="utf-8") as f:
        index = f.read()
    records = {}
    for path in sorted(glob.glob(here(f"{FOLDER}/*.md"))):
        name = os.path.basename(path)
        if name != "README.md":
            try:
                with open(path, encoding="utf-8") as f:
                    records[name] = f.read()
            except UnicodeDecodeError:
                fails.append(f"{FOLDER}/{name}: save it as UTF-8 text")
    for name, text in records.items():
        p = f"{FOLDER}/{name}"
        if not re.match(r"\d{4}-[a-z0-9-]+\.md$", name):
            fails.append(f"{p}: name it with a four-digit number and a short title, such as 0024-short-title.md")
            continue
        number = name[:4]
        if number in numbers:
            fails.append(f"{p}: the number {number} is already used by {numbers[number]}; take the next free one")
        numbers[number] = p
        title = re.match(r"# (\d{4})\. (.+)", text)
        if not title or title[1] != number:
            fails.append(f"{p}: start it with the heading \"# {number}. The decision\"")
        elif f"- [{number}. {title[2].strip()}]({name})" not in index:
            fails.append(f"{FOLDER}/README.md: list \"- [{number}. {title[2].strip()}]({name})\"")
        status = re.search(r"^\*\*Status:\*\* *(.+)$", text, re.M)
        if not status or not re.match(r"(Proposed|Accepted|Superseded)\b", status[1]):
            fails.append(f"{p}: give it a status: Proposed, Accepted, or Superseded by a link to the new record")
        date = re.search(r"^\*\*Last updated:\*\* *(\d{4}-\d\d-\d\d)[ \t]*$", text, re.M)
        try:
            datetime.date.fromisoformat(date[1] if date else "")
        except ValueError:
            fails.append(f"{p}: give it a \"Last updated\" date written as YYYY-MM-DD")
        if status and status[1].startswith("Superseded"):
            new = re.search(r"\((?:\./)?(\d{4}-[a-z0-9-]+\.md)\)", status[1])
            if not new or new[1] not in records or new[1] == name:
                fails.append(f"{p}: link the record that supersedes it in its status")
            elif not re.search(rf"\((?:\./)?{re.escape(name)}\)", records[new[1]]):
                fails.append(f"{FOLDER}/{new[1]}: link back to {name}, which it supersedes")
            continue
        paths = named_paths(text)
        if paths is None:
            fails.append(f"{p}: add a \"### Documented in:\" section, naming the files that hold the decision")
            continue
        names[p] = paths
        for path in sorted(paths):
            if os.path.exists(here(path)) or git("-C", root, "check-ignore", "-q", path).returncode == 0:
                continue  # a file git ignores is a maintainer's own copy
            fails.append(f"{p}: \"Documented in\" names {path}, which does not exist; say where it is now, with a dated note")
    return fails, names


def outdated_notes(names, changed):
    """One note for each changed file that some records name, leaving out records changed with it."""
    for path in sorted(changed - CHANGE_OFTEN):
        records = sorted(r for r, paths in names.items() if path in paths and r not in changed)
        if records:
            yield f"this changes {path}. Are the records that name it still right? {', '.join(records)}"


def line_value(body, label):
    """What follows "Decisions:" or "Follow-ups:", without bold, backticks or a list mark; the last such line counts."""
    body = re.sub(r"<!--.*?(?:-->|\Z)", "", body.replace("\r\n", "\n"), flags=re.S)
    body = re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", "", body, flags=re.S | re.M)
    body = re.sub(r"[*_`]", "", body)
    values = re.findall(rf"^[ \t>+-]*(?:\d+[.)][ \t]+)?{label}[ \t]*:[ \t]*(.*?)[ \t.]*$", body, re.M | re.I)
    return values[-1] if values else ""


def check_description(body, numbers):
    fails = []
    decisions, follow_ups = line_value(body, "Decisions"), line_value(body, "Follow-ups")
    if not decisions:
        fails.append("the description needs a line \"Decisions:\" with the ADR numbers this adds or changes, or none")
    elif decisions.lower() != "none":
        # Record numbers start with 0, which keeps a year such as 2026 from being read as one
        found = re.findall(r"\b0\d{3}\b", decisions)
        if not found or not re.match(r"(?:ADRs?[ -]?)?0\d{3}\b", decisions, re.I):
            fails.append("\"Decisions:\" should start with ADR numbers, such as 0024, or say only: none")
        fails += [f"\"Decisions:\" names {n}, and there is no such record" for n in found if n not in numbers]
    one = r"(?:in Linear|#\d+)"
    if not follow_ups:
        fails.append("the description needs a line \"Follow-ups:\" saying in Linear, an issue such as #12, or none")
    elif not re.fullmatch(rf"none|{one}(?:(?:,| and|, and) *{one})*", follow_ups, re.I):
        fails.append("\"Follow-ups:\" should say only: in Linear, issue numbers such as #12, or none")
    return fails


def changed_entries(compare):
    """(added, changed): the entries a change since COMMIT adds, and those it edits. A pure move is neither."""
    diff = git("-c", "core.quotepath=off", "diff", "--name-status", "-M", compare)
    if diff.returncode:
        sys.exit(f"git could not compare with {compare}: {diff.stderr.strip()}")
    added, changed = [], []
    for line in diff.stdout.splitlines():
        kind, *paths = line.split("\t")
        path = paths[-1]
        if kind in ("D", "R100") or not path.endswith(".md") or path.endswith("README.md") or not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            top = re.match(r"---\n(.*?)\n---\n", f.read().replace("\r\n", "\n"), re.S)
        if top and re.search(r"^status:", top[1], re.M):  # only entries have a status in their frontmatter
            (added if kind == "A" else changed).append(path)
    return added, changed


def check_review(body, added, changed):
    """New and reworded entries go on the list of pages the maintainer still has to read."""
    if not added and not changed:
        return []
    value = line_value(body, "Maintainer review").lower()
    if value == "in linear" or (value == "none" and not added):
        return []
    if added:
        return [f"this adds {', '.join(added)}: put each new entry on the maintainer's reading list in Linear, "
                "then give the description a line that says only: Maintainer review: in Linear"]
    return ["this changes entries, so the description needs a line \"Maintainer review:\" saying only: in Linear, "
            "when a reworded page is on the maintainer's reading list, or none, when the wording is the same"]


def main():
    parser = argparse.ArgumentParser(description="Check the decision records and the pull request's description.")
    parser.add_argument("--compare", metavar="COMMIT", help="note records that a change since COMMIT may have made out of date")
    parser.add_argument("--pull-request", action="store_true", help="also check the description in PR_BODY")
    args = parser.parse_args()
    if not os.path.isdir(FOLDER):
        sys.exit("no adr-decisions folder found: run this from the repo root")
    fails, names = check_folder()
    if args.compare:
        diff = git("diff", "--name-only", args.compare)
        if diff.returncode:
            sys.exit(f"git could not compare with {args.compare}: {diff.stderr.strip()}")
        # The pull request check runs on its own as well, and would print every note twice
        for note in () if args.pull_request else outdated_notes(names, set(diff.stdout.splitlines())):
            print(f"::notice::{note}" if os.environ.get("GITHUB_ACTIONS") else f"note: {note}")
    if args.pull_request:
        numbers = {os.path.basename(p)[:4] for p in glob.glob(f"{FOLDER}/[0-9]*.md")}
        fails += check_description(os.environ.get("PR_BODY", ""), numbers)
        if args.compare:
            for note in check_review(os.environ.get("PR_BODY", ""), *changed_entries(args.compare)):
                print(f"::notice::{note}" if os.environ.get("GITHUB_ACTIONS") else f"note: {note}")
    for line in fails:
        print("PROBLEM:", line)
    print(f"decision records checked, {len(fails)} problems")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
