# Template: a typography term

For every entry in `design-terms/typography/`.
Read [every-page.md](every-page.md) for the parts that all pages share.

**Pages to copy,** each for one part:

| Page | Copy it for | What Sam said yes to |
| --- | --- | --- |
| [Tracking](../../design-terms/typography/tracking.md) | The opening of "Why it matters in design systems" | That its first paragraph says why one setting may not suit every language, and what that means for the tokens ("Yes, all four pages", 2027-01-01). No yes to its exact words is recorded |
| [Line height](../../design-terms/typography/line-height.md) | The table in "Why it matters in design systems", after the opening; "Do and don't"; Common mistake; "Future friendly approach to ..."; everything below the `***` | The layout below the `***` ("agree on the layout", 2026-12-26), the table ("Where the how it matters in design systems gets long, we can use a table for optimal scanning, like we did in line heights", 2026-12-26; [record 0039](../../adr-decisions/0039-a-page-does-not-say-that-something-is-advice.md)), the form of "Do and don't", and what the approach holds (see below for both). Not recorded: Common mistake, and the opening, which was written again on 2027-01-01 |
| [Ascender](../../design-terms/typography/ascender.md) | The Definition, and the length of a page with few connections | How its Definition starts ("Yes, use it", 2026-12-29) |
| [Letter spacing](../../design-terms/typography/letter-spacing.md) | A term that is also the name of a setting: what the term is first, and then what the setting does | Nothing recorded about this |
| [Measure](../../design-terms/typography/measure.md) | Example, when a page has one | Nothing recorded about this |

## Headings, in order

| Heading | On which pages |
| --- | --- |
| `## Definition` | Every one. Opens with "In typography, ..." |
| `### Why it matters in design systems` | Every one |
| `### In your tools and code` | Only for a real list of settings; see [every-page.md](every-page.md#in-your-tools-and-code). Not yet: these pages wait until Sam has read them |
| `### Example` or `### Examples` | Only when it adds something the Definition does not show |
| `### Do and don't` | Only when there is guidance to give |
| `### Common mistake` | Only when there is a real one |
| `### Future friendly approach to ...` | Line height today. Other pages in a later pass, where Sam has a way of her own to share; see below |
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
- **Why it matters in design systems:** starts with [the template](every-page.md#why-it-matters-in-design-systems). Think of the section as the systems map of the term, and always say it positively. Sam, about Line height: "if we were drawing a systems map of all the parts of a design system with a visible connection to light height, did we do a good job of calling that out here?" Check readability, accessibility, languages, scripts, typeface and font, components, tokens and themes, and keep the ones that apply: the closest in the opening, the rest in the case or a table. What breaks goes under Common mistake: "Text that is cut off isn't why it matters in design systems, its a common mistake" (Sam, 2026-12-26).
- **Script has two meanings here.** The first time a page uses the word, say which one: a set of symbols used to write one or more languages, or a handwriting style of typeface.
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

Other typography pages get the section too, where she has a way of her own to share. Sam, 2026-12-29: "We can add a section in the template for the Future friendlly approach to TOPICNAME and you can share some of my skill pro tips/rules of thumb. But that could be a pass across all the typography related terms done separately by an agent after we get the terms sorted."

The points below are Claude's, apart from the words in quotation marks.

- **Not yet.** Wait for that pass, and do not add the section to a page before it. On 2026-12-26 she said "not right now" for Letter spacing and Measure, and that holds until then. Her reason: "Its all very specific to the font choices so I wouldn't want to be suggestive here where there is less of a proven approach (compared to line height)."
- **What never goes in it:** anything about a client, a project or an internal tool, and a value that suits one brand or one typeface, given as a value for everybody. A value from Future Friendly UI, Sam's design system, can stand there as an example, with its name, where she has said so. [Line height](../../design-terms/typography/line-height.md) does that: it names the system, and says which text its values do not cover.
- Write it from her newest accepted decision records, and from the tips and rules of thumb in her own working notes on typography, which are private. A note marked "to confirm" is not a decision, and where two differ, the newer one wins.
- Never write it from one moment in a workshop. The first draft on Line height did that, and it said the opposite of how she works.
- A reviewer compares every piece of advice on the page, not only this section, with those records and notes.
- Show her each one before it is published, because the page gives it as her way.

## State

| | |
| --- | --- |
| State | Still changing. The opening of the Definition, and what "Why it matters" holds, are settled |
| Last changed | 2027-01-01: "In your tools and code", for later; see record 0042. A page to copy for each part, in place of Line height for the whole page. Only Baseline keeps its own opening. Sam's reason for "not right now", and what never goes in "Future friendly approach to ...". 2026-12-29: "Future friendly approach to ..." is for other pages too, in a later pass. Letter spacing is a full page. How script is explained, in words that Sam agreed to. 2026-12-28: "Why it matters" starts with Sam's template; see record 0040. 2026-12-26: all pages follow this template. The reasons for each part are above, and in records 0037 to 0039 |
| In the current shape, apart from the new opening of "Why it matters" | All 17 pages, Letter spacing included, and [Typography](../../terms/typography.md), which is a [standard term](standard-term.md) |
| Open | Which pages get "Future friendly approach to ...", and what each one says, in the later pass. Sam plans to edit the pages by hand when she reads the whole group |
| Decided by | Sam asked for the opening and the example at the top on Ascender, and said where problems go. Claude proposed the rest and using it on every entry, and Sam decided ("Agree to your plan", 2026-12-26) |
