# 0043. Inline code is for code, and samples are plain text

**Status:** Accepted, with the parts under "What Claude proposed" still proposed
**Last updated:** 2027-01-01

### What we learned:
Inline code is for what somebody types or reads as code, such as `1.5rem`, `line-height` or `fr-CA`.
A word or a letter that the reader is meant to see is plain text.
Many pages had both in inline code, so the same look meant two things.

**What Sam decided,** on 2027-01-01, about those two sentences:

> RE plain text, understood, we just need to be sure its consistent across the project if thats the rule for what is and is not inside an inline code block. We can use other gitbook feature, like highlighting for example to call attention as needed.

Then she was asked two things: whether an English sample word, or a single letter, gets quotation marks in a sentence, and whether the pages in Writing systems & scripts that she wrote get the same formatting.
She said: "Yes to both".
So the quotation marks are decided too, with none around words in other scripts, and only the formatting changes on her pages.

**What Claude proposed:**

- What else is plain: a number, a mark, text that is wrong on screen (Ã©), a word on a button, and ordinary text that somebody types into a field or a test.
- Where else the quotation marks stay out: a table cell that holds only the sample, a letter with a mark, a name, words in capitals, and numbers.
- A meaning goes in brackets after the word: "evlerim" ("my houses").
- A punctuation mark has its name first: a question mark (?).
- These last two add words, so they are not for the pages that Sam wrote.

**What was turned down:** inline code to set a sample apart from the sentence.
It is easy to see, but GitBook shows it in another font.
In that font, the accent of ẹ́ stood beside the letter and not on top of it, and the text font placed it right (seen on 2026-12-27).
So a page about marks could show the mark wrong.

### Why it matters:
A reader can trust that inline code is something to type, and that a sample looks as it does in ordinary text.

### Implementation notes:
GitBook's highlight is allowed where it helps, and is no rule.
GitBook saves it as a `<mark>` tag, which `scripts/check_safety.py` refuses today, so somebody has to allow it there before a page can use it.

`scripts/check_templates.py` lists the inline code on a changed page that holds a letter of another script, or a Latin letter with a mark.
It leaves out what looks like code, such as `"José".normalize("NFC")`.
It is a reminder to read, and never a failure.
It cannot see English words, numbers and dates, which can be a sample or code, so a person looks for those.

The pages are changed after this record, and not with it.

**Open:** the ranges in the tables on script pages, such as U+0900 to U+097F, are plain text on all of them. Claude proposes to leave them, as names of a block. Sam has not been asked.

### Documented in:
`maintainer-docs/entry-templates/every-page.md` ("Inline code"); `maintainer-docs/entry-templates/README.md`; `CONTRIBUTING.md` ("Writing rules"); `scripts/check_templates.py`.
