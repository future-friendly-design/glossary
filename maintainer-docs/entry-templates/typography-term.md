# Template: a typography term

For every entry in `design-terms/typography/`.
Read [every-page.md](every-page.md) for the parts that all pages share.

**Pages to copy,** each for one part:

| Page | Copy it for | What Sam said yes to |
| --- | --- | --- |
| [Tracking](../../design-terms/typography/tracking.md) | The opening of "Why it matters in design systems" | That its first paragraph says why one setting may not suit every language, and what that means for the tokens ("Yes, all four pages", 2027-01-01). No yes to its exact words is recorded |
| [Line height](../../design-terms/typography/line-height.md) | The form of "Do and don't"; "Future friendly approach to ..." with values; everything below the `***` | The layout below the `***` ("agree on the layout", 2026-12-26), the form of "Do and don't", and what the approach holds (see below for both). Her yes to a table in "Why it matters" ("Where the how it matters in design systems gets long, we can use a table for optimal scanning, like we did in line heights", 2026-12-26; [record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md)) was about one that she questioned on 2027-01-02, and it is gone. Not recorded: her view of the table on [Font size](../../design-terms/typography/font-size.md), and the opening, which was written again on 2027-01-01 |
| [Legibility](../../design-terms/typography/legibility.md) | "Future friendly approach to ..." with a test, and no values | The section as it stands ("Yes, use it", 2027-01-01) |
| [Line length](../../design-terms/typography/line-length.md) | "In your tools and code" | Nothing recorded about this |
| [Ascender](../../design-terms/typography/ascender.md) | The Definition, and the length of a page with few connections | How its Definition starts ("Yes, use it", 2026-12-29) |
| [Letter spacing](../../design-terms/typography/letter-spacing.md) | A term that is also the name of a setting: what the term is first, and then what the setting does; Common mistake | Nothing recorded about these |
| [Measure](../../design-terms/typography/measure.md) | Example, when a page has one | Nothing recorded about this |

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition` | Every one. Opens with "In typography, ..." |
| `### Why it matters in design systems` | Every one |
| `### In your tools and code` | Only for a real list of settings; see [every-page.md](every-page.md#in-your-tools-and-code). A page that was there before 2027-01-01 gets it after Sam has read that page. A new page does not wait (Claude's reading) |
| `### Example` or `### Examples` | Only when it adds something the Definition does not show |
| `### Do and don't` | Only when there is guidance to give |
| `### Common mistake` | Only when there is a real one |
| `### Future friendly approach to ...` | Only where Sam has a way of her own to share; see below |
| `***` | Every one |
| `## References` | Every one. Holds the parent, and the other names when there are any |
| `### Related terms and mentions` | Every one |
| `### Further learning` | Every one |
| `## Cited sources` | Every one |

Ascender needs only Definition, "Why it matters in design systems" and the references.

## What is particular to this kind

- **Definition:** opens with "In typography, X is ...", with typography linked. That sentence also links any word in it that the next sentence explains, as "glyph" is on Ascender. The shared opening is on purpose: it names the parent term.
- Use the technically accurate word, and explain it at once. An ascender is part of a glyph, not of a letter. The matching measurement for the whole font is the ascent.
- Put the clearest example straight after the definition, as "bold" is on Ascender, and leave out an Example section that would repeat it. Further down, it came too late for readers.
- **Why it matters in design systems:** starts with [the template](every-page.md#why-it-matters-in-design-systems). Think of the section as the systems map of the term, and always say it positively. Sam, about Line height: "if we were drawing a systems map of all the parts of a design system with a visible connection to light height, did we do a good job of calling that out here?" Check readability, accessibility, languages, scripts, typeface and font, components, tokens and themes, and keep the ones that apply: the closest in the opening, the rest in the case or under "Do and don't". For a table, see [every-page.md](every-page.md#keep-it-true-and-simple). What breaks goes under Common mistake: "Text that is cut off isn't why it matters in design systems, its a common mistake" (Sam, 2026-12-26).
- **Script has three meanings.** The first time a page uses the word, say which one: a set of symbols used to write one or more languages, a typeface drawn to look like handwriting, or a set of instructions that a computer follows. See [every-page.md](every-page.md#pages-with-the-same-name).
- **Material Design:** use Material 3, and not Material 2. Sam found the Material 2 page on a draft outdated.
- The detail about one script is on that script's page. This page can say in a sentence or two what the script does to its own term, and links there.
- The page is `deep` when it has a Common mistake, and `core` when it does not.

## "Do and don't", not "In practice"

Line height, published on 2026-12-26, uses "Do and don't": a table with one piece of guidance in each row. So does every other typography page that gives guidance.
Sam, before the two were tested: "I'm fine with do and don't if they performed better on agent tests."
Ten small AI readers, five for each form, found 11.4 of 12 points on average in the table and 10.8 in the bullets, and neither group said anything wrong.
The gap is small, and the person counting knew which answer was which, so it is a hint and not proof.

## "Future friendly approach to ..."

Sam, about Line height: "So the ways I do things today based on the ADRs you've read, thats what you can put in the future friendly approach to line height! It is how I work today. I like the table approach as well."

Other typography pages get the section too, where she has a way of her own to share. Sam asked for it on two pages on 2027-01-01:

- **Legibility:** "intead of an example section, could this not be a future friendly approach to testing for legability?"
- **Readability:** "We are also missing future friendly approach here where we call out that adding a max-line-length token calcualed using a test phrase is one approach on how to work on readability for example. Setting line heights as responsive to the font size is another, font sizes unique to large and small devices is a third." Her ways of working that belong to a page "should be cross listed here and linked in both places."

The points below are Claude's, apart from the words in quotation marks.

- **It is one approach.** Start with one bold sentence that holds the idea, say whose way it is, and end by leaving room for another: "If another way suits your team, use it."
- **Link it at both ends.** The steps and the values are on the page of the term they are about. Another page that they help has a short version in its own section, with a link there, and that page links back.
- **Letter spacing and Measure do not get it** until Sam says otherwise. She said "not right now" on 2026-12-26. Her reason: "Its all very specific to the font choices so I wouldn't want to be suggestive here where there is less of a proven approach (compared to line height)."
- **What never goes in it:** anything about a client, a project or an internal tool, and a value that suits one brand or one typeface, given as a value for everybody. A value from Future Friendly UI, Sam's design system, can stand there as an example, with its name, where she has said so. [Line height](../../design-terms/typography/line-height.md) does that: it names the system, and says which text its values do not cover.
- Write it from her newest accepted decision records, and from the tips and rules of thumb in her own working notes on typography, which are private. A note marked "to confirm" is not a decision, and where two differ, the newer one wins.
- Never write it from one moment in a workshop. The first draft on Line height did that, and it said the opposite of how she works.
- A reviewer compares every piece of advice on the page, not only this section, with those records and notes.
- Show her each one before it is published, because the page gives it as her way.

## State

| | |
| --- | --- |
| State | Still changing. The opening of the Definition, and what "Why it matters" holds, are settled |
| Last changed | 2027-01-01: "Future friendly approach to ..." no longer waits (Claude's reading), and Legibility is a second page to copy; see record 0028. "In your tools and code" is on Line length, and older pages get it after Sam has read them; see record 0042. Script has three meanings. A page to copy for each part, in place of Line height for the whole page. Only Baseline keeps its own opening. Sam's reason for "not right now", and what never goes in "Future friendly approach to ...". 2026-12-29: Letter spacing is a full page. How script is explained, in words that Sam agreed to. 2026-12-28: "Why it matters" starts with Sam's template; see record 0040. 2026-12-26: all pages follow this template. The reasons for each part are above, and in records 0037 to 0039 |
| In the current shape | 18 of the 19 pages, and [Typography](../../terms/typography.md), which is a [standard term](standard-term.md). [Baseline](../../design-terms/typography/baseline.md) differs: it keeps its own opening, and has a section that is not in the table above, "What is measured from the baseline" |
| Open | Which other pages get "Future friendly approach to ...", and what each one says. Line height, Legibility, Readability and Line length have it. Sam plans to edit the pages by hand when she reads the whole group |
| Decided by | Sam asked for the opening and the example at the top on Ascender, and said where problems go. Claude proposed the rest and using it on every entry, and Sam decided ("Agree to your plan", 2026-12-26) |
