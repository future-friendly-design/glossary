# Template: short and unusual pages

Three small kinds of page. Read [every-page.md](every-page.md) for the parts that all pages share.

## A pointer

For a second name that people look up, when another entry holds the full explanation.
The frontmatter has `entry_type: pointer`, and `depth: core`.

| Heading | What it holds |
| --- | --- |
| `## Definition` | What the name means and how it differs from the main term. The first sentence links the main term |
| `***`, then everything from `## References` down | The same as on every entry |

**Pages to copy:** [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) and [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md).

Most other names do not need a page. Put them in `aliases`, and under "Also called" in the References.
When two names mean the same and people look up both, the term of the field itself has the main page, and the other name gets a pointer (proposed).
It comes from what Sam said about [Tracking](../../design-terms/typography/tracking.md) and [Letter spacing](../../design-terms/typography/letter-spacing.md) on 2026-12-26: "letter spacing is only what its called in Figma, if its not an actual typography term and tracking is, then tracking should be the main page with letter spacing being the other name for it, or a new entry entirely because they aren't quite the same."
So Tracking is the main page, because it is the typography term.
The rest is Claude's reading, from [Google Fonts Knowledge](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing) and [Adobe](https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html): the two words mean the same, so no third entry is needed, and Letter spacing keeps a short page.
Letter spacing is a pointer that also shows how to type the value into CSS and Figma. Do not write that letter spacing is only a tool's word, because some typography books use it too.

## A word with several meanings

For a word that names several different things, where the job of the page is to send the reader to the right one.
Definition, "Why it matters in design systems" and the References stay as they are.
The sections between them can be replaced by custom ones, such as "The four senses of ...".
Use it only when each meaning has, or needs, a page of its own ([record 0009](../../adr-decisions/0009-disambiguation-hub-entries-may-use-custom-sections.md)).

## A placeholder

For a term that other pages need and that has no page yet ([record 0021](../../adr-decisions/0021-a-term-with-no-page-gets-a-placeholder.md)).
It has `status: drafted`, the summary "Entry in progress." and a note that the entry is being written.
It gets a "Related terms and mentions" section as soon as a page links to it.
Add its path to `UNFINISHED` in `scripts/check_glossary.py`, and take it out when the entry is written.

**Page to copy:** [Pure alias](../../design-terms/design-tokens/pure-alias.md).

## State

| | |
| --- | --- |
| State | Settled |
| Last changed | 2026-12-26: two names for one term no longer get two full entries. 2026-12-25: records 0009 and 0021 were checked against the pages |
| Pages | Three pointers, one placeholder, and no page for a word with several meanings |
| Open | Whether to keep the kind for a word with several meanings. No page has used it since Mark was rewritten on 2026-06-24 |
