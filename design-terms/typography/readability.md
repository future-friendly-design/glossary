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

A block of text is a paragraph or more. For example, picture a long help article on a wide screen. The lines run from one edge to the other, and there is little space between them. You can make out every word, but the text is tiring. The long lines make it harder to keep track of where you are,<sup>2</sup> and some people find it difficult to follow lines that are close together.<sup>3</sup>

Readability is a different question from [legibility](legibility.md), which is how easily a reader can see and recognise [characters](../../programming-terms/text-in-software/character.md), and tell one from another. Text that is hard to make out is also harder to read. But every character can be clear, and the paragraph can still be tiring to read.

Readability also depends on the person, on the words, and on how the block is set. Here are four things that a designer can change:

* **The size of the type.**<sup>4</sup>
* **The length of each line,** called the [line length](line-length.md), or the [measure](measure.md).<sup>5</sup>
* **The space between the lines,** set with [line height](line-height.md). [Leading](leading.md) is an older word for it.
* **The space between the characters,** called [letter spacing](letter-spacing.md). Changing it evenly is called [tracking](tracking.md). In a paragraph, leave it at zero, which keeps the spacing of the [font](../../programming-terms/fonts/font.md).

"Do and don't" has numbers to start with.

Some people change the spacing of text themselves, because more space helps them read.<sup>6</sup> WCAG 2.2, the standard for [accessible](../design-systems/accessibility.md) web content, requires that your page still shows everything, and still works, when they add space up to set values (1.4.12, Level AA).<sup>7</sup>

The word also has a second meaning, used in writing and content work. There, readability is a measure of how complex the words and sentences are, and it is usually reported as a reading level.<sup>8</sup> Formulas such as Flesch-Kincaid give the score.<sup>9</sup> This entry is about how the text is set, and not about the wording.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), readability is part of typography, and is related to your [text styles](../design-systems/text-style.md), to the [components](../component.md) that hold longer text, such as a card, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because the size, the line height and the line length work together, so a change to one can make a page tiring to read, even when every [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) is clear. One line height may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide these three settings for each kind of text, and check them again for a new [typeface](../../programming-terms/fonts/typeface.md) or language. Then people can read a long page in comfort.

Say your help pages use Open Sans at `1rem` (16px), and your team changes the typeface to EB Garamond. A `rem` is the reader's base text size, usually 16 pixels. The lowercase letters are now shorter, and each line holds more characters. So the team raises the size to `1.25rem` (20px). A line then holds about as many characters as before, and the letters are almost as tall. The line height is saved as 1.5 times the font size, so it grows from 24 to 30 pixels, and the page gets longer.<sup>10</sup>

Readability is also connected to:

| Connected to | How they are connected |
| --- | --- |
| Line length and line height | Longer lines usually need more space between them.<sup>11</sup> When a column gets wider, raise the line height, or give the text a maximum width. |
| Typeface | At the same font size, one typeface can look much bigger than another,<sup>12</sup> so when it changes, choose all three settings again. |
| Languages and scripts | A new language can bring a new [script](../../language-terms/writing-systems-and-scripts/script.md), which is a set of symbols used to write one or more languages. Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) characters are about twice as wide as others, so a line holds about half as many.<sup>13</sup> [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) needs more space between lines, because its consonants and [marks](../../language-terms/writing-systems-and-scripts/mark.md) reach further than those of the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>14</sup> |
| Components and design tokens | When these settings are saved as tokens, one change reaches every component that uses them. A second line height, for Thai, is a signal that your tokens may need a language theme. In Figma, a typed percentage ignores the theme, so Thai needs a second text style, also in a team without tokens. |

### Do and don't

| Do | Don't |
| --- | --- |
| Start long English text at a size of `1rem` (16px), a line height of `1.5` and a maximum width of `36rem`. In Open Sans, a line then holds about 73 characters.<sup>15</sup> The design systems Atlassian and Carbon use this size and line height for long text.<sup>16</sup> <sup>17</sup> | Keep `36rem` when the typeface changes. Find the new width with the steps on [Line length](line-length.md#in-your-tools-and-code). The `39rem` further down is for longer lines, of about 80 characters. |
| Start a large heading, such as `2.5rem` (40px), at a line height of `1.25`.<sup>18</sup> Start the rows of a dense table at `0.875rem` (14px) and `1.2858`, an 18px line.<sup>19</sup> | Give a heading the `1.5` of a paragraph. At 40px, that makes 60px lines, and lines too far apart no longer look like one text.<sup>20</sup> |
| At `1rem`, start Arabic, Hindi, Thai and Vietnamese at a line height of `1.69`, about what Google's Material 3 uses.<sup>21</sup> Start Chinese between `1.5` and `2`.<sup>22</sup> A line of `36rem` holds 36 Chinese characters, under the maximum of 48 in a W3C document.<sup>23</sup> | Use the English line height for every language. Marks above or below the letters can be cut off. |
| Put your product's own text in the page or card where people will read it. Show it to somebody who reads the language, on a phone and on a wide screen, once at `1.5` and once at `1.69`. Ask: "Which one is easier to read? Did you lose your place?" Use the one they choose. | Judge by placeholder text, such as "Lorem ipsum", or by a single line. One line cannot show that lines are too close. |
| Line paragraphs up where each line starts: on the left in English, Hindi and Thai, and on the right in Arabic. In [CSS](../../programming-terms/css.md), the code that styles web pages, `text-align: start` does both, if the code also marks Arabic as right to left.<sup>24</sup> | Justify English text. That stretches each line so that both edges are straight, and the uneven spaces can join up into "rivers of white" down the page.<sup>25</sup> Chinese is different: the text of a book is normally justified.<sup>26</sup> |

#### Test a website with a reader's spacing

1. On a computer, show the bookmarks bar of Chrome or Firefox. Open this [list by Dylan Barrell](https://dylanb.github.io/bookmarklets.html), and drag "1.4.12 Text Spacing" onto the bar. This short script only changes the spacing on a page, until you load it again.
2. Open a page of your product, and select the bookmark. It sets the four values in WCAG: 1.5 times the font size for the line height, 2 times after a paragraph, 0.12 times between characters and 0.16 times between words.<sup>27</sup> If a language does not use one of these, only the others count.<sup>28</sup>
3. Look at every button, menu, card and table heading, in a wide and a narrow window. It fails if words are cut off or cover each other, and the reader has no other way to see them.<sup>29</sup> In our test, a button with a fixed width showed "Change your booki".<sup>30</sup>
4. Replace the fixed width or height with a minimum, such as `min-height` in CSS. Load the page again, and repeat step 2.

### Common mistake

**Reading the WCAG numbers as a recipe,** as in "set the line height to `1.5` and the text passes". Your own design does not have to use these numbers.<sup>31</sup> With a line height of `1.5`, a page still fails if a button cuts off its text when a reader adds space.

The same is true of the 80 characters in a line at the strictest level, AAA (1.4.8).<sup>32</sup> The browser can offer them, so your website does not have to.<sup>33</sup>

### Future friendly approach to readability

**Work out the longest line, the line heights and the font sizes once, and save them in the design system.** These are three ways to work on readability, and you can start with one of them. The examples come from Future Friendly UI, Sam Gordashko's design system.

| What to save | How to work it out | Example | Token name |
| --- | --- | --- | --- |
| [A maximum line length](line-length.md#future-friendly-approach-to-line-length) | Set a test sentence of 78 characters, "Large text that's as dependable as your morning coffee, balanced and readable.", in the boldest text that your paragraphs use. Round its width up to a whole `rem`. | In Inter, semi-bold, at 16px, the sentence is 614px wide, so the maximum is `39rem` (624px). In our test, a line of regular text then held about 79 characters on average. At `36rem`, it held about 72.<sup>34</sup> | `brand-calculated.line-length-max.body-md` |
| [Line heights that follow the font size](line-height.md#future-friendly-approach-to-line-height) | Save a percentage in Figma, and a number with no unit in the code. When the text gets larger or smaller, its lines do too. | At `1.25`, a heading of 40px has lines of 50px, and a heading of 32px has lines of 40px. | `brand-calculated.line-heights.statement-2xl-comfortable` |
| [Font sizes for large and small screens](../design-tokens/breakpoint.md#future-friendly-approach-to-breakpoints) | Give large headings two sizes, because a desktop heading crowds a phone. Keep paragraphs at one size. | The same heading is 40px on screens from 768px wide, and 32px on smaller ones. Paragraphs are 16px on both. | `responsive.font-size.statement-2xl` |

In these names, `body-md` is the medium size for paragraphs, and `statement-2xl` is a large heading. `brand-calculated` means that the value was worked out for one brand, and `responsive` that it changes with the screen. The heading keeps its [text style](../design-systems/text-style.md#future-friendly-approach-to-text-styles) on both screens, and only the size in it changes.

Between two paragraphs, leave the height of one line. For text of 16px with lines of 24px, that is 24px.

These values are for English in the typeface Inter. Measure the sentence again when the typeface changes. The values do not cover text with taller marks, such as Vietnamese, Thai or Arabic, or scripts with wider characters, such as Chinese. Line height and Line length say what to do there.

If another way suits your team, use it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To make a paragraph comfortable to read: which settings work together? (10)</summary>

* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes for a smaller or larger screen. Large headings can get another size there, while paragraphs keep theirs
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
* [CSS](../../programming-terms/css.md): the code that styles web pages. A box with a `min-height` in place of a `height` can grow when a reader adds space
* [Design system](../design-system.md): is shared by many teams. Save the size, the line height and the line length for each kind of text once, so that every page is as comfortable to read
* [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md): people who read in a language they learned later. For them, choose plain words as well as comfortable type

</details>

<details>

<summary>To add a language: which limits change with the script? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean characters are about twice as wide as others, so a comfortable line holds about half as many
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. A new language may be shown in another font, and the default space between lines comes from the font, so check the line height again
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, so show your own text to somebody who reads the language, and ask which line height is easier to read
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

<summary>Backlinks: 11 pages that link to Readability</summary>

**Typography (6):** [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Line length](line-length.md) · [Measure](measure.md) · [Tracking](tracking.md)

**Language & linguistic terms (1):** [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md)

**Design tokens (1):** [Breakpoint](../design-tokens/breakpoint.md)

**Design systems (2):** [Accessibility](../design-systems/accessibility.md) · [Text style](../design-systems/text-style.md)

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
6. "People with low vision who require increased space between lines, words, and letters are able to read text" - Understanding Success Criterion 1.4.12: Text Spacing, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
7. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
8. "Readability measures the complexity of the words and sentence structure in a piece of content" and "It's usually reported as the reading level" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
9. "Readability is usually scored by computer" and "a common formula is built into Microsoft Word: in Word 2013, the Flesch-Kincaid reading level is available under Review > Spelling & Grammar" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
10. Our own test, December 2026: an English text of 1,459 characters, in Chrome 159 and Firefox 162 on a Mac. In a column of 590 pixels, a full line has room for about 80 characters in Open Sans at 16px, 99 in EB Garamond at 16px and 80 in EB Garamond at 20px. The x-height was 8.6, 6.4 to 6.5 and 8 to 8.1 pixels
11. "Longer lines usually require more line height" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
12. "A typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
13. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
14. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
15. Our own test, January 2027: the English text of the Universal Declaration of Human Rights at 16px, in Chrome 159 and Firefox 162 on a Mac. With a maximum of `36rem`, a line held 73 characters on average in Open Sans. Another text gives different numbers
16. The table on the page gives `font.body.large` as "1 rem / 16 px" with a line height of "1.5 rem / 24 px", and says "Body L is the default size for long-form content" - Typography, Atlassian Design System [https://atlassian.design/foundations/typography](https://atlassian.design/foundations/typography)
17. The page gives `body-02` as "Size: 16px / 1rem" and "Line height: 24px / 1.5rem" - Type sets, Carbon Design System, IBM [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
18. "Headings and other content elements no longer than a line or two can have a line height between 1 (line-height 1) and 1.35 (line-height 3)" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
19. The page gives `body-compact-01` as "Size: 14px / .875rem" and "Line height: 18px / 1.125rem", and says "This is for short paragraphs with no more than four lines" - Type sets, Carbon Design System, IBM. Carbon uses it for the row text of its [data table](https://carbondesignsystem.com/components/data-table/style/) [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
20. "Small line heights can make text difficult to read. Large line heights can make text look messy and disjointed" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
21. The token `md.ref.typeface.body-large.line-height` is 27, with the language height set to medium, and `md.sys.typescale.body-large.size` is 16. Arabic, Hindi, Thai and Vietnamese are in that group, "Medium (~7% taller)". In our own test in December 2026, a few words of each, in Noto Sans at 16px, were not cut off at 1.69 in Chrome 159 and Firefox 162 on a Mac - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
22. "The line gap for the type area is commonly set to a value between 50% and 100% of the height of the character frame used for the type area" and "line height = font size / 2 + line gap + font size / 2 = font size + line gap" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
23. "For horizontal writing mode, the line length of body copy should not exceed 48 characters" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
24. start is "The same as left if direction is left-to-right and right if direction is right-to-left" - text-align, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-align](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-align)
25. "The uneven spacing between words in fully justified text can cause "rivers of white" space to run down the page making reading difficult and in some cases impossible" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
26. "In contrast to Western typesetting, the body text in Chinese books are rarely left-aligned, and instead should be justified" - Requirements for Chinese Text Layout, W3C Group Note Draft, 4 November 2026 [https://www.w3.org/TR/2026/DNOTE-clreq-20261104/](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/)
27. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
28. "Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Exception [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
29. "some types of failures when authors do not take into consideration that users may override spacing to the metrics specified in this success criterion" and "Vertical text cut off is a failure" - Understanding Success Criterion 1.4.12: Text Spacing, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
30. Our own test, January 2027: the same label, "Change your booking", in two buttons, before and after the script of this bookmarklet ran, in Chrome 159 and Firefox 162 on a Mac. The button with a fixed width of 170 pixels cut off the end of the label. The button with a minimum height and no fixed width got wider
31. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
32. "For the visual presentation of blocks of text, a mechanism is available to achieve the following": "Foreground and background colors can be selected by the user", "Width is no more than 80 characters or glyphs (40 if CJK)", "Text is not justified (aligned to both the left and the right margins)", "Line spacing (leading) is at least space-and-a-half within paragraphs, and paragraph spacing is at least 1.5 times larger than the line spacing" and "Text can be resized without assistive technology up to 200 percent" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
33. "The mechanism can be provided by the browser or other user agent. Content is not required to provide the mechanism" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
34. Our own test, January 2027: 29 paragraphs of this glossary in English, in Inter at 16px, in Chrome 159 and Firefox 162 on a Mac. With a maximum of `39rem`, a line held 79 characters on average, and with `36rem` 72. Another text gives different numbers
