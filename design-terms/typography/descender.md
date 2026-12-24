---
term: Descender
slug: descender
aliases: []
level: foundational
depth: core
summary: A descender is the part of a letter that drops below the baseline.
related:
  - ascender
  - baseline
  - x-height
  - leading
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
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

# Descender

## Definition

A descender is the part of a letter that drops below the baseline.<sup>1</sup>

A descender is one of the parts of a letter that [typography](../../terms/typography.md), the work of deciding how written text looks, works with.<sup>2</sup>

The [baseline](baseline.md) is the invisible line that letters rest on. In the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), the lowercase letters g, j, p, q and y are the most common ones with descenders.<sup>3</sup> Other shapes can have them too. In italic styles the letter f often has one, and so do the numerals 3, 4, 5, 7 and 9 in the [figure style](figure-styles.md) called old-style.<sup>4</sup> The opposite part, which rises above the [x-height](x-height.md) of the short lowercase letters, is called an [ascender](ascender.md).

### Why it matters in design systems

Write the word `page` on lined paper, and the tails of the `p` and the `g` cross the line you are writing on. Those tails need room. On a screen, that room has to be set aside before any text is shown.

The [font](../../programming-terms/fonts/font.md), the file that holds a [typeface](../../programming-terms/fonts/typeface.md)'s shapes, is where it is set aside. Each font stores a number for how far below the baseline its text may reach. That number is also called the descender, and it is written as a negative value.<sup>5</sup> The font format recommends a sum for line spacing. It subtracts the descender from the matching number for the room above the baseline, then adds any gap the font asks for between lines. The result is the recommended default distance from one baseline to the next,<sup>6</sup> the distance known as [leading](leading.md). So "descender" can mean the tail of one letter or a single number for a whole font, and it helps to say which one you mean.

Two design decisions touch descenders directly.

The first is [line height](line-height.md). To test a tight line height, set two lines so that letters with descenders sit directly above capitals that carry [accents](../../language-terms/writing-systems-and-scripts/diacritic.md), such as `gyp` over `ÉÀ`, and look for the place where they meet.

The second is trimming. [Vertical trim](vertical-trim.md) removes the extra room a font reserves above and below its letters, and in CSS, the code that styles web pages, the bottom of a trimmed text box can be set to the baseline.<sup>7</sup> Descenders then hang below the box. Padding measured from that edge will look tighter under `page` than under `HELLO`.

How much room descenders need depends on the [script](../../language-terms/writing-systems-and-scripts/script.md). In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), ascenders and descenders reach much further from the baseline than they do in Latin.<sup>8</sup> Fonts for Chinese, Japanese and Korean, known together as [CJK](../../language-terms/writing-systems-and-scripts/cjk.md), differ in another way. Each [glyph](../../programming-terms/fonts/glyph.md), a shape the font holds, is designed inside a box, and in fonts made for both horizontal text and [vertical text](../../terms/vertical-text.md) the font's descender number marks the bottom edge of that box, not the reach of any tail.<sup>9</sup> So the same number in the font file can mean something different in a font made for another script.

For your work, treat the space below the baseline as part of the text and not as empty padding. Before you tighten a line height or trim a text box, test it with words your product really shows, in every script it supports.

### Example

The tail of a lowercase `y` that hangs below the baseline is its descender.

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Line height](line-height.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/studio/typography-terms)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

### Sources

1. "Any part in a lowercase letter that extends below the baseline" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "The lower-case g, j, p, q, and y are the most common characters with descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
4. "In italics, f often has a descender. The old-style numerals 3, 4, 5, 7, and 9 also have descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
5. "typoDescender: the depth of the descenders in units (negative value)" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
6. "The baseline-to-baseline distance is calculated as follows: OS/2.sTypoAscender - OS/2.sTypoDescender + OS/2.sTypoLineGap" - Recommendations for OpenType fonts, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
7. "Use the alphabetic baseline as the under edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
8. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
9. "For CJK (Chinese, Japanese, and Korean) fonts that are intended to be used for vertical (as well as horizontal) layout, the required value for sTypoDescender is that which describes the bottom of the ideographic em-box" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
