---
term: Leading
slug: leading
aliases:
  - line spacing
keywords:
  - line spacing
level: foundational
depth: core
summary: In typography, leading is an older word for line height, which is the distance from one line of text to the next, usually measured from one baseline to the next.
related:
  - line-height
  - tracking
  - baseline
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Kerning, tracking, leading and spacing (TypeType)
    url: >-
      https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/
    type: authority
child_of: typography
contrasts_with:
  - line-height
license: CC-BY-4.0
tags:
  - typography
---

# Leading

## Definition

In [typography](../../terms/typography.md), leading is an older word for line height, which is the distance from one line of text to the next, usually measured from one baseline to the next.<sup>1</sup> A [baseline](baseline.md) is the invisible line that the [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) in a line of text are lined up on.

The word is said like "bedding". It comes from metal type, when print shops put strips of lead between lines of type to add space.<sup>2</sup> Today, Figma<sup>3</sup> and [CSS](../../programming-terms/css.md), the code that styles web pages,<sup>4</sup> say [line height](line-height.md). Adobe InDesign still says leading.<sup>5</sup> So ask which of two measurements somebody means:

| What they mean | What it measures | Who uses it this way |
| --- | --- | --- |
| The whole step | From one line to the next. This is the same as [line height](line-height.md) | [Apple](https://developer.apple.com/design/human-interface-guidelines/typography), in its guidelines for app design,<sup>6</sup> and [Adobe InDesign](https://helpx.adobe.com/indesign/using/leading.html)<sup>5</sup> |
| Only the extra space | In print, what is added to the [font size](font-size.md). In CSS, what is left of the line height when the [height that the font sets aside](../../programming-terms/fonts/ascent-and-descent.md) is taken away | Many authors who write about print,<sup>7</sup> [CSS](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/),<sup>8</sup> and Apple in the code of its fonts<sup>9</sup> |

The whole step does not start at a baseline everywhere. Japanese typesetting has two similar ideas under its own names. The line feed is the whole step, usually measured between the centres of the frames that the [characters](../../programming-terms/text-in-software/character.md) sit in. The line gap is the empty space between two lines.<sup>10</sup> In [vertical text](../../terms/vertical-text.md), where a line is a column, both are measured from one column to the next.

The same spelling has another meaning in [components](../component.md), where it sounds like "leader". The leading edge is the side where a line of text starts, which is the left in English<sup>11</sup> and the right in [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), leading is part of typography, and is related to [line height](line-height.md) and to [handoff](../design-systems/handoff.md), when a design goes to the people who build it. It matters because people use this one word for two measurements, so the same number can give two different line heights. So your team has to decide which of the two a number means, and save it under one name, line height. Then, on the website too, people see the space that the designer chose between the lines.

A [brand](../design-tokens/brand.md) guideline may say "16 point type with 24 point leading". A point is a unit for font sizes that comes from print. It is not the point of Apple's apps, which is a unit for screens. For a print designer today, that is usually the whole step, from one baseline to the next. Say the [font](../../programming-terms/fonts/font.md) sets aside 19 points for its symbols. Somebody who reads the 24 as extra space in the CSS meaning adds it to the 19, and the lines end up 43 points apart. Then the cards and rows that hold this text can be taller on the website than in the design.

So when a number arrives with the word leading, first ask which of the two measurements it is. If it is only the extra space, ask what it is added to. In print, that is the [font size](font-size.md), so 16 point type with 4 points of extra space has a line height of 20 points.<sup>12</sup> In the CSS meaning, that is the height that the font sets aside at that font size, which is its [ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) together. Save the result as line height. Check the value again when you add a [language](../../language-terms/linguistics/language.md) or change the [typeface](../../programming-terms/fonts/typeface.md).

### Example

The guideline uses points, and a screen uses pixels. The ratio is the same in both: 24 divided by 16 is 1.5. The size is not: on the web, 16 points are [about 21 pixels](font-size.md#definition). So save `150%` in the Figma [text style](../design-systems/text-style.md), and `1.5` in the code and the [design token](../design-token.md), a named design decision that tools and code share. Say your team chooses `1rem` (16px) for the text. A [`rem`](font-size.md#definition) is a unit based on the reader's base text size, which is usually 16 pixels. The line height is then 24px.

Now suppose the font sets aside 19px for its symbols. In the first meaning of the word, the leading is 24px. As extra space in print, it is 8px. In the CSS meaning it is 5px, with 2.5px placed above those 19px and 2.5px below.<sup>13</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Line height: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) and in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height), the code that styles web pages. It is the main term, so it has [its own page](line-height.md)
* Line spacing: in [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation), the accessibility standard.<sup>14</sup> [Monotype](https://www.monotype.com/resources/expertise/typography-terms-and-definitions) writes it as one word. It mostly means the whole step. [Line height](line-height.md#definition) says where its number can mean something else

### Related terms and mentions

<details>

<summary>To hand over a number: is it the whole step between lines, or only the extra space? (8)</summary>

* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): the height that a font sets aside for its symbols. In the CSS meaning, leading is what is left of the line height after that height is taken away
* [Baseline](baseline.md): the invisible line that symbols are lined up on. In print, leading is usually the distance from one baseline to the next
* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. Its guideline may give a leading in points, so ask which of the two measurements the number is
* [Character](../../programming-terms/text-in-software/character.md): one unit of text. In Japanese typesetting, the step between lines is usually measured from the centre of the frames around the characters, not from a baseline
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. If the number is leading in the CSS meaning, add the height that the font sets aside to get the line height
* [Handoff](../design-systems/handoff.md): when a design goes to the people who build it. Write line height beside the number, and not leading
* [Line height](line-height.md): the name that Figma and CSS use for the whole step. Save the whole step under this name, so that nobody has to ask what you meant
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The font sets aside more height than most symbols need, so the CSS leading is not the empty space you see

</details>

<details>

<summary>To save the number: where does it go, and in what form? (3)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. Its property is `line-height`, and leading in its rules is only the extra space
* [Design token](../design-token.md): a named design decision that tools and code share. Save the ratio in it as line height, such as `1.5`, and not the points from a guideline
* [Text style](../design-systems/text-style.md): a set of text settings saved under one name. In Figma, save the line height there as a percentage, such as `150%`, because a ratio is the same in points and in pixels

</details>

<details>

<summary>To check the value later: what can make it too tight? (2)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can have marks that reach further up or down, and then the old value may be too tight
* [Typeface](../../programming-terms/fonts/typeface.md): a new typeface may not fit the old line height, so check the value again

</details>

<details>

<summary>To talk about leading: what else can the word, or the space, mean? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): runs from right to left, so its leading edge is on the right
* [Component](../component.md): a part of an interface, such as a button. Its leading edge is the side where the text starts, and has nothing to do with the space between lines
* [Design system](../design-system.md): is shared by many teams. If two of them read one number in two ways, the same text gets two line heights, so save the number once, as line height
* [Font size](font-size.md): the number that sets how large text is. In print, leading in the sense of extra space is added to it
* [Tracking](tracking.md): a change to the space between characters. Leading is about the space between lines
* [Vertical text](../../terms/vertical-text.md): text in columns. There the step runs from one column to the next, and not from top to bottom
* [Vertical trim](vertical-trim.md): removes the extra space above the first line and below the last one, and part of that is what CSS calls leading

</details>

<details>

<summary>Backlinks: 10 pages that link to Leading</summary>

**Typography (5):** [Baseline](baseline.md) · [Line height](line-height.md) · [Readability](readability.md) · [Tracking](tracking.md) · [Vertical trim](vertical-trim.md)

**Writing systems & script terms (3):** [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Vertical text](../../terms/vertical-text.md)

**Font terms (1):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Kerning, tracking, leading and spacing (TypeType)](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/)

## Cited sources

1. "In the digital age it now means the vertical space between lines of text, from baseline to baseline. Also known as linespacing" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
2. "The traditional term for line spacing is leading (rhymes with bedding), so named because traditional print shops put strips of lead between lines of type to increase vertical space" - Line spacing, Butterick's Practical Typography [https://practicaltypography.com/line-spacing.html](https://practicaltypography.com/line-spacing.html)
3. "Line height allows you to control the vertical distance between lines of text in a paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
4. "The line-height CSS property sets the height of a line box in horizontal writing modes" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
5. "Leading controls the vertical distance between text baselines" - Adjust line spacing with leading in InDesign, Adobe Help Center [https://helpx.adobe.com/indesign/using/leading.html](https://helpx.adobe.com/indesign/using/leading.html)
6. The table of iOS text styles gives the style Body, at the default size, a "Size (points)" of 17 and a "Leading (points)" of 22, which is the whole step - Typography, Apple Human Interface Guidelines, read 26 December 2026 [https://developer.apple.com/design/human-interface-guidelines/typography](https://developer.apple.com/design/human-interface-guidelines/typography)
7. "Traditionally, leading refers only to additional space inserted between lines of type; many authors retain this distinction" - leading, Fontology glossary, Fonts.com, now on MyFonts [https://www.myfonts.com/pages/fontscom-learning-fontology-glossary-l](https://www.myfonts.com/pages/fontscom-learning-fontology-glossary-l)
8. "Calculate the leading L as L = line-height - (A + D)" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. "The leading value represents additional space between lines of text and is measured in points" - leading, UIFont, Apple Developer Documentation [https://developer.apple.com/documentation/uikit/uifont/leading](https://developer.apple.com/documentation/uikit/uifont/leading)
10. "The smallest amount of space between adjacent lines" and "Line feed is the distance between two adjacent lines measured from their reference points (see Figure 36). The reference point differs from implementation to implementation, however, in vertical writing mode the horizontal center of the character frame is usually used, and with horizontal writing mode, the vertical center of the character frame is used" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
11. "For a device that uses a left-to-right language, the leading edge is on the left" - leading, SwiftUI, Apple Developer Documentation [https://developer.apple.com/documentation/swiftui/horizontalalignment/leading](https://developer.apple.com/documentation/swiftui/horizontalalignment/leading)
12. "For example, when type is specified as 10/12, this notation is traditionally expressed verbally as 10 point type with 2 points of leading" - leading, Fontology glossary, Fonts.com, now on MyFonts [https://www.myfonts.com/pages/fontscom-learning-fontology-glossary-l](https://www.myfonts.com/pages/fontscom-learning-fontology-glossary-l)
13. "Half the leading (its half-leading) is added above A of the first available font, and the other half below D of the first available font" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
14. "Line spacing (leading) is at least space-and-a-half within paragraphs" - Success Criterion 1.4.8 Visual Presentation (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#visual-presentation)
