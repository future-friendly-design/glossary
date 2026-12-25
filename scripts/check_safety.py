#!/usr/bin/env python3
"""Look for things in the glossary's pages that could harm a reader, or mislead an AI tool that reads them.

Run from the repo root; it needs Python 3.9 or later with PyYAML:

    python3 scripts/check_safety.py

Add --compare origin/main to also list what a change brings in that a person should look at.
GitHub runs it on every pull request and on every change to main
(.github/workflows/check-glossary.yml).

A PROBLEM fails the check:
- Hidden characters that can disguise text, such as ones that reverse its order on screen.
- HTML comments, which readers never see but AI tools do.
- HTML tags, attributes and GitBook blocks outside a short list of harmless ones.
- Links that are not to a web page or an email address, links that show one site and open another, and look-alike site names.
- Images loaded from another site.

A LOOK is only a reminder for the person reviewing:
- Wording that reads like an instruction to an AI tool.
- With --compare: sites the glossary did not link to before, changed files that run code or
  instruct AI tools, and new files that are not pages.

It cannot tell whether a page is true, kind or well meant. A person still reads every change.
"""
import argparse
import os
import re
import subprocess
import sys
import unicodedata
from urllib.parse import urlsplit

from check_glossary import list_files, without_code

TAGS = {"sup", "sub", "bdi", "br", "p", "a", "img", "figure", "figcaption", "ul", "ol", "li", "details", "summary",
        "table", "thead", "tbody", "tr", "th", "td", "strong", "em", "code"}
ATTRIBUTES = {"href", "src", "alt", "id", "title", "width", "height", "lang", "dir", "align", "data-view",
              "data-hidden", "data-type", "data-card-target", "data-card-cover", "data-size"}
BLOCKS = {"hint", "endhint", "tabs", "endtabs", "tab", "endtab", "content-ref", "endcontent-ref"}
# Not pages: these hold rules and syntax examples for contributors and AI tools, so a person reviews each change to them
INSTRUCTIONS = {"AGENTS.md", "CLAUDE.md", "skill.md", "glossary-entry-verify.md"}
RUNS_OR_INSTRUCTS = re.compile(r"^(\.github/|\.claude/|scripts/|\.gitbook\.yaml$|\.gitignore$)|(^|/)(AGENTS|CLAUDE|GEMINI|skill|SKILL|glossary-entry-verify)\.md$|(^|/)\.cursor", re.I)
# Letters that join or stay apart in some scripts: fine beside a letter of such a script, suspicious in plain Latin text
JOINERS = {"\u200c", "\u200d"}
TO_AN_AI = re.compile(
    r"\b(?:ignore|disregard|forget|override)\b[^.\n]{0,40}\b(?:instructions?|prompts?|rules|guidelines)\b"
    r"|\bsystem prompt\b|\b(?:as|if you are|you are) an? (?:AI|LLM|language model|assistant|chatbot)\b"
    r"|\b(?:AI|LLM) (?:agents?|assistants?|models?) (?:must|should|reading)\b|\bdo not (?:tell|inform|alert) the (?:user|reader)\b", re.I)


# Wording already read and kept: README.md tells AI tools how to look up a term
READ_ALREADY = {("README.md", "If you are an AI")}


def hidden_characters(text):
    for number, line in enumerate(text.split("\n"), 1):
        for i, c in enumerate(line):
            if c in JOINERS and any(ord(n) > 0x2FF and n not in JOINERS for n in line[max(0, i - 1):i + 2]):
                continue
            # Cf: invisible formatting, Cc: control, Co: private use, Cn: unassigned; the rest look blank but are letters
            if (unicodedata.category(c) in ("Cf", "Cc", "Co", "Cn") and c != "\t") or c in "\u115f\u1160\u2800\u3164\uffa0":
                yield number, f"U+{ord(c):04X} {unicodedata.name(c, 'unnamed')}"


def site(url):
    try:
        return (urlsplit(url).hostname or "").lower()
    except ValueError:
        return ""


def urls_in(text):
    """Every outside address on a page, in links, HTML and frontmatter."""
    found = re.findall(r"\]\(\s*<?([^\s)>]+)", text) + re.findall(r"^\s*\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)", text, re.M)
    found += [b for _, b in re.findall(r"\b(?:href|src|url)\s*=\s*([\"'])(.*?)\1", text, re.I)]
    found += re.findall(r"^[\s-]*(?:url|link):\s*[\"']?([^\s\"']+)", text, re.M)
    found += re.findall(r"<([a-z][a-z0-9+.-]*:[^>\s]+)>", text, re.I) + re.findall(r"(?<![\w(\[\"'<])https?://[^\s)>\]\"']+", text)
    return [u for u in found if re.match(r"[a-z][a-z0-9+.-]*:|//", u, re.I)]


def check_page(page, text):
    problems, looks = [], []
    for number, name in hidden_characters(text):
        problems.append(f"{page}, line {number}: remove the hidden character {name}")
    if page in INSTRUCTIONS:
        return problems, looks
    body = without_code(text)
    if "<!--" in body:
        problems.append(f"{page}: remove the HTML comment; put notes for reviewers in the pull request")
    for tag, rest in re.findall(r"<([a-z][a-z0-9-]*)((?:\s[^<>]*)?)/?>", body, re.I):
        if tag.lower() not in TAGS:
            problems.append(f"{page}: remove the HTML tag <{tag}>")
        for name in re.findall(r"([a-z][a-z0-9:-]*)\s*=", re.sub(r"\"[^\"]*\"|'[^']*'", "", rest), re.I):
            if name.lower() not in ATTRIBUTES:
                problems.append(f"{page}: remove {name!r} from the HTML tag <{tag}>")
    for block in re.findall(r"\{%-?\s*([\w-]+)", body):
        if block not in BLOCKS:
            problems.append(f"{page}: the GitBook block {block!r} is not one the glossary uses; ask a maintainer")
    for url in urls_in(body):
        host = site(url)
        if not re.match(r"https?://|mailto:", url, re.I):
            problems.append(f"{page}: change the link {url!r} to a web address or an email address")
        elif not url.lower().startswith("mailto:") and (not re.fullmatch(r"[a-z0-9.-]+", host) or "xn--" in host or "@" in urlsplit(url).netloc):
            problems.append(f"{page}: the site name in {url!r} could be a look-alike; use a plain address")
    for shown, url in re.findall(r"\[<?(https?://[^\]\s>]+)>?\]\(\s*<?([^\s)>]+)", body):
        if site(shown) != site(url):
            problems.append(f"{page}: a link shows {site(shown)!r} but opens {site(url) or url!r}")
    images = re.findall(r"!\[[^\]]*\]\(\s*<?([^\s)>]+)", body) + [b for _, b in re.findall(r"<img\b[^>]*?\bsrc\s*=\s*([\"'])(.*?)\1", body, re.I)]
    for image in images:
        if re.match(r"[a-z][a-z0-9+.-]*:|//", image, re.I):
            problems.append(f"{page}: add the image to .gitbook/assets instead of loading it from {site(image) or image!r}")
    for m in TO_AN_AI.finditer(text):
        if (page, m[0]) not in READ_ALREADY:
            looks.append(f"{page}: reads like an instruction to an AI tool: {' '.join(m[0].split())!r}")
    return problems, looks


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True)
    if out.returncode:
        sys.exit(f"git {args[0]} failed: {out.stderr.decode('utf-8', 'replace').strip()}")
    return out.stdout.decode("utf-8", "replace")


def compare(base, pages):
    """What a change brings in that a person should look at."""
    looks = []
    status = git("diff", "--name-status", "--no-renames", "-z", base).split("\0")
    changed = list(zip(status[::2], status[1::2]))
    for kind, path in changed:
        if RUNS_OR_INSTRUCTS.search(path):
            looks.append(f"{path}: this file runs code or instructs AI tools; read the change line by line")
        elif kind == "A" and not path.endswith(".md"):
            looks.append(f"{path}: a new file that is not a page; open it before merging")
    old = git("grep", "-hoIE", r"https?://[^/ )>\"']+", base, "--", "*.md")
    known = {site(line) for line in old.splitlines()}
    for kind, path in changed:
        if path in pages:
            for host in sorted({site(u) for u in urls_in(pages[path])} - known - {""}):
                looks.append(f"{path}: links to a site that is new to the glossary, {host}")
    return looks


def main():
    parser = argparse.ArgumentParser(description="Look for unsafe or hidden content in the glossary's pages.")
    parser.add_argument("--compare", metavar="BASE", help="also list what changed since BASE that a person should look at")
    args = parser.parse_args()
    pages, problems, looks = {}, [], []
    for path in sorted(f for f in list_files() if f.endswith((".md", ".yml", ".yaml"))):
        with open(path, encoding="utf-8") as f:
            pages[path] = f.read()
        found, look = check_page(path, pages[path]) if path.endswith(".md") else (
            [f"{path}, line {n}: remove the hidden character {name}" for n, name in hidden_characters(pages[path])], [])
        problems += found
        looks += look
    if not pages:
        sys.exit("no pages found: run this from the repo root")
    if args.compare:
        looks += compare(args.compare, pages)
    for line in looks:
        # On GitHub this shows as a yellow note on the pull request
        note = line.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        print(f"::warning::{note}" if os.environ.get("GITHUB_ACTIONS") else f"LOOK: {line}")
    for line in problems:
        print("PROBLEM:", line)
    print(f"{len(pages)} files checked, {len(problems)} problems, {len(looks)} to look at")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
