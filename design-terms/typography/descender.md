---
term: Descender
slug: descender
aliases: []
level: foundational
depth: core
summary: In typography, a descender is the part of a glyph that drops below the baseline, which is the invisible line that symbols such as x sit on.
related:
  - typography
  - ascender
  - baseline
  - x-height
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
  - ascender
license: CC-BY-4.0
tags:
  - typography
---

# Descender

## Definition

In [typography](../../terms/typography.md), a descender is the part of a [glyph](../../programming-terms/fonts/glyph.md) that drops below the baseline, which is the invisible line that symbols such as x sit on.<sup>1</sup> A glyph is a shape in a [font](../../programming-terms/fonts/font.md), such as the shape of the letter p.

Look at the word "page". The "a" and the "e" sit on the [baseline](baseline.md). The "p" and the "g" each have a tail that hangs lower. The part of the tail below the baseline is the descender.

In the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), which is used for English and French, the lowercase letters g, j, p, q and y are the most common ones with descenders.<sup>2</sup> In italic styles, the letter f often has one too.<sup>3</sup>

The opposite of a descender is an [ascender](ascender.md), the part of a glyph that reaches higher than short [symbols](../../language-terms/writing-systems-and-scripts/symbol.md), for example the top of a lowercase b beside an x.

Other scripts can have descenders too. A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), descenders can reach much further below the baseline than in Latin.<sup>4</sup> [Marks](../../language-terms/writing-systems-and-scripts/mark.md) can hang below the line as well, such as the vowel marks in the Hindi पुल ("bridge") and the Thai อยู่ ("to stay"), and they need room too. Each [Chinese character](../../language-terms/writing-systems-and-scripts/han-characters.md) is usually designed in a square, and the bottom of that square is usually a little lower than the baseline that Latin letters sit on.<sup>5</sup> So the bottom of the character can reach a little below that line, but no part of it is called a descender.<sup>6</sup>

[Digits](../../language-terms/writing-systems-and-scripts/digit.md) can also have descenders. In the [figure style](figure-styles.md) called oldstyle, a design for a whole set of digits, the 3, 4, 5, 7 and 9 usually have them.<sup>7</sup>

Descenders can hang out of a text box, the invisible box around the text. This happens when the [line height](line-height.md), the space that each line takes up, is small. It also happens when a setting called [vertical trim](vertical-trim.md) moves the bottom edge of the box up to the baseline. On the web, vertical trim is off until somebody turns it on.<sup>8</sup>

A descender is easy to mix up with the [descent](../../programming-terms/fonts/ascent-and-descent.md), a number that tells software how much room to leave below the baseline.<sup>9</sup> The descent belongs to the whole font, so it does not have to match the descender of any one glyph.<sup>10</sup> To make it harder, a font file often calls this number "descender" too.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), descenders are part of typography, and are related to the [padding](../design-tokens/spacing.md) (the space around the text) in [components](../component.md), such as buttons, and to vertical trim. They matter because they hang down into the space under a label. So your team has to decide where that space starts, at the baseline or below the descenders, and how much of it there is. Then the tail of a p has room in a small button, and people can see the whole letter.

Put the word "page" in a button, and HELLO in the one beside it. With a vertical trim, both text boxes end at the baseline, and the tails of the "p" and the "g" hang below. The padding is the same number in both buttons, and it looks tighter under "page". Without a trim, both boxes keep room for descenders, so there is more space under both words, and still less under "page" than under HELLO. We tested this in Chrome in December 2026. So for English, choose the padding for "page", which has less room. Then put a label of each other language in the button, because its marks and descenders can hang lower, as in the Hindi पुल and, in some fonts, the Arabic تاريخ ("date").<sup>12</sup> [Vertical trim](vertical-trim.md#why-it-matters-in-design-systems) says how much room a trimmed label needs for names in other languages.

In a paragraph, the tails of letters such as p and g reach towards the next line, and the line height keeps them apart from it. If you change to a [typeface](../../programming-terms/fonts/typeface.md) with longer descenders, they can touch the ascenders below them. Then the line height is too tight,<sup>13</sup> and your team raises it in the [text style](../design-systems/text-style.md), so the cards and rows that hold this text may need to grow.

A new language can also use up the space between the lines. In French, a capital can carry an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md), which reaches up towards the line above, so type "page" above ÀÉÀÉ to test it. In the Arabic script, the descenders themselves can reach further down, so test the line height with real Arabic text too. A higher value for Arabic does not have to change the other languages. The page on line height says where to save it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To give text enough room: what has to change when descenders are longer? (9)</summary>

* [Component](../component.md): a reusable part of an interface, such as a button. When its text box ends at the baseline, the padding looks tighter under a word with descenders
* [CSS](../../programming-terms/css.md): the code that styles web pages. With `line-height: normal`, the room for descenders comes from the font, so it can change when the font does
* [Design system](../design-system.md): saves the line height and the padding, and with them the room below a line of text. Look at both again when the typeface or the language changes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Its "descender" number tells software how much room to leave below the baseline
* [Line height](line-height.md): how much space each line takes up. If it is too tight, descenders can touch the next line, or be cut off by the edge of a box
* [Spacing](../design-tokens/spacing.md): the empty space between things, such as the padding in a button. When the text box ends at the baseline, descenders hang into the padding
* [Text style](../design-systems/text-style.md): saves the line height together with the font and the size. When a new typeface has longer descenders, check each text style again
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Some typefaces have longer descenders than others, so the old line height can be too tight
* [Vertical trim](vertical-trim.md): can end the text box at the baseline. Then the tail of a p hangs below the box, and the padding under it looks tighter

</details>

<details>

<summary>To add a language: what changes below the line? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its descenders tend to reach further from the baseline than Latin ones, so the line height may have to go up
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark, such as the accent on É. A descender can touch an accent on a capital in the next line, so test "page" above ÀÉÀÉ
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used for Chinese. They have no descenders, but the bottom edge of the square they are designed in is usually a little lower than the line that Latin letters sit on. So look at both scripts side by side
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. It decides which letters and accents meet between two lines, so test the line height with real text in each language
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): g, j, p, q and y are the most common letters with descenders
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. In Hindi and Thai, marks can hang below the letters, so leave room for them under a label
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Descenders can reach further down in one script than in another, so test the line height in each one
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Some reach further below the baseline than a Latin p does, so test with the ones your languages use
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): consonants and marks can reach well below Latin descenders, so test the line height with real Thai words

</details>

<details>

<summary>To name the parts of a glyph: which word is right? (8)</summary>

* [Ascender](ascender.md): the opposite, the part of a glyph that reaches higher than short symbols, for example the top of a lowercase b beside an x
* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two numbers that belong to a whole font. The descent is often called "descender" in a font file, so ask whether somebody means that number or the tail of a letter
* [Baseline](baseline.md): the invisible line that symbols are lined up on. In a letter such as p, the part below it is the descender
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. A lowercase p is a character, and its shape in a font has a descender
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. In the oldstyle design, some digits have descenders
* [Figure styles](figure-styles.md): the different designs of digits in a font. In the oldstyle design, the 3, 4, 5, 7 and 9 usually have descenders
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A descender is a part of that shape
* [x-height](x-height.md): the height of short lowercase letters, such as x. It is measured up from the baseline, and a descender goes down from it

</details>

<details>

<summary>Backlinks: 13 pages that link to Descender</summary>

**Typography (7):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Figure styles](figure-styles.md) · [Line height](line-height.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Writing systems & script terms (4):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Font terms (1):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

## Cited sources

1. "A descender goes the other way: It’s a downward vertical stroke that extends below the baseline, such as the stem of a lowercase g or p" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
2. "The lower-case g, j, p, q, and y are the most common characters with descenders" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "In italics, f often has a descender" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
4. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
5. The ideographic-over and ideographic-under baselines are defined as "Corresponds to the line-over design edge of CJK (Han/Hangul/Kana) text" and "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/); in one font family the bottom edge is 120 units below the alphabetic baseline, which is at zero: "The values of the ideographic baseline tags for the Kozuka Mincho font family (designed on a 1000-unit em) are: HorizAxis.ideo = -120" - Baseline tags, OpenType specification, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/baselinetags](https://learn.microsoft.com/en-us/typography/opentype/spec/baselinetags)
6. "Hanzi characters occupy the em square quite fully and, without such components as ascenders and descenders, appear to be much larger than Latin letters" - Designing with the Hanzi script, Keith Tam [https://keithtam.net/designing-with-the-hanzi-script/](https://keithtam.net/designing-with-the-hanzi-script/)
7. "In most typefaces, the old-style figures 3, 4, 5, 7, 9 have descenders, while the 6 and 8 have ascenders" - Manual: Numerals, type.today [https://type.today/en/journal/numerals](https://type.today/en/journal/numerals)
8. "Use the alphabetic baseline as the under edge", and for text-box-trim, "Initial: none" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. "a characteristic depth below it", "called the descent metric", "which CSS uses for laying out text and boxes in an inline formatting context" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
10. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. "The typographic descender for this font" and "This field is similar to the descender field in the 'hhea' table" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
12. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, at a font size of 160px, divided by ten. Below the baseline: "page" 3.4 to 4.3 pixels in Inter, Open Sans, Newsreader, Alegreya and Poppins. पुल 4.2 to 4.6 in Noto Sans Devanagari, Hind and Kohinoor Devanagari. In each of 11 fonts that have both words, पुल hung 0.4 to 1.6 pixels lower than "page". The Arabic word 3.2 to 6.3 in Geeza Pro, Arial and Noto Sans Arabic, and 8.1 in Amiri. The Thai อยู่ was at 4.2 to 4.8 in Noto Sans Thai, Thonburi and Ayuthaya
13. "In paragraph text, the interplay between the descenders of one line with the ascenders of the line below can be a good indicator of an appropriate line height setting. If they touch, the line height is too tight" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
