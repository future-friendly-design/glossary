---
term: Line length
slug: line-length
aliases: [maximum line length, characters per line]
keywords:
  - maximum line length
  - characters per line
tags: [typography]
level: foundational
depth: deep
summary: In typography, line length is the distance from one end of a line of text to the other, usually counted in characters.
related: [measure, line-height, readability, typography]
status: voice-passed
updated: 2027-01-02
contributors: [sam-gordashko]
further_reading:
  - title: "max-width (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-width
    type: code
  - title: "Guide to auto layout in Figma (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma
    type: design-tool
  - title: "Line length (Butterick's Practical Typography)"
    url: https://practicaltypography.com/line-length.html
    type: authority
  - title: "The ideal line length & line height in web design (Pimp my Type)"
    url: https://pimpmytype.com/line-length-line-height/
    type: authority
child_of: typography
license: CC-BY-4.0
---

# Line length

## Definition

In [typography](../../terms/typography.md), line length is the distance from one end of a line of text to the other,<sup>1</sup> usually counted in characters.<sup>2</sup> A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter, a [digit](../../language-terms/writing-systems-and-scripts/digit.md) or a space.

For example, open the same English article on a phone and on a wide screen. On the phone, a line may hold about 40 characters. On the wide screen, it can hold more than 200 when nothing stops it.<sup>3</sup>

So design systems often set a maximum line length. A [token](../design-token.md), a named design decision that tools and code share, can have a name such as `line-length-max`. It says how wide a block of text may get, and not how long each line is. In English, a word that does not fit moves to the next line, so most lines end before the maximum. [In your tools and code](#in-your-tools-and-code) has the steps to choose a width and set it.

Typographers also call line length the [measure](measure.md).<sup>4</sup>

How many characters suit a line changes with the [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) characters are about twice as wide as others, so their numbers are about half as high.<sup>5</sup> For people with some reading or vision disabilities, long lines can become a serious barrier,<sup>6</sup> so the [accessibility](../design-systems/accessibility.md) standard WCAG 2.2 has a number too. These numbers are not all of the same kind:

| Characters in a line | What kind of number it is | For which text |
| --- | --- | --- |
| 45 to 90 | An average | [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), in Butterick's Practical Typography, a style guide<sup>7</sup> |
| 45 to 75, with 66 as the ideal | A range that is seen as good | One column in a serif [typeface](../../programming-terms/fonts/typeface.md), in a guideline quoted in The Elements of Typographic Style Applied to the Web<sup>8</sup> |
| 60 to 80 | A range that is seen as good, for the web | Reading text on a desktop screen, in an article by Oliver Schöndorfer. He says that research does not support it<sup>9</sup> |
| About 40, or about 52 in [vertical text](../../terms/vertical-text.md) | A maximum | Japanese, in a document from the W3C<sup>10</sup> |
| 48, or 55 in vertical text | A maximum | Chinese, in a document from the W3C<sup>11</sup> |
| 80, or 40 in Chinese, Japanese and Korean | A maximum that a reader must be able to get (WCAG 2.2, 1.4.8, Level AAA, the strictest)<sup>12</sup> | Web pages. Your own design does not have to use it. The browser can offer it to the reader instead<sup>13</sup> |

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), line length is part of typography, and is related to [readability](readability.md), how comfortably a reader moves through a block of text, to the [components](../component.md) that hold paragraphs, such as a card or a dialog, and to the typefaces and scripts your product uses. It matters because in a very long line, it is easy to lose your place.<sup>14</sup> So your team has to decide how wide a block of text can get, save that maximum as a token, and check it again when the typeface or the script changes. Then people can find the start of the next line, also on a wide screen.

Say your paragraphs have a maximum of `36rem` in the typeface Open Sans, and a line of English holds about 73 characters on average. A [`rem`](font-size.md#definition) is the reader's base text size, usually 16 pixels. Then your [brand](../design-tokens/brand.md) changes to EB Garamond, which is narrower. Now a line holds about 92, more than the 90 in the table. First decide the [font size](font-size.md#check-a-size-with-people-who-read-the-language): at `1.25rem`, a line would hold about 73 again. Here your team keeps `1rem`, so it lowers the maximum to `29rem`, and a line holds about 74.<sup>15</sup> The article, the card and the dialog all use this token, so they all follow.

Next, your product adds French. It is written in the same script, and at the same width a French line held about as many characters as an English one,<sup>16</sup> so the maximum can stay. Then you add Arabic, which has [another script](../../language-terms/writing-systems-and-scripts/arabic-script.md). For Arabic, we found no number apart from the 80 of WCAG in the table. So the team starts with the `29rem` that it has for English. It holds about 68 characters of Arabic,<sup>17</sup> and somebody who reads Arabic decides. Show them one paragraph from your product at your own maximum and at a wider one, here `29rem` and `36rem`, and ask: "Which one is easier to read? Did you lose your place?" If Arabic needs another width, the token needs a second value. It can live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language), the part of your tokens that changes with the active language.

### In your tools and code

To get from a number of characters to a width:

1. **Choose a number of characters to aim for.** For English, aim for 73 on average, which is inside all the ranges in the table. For Korean, aim for 32, which stays under the 40 in the table: in our test in five [fonts](../../programming-terms/fonts/font.md), the longest line then held 37.<sup>18</sup> For Chinese and Japanese, you do not have to count. Most characters are as wide as the [font size](font-size.md), so in Chinese, `36rem` holds about 36 for text at `1rem`, and `45rem` does for text at `1.25rem`. In Japanese, use `35rem` and `43rem`, because above 35 characters, a [line height](line-height.md) close to `2` is more appropriate.<sup>19</sup> For Arabic, Hindi and [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), do not aim for a number. In Hindi and Thai, software also counts [marks](../../language-terms/writing-systems-and-scripts/mark.md) above or below another symbol.<sup>20</sup> Start with your English maximum, and ask a reader, as above.
2. **Set two paragraphs from your product** in Figma, in the typeface, [weight](../../programming-terms/fonts/font-weight.md) and size of your paragraphs. Each needs at least five lines. Make the text layer 576 pixels wide.
3. **Count.** Copy both paragraphs into Microsoft Word, without the last line of each. Select the word count at the bottom,<sup>21</sup> and take the number of characters that includes the spaces.<sup>22</sup> Divide it by the number of lines that you copied, counted in Figma: 920 characters in 10 lines is 92.
4. **Work out the width.** Multiply the width by the number you want, and divide by the number you counted: 576 × 73 ÷ 92 is about 457. Set the text layer to that width, and count again. Stop when you are 1 character away or less.
5. **Save the width as a token, in `rem`.** Divide the pixels by 16, whatever your font size, and round up to a whole number: 457 ÷ 16 is about 28.6, so the maximum is `29rem`. In Figma, type 464 pixels, which is 29 × 16. Rounding up can add 2 or 3 characters to a line. If your developer says that `html` is set to `62.5%`, [use 10 in place of 16](font-size.md#do-and-dont): `46rem`, or 460 pixels. All other `rem` values on this page are then 1.6 times as high: `36rem` becomes `57.6rem`.

To set it:

* **In Figma,** put the text layer in an auto layout frame, a frame that arranges what is inside it. Open the layer's Width menu, and choose Fill container, so that the text gets as wide as the frame. Then choose "Add max width" and type the width in pixels, such as `576` for `36rem`,<sup>23</sup> or use a number [variable](../figma-variable.md).<sup>24</sup>
* **In [CSS](../../programming-terms/css.md),** the code that styles web pages, write `max-width: 36rem` for the text.<sup>25</sup> In vertical text, a line runs from top to bottom, so write `max-inline-size: 36rem` there, or `35rem` in Japanese.<sup>26</sup> Do not use pixels in the code: when a reader made the text larger in our test, the lines went from 73 characters to 58. In `rem`, they stayed at 73.<sup>27</sup>
* **On the finished page,** open a place that is more than 1.5 times as wide as the maximum, right-click a paragraph, select Inspect, and look at `width` (`height` in vertical text) in the tab Computed. It has to be what you typed in Figma, here 464 pixels. If `box-sizing` is `border-box` there, `width` includes the `padding`,<sup>25</sup> so first take off the `padding` at both ends of the line. In Chrome, your own font has to stand under Rendered Fonts in the same tab. Then set "Font size" to "Very large" in Chrome's settings, under Appearance: now it has to be 1.5 times as wide, here 696 pixels. If it is still 464, the code has pixels in place of `rem`. Set it back to "Medium".

### Do and don't

| Do | Don't |
| --- | --- |
| Put the maximum width on the paragraph itself. In CSS, that is `max-width: 36rem` (576px). In Figma, it is "Add max width" on the text layer. [The steps](#in-your-tools-and-code) are above. | Put it on the card around the text. With 24px of space inside each edge, a card of `36rem` leaves `33rem` for the text, and a line gets shorter: in Open Sans, about 68 characters, not 73.<sup>28</sup> |
| Give each size of paragraph text its own maximum. If text at `1rem` (16px) has `36rem`, text at `1.25rem` (20px) needs 1.25 times as much, `45rem`, to hold about as many characters.<sup>28</sup> Round up to a whole `rem`. | Use `36rem` for both. In Open Sans, the larger text then has about 58 characters in a line, not 73.<sup>28</sup> |

### Common mistake

**Reading `ch` as "characters".** In CSS, `1ch` is the width of the zero in the font being used.<sup>29</sup> In most fonts, most Latin letters in a sentence are narrower than that, so a box of `66ch` has room for more than 66 characters.<sup>30</sup> In our test, it had room for about 80 to 100 characters of English, in ten fonts.<sup>31</sup> In a monospaced font, where every Latin character has the same width, the box has room for 66.<sup>32</sup> For Chinese and Japanese, CSS has the unit `ic`, the typical width of one character,<sup>33</sup> so `35ic` has room for about 35.

### Future friendly approach to line length

**Use one test sentence as a ruler, and measure it again when the typeface changes.** This is how Future Friendly UI, Sam Gordashko's design system, finds its maximum for paragraphs. The sentence has 78 characters, counting spaces:

> Large text that’s as dependable as your morning coffee, balanced and readable.

1. **Set the sentence on one line,** in your typeface and at the size of your paragraphs. In Figma, set the text layer to Auto width, so that the line does not break.<sup>34</sup>
2. **Use the boldest [weight](../../programming-terms/fonts/font-weight.md) that your paragraphs use,** such as semi-bold. Bold text is usually wider, so the regular text fits too. If you also use that weight in italic, measure both, and take the wider one.
3. **Read the width of the text layer.** In Inter, semi-bold, at 16px, it is 614px.
4. **Divide by 16, whatever your font size, and round up to a whole `rem`.** 614 ÷ 16 is about 38.4, so the maximum is `39rem`.
5. **Save it as a token,** and do the same for each size of paragraph text. This one is `brand-calculated.line-length-max.body-md`. `brand-calculated` means that the value was worked out for one brand, and `body-md` is the medium size for paragraphs.

This gives a wider maximum than [the steps](#in-your-tools-and-code) under "In your tools and code", for two reasons. The sentence has 78 characters, and for English those steps aim for 73. The sentence is also measured in the widest text that the paragraphs use. In Inter, it is 603px wide in regular, which gives `38rem`, and 614px in semi-bold, which gives `39rem`.<sup>35</sup> Future Friendly UI takes the widest result. A line of regular text then holds about 80 characters on average, in our test in six fonts.<sup>36</sup> If you do not know yet how many characters you want in a line, aim for 73 and follow the steps. For another script, follow the steps too. [Readability](readability.md#future-friendly-approach-to-readability) shows how the maximum works together with the line height and the font size.

If another way suits your team, use it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Measure: the word that typographers use, and the name of the tokens in the [U.S. Web Design System](https://designsystem.digital.gov/design-tokens/typesetting/measure/). It has [its own page](measure.md)

### Related terms and mentions

<details>

<summary>To choose a maximum: how long can a line get before reading is hard? (6)</summary>

* [Accessibility](../design-systems/accessibility.md): at its strictest level, the WCAG 2.2 standard says that readers can get lines of no more than 80 characters, or 40 in Chinese, Japanese and Korean
* [Character](../../programming-terms/text-in-software/character.md): the unit that line length is usually counted in. A letter, a digit and a space each count as one
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Each one counts as a character in the line
* [Line height](line-height.md): how much space each line takes up. Limit the length first. A longer line often reads better with a little more line height, because the eye has a longer way back, so check it with a reader
* [Measure](measure.md): the typographer's word for line length. You may meet it in the guideline of a brand, or in code
* [Readability](readability.md): how comfortably a reader moves through a block of text. In a long line, the start of the next line is harder to find

</details>

<details>

<summary>To save the maximum and use it: where does the number go? (6)</summary>

* [Component](../component.md): a card or a dialog can hold paragraphs. Give the text inside it the maximum, because the padding of the card can take up part of the width
* [CSS](../../programming-terms/css.md): the code that styles web pages. Use `max-width`, and choose the unit with care, because a width in `ch` is not a number of characters
* [Design system](../design-system.md): shares components across teams. Set the maximum once, so that each team does not have to choose its own
* [Design token](../design-token.md): a named design decision that tools and code share. Save the maximum in `rem`, so that it grows with the reader's text size
* [Figma variable](../figma-variable.md): a named value in Figma. A number variable can set the maximum width of a text layer. It holds `576` and not `36rem`
* [Theme](../theme.md): the styling decisions for one context. If one language needs another maximum, the token can get another value there

</details>

<details>

<summary>To change the typeface: does the old maximum still fit? (5)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. Two brands with different typefaces can need two maximums for the same number of characters
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. In CSS, `1ch` is the width of its zero, so a width of `66ch` does not always mean 66 characters
* [Font size](font-size.md): the number that sets how large text is. Larger text needs a wider maximum to hold as many characters
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Bold text is usually wider, so measure the test sentence in the boldest weight that your paragraphs use
* [Typeface](../../programming-terms/fonts/typeface.md): a new typeface can have wider or narrower symbols, so the same width holds a different number of characters

</details>

<details>

<summary>To add a language: how many characters suit its script? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): apart from the 80 of WCAG, we found no number for it, so show a paragraph from your product at two widths to somebody who reads Arabic
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean characters are about twice as wide as others, so a good line holds about half as many
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, and then the comfortable number of characters in a line may be a different one
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the range of 45 to 90 characters is for Latin letters, so do not use it for every script
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. In Hindi and Thai, a mark above or below another symbol adds to the count, and not to the length of the line
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Show your own text, at your maximum, to somebody who reads each one
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Software usually counts é as one character, and it can also count as two
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): some vowel marks sit above the consonants, so a line can hold more characters than its length suggests
* [Vertical text](../../terms/vertical-text.md): each line runs from top to bottom, so its length is the height of a column. There, `max-width` in CSS does not limit it, and `max-inline-size` does

</details>

<details>

<summary>Backlinks: 13 pages that link to Line length</summary>

**Typography (5):** [Font size](font-size.md) · [Legibility](legibility.md) · [Line height](line-height.md) · [Measure](measure.md) · [Readability](readability.md)

**Writing systems & script terms (1):** [Vertical text](../../terms/vertical-text.md)

**Language & linguistic terms (1):** [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md)

**Design tokens (1):** [Breakpoint](../design-tokens/breakpoint.md)

**Design systems (2):** [Accessibility](../design-systems/accessibility.md) · [Text style](../design-systems/text-style.md)

**Font terms (2):** [Font weight](../../programming-terms/fonts/font-weight.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [max-width (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-width)
* Design tools: [Guide to auto layout in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma)
* Foundations: [Line length (Butterick's Practical Typography)](https://practicaltypography.com/line-length.html)
* Foundations: [The ideal line length & line height in web design (Pimp my Type)](https://pimpmytype.com/line-length-line-height/)

## Cited sources

1. "Line length is the distance between the left and right edges of a text block" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
2. "The most useful way to measure line length is by average characters per line" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
3. Our own test, January 2027: articles of the Universal Declaration of Human Rights in English, in Open Sans at 16px, in Chrome 159 and Firefox 162 on a Mac. With a width of 328 pixels a line held 41 characters on average, and with 1,600 pixels 213. Another text gives different numbers
4. "Measure is the name given to the length of a line of text" - Measure, or line length, Google Fonts Knowledge, in the file that holds the text of the page [https://github.com/google/fonts/blob/main/cc-by-sa/knowledge/glossary/terms/measure_line_length/content.md](https://github.com/google/fonts/blob/main/cc-by-sa/knowledge/glossary/terms/measure_line_length/content.md)
5. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
6. "For people with some reading or vision disabilities, long lines of text can become a significant barrier" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
7. The page gives the range as 45 to 90 (written with a dash): "Aim for an average line length of" 45 to 90 "characters, including spaces" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
8. "Anything from 45 to 75 characters is widely regarded as a satisfactory length of line for a single-column page set in a serifed text face in a text size. The 66-character line (counting both letters and spaces) is widely regarded as ideal" - Choose a comfortable measure, The Elements of Typographic Style Applied to the Web [https://webtypography.net/2.1.2](https://webtypography.net/2.1.2)
9. "the ideal line is said to be around 60 to 80 characters long" - The ideal line length & line height in web design, Oliver Schöndorfer, Pimp my Type. The article then says that research does not support this range [https://pimpmytype.com/line-length-line-height/](https://pimpmytype.com/line-length-line-height/)
10. "The best line length (number of characters per line) is around 52 characters, maximum, in vertical writing mode, and 40 characters, maximum, in horizontal writing mode" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
11. "For horizontal writing mode, the line length of body copy should not exceed 48 characters. For vertical writing mode, the line length of body copy should not exceed 55 characters" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
12. "Width is no more than 80 characters or glyphs (40 if CJK)" - Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
13. "Content is not required to use these values" and "The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism" - Note 1 to Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
14. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
15. Our own test, January 2027: the English text at 16px, in Chrome 159 and Firefox 162 on a Mac. With a maximum of `36rem`, a line held 73 characters on average in Open Sans and 92 in EB Garamond. With `29rem`, it held 74 in EB Garamond. With a second text in EB Garamond at 20px, it held 73 with `36rem`, and 58 with `29rem`. Another text gives different numbers
16. Our own test, January 2027: the Universal Declaration of Human Rights in both languages, with a maximum of `36rem`, in Chrome 159 and Firefox 162 on a Mac. In Open Sans a line held 75 characters of French and 73 of English on average, and in Georgia 80 of each. With `29rem` in EB Garamond, it held 76 and 74
17. Our own test, January 2027: the Declaration in Arabic, in Noto Sans Arabic at 16px, in the same browsers. With `36rem`, a line held 85 characters on average. Another font or text gives different numbers
18. Our own test, January 2027: the Declaration in Korean at 16px, in Noto Sans KR, Noto Serif KR, Nanum Gothic, Gowun Batang and Apple SD Gothic Neo, in Chrome 159 and Firefox 162 on a Mac. For an average of 32, the longest line held 36 characters, and 37 with the CSS rule `word-break: keep-all`, which does not break a word. For an average of 34, it held 37, and up to 41 with that rule
19. "one em spacing or close to it is more appropriate when the line length is longer than 35 characters", about the gap between two lines. With the size of the character added, that is a line height close to 2 - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
20. Our own test, January 2027: the Declaration in Noto Sans Devanagari and Noto Sans Thai at 16px, with a maximum of `36rem`, in the same browsers. By Unicode code points, a line held about 93 characters in Hindi and 82 in Thai. When each symbol was counted together with its marks, it was about 58 and 66
21. "Find the number of characters, paragraphs, and lines by clicking on the word count in the status bar" - Show word count, Microsoft Support [https://support.microsoft.com/en-us/office/show-word-count-3c9e6a11-a04d-43b4-977c-563a0e0d5da3](https://support.microsoft.com/en-us/office/show-word-count-3c9e6a11-a04d-43b4-977c-563a0e0d5da3)
22. Word can count both ways. In the list of its counts, `wdStatisticCharactersWithSpaces` is the "Count of characters including spaces" - WdStatistic enumeration (Word), Microsoft Learn. We did not try the step in the app [https://learn.microsoft.com/en-us/office/vba/api/word.wdstatistic](https://learn.microsoft.com/en-us/office/vba/api/word.wdstatistic)
23. The table on the page says of "Maximum width / height": "Object size is equal to or lesser than the maximum" - Guide to auto layout in Figma, Figma Learn. The steps are from this page, and we did not try them in the app [https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma)
24. The page lists "Maximum width and height" among the properties that take a number variable: "Open the dropdown menu and select Apply variable" - Apply variables to designs, Figma Learn [https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs](https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs)
25. "The max-width CSS property sets the maximum width of an element" - max-width, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-width). "if box-sizing is set to border-box, it sets the width of the border area", and that includes the padding - width, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/width)
26. "If the writing mode is vertically oriented, the value of max-inline-size relates to the maximal height of the element; otherwise, it relates to the maximal width of the element" - max-inline-size, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/max-inline-size)
27. Our own test, January 2027: the English text in Open Sans at `1rem`, in Chrome 159 and Firefox 162 on a Mac, with the text size in the settings of the browser at 16 and then at 20. With a maximum of `36rem` a line held 73 characters both times. With `576px` it held 73, and then 58
28. Our own test, January 2027: the Declaration in English, in Open Sans, in Chrome 159 and Firefox 162 on a Mac. At 16px, a line held 73 characters on average with `36rem`, and 68 with `33rem`. At 20px, it held 58 with `36rem`, and 73 with `45rem`. In EB Garamond and Inter too, 20px text in `45rem` held as many characters as 16px text in `36rem`. Another text gives different numbers
29. The ch unit is "measured as the used advance measure of the “0” (ZERO, U+0030) glyph in the font used to render it" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
30. "despite what the letters ch might imply, ch units are not “character” units" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
31. Our own test, December 2026: an English text of 1,585 characters, at 16px, in Chrome 159 and Firefox 162 on a Mac. We divided the width of 66 zeros by the average width of a character in the text. The fonts were Open Sans, EB Garamond, Inter, Roboto, DM Sans, Source Sans 3, Arial, Georgia, Verdana and Times New Roman. Source Sans 3 gave the lowest number, and DM Sans the highest. With the other English texts we tried, the numbers ran from 79 to 100. Real lines hold a few fewer, because they break between words. Another text gives different numbers
32. "In monospace (fixed-width) fonts, where all characters are the same width, 1ch equals one character" - What is the CSS ‘ch’ Unit?, Eric Meyer [https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/](https://meyerweb.com/eric/thoughts/2018/06/28/what-is-the-css-ch-unit/)
33. "Represents the typical advance measure of CJK letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
34. "Figma only creates a new line when you press Enter or Return", about text with resizing set to Auto width - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
35. Our own test, January 2027: the sentence in Inter at 16px, in Chrome 159 and Firefox 162 on a Mac. It was 603 pixels wide in regular, 611 in regular italic and 614 in semi-bold
36. Our own test, January 2027. Six fonts from Google Fonts at 16px (Inter, Open Sans, DM Sans, EB Garamond, Roboto and Source Sans 3), and 29 paragraphs of this glossary in English, in Chrome 159 and Firefox 162 on a Mac. We set the sentence in semi-bold, rounded its width up to a whole `rem`, and put the paragraphs in that width in the regular weight. The averages were 78 to 82 characters, and the longest lines held 85 to 89. Another text gives different numbers
