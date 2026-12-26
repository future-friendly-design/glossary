# Template: a standard term

For every term that does not have a kind of its own: fonts, internationalization and localization, text shaping, text encoding, and most pages in Writing systems & scripts.

[CONTRIBUTING.md, "Entry format"](../../CONTRIBUTING.md#entry-format) holds the full format to copy, with the frontmatter.
This file adds what each section is for here. Read [every-page.md](every-page.md) for the parts that all pages share.

**Pages to copy:** [Code point](../../programming-terms/text-in-software/code-point.md) and [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) for `core`; [Script](../../language-terms/writing-systems-and-scripts/script.md) and [Character encoding](../../programming-terms/text-in-software/character-encoding.md) for `deep`.

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition` | Every one |
| `### Why it matters in design systems` | Every one |
| `### Example` or `### Examples` | Only when the Definition does not already show it |
| `### Also called` | Only when the term has another name |
| `### Common mistake` | `deep` only |
| `### In practice` | `deep` only |
| `***` | Every one |
| `### Related terms and mentions` | Every one |
| `### Further reading` | Every one |
| `### Sources` | Every one |

## What is particular to this kind

- **Why it matters in design systems** maps the term to the decisions it affects, such as the typeface, font coverage, line height, text direction, tokens or components. Where people often have the wrong idea about the term, clear it up here. End on what is still needed: a correct font may be necessary and not be enough.
- **In practice** is about three bullets. Each opens with the action in bold, then the reason. When a bullet describes doing something in a tool, link a page that shows it.
- **Depth is earned.** Most terms are `core`. Add the two `deep` sections only for a real mistake and for guidance that is worth a paragraph. When you review a `deep` page, check that no section repeats another; if nothing distinct is left, make the page `core` and move what is useful into "Why it matters".

## State

| | |
| --- | --- |
| State | Settled |
| Last changed | 2026-12-26: Example became optional when the Definition already shows the case, because most pages show it there |
| Older shape | None known in the middle sections. All pages of this kind have the older Related terms list |
| Differs | [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) has In practice without a Common mistake. It is one of the pages Sam wrote, so it stays as it is |
| Open | Whether "In practice" becomes "Do and don't" here too; see [typography-term.md](typography-term.md) |
