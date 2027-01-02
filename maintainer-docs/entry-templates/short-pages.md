# Template: short and unusual pages

Three small kinds of page, and what to do with a second name. Read [every-page.md](every-page.md) for the parts that all pages share.

## A second name for the same thing

**What counts is the word that people look up.** Sam, 2027-01-01, asked about Line length when only Measure had a page:

> we should match the approach between tracking, leading and letter spacing for example. Letter spacing got an entry. As a designer with 10 years experience I have no idea what measure is and I wouldn't think to look for it. I would look for line length to understand what the token name in my system means.

So two things are decided: Line length gets an entry, and the word that people look up counts. All of the points below are proposed, for Line length and Measure too ([record 0045](../../adr-decisions/0045-the-word-that-people-look-up-counts.md)):

- **Each name that people look up has a full page.**
- **The word that people look up has the detail:** the numbers, the tables and the steps. Look for it in design tools, code and token names, and not only in books.
- **The word of the field has a shorter page that leads there.** Its Definition says what the word means, links the other page early, and says where somebody may meet the word. The case in "Why it matters" starts with somebody who meets it. It does not give the detail again.
- **Pages to copy:** [Line height](../../design-terms/typography/line-height.md) has the detail. [Leading](../../design-terms/typography/leading.md) names line height in its first sentence, and its case starts with a guideline that says "leading".
- **The page that is there already changes in the same pull request.** The other name leaves its `aliases`, and `keywords.py` updates its `keywords`. The detail moves to the new page, with its sources. What explains the word stays. Links that mean the other name go to the new page. Sam sees the new words first when she wrote the page. When she has only ticked it, she hears afterwards what changed ([record 0033](../../adr-decisions/0033-the-record-of-what-the-maintainer-has-read-is-in-each-entry.md)).
- **Two names for the same thing** are in each other's `related`, and not in `contrasts_with`. Line height and Leading are in both, because leading can also mean only the extra space between lines.
- **When the two names do not mean quite the same,** both pages say how they differ. Letter spacing is the space between the characters, and [tracking](../../design-terms/typography/tracking.md) is adding or removing some.
- **A name that nobody looks up by itself** has no page. It goes in `aliases`, and under "Also called" in the References.

## A pointer

For a second name when the only thing to say is how it differs from the main term.
The frontmatter has `entry_type: pointer`, and `depth: core`.

| Heading | What it holds |
| --- | --- |
| `## Definition` | What the name means and how it differs from the main term. The first sentence links the main term |
| `***`, then everything from `## References` down | The same as on every entry |

**Pages to copy:** [Alphasyllabary](../../language-terms/writing-systems-and-scripts/alphasyllabary.md) and [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md).

## A word with several meanings

For a word that names several different things, where the job of the page is to send the reader to the right one.
Definition, "Why it matters in design systems" and the References stay as they are.
The sections between them can be replaced by custom ones, such as "The four senses of ...".
Use it only when each meaning has, or needs, a page with a name of its own ([record 0009](../../adr-decisions/0009-disambiguation-hub-entries-may-use-custom-sections.md)).
When the pages have the same name, as Script and Script (typeface) do, [each gets a box instead](every-page.md#pages-with-the-same-name) (proposed).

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
| Last changed | 2027-01-01: the word that people look up counts (Sam). It has the detail, and both names have a full page (proposed); see record 0045. This replaces the proposal of 2026-12-26 that the term of the field has the main page. 2026-12-25: records 0009 and 0021 were checked against the pages |
| Pages | Two pointers, one placeholder, and no page for a word with several meanings |
| Open | Whether to keep the kind for a word with several meanings. No page has used it since Mark was rewritten on 2026-06-24 |
