# Template: short and unusual pages

Three small kinds of page. Read [every-page.md](every-page.md) for the parts that all pages share.

## A pointer

For a second name that people look up, when another entry holds the full explanation.
The frontmatter has `entry_type: pointer`, and `depth: core`.

| Heading | What it holds |
| --- | --- |
| `## Definition` | What the name means and how it differs from the main term. The first sentence links the main term |
| `***`, then the closing sections | The same as on every entry |

**Pages to copy:** [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) and [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md).

Most other names do not need a page. Put them in `aliases`, and under "Also called" when a reader needs to know more than the name.
When a design tool or a specification has its own word for a term, and people look that word up, it gets a full entry of its own and the two link to each other, as Tracking and [Letter spacing](../../design-terms/typography/letter-spacing.md) do.

## A word with several meanings

For a word that names several different things, where the job of the page is to send the reader to the right one.
Definition, "Why it matters in design systems" and the closing sections stay as they are.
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
| Last changed | 2026-12-25: records 0009 and 0021 were checked against the pages |
| Pages | Two pointers, one placeholder, and no page for a word with several meanings |
| Open | Whether to keep the kind for a word with several meanings. No page has used it since Mark was rewritten on 2026-06-24 |
