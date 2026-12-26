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
updated: 2026-12-26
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

A script typeface connects the feeling a [brand](../design-tokens/brand.md) wants to the letters people see. Pay the most attention to it when a brand picks a handwriting style, and when a product with such a brand adds a [language](../../language-terms/linguistics/language.md).

The word itself is the first trap. "Does the brand have a script?" and "Which scripts does the brand [font](../../programming-terms/fonts/font.md) support?" sound like the same subject. They are not:

| What somebody says | What "script" means there | Examples |
| --- | --- | --- |
| "A script typeface", "a script font", "set the headline in a script" | A style of typeface that imitates handwriting | Snell Roundhand, Zapfino, Mistral<sup>2</sup> |
| "The Arabic script", "the font supports three scripts", "[right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) scripts" | A set of symbols used to write languages | Latin, Arabic, Devanagari |

So write "script typeface" or "handwriting style" in full in guidelines, and keep the bare word "script" for the symbols a language is written with. A [design token](../design-token.md), a named design decision that tools and code share, can be read both ways if it is called `script`.

The second trap comes with a new language. Think of a wedding invitation or the label on a jar of jam. The letters are often connected and slanted,<sup>3</sup> and in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) that looks like handwriting, because printed Latin letters usually stand apart. Then the product adds Arabic.

In Arabic, connected letters are not a clue to a style, because the script is connected in print as well.<sup>4</sup> The letters kāf ك, tāʾ ت and bāʾ ب are written كتب, joined, in plain typefaces and ornate ones alike. This is a rule of the script, called [joining](../../language-terms/writing-systems-and-scripts/joining.md). Other scripts have handwriting styles with other jobs. Kai, a style for Chinese text with clear handwriting features, is commonly used in official documents and textbooks.<sup>5</sup>

So the choice may not carry over. For each new script, a team asks a designer who reads it which style carries the same feeling. It may not be a handwriting style at all. The product can then have a different typeface for each language.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Script: the short name in [Monotype's guide to type styles](https://www.monotype.com/resources/guide-type-styles). It is easy to mix up with the scripts that languages are written in
* `cursive`: the name in [CSS](https://www.w3.org/TR/css-fonts-3/#generic-font-families), the code that styles web pages, for fonts that look more like handwriting than print

### Related terms and mentions

<details>

<summary>To say which script you mean: a style of typeface, or the letters of a language? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a script in the other meaning, a set of symbols. Its letters are connected in plain typefaces too, so connected letters do not show a handwriting style
* [Design token](../design-token.md): a named design decision that tools and code share. A token called `script` can be read both ways, so choose a clearer name
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A language is written in a script, and that is the other meaning of the word
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. "A right-to-left script" is a set of symbols, such as Arabic, and not a style of typeface
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write languages, such as Latin or Arabic. This is what the word means almost everywhere else in the glossary
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A script typeface is one way to draw a set of symbols

</details>

<details>

<summary>To use one for a brand: where does it work, and where does it not? (3)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand uses a handwriting style, choose again for each new script
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Check which languages a handwriting font can show before a brand depends on it
* [Legibility](legibility.md): how easily a reader can tell characters apart. Handwriting styles are usually less legible, so use another typeface for labels and passwords

</details>

<details>

<summary>To carry the feeling into another script: does handwriting mean the same there? (3)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): the script used to write Chinese. Kai, a style with clear handwriting features, has another job there: it is common in official documents and textbooks
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): a script rule that connects letters, as in Arabic. Joined letters follow that rule in every typeface, handwritten or plain
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): printed Latin letters usually stand apart, so connected letters look like handwriting

</details>

<details>

<summary>To explain what it is: which words come up? (2)</summary>

* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A typeface is a design for symbols and marks together
* [Typography](../../terms/typography.md): the work of deciding how text looks. Choosing a handwriting style is one of those decisions

</details>

<details>

<summary>Backlinks: 11 pages that link to Script (typeface)</summary>

**Typography (2):** [Legibility](legibility.md) · [Line height](line-height.md)

**Writing systems & script terms (1):** [Script](../../language-terms/writing-systems-and-scripts/script.md)

**Design tokens (2):** [Brand](../design-tokens/brand.md) · [Design token](../design-token.md)

**Font terms (4):** [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Generic font families: cursive (CSS Fonts Module Level 3, W3C)](https://www.w3.org/TR/css-fonts-3/#generic-font-families)
* Foundations: [A guide to type styles (Monotype)](https://www.monotype.com/resources/guide-type-styles)

## Cited sources

1. "Scripts are based on handwriting styles, and can often be differentiated based on different tools, such as brushes, markers or pointed nibs" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
2. "Examples: Bello, Bickham Script, FS Shepton, FS Sammy, Mistral, Snell Roundhand, Zapfino" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
3. "The letters are often connected to each other and slanted, like in cursive writing. They can be very formal, based on classical penmanship, or very casual" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
4. "The Arabic script is cursive, even in its printed form" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, Arabic [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
5. "A major typeface, which provides calligraphic styles for Chinese text. It shows notable handwriting features. Kai is commonly used in official documents and textbooks" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.1.5 Generic font families: generic(kai) [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai)
