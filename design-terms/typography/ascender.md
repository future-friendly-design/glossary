---
term: Ascender
slug: ascender
aliases: []
level: foundational
depth: core
summary: In typography, an ascender is the part of a glyph that rises above the height of the short letters around it, such as the tall stem of the letter h.
related:
  - descender
  - x-height
  - cap-height
  - baseline
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/os2
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/studio/typography-terms
    type: authority
  - title: Ascenders & descenders (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/ascenders_descenders
    type: resource
license: CC-BY-4.0
tags:
  - typography
---

# Ascender

## Definition

In [typography](../../terms/typography.md), an ascender is the part of a glyph that rises above the height of the short letters around it, such as the tall stem of the letter h.<sup>1</sup>

Look at the word `bold`. The `b`, the `l` and the `d` each have a stem that stands taller than the `o`. Those stems are ascenders.

A [glyph](../../programming-terms/fonts/glyph.md) is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), such as a letter or a digit. The height of the short lowercase letters, such as `o` and `x`, is called the [x-height](x-height.md). The opposite of an ascender is a [descender](descender.md), the part of a glyph that drops below the [baseline](baseline.md), which is the invisible line that letters rest on.

Letters are not the only characters with ascenders. Some fonts hold digits that are designed to look like lowercase letters, a [figure style](figure-styles.md) called oldstyle. In most typefaces that have them, the 6 and the 8 have ascenders.<sup>2</sup>

### Why it matters in design systems

Type two lines of text and pull them closer together. Sooner or later, the ascenders in the second line touch the descenders in the first. Ascenders need room, and a [design system](../design-system.md) decides how much room they get.

* **Line height.** The [line height](line-height.md) you save in a [text style](../design-systems/text-style.md) sets how much space there is between the lines. If ascenders touch the descenders above them, the line height is too tight.<sup>3</sup>
* **Spacing around text.** A text box includes room for ascenders above the letters. That room can make a button label look off-centre, even when the padding is equal. [Vertical trim](vertical-trim.md) removes the extra space.<sup>4</sup>
* **Support for more than one script.** Ascenders in the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) reach much further from the baseline than they do in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>5</sup> A line height that works for English can be too tight for Arabic, so test it with real text and ask someone who reads the [script](../../language-terms/writing-systems-and-scripts/script.md).

Developers also use the word "ascender" for a number stored in the font file. The number tells software how much room to leave above the baseline. It describes the font as a whole, so it does not have to match the ascender of any one glyph.<sup>6</sup> Each font has its own number, which is why text can move up or down in its box when you change the [typeface](../../programming-terms/fonts/typeface.md).

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Baseline](baseline.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](descender.md) · [Design system](../design-system.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Line height](line-height.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Text style](../design-systems/text-style.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/studio/typography-terms)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

### Sources

1. "An ascender is an upward part of a letterform (often a vertical stroke) that extends above the x-height and usually above the cap height, such as the stem of a lowercase b or d" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
2. "In most typefaces, the old-style figures 3, 4, 5, 7, 9 have descenders, while the 6 and 8 have ascenders" - Manual: Numerals, type.today [https://type.today/en/journal/numerals](https://type.today/en/journal/numerals)
3. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
4. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
5. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
6. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
