---
term: Descender
slug: descender
aliases: []
level: foundational
depth: core
summary: In typography, a descender is the part of a glyph that drops below the baseline, which is the invisible line that letters such as x sit on.
related:
  - typography
  - ascender
  - baseline
  - x-height
  - leading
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
  - ascender
license: CC-BY-4.0
tags:
  - typography
---

# Descender

## Definition

In [typography](../../terms/typography.md), a descender is the part of a [glyph](../../programming-terms/fonts/glyph.md) that drops below the baseline, which is the invisible line that letters such as x sit on.<sup>1</sup> A glyph is the shape a [font](../../programming-terms/fonts/font.md) holds for a [character](../../programming-terms/text-in-software/character.md), such as a letter or a digit.

Look at the word `page`. The `p` and the `g` each have a tail that hangs lower than the `a` and the `e`. The part of each tail below the [baseline](baseline.md) is a descender.

The opposite of a descender is an [ascender](ascender.md), the part of a glyph that rises above the [x-height](x-height.md), which is the height of short lowercase letters such as x.

In the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), the lowercase letters g, j, p, q and y are the most common ones with descenders.<sup>2</sup> In italic styles, the letter f often has one too. Digits can also have descenders. In the [figure style](figure-styles.md) called oldstyle, they are usually the 3, 4, 5, 7 and 9.<sup>3</sup>

### Why it matters in design systems

Descenders connect the shapes in a [typeface](../../programming-terms/fonts/typeface.md) to the space below a line of text, down to the next line or the edge of a button. In a [design system](../design-system.md), pay the most attention to them when the typeface changes, and when a product adds a language.

Put the word `page` in a button and `HELLO` in the one beside it. If [vertical trim](vertical-trim.md) cuts the text box at the baseline, which CSS, the code that styles web pages, allows,<sup>4</sup> the tails of the `p` and the `g` hang below the box. The padding is the same number in both buttons, and it looks tighter under `page`.

In a paragraph, the tails reach towards the next line. The [line height](line-height.md) saved in the [text style](../design-systems/text-style.md) keeps the two apart. When the typeface has longer descenders, they can touch the ascenders below them, and then the line height is too tight.<sup>5</sup>

The language decides what they meet there. In English, it is mostly plain letters. In French, a capital can carry an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md), so put `gyp` above `ÉÀ` to test it. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), descenders themselves reach much further from the baseline than they do in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>6</sup> When the line height goes up for one of these, the rows and buttons that hold the text may need to grow.

In a font file, "descender" is also the name of a number, and it is written as a negative value.<sup>7</sup> It tells software how much room to leave below the baseline, and CSS calls it the [descent](../../programming-terms/fonts/ascent-and-descent.md). It belongs to the whole font, so it does not have to match the descender of any one glyph.<sup>8</sup> In fonts for Chinese, Japanese and Korean, known together as [CJK](../../language-terms/writing-systems-and-scripts/cjk.md), that are made for both horizontal and [vertical text](../../terms/vertical-text.md), the number marks the bottom of the box each glyph is designed in, not the reach of a tail.<sup>9</sup>

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Ascender](ascender.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Design system](../design-system.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Line height](line-height.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Text style](../design-systems/text-style.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

### Sources

1. "A descender goes the other way: It’s a downward vertical stroke that extends below the baseline, such as the stem of a lowercase g or p" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
2. "The lower-case g, j, p, q, and y are the most common characters with descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "In italics, f often has a descender. The old-style numerals 3, 4, 5, 7, and 9 also have descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
4. "Use the alphabetic baseline as the under edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
6. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
7. "typoDescender: the depth of the descenders in units (negative value)" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
8. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. "For CJK (Chinese, Japanese, and Korean) fonts that are intended to be used for vertical (as well as horizontal) layout, the required value for sTypoDescender is that which describes the bottom of the ideographic em-box" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
