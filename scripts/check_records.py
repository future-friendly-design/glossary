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

With --pull-request it reads the pull request's description from the PR_BODY environment variable
and fails if one of these two lines is missing. GitHub asks this only of maintainers' own branches:

    Decisions: 0024                 (the records added or changed, or "none")
    Follow-ups: in Linear           (or issue numbers such as #12, or "none")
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
CHANGE_OFTEN = {"SUMMARY.md", "README.md", f"{FOLDER}/README.md"}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def named_paths(text):
    """The files and folders in backticks or links under "Documented in"."""
    section = re.search(r"^### Documented in:?[ \t]*$(.*?)(?=^#{1,3} |\Z)", text, re.M | re.S)
    if not section:
        return None
    found = {p for p in re.findall(r"`([^`\s]+)`", section[1]) if "/" in p or re.search(r"\.(md|yml|yaml|py|txt)$", p)}
    for link in re.findall(r"\]\(([^)#\s]+)", section[1]):
        if not re.match(r"[a-z]+:", link):
            found.add(posixpath.normpath(posixpath.join(FOLDER, link)))
    return {p for p in found if not re.search(r"[{}*]|\.\.\.", p) and not p.startswith("GITBOOK")}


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
            with open(path, encoding="utf-8") as f:
                records[name] = f.read()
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
        date = re.search(r"^\*\*Last updated:\*\* *(\S+)", text, re.M)
        try:
            datetime.date.fromisoformat(date[1] if date else "")
        except ValueError:
            fails.append(f"{p}: give it a \"Last updated\" date written as YYYY-MM-DD")
        if status and status[1].startswith("Superseded"):
            new = re.search(r"\((\d{4}-[a-z0-9-]+\.md)\)", status[1])
            if not new or new[1] not in records:
                fails.append(f"{p}: link the record that supersedes it in its status")
            elif f"({name})" not in records[new[1]]:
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


def check_description(body, numbers):
    fails = []
    decisions = re.search(r"^[ \t>*-]*Decisions:[ \t*]*(.*?)[ \t*]*$", body, re.M | re.I)
    follow_ups = re.search(r"^[ \t>*-]*Follow-ups:[ \t*]*(.*?)[ \t*]*$", body, re.M | re.I)
    if not decisions or not decisions[1]:
        fails.append("the description needs a line \"Decisions:\" with the ADR numbers this adds or changes, or none")
    elif not re.match(r"none\b", decisions[1], re.I):
        found = re.findall(r"\b\d{4}\b", decisions[1])
        if not found:
            fails.append("\"Decisions:\" should hold ADR numbers, such as 0024, or none")
        fails += [f"\"Decisions:\" names {n}, and there is no such record" for n in found if n not in numbers]
    if not follow_ups or not follow_ups[1]:
        fails.append("the description needs a line \"Follow-ups:\" saying in Linear, an issue such as #12, or none")
    elif not re.match(r"none\b", follow_ups[1], re.I) and not re.search(r"\blinear\b|#\d+", follow_ups[1], re.I):
        fails.append("\"Follow-ups:\" should say in Linear, name an issue such as #12, or say none")
    return fails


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
        for note in outdated_notes(names, set(diff.stdout.splitlines())):
            print(f"::notice::{note}" if os.environ.get("GITHUB_ACTIONS") else f"note: {note}")
    if args.pull_request:
        numbers = {os.path.basename(p)[:4] for p in glob.glob(f"{FOLDER}/[0-9]*.md")}
        fails += check_description(os.environ.get("PR_BODY", ""), numbers)
    for line in fails:
        print("PROBLEM:", line)
    print(f"decision records checked, {len(fails)} problems")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
