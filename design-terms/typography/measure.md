---
term: Measure
slug: measure
aliases: [line length]
keywords:
  - line length
tags: [typography]
level: intermediate
depth: deep
summary: In typography, measure is the length of a line of text, usually counted in characters per line.
related: [line-height, typography]
status: voice-passed
updated: 2026-12-30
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

In [typography](../../terms/typography.md), measure is the length of a line of text, usually counted in characters per line.<sup>1</sup> Every letter or other [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) usually counts as one [character](../../programming-terms/text-in-software/character.md), and so does every digit, [punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) and space.

"Line length" is the everyday name for the same thing, the distance from one edge of a block of text to the other.<sup>2</sup> It is counted in characters because a width in centimetres or pixels holds more characters when the type is small and fewer when it is large.<sup>3</sup> Measure works together with [line height](line-height.md), which is how much space each line takes up, because longer lines usually need more space between them.<sup>4</sup>

How many characters suit a line changes with the [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) characters are about twice as wide as others, so a good line holds about half as many as in other scripts.<sup>5</sup> In [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), [tone marks](../../language-terms/writing-systems-and-scripts/tone-mark.md) and some vowel [marks](../../language-terms/writing-systems-and-scripts/mark.md) sit above the consonants.<sup>6</sup> Software can count each one as a character, but the line gets no longer. In [vertical text](../../terms/vertical-text.md), a line runs from top to bottom, so the measure is the height of a column.

These are some numbers that people quote. The first four are for the team that sets the text. The last one is a width that a reader must be able to get:

| Where the number comes from | What it says | What it is about |
| --- | --- | --- |
| Butterick's Practical Typography, a style guide | An average of 45 to 90 characters, counting spaces<sup>7</sup> | Text in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) |
| A print guideline, quoted in The Elements of Typographic Style Applied to the Web | 45 to 75 characters for one column of text, with 66 as the ideal<sup>8</sup> | One column of text in a serif [typeface](../../programming-terms/fonts/typeface.md) |
| Requirements for Japanese Text Layout, from the W3C | At most about 40 characters in horizontal text, and about 52 in vertical text<sup>9</sup> | Japanese text |
| Requirements for Chinese Text Layout, from the W3C | At most 48 characters in horizontal text, and 55 in vertical text<sup>10</sup> | Chinese text |
| WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard, success criterion 1.4.8 | Readers can get lines of no more than 80 characters, or 40 in Chinese, Japanese and Korean<sup>11</sup> | Web pages. It is a requirement at Level AAA, the strictest. The browser can do this for the reader.<sup>12</sup> One way to allow it is to let your text get narrower when the window does<sup>13</sup> |

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), measure is part of typography, and is related to the [components](../component.md) that hold paragraphs, such as a card or a dialog, and to the [typefaces](../../programming-terms/fonts/typeface.md) and scripts your product uses. It matters because in a very long line, it is easy to lose your place.<sup>14</sup> So your team has to decide how wide a block of text can get, and check that width again when the typeface or the script changes. Then people can find the start of the next line, also on a wide screen.

Picture an article on a wide screen, with text that runs from one edge to the other. For people with some reading or vision disabilities, lines that long can become a serious barrier.<sup>15</sup>

A new typeface can fit more characters in each line, even when the column stays the same width. We set the same English text in the same column twice, at the same font size. In Open Sans, a line held about 79 characters on average. In EB Garamond, it held about 92,<sup>16</sup> which is more than any number in the table above. Chrome 159 and Firefox 162 gave the same numbers (December 2026). So check the width again when the typeface changes.

When you add a language in another script, look for the number of characters that suits it, and set a width of its own. That is a signal: the maximum width may need to live in a language [theme](../theme.md#when-one-setting-does-not-suit-every-language), the decisions that change with the active language. When the measure changes, look at the line height next.

### Example

Here is a sentence of 78 characters, counting spaces.

> Large text that's as dependable as your morning coffee, balanced and readable.

Set a paragraph of body text so that this sentence just fits on one line, and the measure is about 78 characters. A sentence of a known length works as a ruler. Set it in the [font](../../programming-terms/fonts/font.md) and the size you use, because another font makes the same sentence wider or narrower.

### Do and don't

| Do | Don't |
| --- | --- |
| Give paragraphs a maximum measure, as a width of their own. Save it as a [token](../design-token.md), a named design decision that tools and code share. | Let a wide column decide how long the lines get. |
| Set the width in a unit that grows with the text, such as `em`, which is equal to the font size.<sup>17</sup> | Save it in pixels. When a reader sets a larger text size in the browser, fewer characters fit. |
| Set a measure for each script, and check it with real text. | Count in English and use the number for every script. |

### Common mistake

**Reading `ch` as "characters".** In [CSS](../../programming-terms/css.md), the code that styles web pages, `1ch` is the width of the zero in the font being used.<sup>18</sup> In most fonts, most Latin letters in a sentence are narrower than that, so a box of `66ch` has room for more than 66 characters.<sup>19</sup> In our test in December 2026, in Chrome 159 and Firefox 162, it had room for about 80 to 100 characters of English, in ten fonts.<sup>20</sup> In a monospaced font, where every Latin character has the same width, the box has room for 66.<sup>21</sup>

Chinese, Japanese and Korean text is different, because its characters are usually about as wide as each other. The CSS unit `ic` stands for the typical width of one of them.<sup>22</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Line length: the everyday name, used in [Butterick's Practical Typography](https://practicaltypography.com/line-length.html), a style guide

### Related terms and mentions

<details>

<summary>To choose a maximum width: how long can a line get before reading is hard? (6)</summary>

* [Accessibility](../design-systems/accessibility.md): at its strictest level, the WCAG 2.2 standard says that readers can get lines of no more than 80 characters, or 40 in Chinese, Japanese and Korean
* [Design system](../design-system.md): shares components across teams. Set a maximum width for text once, so that each team does not have to choose its own
* [Design token](../design-token.md): a named design decision that tools and code share. Save the maximum width as a token, in a unit that grows with the text and not in pixels
* [Line height](line-height.md): how much space each line takes up. Longer lines usually need more, so check the line height when the measure changes
* [Readability](readability.md): how comfortably a reader moves through a block of text. In a long line, the start of the next line is harder to find
* [Theme](../theme.md): the styling decisions for one context, such as a language. A line of Japanese holds at most about 40 characters, so its theme can hold another maximum width

</details>

<details>

<summary>To count the characters in a line: what counts, and what can mislead you? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit that measure is usually counted in. A letter, a digit and a space each count as one
* [CSS](../../programming-terms/css.md): the code that styles web pages. Choose the unit with care, because a width in `ch` is not a number of characters
* [Font](../../programming-terms/fonts/font.md): in CSS, `1ch` is the width of the zero in the font, so a width of `66ch` does not always mean 66 characters
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. In Thai text, a vowel mark above a consonant can add to the count, and not to the length of the line
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma or a question mark. Each one counts as a character in the measure
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Software usually counts `é` as one character, and it can also count as two
* [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md): in Thai text, it can add a character to the count, and adds nothing to the length of the line

</details>

<details>

<summary>To change the typeface or add a language: does the old maximum still fit? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean characters are about twice as wide as others, so a good line holds about half as many
* [Component](../component.md): a card or a dialog limits how wide its text can get. The same width holds more or fewer characters after a change of typeface or script
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, and then the comfortable number of characters in a line may be a different one
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the range of 45 to 90 characters is for Latin letters, so do not use it for every script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Set a maximum measure for each script, and check it with real text
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): some vowel marks sit above the consonants, so a line can hold more characters than its length suggests
* [Typeface](../../programming-terms/fonts/typeface.md): a new typeface can have wider or narrower symbols, so the same column holds a different number of characters
* [Vertical text](../../terms/vertical-text.md): each line runs from top to bottom, so the measure is the height of a column and not its width

</details>

<details>

<summary>Backlinks: 8 pages that link to Measure</summary>

**Typography (3):** [Legibility](legibility.md) · [Line height](line-height.md) · [Readability](readability.md)

**Writing systems & script terms (1):** [Vertical text](../../terms/vertical-text.md)

**Language & linguistic terms (1):** [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md)

**Design systems (1):** [Accessibility](../design-systems/accessibility.md)

**Font terms (1):** [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Line length (Butterick's Practical Typography)](https://practicaltypography.com/line-length.html)
* Resource library: [Measure, or line length (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/measure_line_length)

## Cited sources

1. "The measure is the number of characters in a single line of a column of text" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
2. "Line length is the distance between the left and right edges of a text block" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
3. "Measuring in inches or centimeters is less useful because the point size of the font affects the number of characters per inch" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
4. "Longer lines usually require more line height" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
5. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
6. "Thai places vowel and tone marks above base characters, one above the other" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
7. The page gives the range as 45 to 90 (written with a dash): "Aim for an average line length of" 45 to 90 "characters, including spaces" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
8. "Anything from 45 to 75 characters is widely regarded as a satisfactory length of line for a single-column page set in a serifed text face in a text size. The 66-character line (counting both letters and spaces) is widely regarded as ideal" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
9. "The best line length (number of characters per line) is around 52 characters, maximum, in vertical writing mode, and 40 characters, maximum, in horizontal writing mode" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
10. "For horizontal writing mode, the line length of body copy should not exceed 48 characters. For vertical writing mode, the line length of body copy should not exceed 55 characters" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
11. "Width is no more than 80 characters or glyphs (40 if CJK)" - Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
12. "The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism" - Note 1 to Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
13. "HTML user agents automatically reflow text as the browser window is narrowed as long as the author does not specify widths using absolute measurements such as pixels or points" - Technique G204, one way to meet Success Criterion 1.4.8, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/general/G204](https://www.w3.org/WAI/WCAG22/Techniques/general/G204)
14. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
15. "For people with some reading or vision disabilities, long lines of text can become a significant barrier" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
16. Our own test, December 2026: an English text of 1,661 characters, counting spaces, at 16px in a column 600 pixels wide, in Chrome 159 and Firefox 162 on a Mac. We divided the number of characters by the number of lines, which was 21 in Open Sans and 18 in EB Garamond. Another text gives different numbers
17. "Represents the calculated font-size of the element" - length, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/length](https://developer.mozilla.org/en-US/docs/Web/CSS/length)
18. The ch unit is "measured as the used advance measure of the “0” (ZERO, U+0030) glyph in the font used to render it" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
19. "despite what the letters ch might imply, ch units are not “character” units" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
20. Our own test, December 2026: an English text of 1,585 characters, at 16px, in Chrome 159 and Firefox 162 on a Mac. We divided the width of 66 zeros by the average width of a character in the text. The fonts were Open Sans, EB Garamond, Inter, Roboto, DM Sans, Source Sans 3, Arial, Georgia, Verdana and Times New Roman. Source Sans 3 gave the lowest number, and DM Sans the highest. With the other English texts we tried, the numbers ran from 79 to 100. Real lines hold a few fewer, because they break between words. Another text gives different numbers
21. "In monospace (fixed-width) fonts, where all characters are the same width, 1ch equals one character" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
22. "Represents the typical advance measure of CJK letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
