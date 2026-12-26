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
updated: 2026-12-26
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

In [typography](../../terms/typography.md), leading is an older word for line height, which is the distance from one line of text to the next, usually measured from one baseline to the next.<sup>1</sup> A [baseline](baseline.md) is the invisible line that the letters of a line of text are lined up on.

The word is said like "bedding". It comes from metal type, when print shops put strips of lead between lines of type to add space.<sup>2</sup> Today, Figma and CSS, the code that styles web pages, say [line height](line-height.md). Adobe InDesign still says leading. So ask which of two measurements somebody means:

| What they mean | What it measures | Who uses it this way |
| --- | --- | --- |
| The whole step | From one line to the next. This is the same as line height | [Apple](https://developer.apple.com/design/human-interface-guidelines/typography), in its guidelines for app design,<sup>3</sup> and [Adobe InDesign](https://helpx.adobe.com/indesign/using/leading.html)<sup>4</sup> |
| Only the extra space | What is left of the line height when the [height that the font sets aside](../../programming-terms/fonts/ascent-and-descent.md) is taken away | [CSS](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)<sup>5</sup> |

The same spelling has another meaning in components, where it sounds like "leader". The leading edge is the side where a line of text starts, which is the left in English.<sup>6</sup>

### Why it matters in design systems

Leading is a word that moves between people and tools, so it matters most when a value is handed over: from a brand guideline to a design file, or from a design to the code.

A brand guideline may say "16 point type with 24 point leading". For a print designer, that is the whole step, 24 points from one baseline to the next. In CSS, the leading is only what is left of the 24 after the height that the font sets aside, and half of it goes above the letters and half below.<sup>7</sup> Somebody who reads the 24 as extra space adds it to the height of the letters, and the lines end up much further apart. Then the design and the website have different line heights, and the cards and rows that hold this text can have different heights too.

So when a value arrives with the word leading, a team first asks which of the two it is. Then it saves the value as [line height](line-height.md), the name that Figma and CSS use. If the number was leading in the CSS meaning, the height that the font sets aside has to be added first. The Line height page says what changes the value later, such as a new [language](../../language-terms/linguistics/language.md) or a new [typeface](../../programming-terms/fonts/typeface.md).

The whole step does not start at a baseline everywhere. Japanese typesetting has the same two ideas under its own names. The line gap is the empty space between two lines. The line feed is the whole step, usually measured between the centres of the frames that the [characters](../../programming-terms/text-in-software/character.md) sit in.<sup>8</sup> So ask the same question about a number from a Japanese guideline.

### Example

Take 16px text with 24px from one baseline to the next. That is 150% of the size of the type.

Now suppose the [font](../../programming-terms/fonts/font.md) sets aside 19px of those 24 for its letters. In the first meaning of the word, the leading is 24px. In the CSS meaning it is 5px, with 2.5px placed above the letters and 2.5px below. Both people are describing the same paragraph.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* Line height: the name in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) and in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height), the code that styles web pages. It is the main term, so it has [its own page](line-height.md)
* Line spacing: in [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing), the accessibility standard.<sup>9</sup> [Monotype](https://www.monotype.com/resources/expertise/typography-terms-and-definitions) writes it as one word

### Related terms and mentions

<details>

<summary>To hand over a number: is it the whole step between lines, or only the extra space? (5)</summary>

* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): the height that a font sets aside for its letters. In the CSS meaning, leading is what is left of the line height after that height is taken away
* [Baseline](baseline.md): the invisible line that letters are lined up on. In print, leading is usually the distance from one baseline to the next
* [Character](../../programming-terms/text-in-software/character.md): one unit of text. In Japanese typesetting, the step between lines is usually measured from the centre of the frames around the characters, not from a baseline
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the letters. If the number is leading in the CSS meaning, add the height that the font sets aside to get the line height
* [Line height](line-height.md): the name that Figma and CSS use for the whole step. Save the value under this name, so that nobody has to ask which meaning you used

</details>

<details>

<summary>To check the value later: what can make it too tight? (2)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can have marks that reach further up or down, and then the old value may be too tight
* [Typeface](../../programming-terms/fonts/typeface.md): a new typeface may not fit the old line height, so check the value again

</details>

<details>

<summary>To talk about space in text: which other words sound close? (2)</summary>

* [Tracking](tracking.md): space between letters. Leading is about the space between lines
* [Vertical trim](vertical-trim.md): removes the extra space above the first line and below the last one, and part of that is what CSS calls leading

</details>

<details>

<summary>Backlinks: 16 pages that link to Leading</summary>

**Typography (6):** [Baseline](baseline.md) · [Kerning](kerning.md) · [Line height](line-height.md) · [Readability](readability.md) · [Tracking](tracking.md) · [Vertical trim](vertical-trim.md)

**Writing systems & script terms (3):** [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Vertical text](../../terms/vertical-text.md)

**Design systems (2):** [Accessibility](../design-systems/accessibility.md) · [Design system](../design-system.md)

**Font terms (3):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Font](../../programming-terms/fonts/font.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Kerning, tracking, leading and spacing (TypeType)](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/)

## Cited sources

1. "In the digital age it now means the vertical space between lines of text, from baseline to baseline. Also known as linespacing" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
2. "The traditional term for line spacing is leading (rhymes with bedding), so named because traditional print shops put strips of lead between lines of type to increase vertical space" - Line spacing, Butterick's Practical Typography [https://practicaltypography.com/line-spacing.html](https://practicaltypography.com/line-spacing.html)
3. The table of iOS text styles gives the style Body, at the default size, a "Size (points)" of 17 and a "Leading (points)" of 22, which is the whole step - Typography, Apple Human Interface Guidelines, read 26 December 2026 [https://developer.apple.com/design/human-interface-guidelines/typography](https://developer.apple.com/design/human-interface-guidelines/typography)
4. "Leading controls the vertical distance between text baselines" - Adjust line spacing with leading in InDesign, Adobe Help Center [https://helpx.adobe.com/indesign/using/leading.html](https://helpx.adobe.com/indesign/using/leading.html)
5. "Calculate the leading L as L = line-height - (A + D)" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
6. "For a device that uses a left-to-right language, the leading edge is on the left" - leading, SwiftUI, Apple Developer Documentation [https://developer.apple.com/documentation/swiftui/horizontalalignment/leading](https://developer.apple.com/documentation/swiftui/horizontalalignment/leading)
7. "Half the leading (its half-leading) is added above A of the first available font, and the other half below D of the first available font" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
8. "The smallest amount of space between adjacent lines" and "Line feed is the distance between two adjacent lines measured from their reference points (see Figure 36). The reference point differs from implementation to implementation, however, in vertical writing mode the horizontal center of the character frame is usually used, and with horizontal writing mode, the vertical center of the character frame is used" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
9. "Line height (line spacing) to at least 1.5 times the font size" - Success Criterion 1.4.12 Text Spacing (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
