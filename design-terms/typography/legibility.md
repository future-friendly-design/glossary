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
updated: 2027-01-01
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

A [character](../../programming-terms/text-in-software/character.md) is one unit of text, such as a letter or a digit. Can a lowercase "l" be mistaken for a capital "I" or the digit "1"? Can a capital "O" pass for a zero? The answer starts with the [typeface](../../programming-terms/fonts/typeface.md), which is the design that a set of letters and other [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) shares, and with the [glyphs](../../programming-terms/fonts/glyph.md), the shapes a [font](../../programming-terms/fonts/font.md) file holds for each character. It also depends on how the text is shown. Tiny text is harder to make out,<sup>2</sup> and so is text that does not stand out from its background.<sup>3</sup> [Accessibility](../design-systems/accessibility.md) says how much contrast text needs. Characters that stand too close together are harder to make out too.<sup>4</sup> With too little [letter spacing](letter-spacing.md), an r and an n can look like an m in some fonts.<sup>5</sup>

Typefaces with unusual shapes, such as ones that imitate handwriting, are usually less legible.<sup>6</sup> At small sizes, the height of the lowercase letters, the [x-height](x-height.md), matters more than the height of the capitals.<sup>7</sup> That holds for [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md).<sup>8</sup> A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md).

If the strokes of a small label are very thin, try a bolder [weight](../../programming-terms/fonts/font-weight.md). In a study of Latin letters on screens, bold helped only with the thinnest strokes.<sup>9</sup>

A font can hold a second shape for the same character. Some fonts have a second zero with a diagonal stroke, which is easier to tell from a capital O.<sup>10</sup> In Open Sans, the normal capital I is a plain line, like the lowercase l, and a second capital I has short bars at both ends. Roboto has no second I or l.<sup>11</sup> An [OpenType feature](../../programming-terms/fonts/opentype-features.md), a named instruction in the font file, swaps the second shape in. In [CSS](../../programming-terms/css.md), the code that styles web pages, a setting asks for the second zero.<sup>12</sup>

The second shape can also be less clear. In Raleway, the normal l has a small tail, and the second l is a plain line, like the capital I.<sup>13</sup> In Red Hat Mono, only the normal zero has a line through it.<sup>14</sup> A smaller copy of a font file, made by [font subsetting](../../programming-terms/fonts/font-subsetting.md), can lose the second shapes.<sup>15</sup>

Legibility is a different question from [readability](readability.md), which is how comfortably a reader can move through a whole block of text. When every character is clear, a paragraph can still be tiring to read, because [line length](measure.md) and [line height](line-height.md) are separate decisions.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), legibility is part of typography, and is related to your typefaces, to the languages you support, and to the [components](../component.md) that hold functional text, such as buttons and form fields. It matters because a typeface that suits a large heading can make two characters look alike in a small label. One typeface may not work for all your languages, so the typeface may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which typeface each kind of text gets, in each language, and test it at the smallest size that the text will have. Then people can read a password or a booking reference, and type it somewhere else without a mistake.

Think of the last time you copied a parcel number from a screen and had to guess whether one shape was a letter or a digit. That is a legibility problem.

Not all text needs the same care. Decorative fonts and big sizes of fonts don't have to be so particular. But when you're getting into instructions, reports, paragraphs, medical text, buttons and other functional text, we really want to make sure that we can see. We want that text to be easy to see, easy to read, and easy to distinguish between all the different glyphs and characters that are in there.

So the job of the text decides which typeface can do it. A handwritten display font can be really okay for the welcome screen of an app. But we definitely don't want that on a label, or where somebody is entering a password. When a [brand](../design-tokens/brand.md) changes to a [typeface that looks like handwriting](script-typeface.md), the design system needs a second typeface for its labels and form fields. A language can need its own typeface too. The font Poppins has no ễ for Vietnamese, so a browser takes it from another font, which nobody tested. So your team tests another typeface for Vietnamese. That is a signal that your tokens may need a language theme.

Sometimes the font can help. Maybe you want all of your zeros to have a line through them, so it's easier to tell 0 from an o. Some fonts hold such a zero. The steps are under "When two characters look alike".

### Examples

Here is a test string for the Latin script and the digits most easily mistaken for its letters. It shows how the characters that are easily mistaken for each other look at different font sizes and settings.

```
iIlL10oO8B
Il1 S5 esa eco 0Oc
turn tum
```

Set the string in the real font, at the smallest size your text will appear. We want to be sure that at small sizes similar letters don't blend into each other (the last line), and that for technical use cases it's easy to identify the difference between letters and numbers with similar shapes.

In the second line, "esa" and "eco" show whether small round letters still look different. In the last line, compare the "rn" in "turn" with the "m" in "tum". The groups do not have to be real words.

Test real names too, such as Illia and Nguyễn, because a font can lack a letter. [Font coverage](../../programming-terms/fonts/font-coverage.md) says what to do then.

Other scripts have other shapes that are easy to confuse. In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), many letters share one base form and are told apart by the number and position of their dots.<sup>16</sup> Beh ب has a single dot below the shared shape. Teh ت has two dots above it,<sup>17</sup> so the dots must stay clear when the text is small.

Write a test string for each script in your product, with somebody who reads it.

#### When two characters look alike

**If r and n look like an m,** a little more letter spacing can keep them apart. Letter spacing can break words whose symbols connect, as in Arabic and Hindi, so do not add it there.

**If I, l and 1 look alike, or O and 0,** more space cannot help. Take these steps:

1. **Test the normal shapes first, at your smallest size.** Ask somebody who has not seen the text to read and type the five characters Il1O0. If they get it right, stop here, because a second shape can be less clear, as in Raleway and Red Hat Mono.
2. **Look for a second shape in the same font.** In Figma, a designer opens the Details tab of the Type menu.<sup>18</sup> A second I or l is often in a stylistic set, a group of other shapes. The set may also change letters that you want to keep, so look at whole words.
3. **Ask a developer to turn the second shape on.** For the zero, the CSS is `font-variant-numeric: slashed-zero`. For the I in Open Sans, it is `font-feature-settings: "ss01"`. Other fonts can use another set, up to `ss20`, so look in the font's documentation, or try them. Then repeat step 1 on the finished product, in each of your languages.
4. **If nothing changed, the font file may have lost the second shapes.** Google Fonts, a service that hosts fonts, leaves them out of the copies it sends to websites, and keeps them in the files that you download.<sup>19</sup> Ask the developer to load the downloaded file instead.<sup>20</sup>
5. **If there is no second shape, or it is not clear enough, choose another typeface.**

When the typeface changes, start again.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To choose a typeface: is it clear enough for what people have to read? (8)</summary>

* [Accessibility](../design-systems/accessibility.md): whether people with disabilities can use what you make. Even a clear typeface is hard to read when the text has too little contrast with its background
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

<summary>To test it in every script: which shapes are easy to mix up? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many letters share one base shape and differ only in their dots, so the dots have to stay clear in small text
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has uppercase and lowercase letters. A test string in Latin letters does not show all the Cyrillic letters that look alike
* [Design token](../design-token.md): a named design decision that tools and code share. The token for a typeface can hold another one for a language, so test the text of that language in its own typeface
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A new language can bring another script, and then the old test string does not test its text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): test l, I and 1, and O and 0. A test string in Latin letters is not a test of another script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The shapes that are easy to mix up can be different in each script, so ask somebody who reads it to write the test
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Test the symbols that look alike at the smallest size your text will have
* [Theme](../theme.md): the styling decisions for one context, such as a language. More letter spacing can help in English, and the theme for Arabic keeps it at zero

</details>

<details>

<summary>To make a whole page easy to read: what is left when every character is clear? (3)</summary>

* [Line height](line-height.md): how much space each line takes up. Lines that are too close together can be hard to follow, even when every character is clear
* [Measure](measure.md): the length of a line. A paragraph with clear characters can still be tiring when its lines are too long
* [Readability](readability.md): how comfortably a reader moves through a block of text. Clear characters help, and they are not enough

</details>

<details>

<summary>Backlinks: 10 pages that link to Legibility</summary>

**Typography (6):** [Figure styles](figure-styles.md) · [Letter spacing](letter-spacing.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Tracking](tracking.md) · [x-height](x-height.md)

**Font terms (3):** [Glyph](../../programming-terms/fonts/glyph.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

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
11. Our own test, December 2026: I, l and 1 in the full files of 19 fonts from the [Google Fonts repository](https://github.com/google/fonts), in Chrome 159 and Firefox 162 on a Mac, with `font-feature-settings`. The normal I and l were both plain lines in Inter, Figtree, Montserrat, Open Sans, DM Sans, Lato, Poppins and Roboto. A stylistic set made them different in the first four, such as `"ss01"` in Open Sans. The last four have no second I or l. Some sets leave letters out, such as the Polish ł in Raleway and the Ukrainian І in Montserrat
12. "slashed-zero Enables display of slashed zeros (OpenType feature: zero)" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 6.7 Numerical formatting: the font-variant-numeric property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-variant-numeric-prop)
13. Our own test, December 2026: the same 19 full files, in the same browsers. In Noto Sans, Nunito Sans, Public Sans, Raleway and Work Sans, the normal I and l were different, and a stylistic set made them alike, such as `"ss05"` in Raleway
14. Our own test, December 2026: the digit 0 with and without `font-variant-numeric: slashed-zero`, in Chrome 159 and Firefox 162 on a Mac. With the full files from the [Google Fonts repository](https://github.com/google/fonts), a line appeared in Inter, Source Sans 3, Source Code Pro, JetBrains Mono, IBM Plex Mono and Open Sans, the line went away in Red Hat Mono, and it became a dot in Fira Code. Nothing changed in Roboto Mono, DM Mono and Space Mono. With the copies that the Google Fonts service sent, nothing changed in any of the eleven
15. Our own test, December 2026: the copies of the same 19 fonts that the Google Fonts service sent to Chrome for English text. None of the files held a second I, l, 1 or zero, and in Chrome 159 and Firefox 162 on a Mac nothing changed when we asked for one
16. "Many of the characters share a common base form, and are distinguished by the number and location of dots or other small diacritics, called i'jam" - Arabic orthography notes, Richard Ishida (r12a) [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
17. "the BEH joining group applies not only to U+0628 ب ARABIC LETTER BEH, which has a single dot below the skeleton, but also to U+062A ت ARABIC LETTER TEH, which has two dots above the skeleton" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, section 9.2.3 Arabic Joining Groups [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/#G28212)
18. "Click to open the Type menu and select the Details tab" - Use OpenType features, Figma Learn [https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features](https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features)
19. "non-essential OpenType features aren’t included in web fonts served via Google Fonts’ API; however, the OpenType features are still present in the downloadable fonts" - OpenType features in practice, Google Fonts Knowledge [https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice](https://fonts.google.com/knowledge/introducing_type/open_type_features_in_practice)
20. Our own test, December 2026: Open Sans and Inter, downloaded from the Google Fonts website and loaded with `@font-face`, in Chrome 159 and Firefox 162 on a Mac. With `"ss01"` and `"ss02"`, both browsers showed the second shapes. When the page also kept the link to Google Fonts for a font with the same name, Chrome went on showing the normal I. The package of Open Sans from Fontsource, which hosts copies of these fonts, had no second I either
