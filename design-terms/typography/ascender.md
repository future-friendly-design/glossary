---
term: Ascender
slug: ascender
aliases: []
level: foundational
depth: core
summary: In typography, an ascender is the part of a glyph that rises above the x-height, which is the height of short lowercase letters such as x.
related:
  - typography
  - descender
  - x-height
  - cap-height
  - baseline
  - ascent-and-descent
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/os2
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/expertise/typography-terms-and-definitions
    type: authority
  - title: Ascenders & descenders (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/ascenders_descenders
    type: resource
child_of: typography
contrasts_with:
  - ascent-and-descent
  - descender
license: CC-BY-4.0
tags:
  - typography
---

# Ascender

## Definition

In [typography](../../terms/typography.md), an ascender is the part of a [glyph](../../programming-terms/fonts/glyph.md) that rises above the x-height, which is the height of short lowercase letters such as x.<sup>1</sup> A glyph is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), such as a letter or a digit.

Look at the word `bold`. The `b`, the `l` and the `d` each have a tall stroke that rises above the `o`. The part of each stroke above the `o` is an ascender.

The `o` in `bold` reaches about the [x-height](x-height.md). The opposite of an ascender is a [descender](descender.md), the part of a glyph that drops below the [baseline](baseline.md), which is the invisible line that letters are lined up on.

The word is mostly used for lowercase letters.<sup>2</sup> Capital letters have a measurement of their own, the [cap height](cap-height.md). Digits can have ascenders too. Some fonts hold digits that are designed to look like lowercase letters, a [figure style](figure-styles.md) called oldstyle, and in most typefaces the oldstyle 6 and 8 have ascenders.<sup>3</sup>

### Why it matters in design systems

Type two lines of text and pull them closer together. At some point, the ascenders in the second line touch the descenders in the first. Ascenders need room, and a [design system](../design-system.md) decides how much room they get.

* **Line height.** The [line height](line-height.md) you save in a [text style](../design-systems/text-style.md) sets how much space each line gets. If ascenders touch the descenders above them, the line height is too tight.<sup>4</sup>
* **Spacing around text.** A text box is often taller than the letters in it, because the font keeps room for the few characters and marks that reach further.<sup>5</sup> That extra room can make a button label look off-centre, even when the padding is equal. [Vertical trim](vertical-trim.md) removes it.<sup>6</sup> If you trim to the cap height, ascenders that are taller than the capitals stick out above the box.
* **Support for more than one script.** The [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) has no lowercase letters, so it has no x-height.<sup>7</sup> The word "ascender" is still used for the parts of its letters that reach high above the baseline, and they reach much further than ascenders in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>8</sup> A line height that works for English can be too tight for Arabic, so test it with real text and ask someone who reads the [script](../../language-terms/writing-systems-and-scripts/script.md).

In a font file, "ascender" is also the name of a number.<sup>9</sup> It tells software how much room to leave above the baseline, and CSS, the code that styles web pages, calls it the [ascent](../../programming-terms/fonts/ascent-and-descent.md). It belongs to the whole font, so it does not have to match the ascender of any one glyph.<sup>10</sup> Fonts store different numbers, so text can sit higher or lower in its box after you change the [typeface](../../programming-terms/fonts/typeface.md).

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Baseline](baseline.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](descender.md) · [Design system](../design-system.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Line height](line-height.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Text style](../design-systems/text-style.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

### Sources

1. "An ascender is an upward part of a letterform (often a vertical stroke) that extends above the x-height and usually above the cap height, such as the stem of a lowercase b or d" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
2. "Any part in a lowercase letter that extends above the x-height" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "In most typefaces, the old-style figures 3, 4, 5, 7, 9 have descenders, while the 6 and 8 have ascenders" - Manual: Numerals, type.today [https://type.today/en/journal/numerals](https://type.today/en/journal/numerals)
4. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
5. "the ascent and descent font metrics themselves often include extra space above and below the most typical glyph shapes in order to accommodate occasional characters and diacritics that ascend or descend beyond the typical bounds" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
6. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
7. "There is no case distinction" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
8. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
9. "The typographic ascender for this font" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
10. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
