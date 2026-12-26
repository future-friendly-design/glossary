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
related: [leading, line-height, typography]
status: voice-passed
updated: 2026-12-26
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

"Line length" is the everyday name for the same thing, the distance from one edge of a block of text to the other.<sup>2</sup> It is counted in characters because a width in centimetres or pixels holds more letters when the type is small and fewer when it is large, so the width alone does not say how much a reader takes in on each line.<sup>3</sup> Measure works together with [line height](line-height.md), which is how much space each line takes up.

### Why it matters in design systems

Open an article on a wide screen with the window at full size. If the text runs from edge to edge, you reach the end of a line and have trouble finding the start of the next one. As lines get longer, the eye has to travel farther back, and it gets harder to keep your place.<sup>4</sup>

These are the numbers people quote for a comfortable measure, and they are not all the same kind of statement. The last one comes from the Web Content Accessibility Guidelines (WCAG), the W3C standard for [accessible](../design-systems/accessibility.md) web content.

| Where the number comes from                                                              | What it says                                                                                                         | What kind of statement it is                                                                                      |
| ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Butterick's Practical Typography, a style guide                                          | An average of 45 to 90 characters, counting spaces.<sup>5</sup>                                                     | Advice.                                                                                                           |
| A print guideline, quoted in The Elements of Typographic Style Applied to the Web        | 45 to 75 characters for one column of text in a serif [typeface](../../programming-terms/fonts/typeface.md), with 66 as the ideal.<sup>6</sup>                    | Advice, from book typography.                                                                                     |
| WCAG 2.2, Success Criterion 1.4.8 Visual Presentation, Level AAA                         | Readers must have a way to get a width of "no more than 80 characters or glyphs (40 if CJK)".<sup>7</sup>              | A requirement, at the strictest of the three WCAG levels. The browser may be what provides it.<sup>8</sup>  |

The last row holds two numbers, and that is the part to notice. A count of characters only means something inside one [script](../../language-terms/writing-systems-and-scripts/script.md). The first two rows were written with the letters of the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) in mind. Butterick's own quick test is to fit between two and three alphabets, a to z, on a line.<sup>9</sup>

Japanese is a clear contrast. Its characters, which are [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md) and two sets of symbols for sounds called [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) and [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), are each designed in a square frame of the same size.<sup>10</sup> The guidance published with WCAG says that [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) characters, meaning Chinese, Japanese and Korean ones, are about twice as wide as other characters at a size that reads equally well, and it gives that as the reason the number is halved.<sup>11</sup> The Japanese layout requirements put the longest good line at about 40 characters for horizontal text and about 52 for [vertical text](../../terms/vertical-text.md).<sup>12</sup> In vertical text the line runs from top to bottom, so the measure is the height of a column.

Counting is harder again where symbols stack. [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) places vowel [marks](../../language-terms/writing-systems-and-scripts/mark.md) and [tone marks](../../language-terms/writing-systems-and-scripts/tone-mark.md) above its letters,<sup>13</sup> so those marks add to a character count without adding any length to the line. The WCAG wording "characters or glyphs" leaves room for this. Its guidance explains that the thing to count is "the element of writing in the [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) for the text".<sup>14</sup>

For your work, a measure is a number plus the script it was counted in. One maximum width for every [language](../../language-terms/linguistics/language.md) will be right for some of them and wrong for the rest.

### Example

Here is a sentence of 78 characters, counting spaces.

> Large text that's as dependable as your morning coffee, balanced and readable.

Set a paragraph of body text so that this sentence just fits on one line, and the measure is about 78 characters. That is inside the 45 to 90 range and under the 80 in the accessibility requirement. A sentence of a known length works as a ruler in any tool, with no character counter needed. Set it in the font and the size you use, in the heaviest weight that your paragraphs use, because another font makes the same sentence wider or narrower.

### Do and don't

| Do | Don't |
| --- | --- |
| Give paragraphs a maximum width of their own. Save it as a [token](../design-token.md), a named design decision that tools and code share. | Put that limit on a whole page or column, on headings or on code. |
| Save the width in `rem`, a unit that follows the text size a reader has set in the browser.<sup>15</sup> | Save it in pixels. When a reader makes the text larger, fewer characters fit. A line that held about 66 characters at 12px holds about 50 at 16px.<sup>16</sup> |
| Longer lines usually need more space between them, so that the eye finds the next line.<sup>17</sup> | Make a column wider and keep the old line height without looking at the text again. |
| Set a limit for each script, and check it with real text. The guidance published with WCAG advises no more than 80 characters, or 40 for Chinese, Japanese and Korean.<sup>18</sup> Treat that as the outer limit. | Count in English and use the number for every script. |

### Common mistake

**Letting the container decide.** Text that fills its container looks fine on a phone. On a wide screen the same paragraph runs far past every number in the table above, and nothing looks broken, so nobody fixes it. Overly long lines are a common problem and an easy one to correct.<sup>19</sup> Give the text a maximum width of its own.

**Reading `ch` as "characters".** In CSS, the code that styles web pages, `1ch` is the width of the zero in the [font](../../programming-terms/fonts/font.md) being used.<sup>20</sup> Most letters in a sentence are narrower than that, so a box of `66ch` holds more than 66 characters.<sup>21</sup> We set the 78 character sentence above at 16px in Chrome, and divided its width by the width of `1ch`. It was about 56ch wide in Georgia, and 63 to 64ch in Arial, Verdana and Times New Roman (December 2026). So measure your width with the sentence, and save the result in `rem`.

Chinese, Japanese and Korean text is different, because its characters are about the same width. The CSS unit `ic` stands for the typical width of one of them.<sup>22</sup>

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Design token](../design-token.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Legibility](legibility.md) · [Line height](line-height.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Typography](./)

### Further reading

* Foundations: [Line length (Butterick's Practical Typography)](https://practicaltypography.com/line-length.html)
* Resource library: [Measure, or line length (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/measure_line_length)

### Sources

1. "The measure is the number of characters in a single line of a column of text" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
2. "Line length is the distance between the left and right edges of a text block" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
3. "Measuring in inches or centimeters is less useful because the point size of the font affects the number of characters per inch" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
4. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
5. The page gives the range as 45 to 90 (written with a dash): "Aim for an average line length of" 45 to 90 "characters, including spaces" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
6. "Anything from 45 to 75 characters is widely regarded as a satisfactory length of line for a single-column page set in a serifed text face in a text size. The 66-character line (counting both letters and spaces) is widely regarded as ideal" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
7. "Width is no more than 80 characters or glyphs (40 if CJK)" - Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
8. "The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism" - Note 1 to Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
9. "You should be able to fit between two and three alphabets on a line" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
10. "Japanese characters like ideographic (cl-19), hiragana (cl-15) and katakana (cl-16) characters are uniformly designed in the same square character frame" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
11. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
12. "The best line length (number of characters per line) is around 52 characters, maximum, in vertical writing mode, and 40 characters, maximum, in horizontal writing mode" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
13. "Thai places vowel and tone marks above base characters, one above the other" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
14. "Lines should not exceed 80 characters or glyphs (40 if CJK), where glyphs are the element of writing in the writing system for the text" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
15. "Represents the font-size of the root element (typically \<html>)", and "A common browser default is 16px, but user-defined preferences may modify this" - length, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/length](https://developer.mozilla.org/en-US/docs/Web/CSS/length)
16. "With text rendering at 12 px this would result in a measure of approximately 66 characters per line. If your reader increases the text size to 16 px then the measure reduces to 50 characters per line" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
17. "Longer lines usually require more line height" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
18. "Lines should not exceed 80 characters or glyphs (40 if CJK)" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
19. "Overly long lines are a common problem, but they're easy to correct" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
20. The ch unit is "measured as the used advance measure of the “0” (ZERO, U+0030) glyph in the font used to render it" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
21. "despite what the letters ch might imply, ch units are not “character” units" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
22. "Represents the typical advance measure of CJK letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
