"""What the other scripts share: listing the repo's files, and reading the links on a page."""
import os
import posixpath
import re
import subprocess
import sys
import urllib.parse

# The section's text, up to the next heading. GitBook can leave "&#x20;" or an <a> anchor after a heading.
RELATED_SECTION = re.compile(r"^#{2,3} Related terms and mentions(?:[ \t]|&#x20;|<a\b.*?</a>)*$(.*?)(?=^#{1,6} |\Z)", re.M | re.S)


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
