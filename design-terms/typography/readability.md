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
  - measure
  - tracking
  - typography
status: voice-passed
updated: 2026-12-26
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

A block of text is a paragraph or more, which means several lines that follow one another. Readability comes from how that block is set. The size of the type and the spacing around it are part of it.<sup>2</sup> So is the length of each line, called the [measure](measure.md).<sup>3</sup> The spacing has its own names. The space between lines is set with [line height](line-height.md), which has the older name [leading](leading.md). The space added evenly between letters is [tracking](tracking.md), set with the [letter spacing](letter-spacing.md) control.

Readability is a different question from [legibility](legibility.md), which is how easily a reader can see and recognise [characters](../../programming-terms/text-in-software/character.md), and tell one from another. Every character in a paragraph can be clear, and the paragraph can still be tiring to read.

The word also has a second meaning, used in writing and content work. There, readability measures how complex the words and sentences are, and it is usually reported as a reading level.<sup>4</sup> Formulas such as Flesch-Kincaid give the score.<sup>5</sup> That meaning is about the wording. This entry is about how the text is set.

### Why it matters in design systems

Everyone has opened a page, seen a dense wall of text and closed it again, even though every letter on it was sharp. The letters were not the problem. The lines were too long, or too close together, or both.

In a [design system](../design-system.md) these settings are shared. Line length, line height and spacing can be stored as [design tokens](../design-token.md), which are named design decisions that tools and code share, and every [component](../component.md) uses them. One good decision improves every screen. One poor decision harms every screen.

The Web Content Accessibility Guidelines (WCAG) 2.2 are the W3C standard for [accessible](../design-systems/accessibility.md) web content. Their requirements are called success criteria, and each one can be tested.<sup>6</sup> Each success criterion has one of three levels, A, AA or AAA, and AAA is the highest.<sup>7</sup> Two success criteria are about these settings, at different levels:

| Success criterion         | Level | What the criterion itself requires                                                                                                                                                                                                              |
| ------------------------- | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.4.12 Text Spacing       | AA    | Nothing is lost when a reader sets line height to at least 1.5 times the font size, spacing after paragraphs to at least 2 times, letter spacing to at least 0.12 times and word spacing to at least 0.16 times.<sup>8</sup>                     |
| 1.4.8 Visual Presentation | AAA   | For blocks of text, a way is available for the reader to get lines no wider than 80 characters or glyphs (40 if CJK), text that is not justified (aligned to both the left and the right margins), and line spacing of at least space-and-a-half within paragraphs, among other things.<sup>9</sup> |

Those numbers are requirements, at the level shown. A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a character, and [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) is short for Chinese, Japanese and Korean.

Look at the line-width row again, because it holds two numbers. A count of characters does not mean the same thing in every [script](../../language-terms/writing-systems-and-scripts/script.md), the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) a [language](../../language-terms/linguistics/language.md) is written with. The W3C's explanation, which is advice and not part of the requirement, says that Chinese, Japanese and Korean characters are about twice as wide as other characters at the same readability, so their limit is half.<sup>10</sup> Japanese typesetting plans a line as a number of characters from the start.<sup>11</sup> And in [vertical text](../../terms/vertical-text.md) the lines themselves are vertical,<sup>12</sup> so the length of a line is a height.

Line spacing changes with the script too. In the [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md), parts of the letters and the [marks](../../language-terms/writing-systems-and-scripts/mark.md) placed above and below them reach well beyond the top and bottom of letters in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and that creates a need for larger line spacing.<sup>13</sup> Thai is one example, and each script has to be checked on its own.

WCAG allows for this. Success criterion 1.4.12 has an exception for languages and scripts that do not use one of its spacing properties,<sup>14</sup> and a note to 1.4.8 encourages authors to follow the guidance for their own [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md), which is a script together with the rules one language has for using it.<sup>15</sup> So a line length and a line height tuned on English paragraphs are settings for one script. Treat them as a starting point when your product adds another.

### Example

Take one paragraph in which every character is clear, and make it hard to read three ways without changing the font. The reasons below come from the W3C's explanation of success criterion 1.4.8, which is advice.

1. Let the lines run the full width of a wide screen. Long lines are a barrier for some readers, who have trouble keeping their place.<sup>16</sup>
2. Pull the lines close together. Some readers find it difficult to track text where the lines are close together.<sup>17</sup>
3. Justify the text, which stretches each line so both edges are straight. The uneven spaces between words can join up into "rivers of white" that run down the page.<sup>18</sup>

In all three versions every character is as sharp as before. The paragraph is still harder to get through. That gap is what readability names.

### Do and don't

| Do | Don't |
| --- | --- |
| Choose the size, the line height and the line length together, for each kind of text, and store them as one set. | Give body paragraphs, dense tables and large headings the same settings. |
| Test with the reader's spacing as well as yours. Apply the four values of success criterion 1.4.12 to a real page, and look for text that is cut off or overlaps. | Test only the spacing that you designed. |
| Set a real paragraph at its real width, in every script you ship, and ask somebody who reads that script whether it is comfortable. | Judge by a single line. It cannot show a line that is too long, or lines that are too close. |

### Common mistake

**Reading the WCAG numbers as a recipe,** as in "set line height to 1.5 and the text passes". Neither criterion asks for that. For 1.4.12, content is not required to use the spacing values. The requirement is that nothing is lost when a reader overrides the spacing.<sup>19</sup> For 1.4.8, the requirement is that a mechanism is available for the reader to change these settings.<sup>20</sup>

So a page can use comfortable spacing and still fail, because text inside a box that cannot grow is cut off when a reader adds space, and cut-off text is a failure.<sup>21</sup> The numbers describe what a reader may need. Your layout has to survive them.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Component](../component.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [L1 speakers](../../language-terms/linguistics/l1-speakers.md) · [L2 speakers](../../language-terms/linguistics/l2-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](measure.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tracking](tracking.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Typography](./)

### Further reading

* Code & specs: [Understanding Success Criterion 1.4.8: Visual Presentation (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)

### Sources

1. "Readability describes how comfortable it is for a person to engage with text created with legible type" - Readability, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/readability](https://fonts.google.com/knowledge/glossary/readability)
2. "Typesetting controls the readability of a text with the size, style, and spacing of its type" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
3. "Controlling the length of lines of text (also known as measure) helps readers' attention flow easily from one line to the next, making reading more natural and comfortable" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
4. "Readability measures the complexity of the words and sentence structure in a piece of content" and "It's usually reported as the reading level" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
5. "Readability is usually scored by computer" and "a common formula is built into Microsoft Word: in Word 2013, the Flesch-Kincaid reading level is available under Review > Spelling & Grammar" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
6. "For each guideline, testable success criteria are provided" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, WCAG 2 Layers of Guidance [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#wcag-2-layers-of-guidance](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#wcag-2-layers-of-guidance)
7. "three levels of conformance are defined: A (lowest), AA, and AAA (highest)" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, WCAG 2 Layers of Guidance [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#wcag-2-layers-of-guidance](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#wcag-2-layers-of-guidance)
8. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size; Spacing following paragraphs to at least 2 times the font size; Letter spacing (tracking) to at least 0.12 times the font size; Word spacing to at least 0.16 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
9. "For the visual presentation of blocks of text, a mechanism is available to achieve the following" including "Width is no more than 80 characters or glyphs (40 if CJK)", "Text is not justified (aligned to both the left and the right margins)" and "Line spacing (leading) is at least space-and-a-half within paragraphs" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
10. "Chinese, Japanese and Korean (CJK) characters are approximately twice as wide as non-CJK characters when both types of characters are displayed with characteristics that achieve the same readability, so the maximum line width for CJK characters is half that of non-CJK characters" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
11. "specify the character size, the line length (the number of characters per line), the number of lines per page, and the line gap" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020, 2.4.1 Procedure for Defining the Kihon-hanmen [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#procedure-for-defining-the-kihon-hanmen](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/#procedure-for-defining-the-kihon-hanmen)
12. "A vertical writing mode is one with vertical lines of text" - CSS Writing Modes Level 4, W3C Candidate Recommendation, 30 July 2019, 1. Introduction to Writing Modes [https://www.w3.org/TR/2019/CR-css-writing-modes-4-20190730/#text-flow](https://www.w3.org/TR/2019/CR-css-writing-modes-4-20190730/#text-flow)
13. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
14. "Exception: Human languages and scripts that do not make use of one or more of these text style properties in written text can conform using only the properties that exist for that combination of language and script" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
15. "Writing systems for some languages use different presentation aspects to improve readability and legibility" and "Authors are encouraged to follow guidance for improving readability and legibility of text in their writing system" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA), Note 2 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
16. "For people with some reading or vision disabilities, long lines of text can become a significant barrier. They have trouble keeping their place and following the flow of text" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
17. "People with some cognitive disabilities find it difficult to track text where the lines are close together" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
18. "The uneven spacing between words in fully justified text can cause "rivers of white" space to run down the page making reading difficult and in some cases impossible" - Understanding Success Criterion 1.4.8: Visual Presentation, W3C [https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)
19. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
20. "Content is not required to use these values. The requirement is that a mechanism is available for users to change these presentation aspects" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.8 Visual Presentation (Level AAA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
21. "some types of failures when authors do not take into consideration that users may override spacing to the metrics specified in this success criterion" and "Vertical text cut off is a failure" - Understanding Success Criterion 1.4.12: Text Spacing, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
