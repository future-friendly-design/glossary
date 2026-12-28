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
updated: 2026-12-28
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

In [typography](../../terms/typography.md), measure is the length of a line of text, usually counted in characters per line.<sup>1</sup> A [character](../../programming-terms/text-in-software/character.md) here is one letter or other [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) of a script, or one digit, [punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) or space.

"Line length" is the everyday name for the same thing, the distance from one edge of a block of text to the other.<sup>2</sup> It is counted in characters because a width in centimetres or pixels holds more characters when the type is small and fewer when it is large, so the width alone does not say how much a reader takes in on each line.<sup>3</sup> Measure works together with [line height](line-height.md), which is how much space each line takes up.

### Why it matters in design systems

Measure is where typography meets the [components](../component.md) that hold text, such as a card or a dialog. The width, the typeface and the script decide together how many characters fit in a line, and that affects how easily a person can read the text. Look at the measure again when a column gets wider, when the typeface changes, and when the product adds a [language](../../language-terms/linguistics/language.md) in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used for writing.

Open an article on a wide screen with the window at full size. If the text runs from edge to edge, you reach the end of a line and have trouble finding the start of the next one.<sup>4</sup> Nobody changed the text. The layout got wider, and the lines got longer with it. For people with some reading or vision disabilities, long lines can become a serious barrier.<sup>5</sup>

The [typeface](../../programming-terms/fonts/typeface.md) changes the measure too. Its symbols can be wider or narrower at the same font size, so the same column holds a different number of characters. We set one English text at 16px in a column 600 pixels wide. In Open Sans a line held 79 characters on average, and in EB Garamond it held 92.<sup>6</sup> That is more than any number in the table below, and nobody touched the layout. So when the typeface changes, the team works out the width again.

The script decides what a good number is. Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) characters are about twice as wide as others, so a good line holds about half as many.<sup>7</sup> In [vertical text](../../terms/vertical-text.md), a line runs from top to bottom, so the measure is the height of a column. In [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), some vowel marks and [tone marks](../../language-terms/writing-systems-and-scripts/tone-mark.md) sit above the consonants,<sup>8</sup> so they add to the count and not to the length of the line.

So a measure is a number plus the script it was counted in. These are the numbers people quote, and the text that each one is about:

| Where the number comes from | What it says | What it is about |
| --- | --- | --- |
| Butterick's Practical Typography, a style guide | An average of 45 to 90 characters, counting spaces<sup>9</sup> | Text in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) |
| A print guideline, quoted in The Elements of Typographic Style Applied to the Web | 45 to 75 characters for one column of text, with 66 as the ideal<sup>10</sup> | One column of text in a serif typeface |
| Requirements for Japanese Text Layout, from the W3C | At most about 40 characters in horizontal text, and about 52 in vertical text<sup>11</sup> | Japanese text |
| WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard, success criterion 1.4.8 | Readers can get lines of "no more than 80 characters or glyphs (40 if CJK)"<sup>12</sup> | Web pages. It is a requirement at Level AAA, the strictest. The browser may be what provides it<sup>13</sup> |

When the measure changes, a team looks at the [line height](line-height.md) next, because longer lines usually need more space between them.

### Example

Here is a sentence of 78 characters, counting spaces.

> Large text that's as dependable as your morning coffee, balanced and readable.

Set a paragraph of body text so that this sentence just fits on one line, and the measure is about 78 characters. That is inside the 45 to 90 range and under the 80 in the accessibility requirement. A sentence of a known length works as a ruler in any tool, with no character counter needed. Set it in the font and the size you use, because another font makes the same sentence wider or narrower.

### Do and don't

| Do | Don't |
| --- | --- |
| Give paragraphs a maximum measure, as a width of their own. Save it as a [token](../design-token.md), a named design decision that tools and code share. | Let a wide column decide how long the lines get. |
| Set the width in a unit that grows with the text, such as `em`, which is equal to the font size.<sup>14</sup> The W3C recommends this kind of unit for column widths.<sup>15</sup> | Save it in pixels. When a reader makes the text larger, fewer characters fit. A line that held about 66 characters at 12px holds about 50 at 16px.<sup>16</sup> |
| Give longer lines more space between them when they need it, as they usually do, so that the eye finds the next line.<sup>17</sup> | Make a column wider and keep the old line height without looking at the text again. |
| Set a measure for each script, and check it with real text. Stay within 80 characters, or 40 for Chinese, Japanese and Korean, the limit in the guidance published with WCAG.<sup>18</sup> | Count in English and use the number for every script. |

### Common mistake

**Letting the container decide.** Text that fills its container looks fine on a phone. On a wide screen the same paragraph runs far past every number in the table above, and nothing looks broken, so nobody fixes it. Overly long lines are a common problem and an easy one to correct.<sup>19</sup> Give the text a maximum width of its own.

**Reading `ch` as "characters".** In CSS, the code that styles web pages, `1ch` is the width of the zero in the [font](../../programming-terms/fonts/font.md) being used.<sup>20</sup> In most fonts, most Latin letters in a sentence are narrower than that, so a box of `66ch` holds more than 66 characters.<sup>21</sup> In a monospaced font, where every Latin character has the same width, the box holds 66.<sup>22</sup> We set the 78 character sentence above at 16px in Chrome, and divided its width by the width of `1ch`. It was about 56ch wide in Georgia, and 63 to 64ch in Arial, Verdana and Times New Roman (December 2026).

Chinese, Japanese and Korean text is different, because its characters are about as wide as each other. The CSS unit `ic` stands for the typical width of one of them.<sup>23</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Line length: the everyday name, used in [Butterick's Practical Typography](https://practicaltypography.com/line-length.html), a style guide

### Related terms and mentions

<details>

<summary>To choose a maximum width: how long can a line get before reading is hard? (4)</summary>

* [Accessibility](../design-systems/accessibility.md): at its strictest level, the WCAG 2.2 standard says that readers can get lines of no more than 80 characters, or 40 in Chinese, Japanese and Korean
* [Design token](../design-token.md): a named design decision that tools and code share. Save the maximum width as a token, in a unit that grows with the text and not in pixels
* [Line height](line-height.md): how much space each line takes up. Longer lines usually need more, so check the line height when the measure changes
* [Readability](readability.md): how comfortably a reader moves through a block of text. In a long line, the start of the next line is harder to find

</details>

<details>

<summary>To count the characters in a line: what counts, and what can mislead you? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit that measure is usually counted in. A letter, a digit and a space each count as one
* [Font](../../programming-terms/fonts/font.md): in CSS, `1ch` is the width of the zero in the font, so a width of `66ch` does not always mean 66 characters
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma or a question mark. Each one counts as a character in the measure
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Software usually counts `é` as one character, and it can also count as two
* [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md): in Thai text, it adds a character to the count, and adds nothing to the length of the line

</details>

<details>

<summary>To change the typeface or add a language: does the old maximum still fit? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean characters are about twice as wide as others, so a good line holds about half as many
* [Component](../component.md): a card or a dialog limits how wide its text can get. The same width holds more or fewer characters after a change of typeface or script
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, and then the comfortable number of characters in a line may be a different one
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the range of 45 to 90 characters is for Latin letters, so do not use it for every script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Set a maximum measure for each script, and check it with real text
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): some vowel marks sit above the consonants, so a line can hold more characters than its length suggests
* [Typeface](../../programming-terms/fonts/typeface.md): a new typeface can have wider or narrower symbols, so the same column holds a different number of characters
* [Vertical text](../../terms/vertical-text.md): each line runs from top to bottom, so the measure is the height of a column and not its width

</details>

<details>

<summary>Backlinks: 7 pages that link to Measure</summary>

**Typography (3):** [Legibility](legibility.md) · [Line height](line-height.md) · [Readability](readability.md)

**Writing systems & script terms (1):** [Vertical text](../../terms/vertical-text.md)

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
4. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
5. "For people with some reading or vision disabilities, long lines of text can become a significant barrier" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
6. Our own test, December 2026: an English text of 1,661 characters, counting spaces, in Chrome 159 and Firefox 162 on a Mac. We divided the number of characters by the number of lines, which was 21 in Open Sans and 18 in EB Garamond
7. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
8. "Thai places vowel and tone marks above base characters, one above the other" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
9. The page gives the range as 45 to 90 (written with a dash): "Aim for an average line length of" 45 to 90 "characters, including spaces" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
10. "Anything from 45 to 75 characters is widely regarded as a satisfactory length of line for a single-column page set in a serifed text face in a text size. The 66-character line (counting both letters and spaces) is widely regarded as ideal" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
11. "The best line length (number of characters per line) is around 52 characters, maximum, in vertical writing mode, and 40 characters, maximum, in horizontal writing mode" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
12. "Width is no more than 80 characters or glyphs (40 if CJK)" - Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
13. "The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism" - Note 1 to Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
14. "Represents the calculated font-size of the element" - length, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/length](https://developer.mozilla.org/en-US/docs/Web/CSS/length)
15. "This technique also allows for column width to grow wider as font sizes increase" and "the recommendation to use relative measurements in CSS layouts" - Technique C20: Using relative measurements to set column widths, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/css/C20](https://www.w3.org/WAI/WCAG22/Techniques/css/C20)
16. "With text rendering at 12 px this would result in a measure of approximately 66 characters per line. If your reader increases the text size to 16 px then the measure reduces to 50 characters per line" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
17. "Longer lines usually require more line height" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
18. "Lines should not exceed 80 characters or glyphs (40 if CJK)" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
19. "Overly long lines are a common problem, but they're easy to correct" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
20. The ch unit is "measured as the used advance measure of the “0” (ZERO, U+0030) glyph in the font used to render it" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
21. "despite what the letters ch might imply, ch units are not “character” units" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
22. "In monospace (fixed-width) fonts, where all characters are the same width, 1ch equals one character" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
23. "Represents the typical advance measure of CJK letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
