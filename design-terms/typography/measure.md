---
term: Measure
slug: measure
aliases: []
tags: [typography]
level: intermediate
depth: core
summary: In typography, measure is the length of a line of text, usually counted in characters per line.
related: [line-length, line-height, typography]
status: voice-passed
updated: 2027-01-02
contributors: [sam-gordashko]
further_reading:
  - title: "Line length (Butterick's Practical Typography)"
    url: https://practicaltypography.com/line-length.html
    type: authority
  - title: "Measure, or line length (Google Fonts Knowledge)"
    url: https://fonts.google.com/knowledge/glossary/measure_line_length
    type: resource
child_of: typography
license: CC-BY-4.0
---

# Measure

## Definition

In [typography](../../terms/typography.md), measure is the length of a line of text, usually counted in characters per line.<sup>1</sup> Every letter or other [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) usually counts as one [character](../../programming-terms/text-in-software/character.md), and so does every [digit](../../language-terms/writing-systems-and-scripts/digit.md), [punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) and space.

[Line length](line-length.md) is the everyday name for the same thing, the distance from one end of a line to the other.<sup>2</sup> That page has numbers to choose from, and the steps to set a maximum in Figma and in [CSS](../../programming-terms/css.md), the code that styles web pages.

You may meet the word measure in a guideline about typography, or in code. The U.S. Web Design System has `measure` tokens for the maximum width of text.<sup>3</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), measure is part of typography, and is related to [readability](readability.md), how comfortably a reader moves through a block of text, to the [components](../component.md) that hold paragraphs, such as a card or a dialog, and to the [typefaces](../../programming-terms/fonts/typeface.md) and [scripts](../../language-terms/writing-systems-and-scripts/script.md) (sets of symbols used to write [languages](../../language-terms/linguistics/language.md)) your product uses. It matters because in a very long line, it is easy to lose your place.<sup>4</sup> So your team has to decide how wide a block of text can get, and check that width again when the typeface or the script changes. Then people can find the start of the next line, also on a wide screen.

Say the guideline of your [brand](../design-tokens/brand.md) asks for "a measure of 66 characters". First ask whether that is an average or a maximum. Often, 66 is given as the ideal length of a line for one column in a serif typeface,<sup>5</sup> and not as a limit. In English, most lines end before the maximum, so for an average of 66, the maximum needs room for about 70. The number is for Latin letters. Lines in Chinese, Japanese and Korean hold about half as many: see the table on [Line length](line-length.md#definition). Somebody may want to type `66ch` in the CSS, but in our test in ten fonts, that had room for about 80 to 100.<sup>6</sup> [Line length](line-length.md#common-mistake) says why.

Your team finds the width with real text, and saves it as a [token](../design-token.md), a named design decision that tools and code share. For its name, choose the words that your team knows, such as `line-length-max`.

### Example

Here is a sentence of 78 characters, counting spaces.

> Large text that's as dependable as your morning coffee, balanced and readable.

Change the width of a paragraph of body text until this sentence just fits on one line. The paragraph then has room for about 78 characters of average width. That is not the average of its lines: in our test, they held about 75, and up to 86 where the letters were narrow.<sup>6</sup> [Line length](line-length.md#future-friendly-approach-to-line-length) gets about 80 from it, because there it is set in the boldest [weight](../../programming-terms/fonts/font-weight.md), and the width is rounded up. A sentence of a known length works as a ruler. Set it in the [font](../../programming-terms/fonts/font.md) and the size you use, because another font makes the same sentence wider or narrower.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Line length: the everyday name, used in [Butterick's Practical Typography](https://practicaltypography.com/line-length.html), a style guide. Most of what you need to set it is on [its own page](line-length.md)

### Related terms and mentions

<details>

<summary>To turn a measure into a width: what do you set, and where? (8)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. Its guideline may give a measure in characters, and the team has to turn that into a width
* [Component](../component.md): a card or a dialog limits how wide its text can get. The same width holds more or fewer characters after a change of typeface, language or script
* [CSS](../../programming-terms/css.md): the code that styles web pages. A measure becomes a maximum width there
* [Design system](../design-system.md): shares components across teams. Set a maximum width for text once, so that each team does not have to choose its own
* [Design token](../design-token.md): a named design decision that tools and code share. Save the width, and give the token a name that your team knows
* [Font](../../programming-terms/fonts/font.md): the same sentence is wider in one font than in another, so set the ruler sentence in the font you use
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Bold text is usually wider, so the same width holds fewer characters
* [Line length](line-length.md): the everyday name for the measure. Its page has numbers to choose from, the steps in Figma and CSS, and the mistake with `ch`

</details>

<details>

<summary>To read more easily: what else changes with the measure? (2)</summary>

* [Line height](line-height.md): how much space each line takes up. Limit the measure first. A longer line often reads better with a little more line height, because the eye has a longer way back, so check it with a reader
* [Readability](readability.md): how comfortably a reader moves through a block of text. In a long line, the start of the next line is harder to find

</details>

<details>

<summary>To count the characters in a line: what counts? (4)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit that measure is usually counted in. A letter, a digit and a space each count as one
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Each one counts as a character in the measure
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma or a question mark. Each one counts as a character in the measure
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Software usually counts é as one character, and it can also count as two

</details>

<details>

<summary>To change the typeface or add a language: does the old measure still fit? (3)</summary>

* [Language](../../language-terms/linguistics/language.md): a new one can bring another script, so look at the measure again
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. A number of characters that suits one script may not suit another
* [Typeface](../../programming-terms/fonts/typeface.md): a new typeface can have wider or narrower symbols, so the same column holds a different number of characters

</details>

<details>

<summary>Backlinks: 3 pages that link to Measure</summary>

**Typography (2):** [Line length](line-length.md) · [Readability](readability.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Line length (Butterick's Practical Typography)](https://practicaltypography.com/line-length.html)
* Resource library: [Measure, or line length (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/measure_line_length)

## Cited sources

1. "The measure is the number of characters in a single line of a column of text" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
2. "Line length is the distance between the left and right edges of a text block" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
3. "USWDS has 6 measure tokens to control the reading length of lines in a block of text" - Measure (line length), U.S. Web Design System [https://designsystem.digital.gov/design-tokens/typesetting/measure/](https://designsystem.digital.gov/design-tokens/typesetting/measure/)
4. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
5. "Anything from 45 to 75 characters is widely regarded as a satisfactory length of line for a single-column page set in a serifed text face in a text size. The 66-character line (counting both letters and spaces) is widely regarded as ideal" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
6. Our own tests, December 2026 and January 2027: English texts at 16px in ten fonts, in Chrome 159 and Firefox 162 on a Mac. When the lines held 66 characters on average, the width had room for 69 to 70 characters of average width. A width of `66ch` had room for 79 to 100. In a monospaced font, it has room for 66. In a paragraph as wide as the sentence under "Example", lines held 75 to 76 characters on average in six fonts, and at most 86. Another text gives different numbers
