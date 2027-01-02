---
term: Ascender
slug: ascender
aliases: []
level: foundational
depth: core
summary: In typography, an ascender is the part of a glyph that reaches higher than short symbols.
related:
  - typography
  - descender
  - x-height
  - cap-height
  - baseline
  - ascent-and-descent
status: voice-passed
updated: 2027-01-02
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

In [typography](../../terms/typography.md), an ascender is the part of a [glyph](../../programming-terms/fonts/glyph.md) that reaches higher than short symbols. In the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), for example, compare a lowercase b with the letter x. The top of the b is the ascender. A glyph is a shape in a [font](../../programming-terms/fonts/font.md), such as the shape of the letter b.

Look at the word "bold". The "o" is short. The "b", the "l" and the "d" each have a tall stroke, an upright line, that goes up past the "o". Only the part of the stroke above the "o" is the ascender, and not the whole stroke.

In the Latin script, which is used for English and French, an ascender starts at the top of short lowercase letters such as x. The height of those letters is called the [x-height](x-height.md).<sup>1</sup> Letters such as b, d, f, h, k and l have an ascender.<sup>2</sup> In this script, the word ascender is mostly used for lowercase letters,<sup>3</sup> so a capital B is not normally said to have one. The height of the capitals has its own name, the [cap height](cap-height.md). Ascenders usually reach a little higher than the capitals,<sup>4</sup> and how high they reach can differ from one [typeface](../../programming-terms/fonts/typeface.md) to another.

The opposite of an ascender is a [descender](descender.md), such as the tail of a p. A descender drops below the [baseline](baseline.md), the invisible line that [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) such as x sit on.

Not every script has lowercase letters. A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). The [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md)<sup>5</sup> and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), which is used for Hindi,<sup>6</sup> have no lowercase letters, so there is no x-height to start from. The word ascender is used there too,<sup>7</sup> for the parts that reach higher than the short symbols. In Arabic, one example is the tall stroke of the letter ل (lam). Arabic ascenders can reach further from the baseline than Latin ones do.<sup>8</sup> Devanagari ascenders can reach higher than Latin ones too.<sup>9</sup> [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) are designed to fill most of a square, and have no ascenders.<sup>10</sup>

[Digits](../../language-terms/writing-systems-and-scripts/digit.md) can have ascenders too. In the [figure style](figure-styles.md) called oldstyle, a design for a whole set of digits, the 6 and the 8 usually have them.<sup>11</sup>

An ascender is easy to mix up with the [ascent](../../programming-terms/fonts/ascent-and-descent.md), a number that tells software how much room to leave above the baseline.<sup>12</sup> The ascent belongs to the whole font, so it does not have to match the ascender of any one glyph.<sup>13</sup> To make it harder, a font file often calls this number "ascender" too.<sup>14</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), ascenders are part of typography, and are related to [line height](line-height.md), and to the typefaces and scripts your product uses. They matter because they reach up towards the line above, further in some typefaces and scripts than in others. So your team has to decide how much space each line gets, and check it again when the typeface or the script changes. Then the lines of a paragraph stay apart, and are easier to read.

Type two lines of text. The ascenders in the second line reach up towards the descenders in the first, and the line height keeps them apart. Then your team changes to a typeface with taller ascenders. If the line height stays the same, the letters can touch.<sup>15</sup> So somebody raises the line height in the [text style](../design-systems/text-style.md), and every [component](../component.md) that holds this text, such as a button, a field or a table row, may need to grow.

A new language can need even more room. In the Arabic script, a line height that works for English can be too tight, because the ascenders can reach further. Test it with the words and the box under "Do and don't" on [Line height](line-height.md#do-and-dont), where nothing may be cut off, and ask somebody who reads the script. If Arabic needs another value, that is a signal that one line height for every language is not enough. The page on line height says where to save a value for one language.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To give text enough room: what has to change when ascenders are taller? (8)</summary>

* [Component](../component.md): a reusable part of an interface, such as a button or a table row. It may need to grow when taller ascenders need a higher line height
* [CSS](../../programming-terms/css.md): the code that styles web pages. With `line-height: normal`, the room for ascenders comes from the font, so it can change when the font does
* [Design system](../design-system.md): saves the line height of each kind of text, and with it the room for the ascenders. Look at it again when the typeface, the language or the script changes
* [Font](../../programming-terms/fonts/font.md): tells software how much room to leave for ascenders, and often for a few characters that reach further. If more of it stays empty above the letters than below them, a label can look off-centre in a button
* [Line height](line-height.md): how much space each line takes up. If it is too tight, ascenders can touch the descenders in the line above
* [Text style](../design-systems/text-style.md): saves the line height together with the font and the size. When a new typeface has taller ascenders, check each text style again
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Some typefaces have taller ascenders than others, so the old line height can be too tight
* [Vertical trim](vertical-trim.md): can cut off the empty room above the text. Ascenders that are taller than the capitals stick out of a box that is trimmed to the cap height

</details>

<details>

<summary>To add a language in another script: how far up do its symbols reach? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its ascenders tend to reach further from the baseline than Latin ones, so a line height that works for English can be too tight
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used for Hindi. It has no lowercase letters, and its ascenders and vowel marks can reach higher than Latin ascenders
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used for Chinese. They have no ascenders, but they fill most of a square and usually need more space between lines than Latin letters. Test the line height with real Chinese text, and not only with a word such as "bold"
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A language in another script can have taller ascenders, so test the line height with its own text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): lowercase letters such as b, d and h have ascenders. Do not take their height as the limit for other scripts
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Some scripts have no lowercase letters, and their tall parts can still be called ascenders
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Some reach much higher than Latin letters do, so test with the ones your languages use
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): its marks reach well above Latin ascenders, so test the line height with real Thai text

</details>

<details>

<summary>To name the parts of a glyph: which word is right? (9)</summary>

* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two numbers that belong to a whole font. The ascent is often called "ascender" in a font file, so ask whether somebody means that number or the top of a letter
* [Baseline](baseline.md): the invisible line that symbols are lined up on. In scripts without lowercase letters, such as Arabic, an ascender is a part that reaches high above it
* [Cap height](cap-height.md): the height of the capital letters. The word ascender is mostly used for lowercase letters
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. A lowercase b is a character, and its shape in a font has an ascender
* [Descender](descender.md): the opposite, the part of a glyph that drops below the baseline
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. In the oldstyle design, the 6 and the 8 usually have ascenders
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
2. "Any part in a lowercase letter that extends above the x-height, found for example in ‘b’, ‘d’, ‘f’, ‘h’, ‘k’, etc" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "Any part in a lowercase letter that extends above the x-height" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
4. "An ascender is an upward part of a letterform (often a vertical stroke) that extends above the x-height and usually above the cap height" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
5. "There is no case distinction" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
6. "There is no case distinction" - Hindi orthography notes, r12a [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
7. "Arabic letters have ascenders and descenders that tend to be longer than the Latin ones" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
8. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
9. "ascenders and vowel signs, especially when accompanied by tone marks, push slightly beyond the Latin ascenders and descenders" - Hindi orthography notes, r12a [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
10. "Hanzi characters occupy the em square quite fully and, without such components as ascenders and descenders, appear to be much larger than Latin letters" - Designing with the Hanzi script, Keith Tam [https://keithtam.net/designing-with-the-hanzi-script/](https://keithtam.net/designing-with-the-hanzi-script/)
11. "In most typefaces, the old-style figures 3, 4, 5, 7, 9 have descenders, while the 6 and 8 have ascenders" - Manual: Numerals, type.today [https://type.today/en/journal/numerals](https://type.today/en/journal/numerals)
12. "a characteristic height above the baseline", "called the ascent metric", "which CSS uses for laying out text and boxes in an inline formatting context" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
13. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
14. "The typographic ascender for this font" and "This field is similar to the ascender field in the 'hhea' table" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
15. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
