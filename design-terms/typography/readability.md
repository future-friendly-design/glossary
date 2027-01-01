---
term: Readability
slug: readability
aliases: []
level: foundational
depth: deep
summary: In typography, readability is how comfortably a reader can move through a block of text.
related:
  - legibility
  - leading
  - line-height
  - line-length
  - measure
  - tracking
  - typography
status: voice-passed
updated: 2027-01-01
contributors:
  - sam-gordashko
further_reading:
  - title: 'Understanding Success Criterion 1.4.8: Visual Presentation (W3C)'
    url: https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html
    type: code
  - title: Legibility, Readability, and Comprehension (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/legibility-readability-comprehension/
    type: authority
child_of: typography
contrasts_with:
  - legibility
license: CC-BY-4.0
tags:
  - typography
---

# Readability

## Definition

In [typography](../../terms/typography.md), readability is how comfortably a reader can move through a block of text.<sup>1</sup>

A block of text is a paragraph or more, which means several lines that follow one another. For example, picture a long help article on a wide screen. The lines run from one edge to the other, and there is little space between them. You can make out every word, but the text is tiring. The long lines make it harder to keep track of where you are,<sup>2</sup> and some people find it difficult to follow lines that are close together.<sup>3</sup>

Readability is a different question from [legibility](legibility.md), which is how easily a reader can see and recognise [characters](../../programming-terms/text-in-software/character.md), and tell one from another. Text that is hard to make out is also harder to read. But every character in a paragraph can be clear, and the paragraph can still be tiring to read.

Readability also depends on the person, on the words, and on how the block is set. Here are four things that a designer can change:

* **The size of the type.**<sup>4</sup>
* **The length of each line,** called the [line length](line-length.md), or the [measure](measure.md).<sup>5</sup>
* **The space between the lines,** set with [line height](line-height.md). [Leading](leading.md) is an older word for it.
* **The space between the characters,** called [letter spacing](letter-spacing.md). Changing it evenly is called [tracking](tracking.md). In a paragraph, start with the spacing that the [font](../../programming-terms/fonts/font.md) already has.

The pages Line height and Line length have numbers to start with.

Some people change the spacing of text themselves. WCAG 2.2, the standard for [accessible](../design-systems/accessibility.md) web content, has many requirements, called success criteria. Two are about space in text. When a reader adds space, up to the values in the standard, the page must still show everything and still work (1.4.12, Level AA).<sup>6</sup> At the strictest level, AAA, there must be a way for the reader to get shorter lines, with more space between them (1.4.8).<sup>7</sup>

The word also has a second meaning, used in writing and content work. There, readability is a measure of how complex the words and sentences are, and it is usually reported as a reading level.<sup>8</sup> Formulas such as Flesch-Kincaid give the score.<sup>9</sup> That meaning is about the wording. This entry is about how the text is set.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), readability is part of typography, and is related to your [text styles](../design-systems/text-style.md), to the [components](../component.md) that hold longer text, such as a card, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because the size, the line height and the line length work together, so a change to one can make a page tiring to read, even when every [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) is clear. One line height may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide these three settings for each kind of text, and check them again for a new [typeface](../../programming-terms/fonts/typeface.md) or language. Then people can read a long page in comfort.

Say your help pages use Open Sans at `1rem` (16px), and your team changes the typeface to EB Garamond. A `rem` is a unit based on the reader's base text size, which is usually 16 pixels. The lowercase letters are now shorter, and each line holds more characters, although the size is still `1rem`. So the team raises the size to `1.25rem` (20px). A line then holds about as many characters as before, and the letters are almost as tall. The line height is saved as 1.5 times the font size, so it grows from 24 to 30 pixels, and the page gets longer.<sup>10</sup> One new typeface, and three settings to look at.

These are the parts to look at:

| Connected to | How they are connected |
| --- | --- |
| [Line length](line-length.md) | When a column gets wider, its lines get longer. The text then may need a maximum width, or more space between its lines. |
| [Line height](line-height.md) | When lines move closer together, the text can get harder to follow. When they move too far apart, they no longer look like a paragraph.<sup>11</sup> |
| Typeface | At the same font size, one typeface can look much bigger than another,<sup>12</sup> so check all three settings when it changes. |
| [Legibility](legibility.md) | Symbols that are hard to tell apart make the whole text harder to read. Better line spacing does not fix that. |
| Languages and scripts | A new language can bring a new [script](../../language-terms/writing-systems-and-scripts/script.md), which is a set of symbols used to write one or more languages. Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) characters are about twice as wide as others, so a line holds about half as many.<sup>13</sup> [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) needs more space between lines, because its consonants and [marks](../../language-terms/writing-systems-and-scripts/mark.md) reach further than those of the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>14</sup> |
| Accessibility | A box that holds text needs room to grow, because a reader can add space. |
| Components and design tokens | When these settings are saved as tokens, one change makes text easier or harder to read in every component that uses them. The line height may need a second value, for Thai. That is a signal that your tokens may need a language theme, which switches the value in the code. In Figma, a typed percentage ignores the theme, so Thai needs a second text style. A team without tokens makes that style too, and sets the value in code. |

### Do and don't

| Do | Don't |
| --- | --- |
| For good readability, choose the size, the line height and the line length together, for each kind of text, and store them so that they are used together. | Give body paragraphs, dense tables and large headings the same settings. |
| Test with the reader's spacing as well as yours. For the test only, give a real page the spacing that a reader may set. Success criterion 1.4.12 has four values for it: at least 1.5 times the font size for line height, 2 times for the space after a paragraph, 0.12 times between characters and 0.16 times between words.<sup>15</sup> If a language and its script do not use one of these, only the others count.<sup>16</sup> Then look for text that is cut off or overlaps. | Test only the spacing that you designed. |
| Set a real paragraph at its real width, in every language you ship, and ask somebody who reads that language whether it is comfortable. | Judge by a single line. It cannot show a line that is too long, or lines that are too close. |
| Line English paragraphs up on the left, where the text starts. | Justify English text. That stretches each line so that both edges are straight, and the uneven spaces between words can join up into "rivers of white" that run down the page.<sup>17</sup> |

### Common mistake

**Reading the WCAG numbers as a recipe,** as in "set line height to 1.5 and the text passes". Neither criterion asks for that. For 1.4.12, content is not required to use the spacing values. The requirement is that nothing is lost when a reader overrides the spacing.<sup>18</sup>

So a page can use comfortable spacing and still fail, because text inside a box that cannot grow can be cut off when a reader adds space. If the reader then has no way to see that text, it is a failure.<sup>19</sup> The numbers describe what a reader may need. Your layout has to survive them.

Success criterion 1.4.8 (Level AAA) requires that a reader can get lines of no more than 80 characters, or 40 in Chinese, Japanese and Korean, with at least space-and-a-half between them. It also covers colours, justified text, paragraph spacing and text size.<sup>20</sup> Your own design does not have to use these values.<sup>21</sup> The browser can offer them, so your website does not have to.<sup>22</sup>

Space-and-a-half is between single and double spacing. The W3C's explanation counts it from the font's default spacing.<sup>23</sup> It also lists a line height between 1.5 and 2 in [CSS](../../programming-terms/css.md), the code that styles web pages, as one way to meet the line spacing.<sup>24</sup> One thing that your team can do is let the lines get shorter when a reader makes the window narrower.<sup>25</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To make a paragraph comfortable to read: which settings work together? (9)</summary>

* [Design token](../design-token.md): a named design decision that tools and code share. When a token holds the line height, one change makes text easier or harder to read in every component that uses it
* [Leading](leading.md): an older word for line height. It can also mean only the extra space between lines, so ask which one a piece of advice is about
* [Letter spacing](letter-spacing.md): the setting for tracking in Figma and CSS. Some readers change it themselves to make text easier to read
* [Line height](line-height.md): how much space each line takes up. Lines that are too close are hard to follow, and lines that are too far apart stop looking like a paragraph
* [Line length](line-length.md): how far a line runs. When a line is too long, the start of the next one is hard to find
* [Measure](measure.md): the typographer's word for line length. Its page has a sentence that helps you turn a number of characters into a width
* [Text style](../design-systems/text-style.md): saves the size and the line height together. In Figma it does not save the line length, so save that beside it
* [Tracking](tracking.md): an even change to the space between characters. Very small lowercase text often gets a little more space, to keep the letters apart
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. A new one can look bigger or smaller, so check the size, the line height and the measure again

</details>

<details>

<summary>To include more readers: what do they need, or change for themselves? (5)</summary>

* [Accessibility](../design-systems/accessibility.md): some people change the spacing of text themselves. The WCAG 2.2 standard requires that nothing is lost when they do, up to set values
* [Component](../component.md): a reusable part of an interface, such as a card. Let it grow with its text, or text may be cut off when a reader adds space
* [CSS](../../programming-terms/css.md): the code that styles web pages. A line height between 1.5 and 2 there is one way to meet what WCAG asks of line spacing at its strictest level
* [Design system](../design-system.md): is shared by many teams. Save the size, the line height and the line length for each kind of text once, so that every page is as comfortable to read
* [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md): people who read in a language they learned later. For them, choose plain words as well as comfortable type

</details>

<details>

<summary>To add a language: which limits change with the script? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean characters are about twice as wide as others, so a comfortable line holds about half as many
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. A new language may be shown in another font, and the default space between lines comes from the font, so check the line height again
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, so set a real paragraph and ask somebody who reads that script if it is comfortable
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): one vowel can carry two marks in Vietnamese, so a line height that is comfortable in English can be too tight
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. Marks above and below the other symbols can need more space between lines
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The comfortable number of characters in a line, and the space between lines, can change with it
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): needs more space between lines than Latin text, because its consonants and marks reach further
* [Theme](../theme.md): the styling decisions for one context, such as a language. A theme for Thai can hold a higher line height, and the English text stays as it is

</details>

<details>

<summary>To name the problem: are the characters unclear, or is the text tiring? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Every character can be clear while the paragraph is still tiring to read
* [Legibility](legibility.md): how easily a reader can tell one character from another. If the characters are hard to tell apart, better line spacing does not fix that
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Each one can be clear while the lines are too long or too close together

</details>

<details>

<summary>Backlinks: 9 pages that link to Readability</summary>

**Typography (6):** [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Line length](line-length.md) · [Measure](measure.md) · [Tracking](tracking.md)

**Language & linguistic terms (1):** [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md)

**Design systems (1):** [Accessibility](../design-systems/accessibility.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Understanding Success Criterion 1.4.8: Visual Presentation (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)

## Cited sources

1. "Readability describes how comfortable it is for a person to engage with text created with legible type" - Readability, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/readability](https://fonts.google.com/knowledge/glossary/readability)
2. "As line length increases, your eye has to travel farther from the end of one line to the beginning of the next, making it harder to track your progress vertically" - Line length, Butterick's Practical Typography [https://practicaltypography.com/line-length.html](https://practicaltypography.com/line-length.html)
3. "People with some cognitive disabilities find it difficult to track text where the lines are close together" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
4. "Typesetting controls the readability of a text with the size, style, and spacing of its type" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
5. "Controlling the length of lines of text (also known as measure) helps readers' attention flow easily from one line to the next, making reading more natural and comfortable" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
6. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
7. "For the visual presentation of blocks of text, a mechanism is available to achieve the following" including "Width is no more than 80 characters or glyphs (40 if CJK)", "Text is not justified (aligned to both the left and the right margins)" and "Line spacing (leading) is at least space-and-a-half within paragraphs" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
8. "Readability measures the complexity of the words and sentence structure in a piece of content" and "It's usually reported as the reading level" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
9. "Readability is usually scored by computer" and "a common formula is built into Microsoft Word: in Word 2013, the Flesch-Kincaid reading level is available under Review > Spelling & Grammar" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
10. Our own test, December 2026: an English text of 1,459 characters, in Chrome 159 and Firefox 162 on a Mac. In a column of 590 pixels, a full line has room for about 80 characters in Open Sans at 16px, 99 in EB Garamond at 16px and 80 in EB Garamond at 20px. The x-height was 8.6, 6.4 to 6.5 and 8 to 8.1 pixels
11. "Small line heights can make text difficult to read. Large line heights can make text look messy and disjointed" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
12. "A typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
13. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
14. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
15. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
16. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Exception [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
17. "The uneven spacing between words in fully justified text can cause "rivers of white" space to run down the page making reading difficult and in some cases impossible" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
18. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
19. "some types of failures when authors do not take into consideration that users may override spacing to the metrics specified in this success criterion" and "Vertical text cut off is a failure" - Understanding Success Criterion 1.4.12: Text Spacing, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
20. "For the visual presentation of blocks of text, a mechanism is available to achieve the following": "Foreground and background colors can be selected by the user", "Width is no more than 80 characters or glyphs (40 if CJK)", "Text is not justified (aligned to both the left and the right margins)", "Line spacing (leading) is at least space-and-a-half within paragraphs, and paragraph spacing is at least 1.5 times larger than the line spacing" and "Text can be resized without assistive technology up to 200 percent" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
21. "Content is not required to use these values. The requirement is that a mechanism is available for users to change these presentation aspects" and "The mechanism can be provided by the browser or other user agent" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
22. "The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
23. "By space and a half within paragraphs we mean that top of one line is 150% further from the top of the line below it than would be true when the text is 'single spaced' (the default spacing for the font)" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
24. "This technique relates to: 1.4.8 Visual Presentation (Sufficient)" and "Check that the spacing between lines in blocks of text is between 1.5 and 2" - Technique C21: Specifying line spacing in CSS, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Techniques/css/C21](https://www.w3.org/WAI/WCAG22/Techniques/css/C21)
25. "Not interfering with the user agent's reflow of text as the viewing window is narrowed" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C, Sufficient Techniques, G204 [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
