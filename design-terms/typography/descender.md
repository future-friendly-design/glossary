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

Descenders need room below a line of text, before the next line or the edge of a button. A [design system](../design-system.md) decides how much, and its team has to look again when the [typeface](../../programming-terms/fonts/typeface.md) changes or a product adds a language.

Put the word `page` in a button and `HELLO` in the one beside it. If [vertical trim](vertical-trim.md) cuts the text box at the baseline, which CSS, the code that styles web pages, allows,<sup>4</sup> the tails of the `p` and the `g` hang below the box. The padding is the same number in both buttons, and it looks tighter under `page`.

In a paragraph, the tails reach towards the next line. The [line height](line-height.md) saved in the [text style](../design-systems/text-style.md) keeps the two apart. When the typeface has longer descenders, they can touch the ascenders below them, and then the line height is too tight.<sup>5</sup>

The language decides what the descenders meet in the next line. In English, that is mostly plain letters. In French, a capital can carry an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md), so put `gyp` above `ÉÀ` to test it. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), descenders themselves reach much further from the baseline than they do in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md).<sup>6</sup> When the line height goes up for one of these, the rows and buttons that hold the text may need to grow.

In a font file, "descender" is also the name of a number, and it is written as a negative value.<sup>7</sup> It tells software how much room to leave below the baseline, and CSS calls it the [descent](../../programming-terms/fonts/ascent-and-descent.md). It belongs to the whole font, so it does not have to match the descender of any one glyph.<sup>8</sup> A font file can store more than one of these numbers.<sup>9</sup> In fonts for Chinese, Japanese and Korean, known together as [CJK](../../language-terms/writing-systems-and-scripts/cjk.md), that are made for both horizontal and [vertical text](../../terms/vertical-text.md), one of them, `sTypoDescender`, marks the bottom of the box each glyph is designed in, not the reach of a tail.<sup>10</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To give text enough room: what has to change when descenders are longer? (6)</summary>

* [Design system](../design-system.md): decides how much room there is below a line of text. Look at that decision again when the typeface or the language changes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Its "descender" number tells software how much room to leave below the baseline
* [Line height](line-height.md): how much space each line takes up. If it is too tight, descenders can touch the next line, or be cut off by the edge of a box
* [Text style](../design-systems/text-style.md): saves the line height together with the font and the size. When a new typeface has longer descenders, check each text style again
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Some typefaces have longer descenders than others, so the old line height can be too tight
* [Vertical trim](vertical-trim.md): can cut the text box at the baseline. Then the tail of a p hangs below the box, and the padding under it looks tighter

</details>

<details>

<summary>To add a language: what changes below the line? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its descenders tend to reach further from the baseline than Latin ones, so the line height may have to go up
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean fonts can store a "descender" number that has nothing to do with the tail of a letter
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark, such as the accent on É. A descender can touch an accent on a capital in the next line, so test `gyp` above `ÉÀ`
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): g, j, p, q and y are the most common letters with descenders
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): consonants and marks can reach well below Latin descenders, so test the line height with real Thai words
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom. In Chinese, Japanese and Korean fonts that are made for vertical and horizontal text, one "descender" number marks the bottom of each glyph's box

</details>

<details>

<summary>To name the parts of a glyph: which word is right? (7)</summary>

* [Ascender](ascender.md): the opposite, the part of a glyph that rises above the short lowercase letters
* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two numbers that belong to a whole font. The descent is often called "descender" in a font file, so ask whether somebody means that number or the tail of a letter
* [Baseline](baseline.md): the invisible line that symbols are lined up on. The part of a glyph below it is the descender
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. A lowercase p is a character, and its shape in a font has a descender
* [Figure styles](figure-styles.md): the different designs of digits in a font. In the oldstyle design, the 3, 4, 5, 7 and 9 usually have descenders
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A descender is a part of that shape
* [x-height](x-height.md): the height of short lowercase letters, such as x. It is measured up from the baseline, and a descender goes down from it

</details>

<details>

<summary>Backlinks: 19 pages that link to Descender</summary>

**Typography (7):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Figure styles](figure-styles.md) · [Line height](line-height.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Writing systems & script terms (5):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Vertical text](../../terms/vertical-text.md)

**Design systems (1):** [Design system](../design-system.md)

**Font terms (4):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

## Cited sources

1. "A descender goes the other way: It’s a downward vertical stroke that extends below the baseline, such as the stem of a lowercase g or p" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
2. "The lower-case g, j, p, q, and y are the most common characters with descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "In italics, f often has a descender. The old-style numerals 3, 4, 5, 7, and 9 also have descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
4. "Use the alphabetic baseline as the under edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
6. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
7. "typoDescender: the depth of the descenders in units (negative value)" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
8. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. "there are no less than three sets of values that deal with your vertical metrics inside a font file" and "Depending on which OS you’re on and which application you’re in, a different set is used for rendering the font on the screen" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
10. "For CJK (Chinese, Japanese, and Korean) fonts that are intended to be used for vertical (as well as horizontal) layout, the required value for sTypoDescender is that which describes the bottom of the ideographic em-box" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
