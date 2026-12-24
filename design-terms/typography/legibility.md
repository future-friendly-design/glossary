---
term: Legibility
slug: legibility
aliases: []
level: foundational
depth: core
summary: Legibility is how easily a reader can tell one character apart from another.
related:
  - readability
  - glyph
  - typeface
  - x-height
  - symbol
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Legibility, Readability, and Comprehension (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/legibility-readability-comprehension/
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Legibility

## Definition

Legibility is how easily a reader can tell one character apart from another.<sup>1</sup>

Legibility is one of the things [typography](../../terms/typography.md) aims for. Typography is the work of deciding how written text looks.<sup>2</sup>

A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter or a digit. Legibility is a question about single shapes. Can a lowercase "l" be mistaken for a capital "I" or the digit "1"? Can a capital "O" pass for a zero? The answer starts with the [typeface](../../programming-terms/fonts/typeface.md), which is the design that a set of letters and other [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) shares, and with the [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) file holds for each character. It also depends on how the text is shown. Tiny text is harder to make out,<sup>3</sup> and so is text that does not stand out from its background.<sup>4</sup>

Legibility is a different question from [readability](readability.md), which is how comfortably a reader can move through a whole block of text. Legibility is about the shapes. Readability is about how the lines are spaced and laid out.

### Why it matters in design systems

Think of the last time you copied a password, a booking reference or a parcel number from a screen and had to guess whether one shape was a letter or a digit. Nothing was wrong with the words. Two shapes were too alike, and that is a legibility problem.

Not all text needs the same care. Decorative fonts and big sizes of fonts don't have to be so particular. But when you're getting into instructions, reports, paragraphs, medical text, buttons and other functional text, we really want to make sure that we can see. We want that text to be easy to see, easy to read, and easy to distinguish between all the different glyphs and characters that are in there.

A [design system](../design-system.md) makes that decision in three places.

**The typeface.** Typefaces with unusual shapes, such as ones that imitate handwriting, are less legible.<sup>5</sup> A handwritten display font can be really okay for the welcome screen of an app. But we definitely don't want that on a label, or where somebody is entering a password. The [script typeface](script-typeface.md) entry covers that style.

**The proportions of the letters.** Some [scripts](../../language-terms/writing-systems-and-scripts/script.md) have two letter cases, which means each letter has a capital form and a small form. The [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) and the [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) are two of them. In those scripts, how tall the small letters are compared with the capitals is a deciding factor in legibility.<sup>6</sup> That height is called the [x-height](x-height.md). Taller is not always better. Where letters carry [diacritics](../../language-terms/writing-systems-and-scripts/diacritic.md), which are small [marks](../../language-terms/writing-systems-and-scripts/mark.md) added to a symbol, too large an x-height cramps the marks and legibility goes down.<sup>7</sup>

**Alternate glyphs.** Some fonts hold a second zero with a diagonal stroke through it, for the places where 0 and O are hard to tell apart.<sup>8</sup> Maybe you want all of your zeros to have a line through them, so it's easier to tell 0 from an o. That switch is one of the font's [OpenType features](../../programming-terms/fonts/opentype-features.md), which are named instructions in a font file that tell software how to swap or place the font's glyphs. Its name is `zero`. In CSS, the code that styles web pages, it is written `font-variant-numeric: slashed-zero`.<sup>9</sup> Other fonts collect alternative shapes into groups called stylistic sets, named `ss01` to `ss20`.<sup>10</sup> What a stylistic set changes is different in every font, and none of these switches does anything unless the font holds the alternate glyph, so check the font you ship.

Legibility is a floor. A typeface can keep every character distinct, and the paragraph can still be tiring to read, because [line length](measure.md) and spacing are separate decisions. Getting the shapes right is necessary, and it is not enough on its own.

### Examples

Here is a test string for the Latin script and the digits most easily mistaken for its letters. It shows how the characters that are easily mistaken for each other look at different font sizes and settings.

```
iIlL10oO8B
Il1 S5 esa eco 0Oc
turn tum
```

The first line sets i, I, l, L and 1 beside 0, o and O, and then 8 beside B. The second line repeats the hardest groups the way they could appear in a code. It has capital I, lowercase l and the digit 1, then S and 5, then round lowercase letters, then 0, O and c. In the last line, the "rn" in "turn" sits beside the "m" in "tum".

Set the string in the real font, at the smallest size your text will appear. We want to be sure that at small sizes similar letters don't blend into each other (the last line), and that for technical use cases it's easy to identify the difference between letters and numbers with similar shapes.

That string tests one script. Shapes that are easy to confuse exist in other scripts too, and they are different shapes. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), many letters share one base form and are told apart by the number and position of their dots.<sup>11</sup> The letters beh ب and teh ت are one such pair. Beh has a single dot below the shared shape and teh has two dots above it,<sup>12</sup> so in Arabic text the dots are what must stay clear when the text is small.

A test string for another script has to be written with somebody who reads that script. A Latin string that passes tells you nothing about the text in any other script in the same product.

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Character](../../programming-terms/text-in-software/character.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Design system](../design-system.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](measure.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script (typeface)](script-typeface.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)

### Sources

1. "Legibility is the lowest-level consideration in content usability: it's whether people are able to see, distinguish, and recognize the characters and words in your text" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "Use a reasonably large default font size and allow users to change the font size. Tiny text dooms legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
4. "Have high contrast between characters and background" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
5. "strangely shaped fonts (e.g., emulating handwriting or gothic style) have reduced legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
6. "For bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 4, W3C Working Draft, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/css-fonts-4/#font-size-adjust-prop](https://www.w3.org/TR/css-fonts-4/#font-size-adjust-prop)
7. "For text which uses diacritics, too large an x-height will actually decrease legibility as the diacritics become cramped" - CSS Fonts Module Level 4, W3C Working Draft, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/css-fonts-4/#font-size-adjust-prop](https://www.w3.org/TR/css-fonts-4/#font-size-adjust-prop)
8. 'zero': "Some fonts contain both a default form of zero, and an alternative form which uses a diagonal slash through the counter. Especially in condensed designs, it can be difficult to distinguish between 0 and O (zero and capital O)" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
9. "slashed-zero Enables display of slashed zeros (OpenType feature: zero)" - CSS Fonts Module Level 4, W3C Working Draft, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/css-fonts-4/#font-variant-numeric-prop](https://www.w3.org/TR/css-fonts-4/#font-variant-numeric-prop)
10. 'ss01' to 'ss20': "some fonts can contain sets of stylistic variant glyphs corresponding to portions of the character set, e.g., multiple variants for lowercase letters in a Latin font" - Registered features, p-t, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_pt](https://learn.microsoft.com/en-us/typography/opentype/spec/features_pt)
11. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
12. "the BEH joining group applies not only to U+0628 ب ARABIC LETTER BEH, which has a single dot below the skeleton, but also to U+062A ت ARABIC LETTER TEH, which has two dots above the skeleton" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, section 9.2.3 Arabic Joining Groups [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212)
