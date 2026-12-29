---
term: Legibility
slug: legibility
aliases: []
level: foundational
depth: core
summary: In typography, legibility is how easily a reader can see and recognise characters, and tell one from another.
related:
  - readability
  - glyph
  - typeface
  - x-height
  - symbol
  - typography
status: voice-passed
updated: 2026-12-29
contributors:
  - sam-gordashko
further_reading:
  - title: Legibility, Readability, and Comprehension (Nielsen Norman Group)
    url: https://www.nngroup.com/articles/legibility-readability-comprehension/
    type: authority
child_of: typography
contrasts_with:
  - readability
license: CC-BY-4.0
tags:
  - typography
---

# Legibility

## Definition

In [typography](../../terms/typography.md), legibility is how easily a reader can see and recognise characters, and tell one from another.<sup>1</sup>

A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter or a digit. Legibility is a question about shapes, seen up close. Can a lowercase "l" be mistaken for a capital "I" or the digit "1"? Can a capital "O" pass for a zero? The answer starts with the [typeface](../../programming-terms/fonts/typeface.md), which is the design that a set of letters and other [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) shares, and with the [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) file holds for each character. It also depends on how the text is shown. Tiny text is harder to make out,<sup>2</sup> and so is text that does not stand out from its background.<sup>3</sup> So are characters that stand too close together.<sup>4</sup> With too little [letter spacing](letter-spacing.md), an r and an n can look like an m in some fonts.<sup>5</sup>

Legibility is a different question from [readability](readability.md), which is how comfortably a reader can move through a whole block of text. Legibility is about the shapes. Readability is about how the lines are spaced and laid out.

Typefaces with unusual shapes, such as ones that imitate handwriting, are usually less legible.<sup>6</sup> At small sizes, the height of the lowercase letters, the [x-height](x-height.md), matters more than the height of the capitals.<sup>7</sup> That holds for [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md).<sup>8</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md).

Some fonts hold a second zero with a diagonal stroke, which is easier to tell from a capital O,<sup>9</sup> and an [OpenType feature](../../programming-terms/fonts/opentype-features.md), a named instruction in the font file, that swaps it in. In [CSS](../../programming-terms/css.md), the code that styles web pages, `font-variant-numeric: slashed-zero` turns the feature on.<sup>10</sup> The setting does nothing in a font that has no second zero. In a few fonts, such as Red Hat Mono, it is the other way round: the normal zero has a line and the second one has none, so the setting takes the line away. A smaller copy of a font file, made by [font subsetting](../../programming-terms/fonts/font-subsetting.md), can lose the feature. In our test, the copies from Google Fonts, a service that hosts fonts, did not react to the setting in any of the eleven fonts, although the full files of eight of them did.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), legibility is part of typography, and is related to your typefaces and to the [components](../component.md) that hold functional text, such as buttons and form fields. It matters because a typeface that suits a large heading can make two characters look alike in a small label. So your team has to decide which typeface each kind of text gets, and test it at the smallest size that the text will have. Then people can read a password or a booking reference, and copy it without a mistake.

Think of the last time you copied a parcel number from a screen and had to guess whether one shape was a letter or a digit. Nothing was wrong with the words. Two shapes were too alike, and that is a legibility problem.

Not all text needs the same care. Decorative fonts and big sizes of fonts don't have to be so particular. But when you're getting into instructions, reports, paragraphs, medical text, buttons and other functional text, we really want to make sure that we can see. We want that text to be easy to see, easy to read, and easy to distinguish between all the different glyphs and characters that are in there.

So the job of the text decides which typeface can do it. A handwritten display font can be really okay for the welcome screen of an app. But we definitely don't want that on a label, or where somebody is entering a password. When a [brand](../design-tokens/brand.md) changes to a typeface that looks like handwriting, called a [script typeface](script-typeface.md), the design system needs a second typeface for its labels and form fields.

The size of the text changes legibility again. A typeface that is clear in a heading has to be tested once more in a caption.

Sometimes the font can help. Maybe you want all of your zeros to have a line through them, so it's easier to tell 0 from an o. Look at the normal zero first, because it may already have a line. If it has none, ask a developer to turn on the zero with a line, and then look at the zeros on the finished page, and not only in the design file. The website may use a smaller copy of the font that has lost that zero. When the font changes, look at the zeros again.

Legibility is the minimum that text needs. A typeface can keep every character distinct, and the paragraph can still be tiring to read, because [line length](measure.md) and [line height](line-height.md) are separate decisions. Getting the shapes right is necessary, and it is not enough on its own.

### Examples

Here is a test string for the Latin script and the digits most easily mistaken for its letters. It shows how the characters that are easily mistaken for each other look at different font sizes and settings.

```
iIlL10oO8B
Il1 S5 esa eco 0Oc
turn tum
```

The first line sets i, I, l, L and 1 beside 0, o and O, and then 8 beside B. The second line sets groups of characters that are easy to misread, the way they could appear in a code. It has capital I, lowercase l and the digit 1, then S and 5, then round lowercase letters, then 0, O and c. In the last line, the "rn" in "turn" sits beside the "m" in "tum", a word that is there only for its m.

Set the string in the real font, at the smallest size your text will appear. We want to be sure that at small sizes similar letters don't blend into each other (the last line), and that for technical use cases it's easy to identify the difference between letters and numbers with similar shapes.

A little more letter spacing can keep r and n apart. It cannot help with l, I and 1, because their shapes stay the same. For those, you may need another typeface.

That string tests a font in one script. Shapes that are easy to confuse exist in other scripts too, and they can be different shapes. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), many letters share one base form and are told apart by the number and position of their dots.<sup>12</sup> The letters beh ب and teh ت are one such pair. Beh has a single dot below the shared shape and teh has two dots above it,<sup>13</sup> so in Arabic text the dots are what must stay clear when the text is small.

A test string for another script has to be written with somebody who reads that script. A string in Latin letters is not a test of the text in any other script in the same product.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose a typeface: is it clear enough for what people have to read? (6)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand picks a typeface that looks like handwriting, labels and form fields need a second one
* [Component](../component.md): a reusable part of an interface, such as a button or a form field. Its text is often small, so test the typeface at that size
* [Design system](../design-system.md): may need one typeface for headings and a clearer one for buttons, form fields and other functional text
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. It is usually less legible, so keep it away from labels and passwords
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. It decides whether l, I and 1 look alike
* [x-height](x-height.md): the height of the lowercase letters. At small sizes, it matters more for legibility than the height of the capitals

</details>

<details>

<summary>To tell similar characters apart: what can you check in the font? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. Legibility asks whether a reader can tell one character from another
* [CSS](../../programming-terms/css.md): the code that styles web pages. It can ask for the zero with a line, and nothing warns you when the font has none
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Not every font has a second zero with a line through it, so look at the zeros again when the font changes
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. The copy can lose the zero with a line, so look at the finished page
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Two characters are easy to mix up when their glyphs are too alike
* [Letter spacing](letter-spacing.md): the space between characters. Too little of it can make an r and an n look like an m, and more of it cannot help when the shapes are the same
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. One of them can put a line through the zero, and in a few fonts it takes the line away

</details>

<details>

<summary>To test it in every script: which shapes are easy to mix up? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many letters share one base shape and differ only in their dots, so the dots have to stay clear in small text
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has uppercase and lowercase letters. A test string in Latin letters does not show all the Cyrillic letters that look alike
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A new language can bring another script, and then the old test string does not test its text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): test l, I and 1, and O and 0. A test string in Latin letters is not a test of another script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The shapes that are easy to mix up can be different in each script, so ask somebody who reads it to write the test
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Test the symbols that look alike at the smallest size your text will have

</details>

<details>

<summary>To make a whole page easy to read: what is left when every character is clear? (3)</summary>

* [Line height](line-height.md): how much space each line takes up. Lines that are too close together can be hard to follow, even when every character is clear
* [Measure](measure.md): the length of a line. A paragraph with clear characters can still be tiring when its lines are too long
* [Readability](readability.md): how comfortably a reader moves through a block of text. Clear characters help, and they are not enough

</details>

<details>

<summary>Backlinks: 8 pages that link to Legibility</summary>

**Typography (5):** [Figure styles](figure-styles.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [x-height](x-height.md)

**Font terms (2):** [Glyph](../../programming-terms/fonts/glyph.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Foundations: [Legibility, Readability, and Comprehension (Nielsen Norman Group)](https://www.nngroup.com/articles/legibility-readability-comprehension/)

## Cited sources

1. "Legibility is the lowest-level consideration in content usability: it's whether people are able to see, distinguish, and recognize the characters and words in your text" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
2. "Use a reasonably large default font size and allow users to change the font size. Tiny text dooms legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
3. "Have high contrast between characters and background" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
4. "Identification in the decreased spacing condition was slower than identification of normally spaced strings" - The effect of decreased interletter spacing on orthographic processing, by Montani, Facoetti and Zorzi, Psychonomic Bulletin & Review, 2015, summary [https://doi.org/10.3758/s13423-014-0728-9](https://doi.org/10.3758/s13423-014-0728-9)
5. Our own test, December 2026: the letters rn in 14 fonts, in Chrome 159 and Firefox 162 on a Mac. With a letter spacing of `-0.05em`, the gap between them closed in Arial, Georgia, Lora and EB Garamond. It stayed open in Inter, Open Sans, Roboto, Lato, Montserrat, Source Sans 3, Raleway, Merriweather, Poppins and DM Sans
6. "strangely shaped fonts (e.g., emulating handwriting or gothic style) have reduced legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
7. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
8. "For bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop)
9. 'zero': "Some fonts contain both a default form of zero, and an alternative form which uses a diagonal slash through the counter. Especially in condensed designs, it can be difficult to distinguish between 0 and O (zero and capital O)" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
10. "slashed-zero Enables display of slashed zeros (OpenType feature: zero)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
11. Our own test, December 2026: the digit 0 with and without `font-variant-numeric: slashed-zero`, in Chrome 159 and Firefox 162 on a Mac. With the full files from the [Google Fonts repository](https://github.com/google/fonts), a line appeared in Inter, Source Sans 3, Source Code Pro, JetBrains Mono, IBM Plex Mono and Open Sans, the line went away in Red Hat Mono, and it became a dot in Fira Code. Nothing changed in Roboto Mono, DM Mono and Space Mono. With the copies that the Google Fonts service sent, nothing changed in any of the eleven
12. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
13. "the BEH joining group applies not only to U+0628 ب ARABIC LETTER BEH, which has a single dot below the skeleton, but also to U+062A ت ARABIC LETTER TEH, which has two dots above the skeleton" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, section 9.2.3 Arabic Joining Groups [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212)
