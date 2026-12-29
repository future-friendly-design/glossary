---
term: Ascent and descent
slug: ascent-and-descent
aliases:
  - ascent
  - descent
keywords:
  - ascent
  - descent
level: intermediate
depth: core
summary: Ascent and descent are two measurements in a font that tell software how much room to leave above and below the baseline.
related:
  - font
  - ascender
  - descender
  - baseline
  - line-height
  - fallback-font
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: "Ascent and descent metrics (CSS Inline Layout Module Level 3, W3C)"
    url: https://www.w3.org/TR/2024/WD-css-inline-3-20241218/
    type: code
  - title: Vertical metrics (Glyphs)
    url: https://glyphsapp.com/learn/vertical-metrics
    type: authority
child_of: font
contrasts_with:
  - ascender
  - descender
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Ascent and descent

## Definition

Ascent and descent are two measurements in a font that tell software how much room to leave above and below the baseline.<sup>1</sup>

The ascent is the height above the [baseline](../../design-terms/typography/baseline.md), the invisible line that letters such as x sit on. The descent is the depth below it. Both belong to the whole [font](font.md), the file that holds the shapes software uses to show text. A font file can store three pairs of these numbers, and the system or the app decides which pair it uses.<sup>2</sup>

They are easy to mix up with an [ascender](../../design-terms/typography/ascender.md) and a [descender](../../design-terms/typography/descender.md). Those are parts of one [glyph](glyph.md), the shape a font holds for a [character](../text-in-software/character.md), such as the top of an `h` or the tail of a `p`. The ascent and the descent do not have to match any one glyph.<sup>3</sup> A mark can reach past them. In the font Noto Sans Thai Looped, the lower mark in ฎู goes below the descent, as we measured in Chrome in December 2026.

### Why it matters in design systems

The ascent and the descent of a font decide where text sits in its box, and often how much room each line gets. They matter most when the font changes, when a second font shows part of the text, and when the product adds a [language](../../language-terms/linguistics/language.md) with tall or deep [marks](../../language-terms/writing-systems-and-scripts/mark.md).

Change the [typeface](typeface.md) in a design, and the text can move up or down, even when the size stays the same. The new font has its own ascent and descent, so a label that looked centred in a button may not look centred any more. When the [line height](../../design-terms/typography/line-height.md) is left to the font (Auto in Figma, `normal` in CSS, the code that styles web pages), software works it out from the font's own measurements.<sup>4</sup> Then the space between lines can change too, and the card or the row around the text can get taller or shorter. So look at every text style again when the font changes.

One page can also use two fonts. A [fallback font](fallback-font.md), the one software uses when your main font is not available or has no shape for a character, has its own ascent and descent, so the text can jump at the moment when one font replaces the other. In CSS, a developer can set both to match your main font with `ascent-override` and `descent-override`.<sup>5</sup> Safari supports them only since version 27.3, from December 2026, so in older versions the text can still jump.<sup>6</sup>

A new language can show that the two numbers do not leave enough room. Google's guide for font makers asks for an ascent as tall as the Vietnamese letter Ắ, except in fonts for Chinese, Japanese and Korean. It strongly suggests planning for that letter even in a font that does not support Vietnamese yet.<sup>7</sup> Not every font is made this way, so check each one with real text in every language you support.

In many font files, one of the three pairs is a top and a bottom limit for Windows, and some Windows software cuts off the parts of a glyph that go past them.<sup>8</sup> If marks are cut off in one app and not in another, the font may be the cause, and a higher line height alone may not fix it.

Fonts for Chinese, Japanese and Korean, known together as [CJK](../../language-terms/writing-systems-and-scripts/cjk.md), can use one pair for another job as well. When such a font is made for both horizontal and [vertical text](../../terms/vertical-text.md), the rules of OpenType, a font file format, say that the pair called `sTypoAscender` and `sTypoDescender` has to mark the top and the bottom of the box that each glyph is designed in.<sup>9</sup> So these two numbers do not tell you how far a symbol or a mark reaches.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Vertical metrics: what type designers call these and similar measurements, as in the font editor [Glyphs](https://glyphsapp.com/learn/vertical-metrics)<sup>10</sup>
* Ascender and descender: the names that a font file often uses for the two numbers, as in its [`hhea` table](https://learn.microsoft.com/en-us/typography/opentype/spec/hhea).<sup>11</sup> When a developer says "the font's ascender", they may mean the ascent

### Related terms and mentions

<details>

<summary>To change the font: why did the text or the row around it move? (4)</summary>

* [Fallback font](fallback-font.md): the font software uses when the main one cannot show the text. It has an ascent and a descent of its own, so the text can jump when one font replaces the other
* [Leading](../../design-terms/typography/leading.md): in CSS, what is left of the line height after the ascent and the descent are taken away. A new font can change it, although the line height is the same
* [Line height](../../design-terms/typography/line-height.md): when it is set to Auto in Figma or `normal` in CSS, software works it out from the font's own measurements, so a new font can change it
* [Typeface](typeface.md): the design that a font file carries. A new font file has its own ascent and descent, so a centred label may move

</details>

<details>

<summary>To add a language: do its marks fit in the room that the font leaves? (2)</summary>

* [Language](../../language-terms/linguistics/language.md): a new language can have taller or deeper marks than the font leaves room for, so test the font with real text
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A mark can reach past the ascent or the descent

</details>

<details>

<summary>To name what you measure: is it the whole font or one glyph? (7)</summary>

* [Ascender](../../design-terms/typography/ascender.md): the part of one glyph that rises above the short letters, such as the top of an h. The ascent is about the whole font
* [Baseline](../../design-terms/typography/baseline.md): the invisible line that symbols are lined up on. The ascent is measured up from it, and the descent down
* [Character](../text-in-software/character.md): one unit of text, such as a letter. The ascent and the descent belong to the whole font, so they do not have to match the shape of any one character
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean. In fonts made for vertical and horizontal text, one pair of numbers normally marks the box each glyph is designed in, not how far the symbols reach
* [Descender](../../design-terms/typography/descender.md): the part of one glyph that drops below the baseline, such as the tail of a p. The descent is about the whole font
* [Glyph](glyph.md): the shape a font holds for a character. It can be shorter than the ascent, or reach past it
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom. A CJK font made for it normally uses one pair of numbers for the top and the bottom of each glyph's box

</details>

<details>

<summary>Backlinks: 9 pages that link to Ascent and descent</summary>

**Font terms (3):** [Fallback font](fallback-font.md) · [Font](font.md) · [Typeface](typeface.md)

**Typography (6):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Leading](../../design-terms/typography/leading.md) · [Line height](../../design-terms/typography/line-height.md)

</details>

### Further learning

* Code & specs: [Ascent and descent metrics (CSS Inline Layout Module Level 3, W3C)](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
* Foundations: [Vertical metrics (Glyphs)](https://glyphsapp.com/learn/vertical-metrics)

## Cited sources

1. "CSS assumes that every font has font metrics that specify a characteristic height above the baseline" and "a characteristic depth below it", "which CSS uses for laying out text and boxes in an inline formatting context" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
2. "there are no less than three sets of values that deal with your vertical metrics inside a font file" and "Depending on which OS you’re on and which application you’re in, a different set is used for rendering the font on the screen" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
3. "these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
4. "Determine the preferred line height automatically based on font metrics" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/); "This is calculated using the font's default line height, which varies between typefaces" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
5. "We may override the metrics of a local fallback font to match the primary font, which is a web font" and "This reduces layout shifting when switching from fallback to the primary font" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 4.11 Default font metrics overriding [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-metrics-override-desc](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-metrics-override-desc)
6. "Since December 2026, this feature works across the latest devices and browser versions", with Safari from version 27.3 in the browser compatibility data, read 26 December 2026 - ascent-override and descent-override, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override) and [https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override)
7. "we now require that (typo/hhea)Ascender be equal to Abreveacute U+1EAE" and "Even if the font does not support Vietnamese yet", under "Requirements for all fonts (except CJK)" - Vertical metrics, Google Fonts guide [https://googlefonts.github.io/gf-guide/metrics.html](https://googlefonts.github.io/gf-guide/metrics.html)
8. "Windows GDI will clip any portion of a TrueType glyph outline that appears above the usWinAscent value" and "appears below (-1 × usWinDescent)" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
9. "For CJK (Chinese, Japanese, and Korean) fonts that are intended to be used for vertical (as well as horizontal) layout, the required value for sTypoAscender is that which describes the top of the ideographic em-box", and the same for sTypoDescender and "the bottom of the ideographic em-box" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
10. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
11. The 'hhea' table of a font holds "ascender Typographic ascent" and "descender Typographic descent" - hhea - Horizontal header table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/hhea](https://learn.microsoft.com/en-us/typography/opentype/spec/hhea)
