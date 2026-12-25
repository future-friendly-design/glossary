---
term: Leading
slug: leading
aliases:
  - line spacing
level: foundational
depth: core
summary: Leading is the distance from one line of text to the next, usually measured from one baseline to the next.
related:
  - line-height
  - tracking
  - baseline
  - measure
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Kerning, tracking, leading and spacing (TypeType)
    url: >-
      https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Leading

## Definition

Leading is the distance from one line of text to the next, usually measured from one baseline to the next.<sup>1</sup> A [baseline](baseline.md) is the invisible line that the letters of a line of text are lined up on.

Leading is one of the spacing decisions in [typography](../../terms/typography.md), the work of deciding how written text looks.<sup>2</sup>

The word is said like "bedding". It comes from metal type, when print shops put strips of lead between lines of type to add space.<sup>3</sup> Since then the word has been used for two different measurements, and it helps to know which one somebody means. The first is the whole step from one line to the next, which is the one this entry opens with. The second is only the extra space, which is what is left of that step once the height of the letters has been taken away. CSS, the code that styles web pages, uses the word in the second way.<sup>4</sup>

### Why it matters in design systems

Lines of text that sit too close together are hard to read, and most people feel that before they can say what is wrong. Lines that sit too far apart look messy and stop looking like one paragraph.<sup>5</sup>

How much space is enough has been written down as advice, and separately as a requirement in the Web Content Accessibility Guidelines (WCAG), the W3C standard for [accessible](../design-systems/accessibility.md) web content. These are different kinds of statement, so keep them apart when you write a guideline.

| Where the number comes from                                              | What it says                                                                                                  | What kind of statement it is                                                                                            |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Butterick's Practical Typography, a style guide                          | For most text, line spacing between 120% and 145% of the size of the type.<sup>6</sup>                      | Advice. Nothing requires it.                                                                                            |
| WCAG 2.2, Success Criterion 1.4.8 Visual Presentation, Level AAA         | Readers must have a way to get line spacing of at least space-and-a-half within paragraphs.<sup>7</sup>        | A requirement, at the strictest of the three WCAG levels. The content does not have to use that value itself.<sup>8</sup> |

The requirement does not say what "space-and-a-half" is measured against. The guidance published with WCAG, which is advice and not part of the requirement, explains it as 150% of single spacing, and it describes single spacing as "the default spacing for the font".<sup>9</sup> That depends on the font, so it is not the same as 150% of the size of the type.

Because the word has two meanings, a number on its own can mislead. A print designer who asks for 24 point leading on 16 point type means 24 points from one baseline to the next. In CSS, the leading for that same setting is whatever is left of the 24 once the height of the letters is taken out, and software puts half of it above the letters and half below.<sup>10</sup> Say which measurement you mean and the confusion goes away.

Measuring from baseline to baseline also describes one kind of text, which is horizontal text in a [script](../../language-terms/writing-systems-and-scripts/script.md) that sits on a bottom baseline. Japanese typesetting has the same two ideas under its own names, with its own reference point. The line gap is the empty space between one line and the next. The line feed is the whole step from line to line, and it is usually measured between the centres of the frames that the [characters](../../programming-terms/text-in-software/character.md) sit in, not between baselines.<sup>11</sup> For characters of one size, the line feed is the character size plus the line gap.<sup>12</sup> In [vertical text](../../terms/vertical-text.md), where the lines are columns standing side by side, that step runs across the page and not down it.

The comfortable amount changes with the script as well. The Japanese layout requirements note that the usual gap in Western text is said to be about a third of the size of the type, which is smaller than the gap in Japanese text.<sup>13</sup> In [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), [marks](../../language-terms/writing-systems-and-scripts/mark.md) above and below the letters reach well past the tallest and lowest Latin letters, so Thai needs larger line spacing than Latin text.<sup>14</sup> Line length changes it too. The same Japanese requirements suggest a gap of half the character size when lines are short, and close to the full character size once a line is longer than 35 characters.<sup>15</sup> The name for line length is [measure](measure.md).

For a [design system](../design-system.md), this means a line spacing value belongs to one script and one [typeface](../../programming-terms/fonts/typeface.md). It is not one number for every [language](../../language-terms/linguistics/language.md). Write down which of the two measurements each value is, and check it against real text in every script you support.

### Example

Take 16px text with 24px from one baseline to the next. That is 150% of the size of the type, a little above the 120% to 145% in the advice above.

Now suppose the letters of the [font](../../programming-terms/fonts/font.md), from the top of the tallest to the bottom of the lowest, take up 19px of those 24. In the first meaning of the word, the leading is 24px. In the CSS meaning it is 5px, with 2.5px placed above the letters and 2.5px below. Both people are describing the same paragraph.

### Also called

Line spacing. In design tools and in CSS, the control that sets it is called [line height](line-height.md) (Figma: Line height · CSS: `line-height`). WCAG treats the names as the same thing and writes "Line height (line spacing)".<sup>16</sup>

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Baseline](baseline.md) · [Character](../../programming-terms/text-in-software/character.md) · [Descender](descender.md) · [Design system](../design-system.md) · [Font](../../programming-terms/fonts/font.md) · [Kerning](kerning.md) · [Language](../../language-terms/linguistics/language.md) · [Line height](line-height.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](measure.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tracking](tracking.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [Typography](./)

### Further reading

* Foundations: [Kerning, tracking, leading and spacing (TypeType)](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/)

### Sources

1. "Leading (or line height) is the vertical distance between lines of text. More precisely, the distance between their baselines (from one line's baseline to the following line's baseline)" - Kerning, Tracking, Leading & Spacing in Typography, TypeType [https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "The traditional term for line spacing is leading (rhymes with bedding), so named because traditional print shops put strips of lead between lines of type to increase vertical space" - Line spacing, Butterick's Practical Typography [https://practicaltypography.com/line-spacing.html](https://practicaltypography.com/line-spacing.html)
4. "Calculate the leading L as L = line-height - (A + D)" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "Small line heights can make text difficult to read. Large line heights can make text look messy and disjointed" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "For most text, the optimal line spacing is between 120% and 145% of the point size" - Line spacing, Butterick's Practical Typography [https://practicaltypography.com/line-spacing.html](https://practicaltypography.com/line-spacing.html)
7. "Line spacing (leading) is at least space-and-a-half within paragraphs, and paragraph spacing is at least 1.5 times larger than the line spacing" - Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
8. "Content is not required to use these values. The requirement is that a mechanism is available for users to change these presentation aspects" - Note 1 to Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
9. "By space and a half within paragraphs we mean that top of one line is 150% further from the top of the line below it than would be true when the text is 'single spaced' (the default spacing for the font)" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
10. "Half the leading (its half-leading) is added above A of the first available font, and the other half below D of the first available font" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. "Line feed is the distance between two adjacent lines measured from their reference points (see Figure 36). The reference point differs from implementation to implementation, however, in vertical writing mode the horizontal center of the character frame is usually used, and with horizontal writing mode, the vertical center of the character frame is used" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
12. "line feed = character size / 2 + line gap + character size / 2 = character size + line gap" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
13. "It is said that the standard line-gap in Western text layout is one third em spacing, which is smaller than that in Japanese composition" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
14. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
15. "Half-em spacing can be chosen in cases where the line length is short, but one em spacing or close to it is more appropriate when the line length is longer than 35 characters" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
16. "Line height (line spacing) to at least 1.5 times the font size" - Success Criterion 1.4.12 Text Spacing (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
