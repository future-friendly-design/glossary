---
term: Script (typeface)
slug: script-typeface
aliases:
  - script typeface
  - script type
keywords:
  - script typeface
  - script type
level: foundational
depth: core
summary: In typography, a script typeface is a typeface drawn to look like handwriting.
related:
  - typeface
  - typography
  - font
  - script
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: 'Generic font families: cursive (CSS Fonts Module Level 3, W3C)'
    url: https://www.w3.org/TR/css-fonts-3/#generic-font-families
    type: code
  - title: A guide to type styles (Monotype)
    url: https://www.monotype.com/resources/guide-type-styles
    type: authority
child_of: typeface
contrasts_with:
  - script
license: CC-BY-4.0
tags:
  - typography
---

# Script (typeface)

## Definition

In [typography](../../terms/typography.md), a script typeface is a typeface drawn to look like handwriting.<sup>1</sup>

A [typeface](../../programming-terms/fonts/typeface.md) is the design that a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) shares, the look that makes them belong together. In this term, "script" names a style of drawing. It does not mean a [script](../../language-terms/writing-systems-and-scripts/script.md) in the sense used everywhere else in this glossary, which is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md), such as Latin, [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or Devanagari. One word, two different meanings.

### Why it matters in design systems

Think of a wedding invitation or the label on a jar of jam. The letters are often connected and slanted,<sup>2</sup> as if somebody wrote them by hand. A [brand](../design-tokens/brand.md) that wants this feeling can use a script typeface for its headings. That is a typography decision in a [design system](../design-system.md), and it depends on the font in the code, the file that holds the shapes. Look at the decision again when the product adds a [language](../../language-terms/linguistics/language.md) that is written with other symbols.

A [font](../../programming-terms/fonts/font.md) can only show the symbols it has shapes for. Pacifico is a font that looks like handwriting, and it covers the Latin and Cyrillic scripts.<sup>3</sup> In a heading set in Pacifico, the word `Welcome` looks as if it was written with a brush. Now the heading is translated into Arabic and Hindi, and the text style still asks for Pacifico. The font has no shapes for مرحبا or नमस्ते, so the browser goes on to another font,<sup>4</sup> called a [fallback font](../../programming-terms/fonts/fallback-font.md). In our test, both words appeared in a plain font from the computer.<sup>5</sup> The words are there, and the feeling is gone.

Looking for another font with connected letters does not solve it. In the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), connected letters look like handwriting, because printed Latin letters usually stand apart. In Arabic, they are not a clue to a style, because the script is connected in print as well.<sup>6</sup> The letters kāf ك, tāʾ ت and bāʾ ب are written كتب, joined, in plain typefaces and ornate ones alike. This is a rule of the script, called [joining](../../language-terms/writing-systems-and-scripts/joining.md). Other scripts have handwriting styles with other jobs. Kai, a style for Chinese text with clear handwriting features, is commonly used in official documents and textbooks.<sup>7</sup>

So the choice may not carry over. For each new script, a team asks a designer who reads it which style carries the same feeling. It may not be a handwriting style at all. The product can then have a different typeface for each script, and the code names each of those fonts, so that the browser does not have to pick one.

The word "script" can confuse that conversation. "Does the brand have a script?" and "Which scripts does the brand font support?" sound like the same subject. They are not:

| What somebody says | What "script" means there | Examples |
| --- | --- | --- |
| "A script typeface", "a script font", "set the headline in a script" | A style of typeface that imitates handwriting | Snell Roundhand, Zapfino, Mistral<sup>8</sup> |
| "The Arabic script", "the font supports three scripts", "[right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) scripts" | A set of symbols used to write languages | Latin, Arabic, Devanagari |

So write "script typeface" or "handwriting style" in full in guidelines, and keep the bare word "script" for the symbols a language is written with. A [design token](../design-token.md), a named design decision that tools and code share, can be read both ways if it is called `script`.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Script: the short name in [Monotype's guide to type styles](https://www.monotype.com/resources/guide-type-styles). It is easy to mix up with the scripts that languages are written in
* `cursive`: the name in [CSS](https://www.w3.org/TR/css-fonts-3/#generic-font-families), the code that styles web pages, for fonts that look more like handwriting than print

### Related terms and mentions

<details>

<summary>To say which script you mean: a style of typeface, or a set of symbols used for writing? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a script in the other meaning, a set of symbols. Its letters are connected in plain typefaces too
* [Design token](../design-token.md): a named design decision that tools and code share. A token called `script` can be read both ways, so choose a clearer name
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A language that is written uses a script, in the other meaning of the word
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. "A right-to-left script" is a set of symbols, such as Arabic, and not a style of typeface
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write languages, such as Latin or Arabic. This is what the word means almost everywhere else in the glossary
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A script typeface is one way to draw a set of symbols

</details>

<details>

<summary>To use one for a brand: where does it work, and where does it not? (6)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand uses a handwriting style, choose again for each new script
* [Design system](../design-system.md): when it adds a script that the handwriting font does not cover, headings in that script lose the look, so choose a typeface for it too
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that is used when yours has no shape for a character. It can replace a handwriting font with a plain one, and nothing looks broken
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Check which languages a handwriting font can show before a brand depends on it
* [Legibility](legibility.md): how easily a reader can tell characters apart. Handwriting styles are usually less legible, so use another typeface for labels and passwords
* [Tracking](tracking.md): an even change to the space between characters. When the letters of a handwriting style connect, tracking can pull them apart, so keep it at zero

</details>

<details>

<summary>To carry the feeling into another script: does handwriting mean the same there? (3)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese. Kai, a style with clear handwriting features, is common in official documents and textbooks
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): a script rule that connects letters, as in Arabic. It holds in every typeface, so joined Arabic letters are no sign of a handwriting style
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): printed Latin letters usually stand apart, so connected letters look like handwriting

</details>

<details>

<summary>To explain what it is: which words come up? (2)</summary>

* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A script typeface draws the marks in the same handwriting style as the other symbols
* [Typography](../../terms/typography.md): the work of deciding how text looks. Choosing a handwriting style is one of those decisions

</details>

<details>

<summary>Backlinks: 6 pages that link to Script (typeface)</summary>

**Typography (3):** [Legibility](legibility.md) · [Line height](line-height.md) · [Tracking](tracking.md)

**Writing systems & script terms (1):** [Script](../../language-terms/writing-systems-and-scripts/script.md)

**Font terms (1):** [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Generic font families: cursive (CSS Fonts Module Level 3, W3C)](https://www.w3.org/TR/css-fonts-3/#generic-font-families)
* Foundations: [A guide to type styles (Monotype)](https://www.monotype.com/resources/guide-type-styles)

## Cited sources

1. "Scripts are based on handwriting styles, and can often be differentiated based on different tools, such as brushes, markers or pointed nibs" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
2. "The letters are often connected to each other and slanted, like in cursive writing. They can be very formal, based on classical penmanship, or very casual" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
3. The file gives the category as `HANDWRITING`, and the subsets as `cyrillic`, `cyrillic-ext`, `latin`, `latin-ext`, `menu` and `vietnamese` - METADATA.pb for Pacifico, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/METADATA.pb](https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/METADATA.pb)
4. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 5.2 Matching font styles [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-style-matching](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-style-matching)
5. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: one line with "Welcome", مرحبا and नमस्ते, set in Pacifico from Google Fonts, with only Pacifico in the list of fonts
6. "The Arabic script is cursive, even in its printed form" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, Arabic [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
7. "A major typeface, which provides calligraphic styles for Chinese text. It shows notable handwriting features. Kai is commonly used in official documents and textbooks" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.1.5 Generic font families: generic(kai) [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai)
8. "Examples: Bello, Bickham Script, FS Shepton, FS Sammy, Mistral, Snell Roundhand, Zapfino" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
