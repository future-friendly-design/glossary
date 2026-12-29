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
updated: 2026-12-28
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

The `o` in `bold` reaches about the [x-height](x-height.md). The opposite of an ascender is a [descender](descender.md), the part of a glyph that drops below the [baseline](baseline.md), which is the invisible line that [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) are lined up on.

The word is mostly used for lowercase letters.<sup>2</sup> A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of symbols used for writing. The [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) has no lowercase letters,<sup>3</sup> and there the word ascender is used for the parts of its letters that reach high above the baseline. These can reach much further from the baseline than ascenders do in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>4</sup> Capital letters have a measurement of their own, the [cap height](cap-height.md). Digits can have ascenders too. Some fonts hold digits that are designed to look like lowercase letters, a [figure style](figure-styles.md) called oldstyle, and in most [typefaces](../../programming-terms/fonts/typeface.md) the oldstyle 6 and 8 have ascenders.<sup>5</sup>

In a font file, "ascender" is also the name of a number.<sup>6</sup> It tells software how much room to leave above the baseline, for the ascenders and often for a few characters that reach further,<sup>7</sup> and [CSS](../../programming-terms/css.md), the code that styles web pages, calls it the [ascent](../../programming-terms/fonts/ascent-and-descent.md). It belongs to the whole font, so it does not have to match the ascender of any one glyph.<sup>8</sup> [Vertical trim](vertical-trim.md) can remove the room that stays empty above the letters.<sup>9</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), ascenders are part of typography, and are related to [line height](line-height.md), and to the [typefaces](../../programming-terms/fonts/typeface.md) and [scripts](../../language-terms/writing-systems-and-scripts/script.md) your product uses. They matter because they reach up towards the line above, further in some typefaces and scripts than in others. So your team has to decide how much space each line gets, and check it again when the typeface or the script changes. Then the lines of a paragraph stay apart, and are easier to read.

Type two lines of text. The ascenders in the second line reach up towards the descenders in the first, and the line height keeps them apart. Then your team changes to a typeface with taller ascenders. If the line height stays the same, the letters can touch.<sup>10</sup> So somebody raises the line height in the [text style](../design-systems/text-style.md), and every [component](../component.md) that holds this text, such as a button, a field or a table row, may need to grow.

A new [language](../../language-terms/linguistics/language.md) can need even more room. In the Arabic script, a line height that works for English can be too tight, because the ascenders can reach further. Test it with real text, and ask somebody who reads the script.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To give text enough room: what has to change when ascenders are taller? (8)</summary>

* [Component](../component.md): a reusable part of an interface, such as a button or a table row. It may need to grow when taller ascenders need a higher line height
* [CSS](../../programming-terms/css.md): the code that styles web pages. It calls the room above the baseline the ascent, so somebody who asks for "the ascender" may mean that number
* [Design system](../design-system.md): saves the line height of each kind of text, and with it the room for the ascenders. Look at it again when the typeface or the script changes
* [Font](../../programming-terms/fonts/font.md): tells software how much room to leave for ascenders, and often for a few characters that reach further. If more of it stays empty above the letters than below them, a label can look off-centre in a button
* [Line height](line-height.md): how much space each line takes up. If it is too tight, ascenders can touch the descenders in the line above
* [Text style](../design-systems/text-style.md): saves the line height together with the font and the size. When a new typeface has taller ascenders, check each text style again
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Some typefaces have taller ascenders than others, so the old line height can be too tight
* [Vertical trim](vertical-trim.md): can cut off the empty room above the text. Ascenders that are taller than the capitals stick out of a box that is trimmed to the cap height

</details>

<details>

<summary>To add a language in another script: how far up do its symbols reach? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its ascenders tend to reach further from the baseline than Latin ones, so a line height that works for English can be too tight
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A language in another script can have taller ascenders, so test the line height with its own text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): lowercase letters such as b, d and h have ascenders. Do not take their height as the limit for other scripts
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. Some scripts have no lowercase letters, and their tall parts can still be called ascenders
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Some reach much higher than Latin letters do, so test with the ones your languages use
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): its marks reach well above Latin ascenders, so test the line height with real Thai text

</details>

<details>

<summary>To name the parts of a glyph: which word is right? (8)</summary>

* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two numbers that belong to a whole font. The ascent is often called "ascender" in a font file, so ask whether somebody means that number or the top of a letter
* [Baseline](baseline.md): the invisible line that symbols are lined up on. In scripts without lowercase letters, such as Arabic, an ascender is a part that reaches high above it
* [Cap height](cap-height.md): the height of the capital letters. The word ascender is mostly used for lowercase letters
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. A lowercase b is a character, and its shape in a font has an ascender
* [Descender](descender.md): the opposite, the part of a glyph that drops below the baseline
* [Figure styles](figure-styles.md): the different designs of digits in a font. In the oldstyle design, the 6 and the 8 usually have ascenders
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. An ascender is a part of that shape
* [x-height](x-height.md): the height of short lowercase letters. In a letter such as b, the part above it is the ascender

</details>

<details>

<summary>Backlinks: 12 pages that link to Ascender</summary>

**Typography (6):** [Baseline](baseline.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Figure styles](figure-styles.md) · [Line height](line-height.md) · [x-height](x-height.md)

**Writing systems & script terms (4):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Font terms (1):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

## Cited sources

1. "An ascender is an upward part of a letterform (often a vertical stroke) that extends above the x-height and usually above the cap height, such as the stem of a lowercase b or d" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
2. "Any part in a lowercase letter that extends above the x-height" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "There is no case distinction" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
4. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
5. "In most typefaces, the old-style figures 3, 4, 5, 7, 9 have descenders, while the 6 and 8 have ascenders" - Manual: Numerals, type.today [https://type.today/en/journal/numerals](https://type.today/en/journal/numerals)
6. "The typographic ascender for this font" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
7. "the ascent and descent font metrics themselves often include extra space above and below the most typical glyph shapes in order to accommodate occasional characters and diacritics that ascend or descend beyond the typical bounds" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
8. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
10. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
