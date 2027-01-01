# Template: a standard term

For every term that does not have a kind of its own: fonts, internationalization and localization, text shaping, text encoding, and most pages in Writing systems & scripts.

[CONTRIBUTING.md, "Entry format"](../../CONTRIBUTING.md#entry-format) holds the full format to copy, with the frontmatter.
This file adds what each section is for here. Read [every-page.md](every-page.md) for the parts that all pages share.

**Pages to copy:** [Code point](../../programming-terms/text-in-software/code-point.md) and [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) for `core`; [Character encoding](../../programming-terms/text-in-software/character-encoding.md) for `deep`.

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition` | Every one |
| `### Why it matters in design systems` | Every one |
| `### In your tools and code` | Only for a real list of settings; see [every-page.md](every-page.md#in-your-tools-and-code) |
| `### Example` or `### Examples` | Only when the Definition does not already show it |
| `### Common mistake` | `deep` only |
| `### In practice` | `deep` only |
| `***` | Every one |
| `## References` | Every one. Holds the parent, and the other names when there are any |
| `### Related terms and mentions` | Every one |
| `### Further learning` | Every one |
| `## Cited sources` | Every one |

## What is particular to this kind

- **Why it matters in design systems:** starts with [the template](every-page.md#why-it-matters-in-design-systems). A change here often reaches the typeface, font coverage, line height, text direction, tokens or components. Say what is still needed: a correct font may be necessary and not be enough.
- **In practice** is about three bullets. Each opens with the action in bold, then the reason. See [every-page.md](every-page.md#guidance). When a bullet describes doing something in a tool, link a page that shows it.
- **Depth is earned.** Most terms are `core`. Add the two `deep` sections only for a real mistake and for guidance that is worth a paragraph. When you review a `deep` page, check that no section repeats another; if nothing distinct is left, make the page `core` and move what is useful into "Why it matters", as a connection, such as what the team decides and why, and not as a list of instructions.

## State

| | |
| --- | --- |
| State | Settled |
| Last changed | 2027-01-01: "In your tools and code"; see record 0042. 2026-12-28: "Why it matters" starts with Sam's template; see record 0040. 2026-12-26: "Why it matters" and guidance follow every-page.md. Earlier the same day: Example became optional when the Definition already shows the case, because most pages show it there |
| Older shape | The opening of "Why it matters" on [Vertical text](../../terms/vertical-text.md), counted on 2027-01-01. The 33 pages of this kind in Writing systems & scripts [keep their own](every-page.md#why-it-matters-in-design-systems), and the other 58 start with the template. Otherwise none |
| Differs | [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) has In practice without a Common mistake. Sam wrote it, so it stays as it is |
| Open | Whether "In practice" becomes "Do and don't" here too; see [typography-term.md](typography-term.md) |
