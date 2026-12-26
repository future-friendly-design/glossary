---
term: Cap height
slug: cap-height
aliases: []
level: foundational
depth: core
summary: In typography, cap height is the distance from the baseline to the top of flat-topped capital letters, such as H.
related:
  - x-height
  - baseline
  - ascender
  - vertical-trim
  - typography
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: CSS Inline Layout Module Level 3 (W3C)
    url: https://www.w3.org/TR/2024/WD-css-inline-3-20241218/
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/expertise/typography-terms-and-definitions
    type: authority
  - title: Cap height (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/cap_height
    type: resource
child_of: typography
contrasts_with:
  - x-height
license: CC-BY-4.0
tags:
  - typography
---

# Cap height

## Definition

In [typography](../../terms/typography.md), cap height is the distance from the baseline to the top of flat-topped capital letters, such as H.<sup>1</sup>

The [baseline](baseline.md) is the invisible line that letters are lined up on. The measurement leaves out [diacritics](../../language-terms/writing-systems-and-scripts/diacritic.md), the accents and other small [marks](../../language-terms/writing-systems-and-scripts/mark.md) that can sit above a capital, as in É.<sup>2</sup> Type designers record cap height as one of four vertical measurements of a [typeface](../../programming-terms/fonts/typeface.md). The other three are the [x-height](x-height.md), which is the height of short lowercase letters such as x, the height of the [ascenders](ascender.md), and the reach of the [descenders](descender.md) below the baseline.<sup>3</sup> The [ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) of a font are different numbers.

### Why it matters in design systems

Whether a label looks centred, beside an icon or inside a button, depends on the cap height of its [typeface](../../programming-terms/fonts/typeface.md). It matters most when the typeface changes, and when a label is shown in a script that has no capital letters.

Type a capital H in two typefaces at the same font size. One can be taller than the other.<sup>4</sup> An icon that looked level with the capitals can now look too high or too low, so its place or its size has to be checked again. Measure with a letter that has a flat top. Round letters such as O reach a little higher, so that they do not look smaller, and the extra amount is called overshoot.<sup>5</sup>

Software uses the cap height as well. A [font](../../programming-terms/fonts/font.md) file can store its cap height, and [vertical trim](vertical-trim.md), which cuts off the empty space above and below text, can cut the text box there.<sup>6</sup> When the font changes, the trimmed box can get taller or shorter, and the button around it can change with it. Cap height leaves out accents, so the accent on É sits outside that box.

Then the product adds a language in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used for writing. Cap height belongs to scripts with capitals, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md).<sup>7</sup> [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) has none.<sup>8</sup> CSS, the code that styles web pages, still defines a cap height for every font,<sup>9</sup> and the number may not match anything a reader sees.

So a rule such as "centre the icon on the cap height" is a rule for scripts with capitals. For any other script, a team has to decide again what the icon and the label line up with, together with somebody who reads it.

***

### Related terms and mentions

[Ascender](ascender.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Baseline](baseline.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](descender.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [CSS Inline Layout Module Level 3 (W3C)](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Cap height (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/cap_height)

### Sources

1. "Cap height is the height of a typeface’s uppercase letters, measured from the baseline to the top of flat-topped glyphs" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
2. "The height from the baseline to the top of the uppercase letters (not including diacritics)" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
4. "This is usually slightly lower than the ascender height, and cap height can vary between typefaces" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
5. "The amount to which a round or pointed letter extends beyond comparable letters with flat tops or bottoms. This optical correction prevents those letters from appearing smaller" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
6. "Use the cap-height baseline as the over edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
7. "Corresponds to the top of capital letters (such as “T”, “Б”, “Σ”) in Latin, Cyrillic, Greek, etc." - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
8. "There is no case distinction" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
9. "However, a cap is defined even for fonts that do not contain Latin letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
