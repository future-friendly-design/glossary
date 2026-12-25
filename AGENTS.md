# Working in this repo with an AI agent

This file is for contributors using an AI coding assistant (Claude Code or similar).
The human-facing guide is [CONTRIBUTING.md](CONTRIBUTING.md), and it is the source of truth for the entry format and how to propose or edit a term.
Read it first.
The notes below are the operational rules an agent most often gets wrong.
If you are using the glossary to answer a question, not editing it, the next section is all you need.

## How to look something up
- **By slug:** the filename is the slug (lowercase, hyphenated) and is used only once, so search every folder for it: `git ls-files '*/grapheme-cluster.md'`.
- **By name or alias:** each entry's frontmatter holds its `term` and its `aliases` (other names for the same thing), and `tool_names` on a few entries.
  A plain text search finds both, for example `git grep -il "user-perceived character" -- '*.md'`; prefer the entry whose frontmatter matches over pages that only mention the words.
- **By topic:** [SUMMARY.md](SUMMARY.md) lists every entry under its section, and each section's `README.md` introduces its terms.
- **If nothing matches,** the glossary has no entry for it yet; say so rather than treating a nearby term as the same thing.

What the page sections hold (a page has only the ones it needs, and some add their own):

| Section | What it holds |
| --- | --- |
| Definition | What the term is; `summary` in the frontmatter is a short version |
| Why it matters in design systems | Where it shows up in real work |
| Example | A concrete case |
| Also called | What tools and specs call it |
| Common mistake | The pitfall practitioners hit |
| In practice | What to do about it in design, code and content |
| Related terms and mentions | Links to connected entries |
| Further reading | Pages to learn more from |
| Sources | The numbered sources behind the small raised numbers in the text, most with the quoted words and a link |

To back up a fact, quote and link the source listed under Sources, not only the glossary page.

**What `status` tells you:** it runs `drafted`, `voice-passed`, `expert-reviewed`, `published` (see [CONTRIBUTING.md](CONTRIBUTING.md)).
`voice-passed` means the writing has been edited for voice.
It does not mean a subject-matter expert has checked the facts; that is `expert-reviewed`, and only `published` is safe to treat as final.
Almost every entry is `voice-passed` today, so treat specifics as provisional and tell the person you are helping that they have not been expert-reviewed.
A `drafted` page may be only a placeholder.

## Source of truth
- Each term is one markdown file named `{slug}.md`, under `language-terms/`, `design-terms/`, `programming-terms/` or `terms/`; the filename is the slug.
- Those files are the content source of truth.
  Do not rewrite an entry's meaning to make an unrelated change.
- Layout is by topic: most entries are in topic subfolders (for example `language-terms/writing-systems-and-scripts/`) with a `README.md` landing page, some are directly in `design-terms/`, and only a few remain flat in `terms/`.
  This is where the move described in ADR 0011 has reached, and pages keep moving in GitBook, so find a file by its slug rather than assuming its folder; see [adr-decisions/0011](adr-decisions/0011-linguistic-clusters-as-dedicated-sections.md) and `HANDOVER.md` (a maintainer's local file, not in the repo).
  The slug stays stable when a file moves.

## Frontmatter must be strict-YAML-safe (the sync depends on it)
This content publishes through GitBook Git Sync, which parses strictly.
One malformed file fails the entire sync, not just that page.
- **Quote any frontmatter value** containing a colon-space (`: `), a leading special character (`@ \` # ! & * | > % ?`), or a wrapping quote.
  Double quotes, escape interior `"`.
  The usual culprit is `summary` (prose, often has a colon).
- **Author frontmatter values on one line** (especially `summary`).
  Note: GitBook itself re-folds `summary` into a `>-` block scalar on every editor save, and those pages render and register fine, so a folded `>-` summary is harmless and not worth chasing (flattening it just gets undone on the next GitBook edit).
  What to still avoid is a genuinely multi-line *literal* (`|`) value or a folded value that a strict YAML loader can't parse; keep the value semantically single-line.
- **Validate before opening a PR:** every file's frontmatter parses under a strict YAML loader, no `[[` remains in any body, and every relative link resolves to a real file.
  Run the script below from the repo root; it needs Python with PyYAML, covers every entry in every folder (new files included), and exits with an error if anything fails.

```bash
python3 - <<'PY'
import os, posixpath, re, subprocess, sys, urllib.parse, yaml
out = subprocess.run(["git", "ls-files", "-coz", "--exclude-standard"], capture_output=True, check=True).stdout
files = {f for f in out.decode("utf-8").split("\0") if f and os.path.isfile(f)}
folders = {posixpath.dirname(f) for f in files if posixpath.basename(f) == "README.md"}
# skill.md is GitBook's own syntax reference, so its links are only examples
pages = sorted(f for f in files if f.endswith(".md") and f != "skill.md")
slugs, fails = {}, []
for p in pages:
    s = open(p, encoding="utf-8").read()
    # An entry is any page in a *-terms/ or terms/ folder that is not a landing page
    entry = p.split("/")[0].endswith("terms") and posixpath.basename(p) != "README.md"
    if entry or s.startswith("---\n"):
        m = re.match(r"---\n(.*?)\n---(?:\n|$)", s, re.S)
        try: data = yaml.safe_load(m.group(1)) if m else None
        except yaml.YAMLError as e: data = None; fails.append(f"YAML FAIL {p}: {e}")
        else:
            if not isinstance(data, dict): fails.append(f"NO FRONTMATTER {p}")
        if entry and isinstance(data, dict):
            slug = data.get("slug")
            if slug != posixpath.basename(p)[:-3]: fails.append(f"SLUG IS NOT THE FILENAME {p}: {slug}")
            if slug in slugs: fails.append(f"SLUG USED TWICE {p}: {slugs[slug]}")
            slugs[slug] = p
    body = re.sub(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", "", s, flags=re.S | re.M)
    body = re.sub(r"`[^`\n]*`", "", body)
    if "[[" in body: fails.append(f"WIKILINK LEFT {p}")
    links = re.findall(r"\]\(\s*<?([^\s)>]+)", body) + re.findall(r"\b(?:href|src|url)=\"([^\"]+)\"", body)
    for link in links:
        if re.match(r"[a-z][a-z0-9+.-]*:|//|#", link, re.I): continue
        target = urllib.parse.unquote(re.split(r"[?#]", link)[0])
        path = posixpath.normpath(posixpath.join(posixpath.dirname(p), target))
        if path not in files and ("" if path == "." else path) not in folders: fails.append(f"BROKEN LINK {p}: {link}")
print("\n".join(fails + [f"{len(slugs)} entries and {len(pages)} pages checked, {len(fails)} problems"]))
sys.exit(bool(fails) or not slugs)
PY
```

## Links between entries
- Use relative markdown links, never Obsidian-style `[[wiki-links]]` (GitBook renders those as literal text).
  Link a sibling entry by filename: `[Display](slug.md)`, and an entry in another folder by its relative path: `[Script](../../language-terms/writing-systems-and-scripts/script.md)`.
- In the `Key terms` and `Related terms` lists, use the target entry's display name, e.g. `[Code point](code-point.md)`.
  In inline prose, use the wording that reads naturally in the sentence, e.g. `the work that makes [localization](localization.md) possible`.

## GitBook syntax (custom blocks)
Entries are plain markdown today.
If you add GitBook custom blocks (hints, tabs, cards, content-refs, includes) or touch `.gitbook.yaml` / `SUMMARY.md` config, read `skill.md` in the repo root for the correct GitBook-flavored syntax before authoring them.

> Maintainers: `skill.md` is GitBook's official, maintained syntax reference.
> Keep a copy committed in the repo root and refresh it from GitBook's docs (https://gitbook.com/docs/creating-content/ai-coding-assistants-and-skillmd) when GitBook ships new block types.
> Do not hand-write or paraphrase it; the file stays verbatim, so this note carries the date instead.
> Last refreshed: 2026-06-20.

- **Content-ref cards re-bind on edit, not on every git change.**
  When you edit a term file that a content-ref card points to, the card may show "Broken link" in GitBook's synced/view mode until GitBook re-resolves; opening the edit branch or re-syncing fixes it.
  The file is not broken, so do not chase it with commits.
  For sync-proof cross-references, plain relative markdown links resolve by path with no page-binding to go stale.

## Accuracy and honesty
- Verify every fact and URL against a primary source before adding it.
  Prefer Unicode, W3C, MDN, type foundries, and recognized references over aggregators.
- If something is uncertain or data-sensitive (speaker counts, endangerment status, contested classifications), state the concept plainly and flag it in the tracker's Flags field rather than asserting a shaky fact. Do not put `<!-- ... -->` comments in entries: GitBook drops them when a page is saved, and internal notes stay out of published pages.
- Do not attribute a characterization to a named authority unless you have seen that authority say it.
  Otherwise state the property plainly and flag it.
- This is a v0.1 draft under expert review.
  Do not mark an entry as expert-reviewed or published; that is a human decision.

## Tracker relationships (Airtable)
The tracker records how terms relate, using two structures that must stay separate; see [adr-decisions/0010](adr-decisions/0010-term-relationships-is-a-tree-vs-faceted-groupings.md).
Parent/Child in the Terms table is a single nesting hierarchy: a term's parent is what it is nested under, one parent per term (Cyrillic under Alphabet under Script; Ethnologue under Language). This is broader/narrower in the thesaurus sense, usually "is a kind of" but also "belongs under / is scoped to".
The Groupings table holds faceted, cross-cutting views of the same terms (anatomy, rules, classifications, examples, reference/measurement); a term can be in several, and a grouping can pull terms from any topic.
Do not tangle the two: classifications, parts, and instances are facets (Groupings), not parent edges.
The Airtable field descriptions carry the short version of these rules.
Entry-structure exceptions (disambiguation hubs may swap the middle beats for custom sections) are in [adr-decisions/0009](adr-decisions/0009-disambiguation-hub-entries-may-use-custom-sections.md).

## Prose wrapping
Docs in this repo use semantic line breaks (one sentence per line); see [adr-decisions/0006](adr-decisions/0006-semantic-line-breaks-in-docs.md).

## No em dashes
Use commas, semicolons, colons, or periods.
