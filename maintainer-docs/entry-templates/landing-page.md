# Template: a section's landing page

For the `README.md` in each topic folder, which is the first page of that section on the site.

**Page to copy:** [Internationalization & localization](../../programming-terms/internationalization-and-localization/README.md).

Sam writes the introduction herself. An agent keeps the cards and links in order.

## Headings, in order

| Heading | What it holds |
| --- | --- |
| `# Name of the section` | As in `SUMMARY.md` |
| `## ...` and `### Why it matters` | A short introduction, in Sam's words. Four sections do not have one yet |
| `***` | Before the terms |
| `### Terms by topic`, then an info callout | The callout says only that the glossary does not cover everything, and links to `CONTRIBUTING.md`. It has no note about a course or a cohort |
| `#### Name of a group` | A line or two on how the terms in the group relate, then a card for each term |
| `***`, then `### Where to go next` | Links to related sections, where they help |

**A card** is the term as a bold link on its own line, then the entry's `summary` word for word as a paragraph:

```markdown
[**Locale**](locale.md)

A locale is ...
```

- Every entry in the section has a card.
- A term that lives in another section but belongs to this subject gets a card too, linked and never moved.
- Name the parent term of the section in a group's lead-in.
- There is no frontmatter and no Related terms and mentions. A landing page lists its section by design, so it needs no links back.

## State

| | |
| --- | --- |
| State | Settled on 2026-10-14 |
| Last changed | 2026-10-14: cards in place of plain lists, so that a reader sees what each term means |
| Older shape, a plain list with no summaries | [Text encoding & characters](../../programming-terms/text-in-software/README.md), and [Writing systems & scripts](../../language-terms/writing-systems-and-scripts/README.md), which is one of the pages Sam wrote |
| Cards that differ from their `summary` | Script (typeface) on [Font terms](../../programming-terms/fonts/README.md), and GSUB and GPOS on [Text shaping & layout](../../programming-terms/text-shaping-and-layout/README.md) |
| Without an introduction | [Typography](../../design-terms/typography/README.md), [Design tokens](../../design-terms/design-tokens/README.md), [Design systems](../../design-terms/design-systems/README.md) and [Systems thinking](../../design-terms/systems-thinking/README.md) |
