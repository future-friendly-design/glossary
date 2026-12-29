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

Legibility is a different question from [readability](readability.md), which is how comfortably a reader can move through a whole block of text. A typeface can keep every character distinct. A paragraph can still be tiring to read, because [line length](measure.md) and [line height](line-height.md) are separate decisions.

Typefaces with unusual shapes, such as ones that imitate handwriting, are usually less legible.<sup>6</sup> At small sizes, the height of the lowercase letters, the [x-height](x-height.md), matters more than the height of the capitals.<sup>7</sup> That holds for [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md).<sup>8</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md).

In a study of Latin letters on screens, a bolder [weight](../../programming-terms/fonts/font-weight.md) helped people to make out small text only at the thinnest stroke width in the test.<sup>9</sup>

A font can hold a second shape for the same character. Some fonts have a second zero with a diagonal stroke, which is easier to tell from a capital O.<sup>10</sup> In Open Sans, the normal capital I is a plain line, like the lowercase l, and a second one has short bars at both ends. Roboto has no second I or l.<sup>11</sup> An [OpenType feature](../../programming-terms/fonts/opentype-features.md), a named instruction in the font file, swaps the second shape in. In [CSS](../../programming-terms/css.md), the code that styles web pages, `font-variant-numeric: slashed-zero` does this for the zero.<sup>12</sup>

The second shape is not always clearer. In Red Hat Mono, the normal zero has a line and the second one has none.<sup>13</sup> A smaller copy of a font file, made by [font subsetting](../../programming-terms/fonts/font-subsetting.md), can lose the second shapes. The copies that we tested from Google Fonts, a service that hosts fonts, had none for I, l, 1 or 0.<sup>14</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), legibility is part of typography, and is related to your typefaces and to the [components](../component.md) that hold functional text, such as buttons and form fields. It matters because a typeface that suits a large heading can make two characters look alike in a small label. So your team has to decide which typeface each kind of text gets, and test it at the smallest size that the text will have. Then people can read a password or a booking reference, and copy it without a mistake.

Think of the last time you copied a parcel number from a screen and had to guess whether one shape was a letter or a digit. That is a legibility problem.

Not all text needs the same care. Decorative fonts and big sizes of fonts don't have to be so particular. But when you're getting into instructions, reports, paragraphs, medical text, buttons and other functional text, we really want to make sure that we can see. We want that text to be easy to see, easy to read, and easy to distinguish between all the different glyphs and characters that are in there.

So the job of the text decides which typeface can do it. A handwritten display font can be really okay for the welcome screen of an app. But we definitely don't want that on a label, or where somebody is entering a password. When a [brand](../design-tokens/brand.md) changes to a typeface that looks like handwriting, called a [script typeface](script-typeface.md), the design system needs a second typeface for its labels and form fields.

Sometimes the font can help. Maybe you want all of your zeros to have a line through them, so it's easier to tell 0 from an o. Or l and I look alike in your labels. Try this, in this order:

1. **Look at the normal shapes first.** The zero may already have a line, and the I and the l may already look different.
2. **Look for a second shape in the same font.** In Figma, a designer opens the Details tab of the Type menu.<sup>15</sup> A second I or l is often in a stylistic set, a group of other shapes. A set can change more letters, so look at whole words.
3. **Ask a developer to turn the second shape on.** Then look at the finished page, in each of your languages, and not only at the design file. If nothing changed, the website may use a smaller copy of the font that has lost that shape. The developer can load a copy that still has it.
4. **If the font has no clearer shape, choose another typeface for these labels.**

When the font changes, start again at step 1.

### Examples

Here is a test string for the Latin script and the digits most easily mistaken for its letters. It shows how the characters that are easily mistaken for each other look at different font sizes and settings.

```
iIlL10oO8B
Il1 S5 esa eco 0Oc
turn tum
```

Set the string in the real font, at the smallest size your text will appear. We want to be sure that at small sizes similar letters don't blend into each other (the last line), and that for technical use cases it's easy to identify the difference between letters and numbers with similar shapes.

In the last line, the "rn" in "turn" sits beside the "m" in "tum", a word that is there only for its m.

If r and n look like an m, a little more letter spacing can keep them apart. If l, I and 1 look alike, more space cannot help, because their shapes stay the same. Go through the four steps above.

Test real names too, such as Illia and Nguyễn. The font Poppins has no ễ, so a browser takes that letter from another font. [Font coverage](../../programming-terms/fonts/font-coverage.md) says what to do then.

Other scripts have other shapes that are easy to confuse. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), many letters share one base form and are told apart by the number and position of their dots.<sup>16</sup> The letter beh ب has a single dot below the shared shape. The letter teh ت has two dots above it,<sup>17</sup> so the dots must stay clear when the text is small.

A string in Latin letters does not test any other script in your product. So write a test string for each script, with somebody who reads it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose a typeface: is it clear enough for what people have to read? (7)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand picks a typeface that looks like handwriting, labels and form fields need a second one
* [Component](../component.md): a reusable part of an interface, such as a button or a form field. Its text is often small, so test the typeface at that size
* [Design system](../design-system.md): may need one typeface for headings and a clearer one for buttons, form fields and other functional text
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Bold does not always make a small label clearer, so compare the weights at the real size
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. It is usually less legible, so keep it away from labels and passwords
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. It decides whether l, I and 1 look alike
* [x-height](x-height.md): the height of the lowercase letters. At small sizes, it matters more for legibility than the height of the capitals

</details>

<details>

<summary>To tell similar characters apart: what can you check in the font? (8)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter or a digit. Legibility asks whether a reader can tell one character from another
* [CSS](../../programming-terms/css.md): the code that styles web pages. It can ask for the zero with a line, and nothing warns you when the font has none
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Not every font has a second shape for the zero, the I or the l, so look at them again when the font changes
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters that a font has shapes for. One letter of a name can come from another font, so test real names
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font file. The copy can lose the zero with a line and other second shapes, so look at the finished page
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Two characters are easy to mix up when their glyphs are too alike
* [Letter spacing](letter-spacing.md): the space between characters. Too little of it can make an r and an n look like an m, and more of it cannot help when the shapes are the same
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named instructions in a font file. They can swap in a zero with a line, or a clearer I or l. In some fonts the second shape is less clear than the normal one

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
9. "Increased stroke width (bold) improved threshold legibility but only at the thinnest width tested" - Text legibility and the letter superiority effect, by Sheedy, Subbaram, Zimmerman and Hayes, Human Factors, 2005, summary [https://doi.org/10.1518/001872005775570998](https://doi.org/10.1518/001872005775570998)
10. 'zero': "Some fonts contain both a default form of zero, and an alternative form which uses a diagonal slash through the counter. Especially in condensed designs, it can be difficult to distinguish between 0 and O (zero and capital O)" - Registered features, u-z, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
11. Our own test, December 2026: I, l and 1 in the full files of 19 fonts from the [Google Fonts repository](https://github.com/google/fonts), in Chrome 159 and Firefox 162 on a Mac, with `font-feature-settings`. The normal I and l were both plain lines in Inter, Figtree, Montserrat, Open Sans, DM Sans, Lato, Poppins and Roboto. A stylistic set made them different in the first four, such as `"ss01"` in Open Sans. The last four have no second I or l. In Noto Sans, Nunito Sans, Public Sans, Raleway and Work Sans it was the other way round: the normal I and l were different, and a set made them alike. Some sets leave letters out, such as the Polish ł in Raleway and the Ukrainian І in Montserrat
12. "slashed-zero Enables display of slashed zeros (OpenType feature: zero)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
13. Our own test, December 2026: the digit 0 with and without `font-variant-numeric: slashed-zero`, in Chrome 159 and Firefox 162 on a Mac. With the full files from the [Google Fonts repository](https://github.com/google/fonts), a line appeared in Inter, Source Sans 3, Source Code Pro, JetBrains Mono, IBM Plex Mono and Open Sans, the line went away in Red Hat Mono, and it became a dot in Fira Code. Nothing changed in Roboto Mono, DM Mono and Space Mono. With the copies that the Google Fonts service sent, nothing changed in any of the eleven
14. Our own test, December 2026: the copies of the same 19 fonts that the Google Fonts service sent to Chrome for English text. None of the files held a second I, l, 1 or zero, and in Chrome 159 and Firefox 162 on a Mac nothing changed when we asked for one
15. "Click to open the Type menu and select the Details tab" - Use OpenType features, Figma Learn [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
16. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
17. "the BEH joining group applies not only to U+0628 ب ARABIC LETTER BEH, which has a single dot below the skeleton, but also to U+062A ت ARABIC LETTER TEH, which has two dots above the skeleton" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, section 9.2.3 Arabic Joining Groups [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212)
