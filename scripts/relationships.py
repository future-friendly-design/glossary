#!/usr/bin/env python3
"""One table of how every entry is connected to others, built from the pages. Never edit the table: change the page.

Run from the repo root:

    python3 scripts/relationships.py            write relationships.html, a table to filter in a browser, and relationships.csv
    python3 scripts/relationships.py FOLDER     write them in that folder

Both files are ignored by git, so run it again whenever you want a fresh one. Each row is one term as seen from one page:

    From, To       the page, and the term it is connected to, with the section each one is in
    Kind           Group: in a group, with a reason
                   Parent: the term above this one, from `child_of`
                   Backlink only: that page links here, and this page does not sort it into a group
                   Linked, no reason yet: the page still has an older list, or names the term only to tell the two apart
    Goal, Question, Reason   from the group's label and the words beside the term
    Parent, Contrast         yes, when `child_of` or `contrasts_with` names the term
    Links back     yes, when the other page's own text, tables or groups link here
"""
import csv
import json
import os
import posixpath
import re
import sys

import backlinks
import references
from check_glossary import as_list, frontmatter

COLUMNS = ("From", "From section", "To", "To section", "Kind", "Goal", "Question", "Reason", "Parent", "Contrast", "Links back")
FILTERS = ("From", "To", "From section", "To section", "Kind", "Goal", "Parent", "Contrast", "Links back")
NAMES = ("relationships.html", "relationships.csv")


def words(page, text):
    """A reason as a reader sees it."""
    text = re.sub(r"\[((?:\\.|[^\]\\])+)\]\([^()\s]+\)", r"\1", re.sub(r"<sup>.*?</sup>", "", text))
    text = re.sub(r"(`+|\*\*|\*)(.+?)\1", r"\2", text.strip().lstrip(":").strip())
    return backlinks.plain(text)


def rows(site):
    paths = {posixpath.basename(p)[:-3]: p for p in site.text}
    section = site.section.get

    def name(p):
        return backlinks.term(p, site.text[p])

    found = []
    for page in sorted(site.text, key=lambda p: (name(p).casefold(), p)):
        data = frontmatter(site.text[page])[0]
        parent = data.get("child_of") if isinstance(data.get("child_of"), str) else None
        contrast = {paths.get(s) for s in as_list(data.get("contrasts_with")) if isinstance(s, str)}
        parent, new = paths.get(parent), references.has_layout(site.text[page])
        seen = {}
        for goal, question, _, items, _ in references.groups(page, site.text[page]) if new else ():
            for _, path, reason in items:
                if path in site.text:
                    seen.setdefault(path, ("Group", goal, question or "", words(page, reason)))
        if parent:
            seen.setdefault(parent, ("Parent", "", "", ""))
        back = {p for p in site.links if p != page and page in site.links[p]}
        for path in sorted((site.links[page] & site.text.keys()) | (contrast - {None}) | (back if new else set())):
            if path != page:
                only = new and path not in site.links[page]
                seen.setdefault(path, ("Backlink only" if only else "Linked, no reason yet", "", "", ""))
        for path, (kind, goal, question, reason) in sorted(seen.items(), key=lambda i: (name(i[0]).casefold(), i[0])):
            found.append((name(page), section(page, ""), name(path), section(path, ""), kind, goal, question, reason,
                          "yes" if path == parent else "", "yes" if path in contrast else "", "yes" if path in back else ""))
    return found


PAGE = """<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Glossary relationships</title>
<style>
:root { color-scheme: light dark; font: 16px/1.5 system-ui, sans-serif }
body { margin: 1.5rem }
form { display: flex; flex-wrap: wrap; gap: .75rem; margin: 1rem 0 }
label { display: grid; font-size: .875rem }
input, select, button { font: inherit; padding: .25rem .5rem; max-width: 16rem }
button { align-self: end }
table { border-collapse: collapse; width: 100% }
th, td { text-align: start; vertical-align: top; padding: .5rem; border-bottom: 1px solid color-mix(in srgb, currentColor 25%, transparent) }
th { position: sticky; top: 0; background: Canvas }
th:nth-child(8) { min-width: 18rem }
th:nth-child(n + 6):nth-child(-n + 7) { min-width: 9rem }
</style>
<h1>How the glossary's terms are connected</h1>
<p>Built from the pages by <code>scripts/relationships.py</code>. To change a row, change the page and run it again.</p>
<form id="filters"><label>Find a word or a term <input type="search" id="find"></label></form>
<p id="count" role="status"></p>
<table><thead><tr id="head"></tr></thead><tbody id="body"></tbody></table>
<button type="button" id="more" hidden>Show 500 more</button>
<script>
const columns = COLUMNS, filters = FILTERS, rows = ROWS
const $ = id => document.getElementById(id), make = (tag, text) => Object.assign(document.createElement(tag), { textContent: text })
let limit = 500
const picks = filters.map(name => {
  const at = columns.indexOf(name), label = make('label', name + ' '), select = document.createElement('select')
  select.append(new Option('All', '*'))
  for (const value of [...new Set(rows.map(r => r[at]))].sort((a, b) => a.localeCompare(b, 'en'))) select.append(new Option(value || '(empty)', value))
  label.append(select); $('filters').append(label)
  return [at, select]
})
const clear = make('button', 'Clear'); clear.type = 'reset'; $('filters').append(clear)
columns.forEach(name => { const th = make('th', name); th.scope = 'col'; $('head').append(th) })
function draw() {
  const text = $('find').value.trim().toLowerCase()
  const shown = rows.filter(r => picks.every(([at, s]) => s.value === '*' || r[at] === s.value) && (!text || r.join(' ').toLowerCase().includes(text)))
  $('body').replaceChildren(...shown.slice(0, limit).map(r => { const tr = document.createElement('tr'); tr.append(...r.map(v => make('td', v))); return tr }))
  $('count').textContent = `${shown.length} of ${rows.length} rows` + (shown.length > limit ? `, showing the first ${limit}` : '')
  $('more').hidden = shown.length <= limit
}
$('filters').addEventListener('input', () => { limit = 500; draw() })
$('filters').addEventListener('reset', () => setTimeout(() => { limit = 500; draw() }))
$('filters').addEventListener('submit', e => e.preventDefault())
$('more').addEventListener('click', () => { limit += 500; draw() })
draw()
</script>
</html>
"""


def as_script(value):
    """JSON that can sit inside a <script>, whatever a page holds."""
    return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


def main():
    if len(sys.argv) > 2 or sys.argv[1:2] and sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    folder = sys.argv[1] if len(sys.argv) == 2 else "."
    if not os.path.isdir(folder):
        sys.exit(f"there is no folder {folder}")
    found = rows(backlinks.load()[0])
    page = PAGE
    for word, value in (("COLUMNS", COLUMNS), ("FILTERS", FILTERS), ("ROWS", found)):
        page = page.replace(f"= {word}", "= " + as_script(value), 1)
    with open(os.path.join(folder, NAMES[0]), "w", encoding="utf-8") as f:
        f.write(page)
    with open(os.path.join(folder, NAMES[1]), "w", encoding="utf-8-sig", newline="") as f:
        out = csv.writer(f)
        out.writerow(COLUMNS)
        # A spreadsheet would run a cell that starts with one of these as a formula
        out.writerows([("'" + v if v[:1] in "=+-@" and v else v) for v in row] for row in found)
    print(f"{len(found)} rows written to {' and '.join(os.path.join(folder, n) for n in NAMES)}")


if __name__ == "__main__":
    main()
