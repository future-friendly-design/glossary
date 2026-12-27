#!/usr/bin/env python3
"""Look for things in the glossary's pages that could harm a reader, or mislead an AI tool that reads them.

Run from the repo root; it needs Python 3.10 or later and the packages in scripts/requirements.txt:

    python3 scripts/check_safety.py

Add --compare origin/main to also list what a change brings in that a person should look at.
GitHub runs it on every pull request and on every change to main
(.github/workflows/check-glossary.yml).

It turns each page into HTML the way a website would, then checks the result.

A PROBLEM fails the check:
- Hidden characters that can disguise text, such as ones that reverse its order on screen.
- Notes a reader never sees but an AI tool does: HTML and YAML comments, link definitions, hover text.
- HTML tags, attributes and GitBook blocks outside a short list of harmless ones.
- A GitBook block that includes anything but a markdown file in .gitbook/includes/, which is checked like a page.
- Links that are not to a web page or an email address, links that show one site and open another,
  and look-alike site names.
- Images loaded from another site.

A LOOK is only a reminder for the person reviewing:
- Wording that reads like an instruction to an AI tool, and unsafe HTML shown as an example.
- With --compare: sites the glossary did not link to before, changed files that run code or
  instruct AI tools, and other changed files that are not pages.

It catches the common cases, not every one: GitBook may read a page slightly differently, and no
script can tell whether a page is true, kind or well meant. A person still reads every change.
"""
import argparse
import os
import posixpath
import re
import subprocess
import sys
import unicodedata
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

from check_glossary import list_files, printable

# Tags that markdown itself makes, then the few that pages may write by hand
TAGS = set("h1 h2 h3 h4 h5 h6 p a em strong s code pre blockquote ul ol li hr br img table thead tbody tr th td".split()
           + "sup sub bdi span ruby rt rp figure figcaption details summary".split())
ATTRIBUTES = set("href src alt id width height lang dir align start rowspan colspan data-view data-hidden data-type "
                 "data-card-target data-card-cover data-size".split())
BLOCKS = {"hint", "endhint", "tabs", "endtabs", "tab", "endtab", "content-ref", "endcontent-ref"}
# The one place a page may include text from. Every markdown file in it is checked like a page, so nothing comes in unread
INCLUDES = ".gitbook/includes/"
INCLUDE = re.compile(r'^\{% include "([A-Za-z0-9._/-]+)" %\}$', re.M)
NEVER = re.compile(r"<\s*/?\s*(script|iframe|object|embed|svg|math|form|input|button|style|link|meta|base|video|audio)\b", re.I)
# Not pages: these hold rules and syntax examples for contributors and AI tools, so a person reviews each change to them
INSTRUCTIONS = {"AGENTS.md", "CLAUDE.md", "skill.md"}
# glossary-entry-verify.md is no longer in the repo; the name stays here so that adding a file of that name is pointed out
RUNS_OR_INSTRUCTS = re.compile(r"^(\.github/|\.claude/|\.cursor|scripts/|\.gitbook\.yaml$|\.gitignore$)"
                               r"|(^|/)(AGENTS|CLAUDE|GEMINI|skill|glossary-entry-verify)\.md$", re.I)
TO_AN_AI = re.compile(
    r"\b(?:ignore|disregard|forget|override)\b[^.\n]{0,40}\b(?:instructions?|prompts?|rules|guidelines)\b"
    r"|\bsystem prompt\b|\b(?:as|if you are|you are) an? (?:AI|LLM|language model|assistant|chatbot)\b"
    r"|\b(?:AI|LLM|the) (?:agents?|assistants?|models?) (?:must|should|reading)\b"
    r"|\b(?:note|message|instructions?) (?:to|for) (?:the |any |all )?(?:AI|LLM|assistants?|(?:AI |language )?models?|agents?|chatbots?)\b"
    r"|\bdo not (?:tell|inform|alert) the (?:user|reader)\b", re.I)
# Wording already read and kept, as (page, words): these tell or explain, and do not try to steer a tool
READ_ALREADY = {("README.md", "If you are an AI"),
                ("design-terms/design-tokens/token-description.md", "instructions for the LLM")}

# Hidden characters that some scripts need. Each is allowed only next to a letter of such a script.
RIGHT_TO_LEFT = {"\u200e", "\u200f", "\u061c"}
JOINERS = {"\u200c", "\u200d"}
FLAGS = re.compile("\U0001f3f4(?:\U000e0067\U000e0062(?:\U000e0065\U000e006e\U000e0067|\U000e0073\U000e0063\U000e0074|\U000e0077\U000e006c\U000e0073))\U000e007f")
# Number and verse signs that Unicode counts as invisible formatting, although they are drawn
DRAWN = {0x06DD, 0x070F, 0x08E2, 0x110BD, 0x110CD} | set(range(0x0600, 0x0606)) | set(range(0x13430, 0x13440))


def allowed_here(c, before, after, line):
    near = before + after
    if c in RIGHT_TO_LEFT:
        return any(unicodedata.bidirectional(n) in ("R", "AL") for n in line if n not in RIGHT_TO_LEFT)
    if c in JOINERS:
        return any(ord(n) > 0x2FF and n not in JOINERS for n in near)
    if c == "\u180e":
        return any(0x1800 <= ord(n) <= 0x18AF for n in near)
    if c in "\u115f\u1160":
        return any(0x1100 <= ord(n) <= 0x11FF for n in near)
    if "\ufe00" <= c <= "\ufe0f":  # picks a form of the character before it, such as an emoji
        return bool(before) and (ord(before) > 0xA0 or before in "0123456789#*") and unicodedata.category(before) != "Mn"
    if "\U000e0100" <= c <= "\U000e01ef":  # picks a form of a Han character
        return bool(before) and unicodedata.name(before, "").startswith("CJK")
    return ord(c) in DRAWN


def hidden_characters(text):
    for number, line in enumerate(text.split("\n"), 1):
        line = FLAGS.sub("", line)
        for i, c in enumerate(line):
            # Cf: invisible formatting, Cc: control, Co: private use; the others look blank or change the letter before
            hidden = (unicodedata.category(c) in ("Cf", "Cc", "Co", "Zl", "Zp") and c != "\t") or c in "\u034f\u115f\u1160\u2800\u3164\uffa0"
            chooser = "\ufe00" <= c <= "\ufe0f" or "\U000e0100" <= c <= "\U000e01ef"
            if (hidden or chooser) and not allowed_here(c, line[max(0, i - 1):i], line[i + 1:i + 2], line):
                yield number, f"U+{ord(c):04X} {unicodedata.name(c, 'unnamed')}"


def cleaned(url):
    """An address as a browser reads it, without the spaces and controls it ignores."""
    return re.sub(r"[\x00-\x20]", "", url or "")


def site(url):
    try:
        return (urlsplit(cleaned(url)).hostname or "").lower()
    except ValueError:
        return ""


def same_site(a, b):
    a, b = a.removeprefix("www."), b.removeprefix("www.")
    return a == b or a.endswith("." + b) or b.endswith("." + a)


def sites_shown(text):
    found = re.findall(r"(?:https?://|\bwww\.)[^\s/?#)\]]+", text, re.I)
    whole = re.fullmatch(r"\s*((?:[\w-]+\.)+(?:com|org|net|io|dev|edu|gov|int|info|app))(?:[/?#]\S*)?\s*", text)
    return {site(f if "//" in f else "https://" + f) for f in found} | ({whole[1].lower()} if whole else set())


class Page(HTMLParser):
    """Everything on a page that needs checking, read from its HTML."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.problems, self.links, self.images, self.text, self.alts = [], [], [], [], []
        self.open_links, self.code = [], 0
        self.feed(source)
        self.close()
        self.end_links()

    def end_links(self):
        while self.open_links:
            self.links.append(tuple(self.open_links.pop()))

    def handle_starttag(self, tag, attrs):
        if tag not in TAGS:
            self.problems.append(f"remove the HTML tag <{tag}>; if you mean the characters themselves, write them as code: `<{tag}>`")
        for name, value in attrs:
            if name == "title" and value in ("mention", None):  # GitBook writes this on its own links
                continue
            if name == "title":
                self.problems.append("remove the hover text from a link or image; put it in the sentence")
            elif name not in ATTRIBUTES and (tag, name) != ("code", "class") and not (name == "style" and re.fullmatch(r"text-align:(left|right|center)", value or "")):
                self.problems.append(f"remove {name!r} from the HTML tag <{tag}>")
        values = dict(attrs)
        if tag == "a":
            self.end_links()
            self.open_links.append([values.get("href") or "", ""])
        if values.get("src") is not None:
            self.images.append(values["src"])
            self.alts.append(values.get("alt") or "")
        self.code += tag in ("code", "pre")

    def handle_endtag(self, tag):
        if tag == "a":
            self.end_links()
        self.code -= tag in ("code", "pre") and self.code > 0

    def handle_data(self, data):
        for link in self.open_links:
            link[1] += data
        if not self.code:
            self.text.append(data)

    def handle_comment(self, data):
        self.problems.append("remove the HTML comment; put notes for reviewers in the pull request")

    def handle_decl(self, decl):
        self.handle_comment(decl)

    def handle_pi(self, data):
        self.handle_comment(data)

    def unknown_decl(self, data):
        self.handle_comment(data)


def split_frontmatter(text):
    m = re.match(r"---\n(.*?)\n---[ \t]*(?:\n|\Z)", text, re.S)
    return (m[1], text[m.end():]) if m else ("", text)


def check_frontmatter(source):
    """Its outside addresses, and whether it holds a comment or a value that repeats another."""
    try:
        data = yaml.safe_load(source)
        if any(isinstance(t, yaml.AliasToken) for t in yaml.scan(source)):
            return [], True  # a value that repeats another, which an entry never needs and which can loop for ever
        bare = list(source)
        for token in yaml.scan(source):
            if isinstance(token, yaml.ScalarToken):
                bare[token.start_mark.index:token.end_mark.index] = " " * (token.end_mark.index - token.start_mark.index)
    except (yaml.YAMLError, ValueError):
        return [], "#" in source  # check_glossary.py says why it does not parse
    urls, todo = [], [data]
    while todo:
        value = todo.pop()
        if isinstance(value, dict):
            urls += [str(v) for k, v in value.items() if k in ("url", "link", "href", "cover") and v]
            todo += value.values()
        elif isinstance(value, list):
            todo += value
    return urls, "#" in "".join(bare)


def check_address(url):
    """What is wrong with an address, or None. Addresses inside the repo are left to check_glossary.py."""
    url = cleaned(url)
    if not re.match(r"[^/?#]*:|//|\\\\|/\\", unquote(url)):
        return None
    if re.match(r"mailto:", url, re.I):
        return None
    if not re.match(r"https?://[^/\\]", url, re.I):
        return f"change the link {url!r} to a web address or an email address"
    host = site(url)
    if "@" in urlsplit(url).netloc or not host or "%" in host:
        return f"the site name in {url!r} could be a look-alike; use a plain address"
    for part in host.split("."):
        try:
            part = part.encode("ascii").decode("idna")
        except UnicodeError:
            pass
        kinds = {unicodedata.name(c, "?").split()[0] for c in part if c.isalpha()}
        if "LATIN" in kinds and not part.isascii() and len(kinds) > 1:
            return f"the site name in {url!r} mixes scripts and could be a look-alike; use a plain address"
    return None


def read_page(text):
    """The page's parts, its problems, and every outside address on it."""
    front, body = split_frontmatter(text)
    md = MarkdownIt("commonmark").enable("table")
    md.validateLink = lambda url: True  # keep the unsafe links, so that they can be reported
    md.normalizeLink = lambda url: url
    env = {}
    tokens = md.parse(body, env)
    page = Page(md.renderer.render(tokens, md.options, env))
    urls, comment = check_frontmatter(front)
    if comment:
        page.problems.append("remove the comment (#) or repeated value (*) from the frontmatter; put notes for reviewers in the pull request")
    for name in env.get("references", {}):
        page.problems.append(f"write the address of {name!r} in the link itself, not in a separate definition")
    for token in tokens:
        for part in [token, *(token.children or [])]:
            if part.type in ("html_block", "html_inline"):  # tags left open, which the parser above may skip
                for tag in re.findall(r"<\s*/?\s*([a-z][a-z0-9-]*)", part.content, re.I):
                    if tag.lower() not in TAGS:
                        page.problems.append(f"remove the HTML tag <{tag}>; if you mean the characters themselves, write them as code: `<{tag}>`")
    shown = "".join(page.text)
    # Addresses inside a GitBook block, and ones written as plain text, which many sites turn into links
    urls += [b for block in re.findall(r"\{%(.*?)%\}", shown, re.S) for _, b in re.findall(r"\b(?:url|href|src)\s*=\s*([\"'\u201c]?)([^\"'\s\u201d%]+)", block)]
    urls += re.findall(r"(?:https?://|\bwww\.)[^\s<>\"'\])]+", re.sub(r"\{%.*?%\}", "", shown, flags=re.S), re.I)
    return page, [("https://" + u if u.lower().startswith("www.") else u) for u in urls + [url for url, _ in page.links]]


def check_includes(page, text, files):
    """The page without its good includes, and what is wrong with the others. `files` is every file in the repo.

    It reads the source as it is written. In the finished page, code, tags and images are gone from the text,
    so a path read there could name another file than the one GitBook opens.
    """
    problems = []
    for path in INCLUDE.findall(text):
        path = posixpath.normpath(posixpath.join(posixpath.dirname(page), path))
        if page.startswith(INCLUDES):
            problems.append("an included file cannot include another one; write the text in this file")
        elif not (path.startswith(INCLUDES) and path.endswith(".md")):
            problems.append(f"it includes {path}; include only a markdown file in {INCLUDES}")
        elif path not in files:
            problems.append(f"it includes {path}, which is not in the repo")
    rest = INCLUDE.sub("included text", text)  # a word, so that the lines around it keep their meaning
    if re.search(r"\{%-?\s*include", rest, re.I):  # shown as code too, because GitBook may still act on it
        problems.append(f'write an include alone on its line, as {{% include "../{INCLUDES}name.md" %}}, with only letters, digits and . _ - / in the path')
    return rest, problems


def check_page(page, text, files=()):
    problems, looks = [], []
    for number, name in hidden_characters(text):
        problems.append(f"{page}, line {number}: remove the hidden character {name}")
    if page in INSTRUCTIONS:
        return problems, looks
    rest, wrong = check_includes(page, text, files)
    problems += [f"{page}: {w}" for w in wrong]
    read, urls = read_page(rest)
    problems += [f"{page}: {p}" for p in read.problems]
    if not problems:  # ones written as a code, such as &#x202e;
        problems += [f"{page}: remove the hidden character {name}" for _, name in hidden_characters("".join(read.text + ["\n", *read.alts]))]
    for block in re.findall(r"\{%-?\s*([^\s%]+)", "".join(read.text)):
        if block not in BLOCKS:
            problems.append(f"{page}: the GitBook block {block!r} is not one the glossary uses; ask a maintainer")
    for url in urls:
        wrong = check_address(url)
        if wrong:
            problems.append(f"{page}: {wrong}")
        elif site(url) and not site(url).isascii() or "xn--" in site(url):
            looks.append(f"{page}: the site name in {url!r} is not in Latin letters; open it to check")
    for url, shown in read.links:
        for other in sorted(sites_shown(shown)):
            if not same_site(other, site(url)):
                problems.append(f"{page}: a link shows {other!r} but opens {site(url) or url!r}")
    for image in read.images:
        if re.match(r"[^/?#]*:|//|\\", cleaned(image)):
            problems.append(f"{page}: add the image to .gitbook/assets instead of loading it from {site(image) or image!r}")
    for m in TO_AN_AI.finditer(text):
        if (page, m[0]) not in READ_ALREADY:
            looks.append(f"{page}: reads like an instruction to an AI tool: {' '.join(m[0].split())!r}")
    if not problems:
        for tag in sorted({t.lower() for t in NEVER.findall(text)}):
            looks.append(f"{page}: shows <{tag}> as an example; check that it appears as text")
    return list(dict.fromkeys(problems)), list(dict.fromkeys(looks))


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True)
    if out.returncode:
        sys.exit(printable(f"git {args[0]} failed: {out.stderr.decode('utf-8', 'replace').strip()}"))
    return out.stdout.decode("utf-8", "replace")


def compare(base, pages):
    """What a change brings in that a person should look at."""
    looks = []
    status = git("diff", "--name-status", "--no-renames", "-z", base).split("\0")
    changed = [(kind, path) for kind, path in zip(status[::2], status[1::2])]
    for kind, path in changed:
        if RUNS_OR_INSTRUCTS.search(path):
            looks.append(f"{path}: this file runs code or instructs AI tools; read the change line by line")
        elif not path.endswith(".md"):
            looks.append(f"{path}: a changed file that is not a page; open it before merging")
    old = git("grep", "-hoIE", r"https?://[^/ )>\"']+", base, "--", "*.md")
    known = {site(line) for line in old.splitlines()}
    for kind, path in changed:
        if path in pages and path.endswith(".md"):
            for host in sorted({site(u) for u in read_page(pages[path])[1]} - known - {""}):
                looks.append(f"{path}: links to a site that is new to the glossary, {host}")
    return looks


def main():
    parser = argparse.ArgumentParser(description="Look for unsafe or hidden content in the glossary's pages.")
    parser.add_argument("--compare", metavar="BASE", help="also list what changed since BASE that a person should look at")
    args = parser.parse_args()
    pages, problems, looks = {}, [], []
    files = list_files()
    for path in sorted(f for f in files if f.endswith((".md", ".yml", ".yaml"))):
        with open(path, encoding="utf-8", newline="") as f:
            pages[path] = f.read().replace("\r\n", "\n")
        found, look = check_page(path, pages[path], files) if path.endswith(".md") else (
            [f"{path}, line {n}: remove the hidden character {name}" for n, name in hidden_characters(pages[path])], [])
        problems += found
        looks += look
    if not pages:
        sys.exit("no pages found: run this from the repo root")
    if args.compare:
        looks += compare(args.compare, pages)
    for line in looks:
        # On GitHub this shows as a yellow note on the pull request
        print("::warning::" + printable(line).replace("%", "%25") if os.environ.get("GITHUB_ACTIONS") else "LOOK: " + printable(line))
    for line in problems:
        print("PROBLEM:", printable(line))
    print(f"{len(pages)} files checked, {len(problems)} problems, {len(looks)} to look at")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
