# Template: a typography term

For every entry in `design-terms/typography/`.
Read [every-page.md](every-page.md) for the parts that all pages share.

**Page to copy:** [Line height](../../design-terms/typography/line-height.md), for the whole page. For a term with few connections, copy the length of [Ascender](../../design-terms/typography/ascender.md), and not its first sentences or its older references.

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition` | Every one. Opens with "In typography, ..." |
| `### Why it matters in design systems` | Every one |
| `### Example` or `### Examples` | Only when it adds something the Definition does not show |
| `### Do and don't` | Only when there is guidance to give |
| `### Common mistake` | Only when there is a real one |
| `### Future friendly approach to ...` | Only when Sam's current decision records hold a way of doing it; see below |
| `***` | Every one |
| `## References` | Every one. Holds the parent, and the other names when there are any |
| `### Related terms and mentions` | Every one |
| `### Further learning` | Every one |
| `## Cited sources` | Every one |

Ascender needs only Definition, "Why it matters in design systems" and the references.

## What is particular to this kind

- **Definition:** opens with "In typography, X is ...", with typography linked. That sentence also links any word in it that the next sentence explains, as `glyph` is on Ascender. The shared opening is on purpose: it names the parent term.
- Use the technically accurate word, and explain it at once. An ascender is part of a glyph, not of a letter. The matching measurement for the whole font is the ascent.
- Put the clearest example straight after the definition, as `bold` is on Ascender, and leave out an Example section that would repeat it.
- **Why it matters in design systems:** say what the term connects to in a design system, and when, and always positively. Think of it as the systems map of the term. Sam, about Line height: "if we were drawing a systems map of all the parts of a design system with a visible connection to light height, did we do a good job of calling that out here?" Check readability, accessibility, languages, scripts, typeface and font, components, tokens and themes, and keep the ones that apply. With up to about four, write short bullets, one design system decision each, as on Ascender. With more, use a table of what the term is connected to and how, as on Line height. A problem goes under Common mistake: "Text that is cut off isn't why it matters in design systems, its a common mistake" (Sam, 2026-12-26).
- **Script has two meanings here.** The first time a page uses the word, say which one: a set of symbols used for writing, or a handwriting style of typeface.
- **Material Design:** use Material 3, and not Material 2. Sam found the Material 2 page on a draft outdated.
- A fact about one script stays on that script's page. This page links there.
- The page is `deep` when it has a Common mistake, and `core` when it does not.

## "Do and don't", not "In practice"

Line height, published on 2026-12-26, uses "Do and don't": a table with one piece of guidance in each row. The other pages follow it as they are reworked, and 7 still have "In practice".
Sam, before the two were tested: "I'm fine with do and don't if they performed better on agent tests."
Ten small AI readers, five for each form, found 11.4 of 12 points on average in the table and 10.8 in the bullets, and neither group said anything wrong.
The gap is small, and the person counting knew which answer was which, so it is a hint and not proof.

## "Future friendly approach to ..."

Sam, about Line height: "So the ways I do things today based on the ADRs you've read, thats what you can put in the future friendly approach to line height! It is how I work today. I like the table approach as well."

- Write it from her newest accepted decision records, never from one moment in a workshop. The first draft on Line height did that, and it said the opposite of how she works.
- A reviewer compares every piece of advice on the page, not only this section, with those records.
- Using the section on other typography pages is Claude's reading of her words, so show her each one.

## State

| | |
| --- | --- |
| State | Still changing. The opening, and what "Why it matters" holds, are settled |
| Last changed | 2026-12-26: the References layout, Line height as the page to copy, and a table in "Why it matters" when a term has many connections. Earlier the same day: "Do and don't" was chosen, and Line height has the approach section. Earlier the same day: "Why it matters" no longer starts from a problem, because Sam said that a problem is a common mistake. Earlier the same day: "In typography, ...", the example at the top, and short bullets, because the example came too late and the text was hard to get into |
| In the current shape | Line height. Ascender and Descender above the `***`, apart from the first sentences of "Why it matters", which still start from a problem |
| Older shape | All 17 open with "In typography", and 14 still need the rest: Baseline, Cap height, Figure styles, Kerning, Leading, Legibility, Letter spacing, Measure, Readability, Script (typeface), Small caps, Tracking, Vertical trim, x-height |
| Open | Whether every typography page with a matching decision record gets "Future friendly approach to ...". Sam plans to edit the pages by hand when she reads the whole group |
| Decided by | Sam asked for the opening and the example at the top on Ascender, and said where problems go. Claude proposed the rest and using it on every entry, and Sam decided ("Agree to your plan", 2026-12-26) |
