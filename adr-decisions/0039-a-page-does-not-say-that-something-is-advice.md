# 0039. A page does not say that something is advice

**Status:** Accepted, with the parts under "What Claude proposed" still proposed
**Last updated:** 2026-12-26

### What we learned:
No sentence on a page says that something is advice.
A real requirement is named in its own row or sentence, with the standard and the level.

The template for language and linguistics asked for a line above or below "Do and don't" that says "whether the rows are advice or a requirement from a standard, and which row is which".
So [Language](../language-terms/linguistics/language.md) ended that table with "The WCAG row is a requirement. The other rows are advice."
It also had a paragraph after the table in "Why it matters in design systems", which began "The rows are connected too."

Sam Gordashko read the page on 2026-12-26 and wrote, starting with that paragraph:

> RE The rows are connected too. As suspected, this confuses me. Why is it here? We already talk about multi-language before the table, why also below the table?  We do the same thing in the one language several regions table as well. We should never be stating something is advice. The sentence under the do/dont table isn't adding value to the entry. The rest of the entry is good.

**What Sam decided:** a page never states that something is advice.
On Language, the sentence under "Do and don't" adds nothing, and the text below two tables goes over what the page already said before them.

**What Claude proposed:**

- Naming a requirement in its own row or sentence. Language already does: "The accessibility standard WCAG 2.2 requires this at Level A."
- On every page, what a reader needs goes before a table, and text after it never goes over the same ground again.
- In "Why it matters", a table is enough, and no paragraph is added after it to make a chain. [Line height](../design-terms/typography/line-height.md) has a table there that Sam approved.

**What was turned down, by Sam:** the line that sorts the rows into advice and requirements.

### Why it matters:
A reader can already see that "Do and don't" is advice, so the line is one more thing to read.
A requirement is still clear, because its own row names the standard.

### Implementation notes:
When this was written, 22 lines on 21 pages had such words, most in Language & linguistics. A page that still has one loses it when the text above its `***` is next edited, and not during a conversion.
`scripts/check_templates.py` prints a reminder when a changed page says "is advice", "are advice", "is only advice" or "are only advice". It never fails, and it does not read the quotes under Cited sources.

**Open:** whether a page may say that a rule from an outside source is only advice. Claude's reading is no: say what the source made the rule for.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Every sentence", "Why it matters in design systems" and "Tables"); `scripts/words-to-avoid.txt`.
