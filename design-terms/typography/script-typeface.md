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
updated: 2027-01-01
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

In [typography](../../terms/typography.md), a script typeface is a typeface drawn to look like handwriting.<sup>1</sup> In English, for example, the letters are often connected and slanted,<sup>2</sup> as on a wedding invitation. Script typefaces include Snell Roundhand, Zapfino and Mistral.<sup>3</sup>

A [typeface](../../programming-terms/fonts/typeface.md) is the design that a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) shares, the look that makes them belong together. In this term, "script" names a style of drawing. It does not mean a [script](../../language-terms/writing-systems-and-scripts/script.md) in the sense used almost everywhere else in this glossary, which is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md), such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md). One word, two different meanings. The words around it usually show which one somebody means:

| What somebody says | What "script" means there |
| --- | --- |
| "A script typeface", "a script font", "set the headline in a script" | A style of typeface that looks like handwriting |
| "The Arabic script", "the font supports three scripts", "[right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) scripts" | A set of symbols used to write languages |

Typefaces that imitate handwriting are usually less [legible](legibility.md), which means that it is harder to tell their [characters](../../programming-terms/text-in-software/character.md) apart.<sup>4</sup> Connected letters can come apart when [tracking](tracking.md), an even change to the space between characters, adds space.<sup>5</sup>

In the Latin script, connected letters are a sign of handwriting, because printed letters usually stand apart. In the Arabic script they are not, because Arabic letters [join](../../language-terms/writing-systems-and-scripts/joining.md) in print too.<sup>6</sup> Arabic has handwriting styles of its own. One of them, called Ruqʻah, is still common for everyday writing in part of the Middle East.<sup>7</sup> In [Chinese](../../language-terms/writing-systems-and-scripts/han-characters.md), a style with clear handwriting features, called Kai, is commonly used in official documents and textbooks.<sup>8</sup> So handwriting features are not only for wedding invitations.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), a script typeface is part of typography, and is related to your [brand](../design-tokens/brand.md) and the languages your product supports. It matters because it can make a heading feel like a wedding invitation, and that feeling does not come along by itself into Arabic or Hindi. One typeface may not work for all your languages, so the typeface may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which text gets a script typeface, and which typeface brings the same feeling in each language you support. Then people can feel welcome in every language.

Pacifico is a [font](../../programming-terms/fonts/font.md) that looks like handwriting, and it covers the Latin and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) scripts.<sup>9</sup> Say your team uses it for headings, and `Welcome` looks as if somebody wrote it with a brush. Then the heading is translated into Arabic and Hindi. Pacifico has no shapes for مرحبا or नमस्ते, so the browser goes on to another font,<sup>10</sup> called a [fallback font](../../programming-terms/fonts/fallback-font.md). In our test, both words appeared in a plain font from the computer.<sup>11</sup> The words are there, and the feeling is gone.

Another font with connected letters may not bring that feeling back, because printed Arabic letters normally connect. So for each new script, ask a designer who reads it which typeface carries the same feeling. It may not look like handwriting at all. Then a developer loads that font. Now one heading has two typefaces. That is a signal that your tokens may need a language theme, which can switch the typeface in the code and in Figma. Without tokens, a designer makes a second [text style](../design-systems/text-style.md), and a developer names the font for Arabic in code.

Keep a script typeface for text that sets a mood, such as a heading. Choose a plainer one for labels, form fields and passwords, because people have to read those exactly.

In your guidelines, write "script typeface" in full, and keep "script" for the symbols a language is written with. A token called `script` can be read both ways, so choose a name that says what the text is for, such as `display-expressive`.

***

## References

**Parent:** [Typeface](../../programming-terms/fonts/typeface.md)

**Also called:**

* Script: the short name in [Monotype's guide to type styles](https://www.monotype.com/resources/guide-type-styles). It is easy to mix up with the scripts that languages are written in
* `cursive`: the name in [CSS](https://www.w3.org/TR/css-fonts-3/#generic-font-families), the code that styles web pages, for fonts that look more like handwriting than print

### Related terms and mentions

<details>

<summary>To say which script you mean: a style of typeface, or a set of symbols used to write languages? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): a script in the other meaning, a set of symbols. Its letters are connected in plain typefaces too
* [Design token](../design-token.md): a named design decision that tools and code share. A token called `script` can be read both ways, so choose a clearer name
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. A language that is written uses a script, in the other meaning of the word
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): a direction of writing. "A right-to-left script" is a set of symbols, such as Arabic, and not a style of typeface
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write languages, such as Latin or Arabic. This is what the word means almost everywhere else in the glossary
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A script typeface is one way to draw a set of symbols

</details>

<details>

<summary>To use one for a brand: where does it work, and where does it not? (8)</summary>

* [Brand](../design-tokens/brand.md): the decisions that make a product look and feel unique. If the brand uses a handwriting style, choose again for each new script
* [Design system](../design-system.md): when it adds a script that the handwriting font does not cover, headings in that script lose the look, so choose a typeface for it too
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that is used when yours has no shape for a character. It can replace a handwriting font with a plain one, and nothing looks broken
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. Check which languages a handwriting font can show before a brand depends on it
* [Legibility](legibility.md): how easily a reader can tell characters apart. Handwriting styles are usually less legible, so use another typeface for labels and passwords
* [Text style](../design-systems/text-style.md): saves the typeface and the other settings of a text together. Without tokens, a language with another typeface needs a text style of its own
* [Theme](../theme.md): the styling decisions for one context, such as a language. Under one token name, it can hold a typeface with the same feeling for each language
* [Tracking](tracking.md): an even change to the space between characters. When the letters of a handwriting style connect, tracking can pull them apart, so keep it at zero

</details>

<details>

<summary>To carry the feeling into another script: does handwriting mean the same there? (5)</summary>

* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): some handwriting fonts, such as Pacifico, cover it as well as Latin. Check this for each font before you choose it
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi. A handwriting font made for Latin may have no shapes for it, and then the heading appears in another font
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese. Kai, a style with clear handwriting features, is common in official documents and textbooks
* [Joining](../../language-terms/writing-systems-and-scripts/joining.md): a script rule that connects letters, as in Arabic. It holds in print too, so joined Arabic letters are no sign of a handwriting style
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): printed Latin letters usually stand apart, so connected letters look like handwriting

</details>

<details>

<summary>To explain what it is: which words come up? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. In a typeface that looks like handwriting, characters are usually harder to tell apart
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A script typeface draws the marks in the same handwriting style as the other symbols
* [Typography](../../terms/typography.md): the work of deciding how text looks. Choosing a handwriting style is one of those decisions

</details>

<details>

<summary>Backlinks: 7 pages that link to Script (typeface)</summary>

**Typography (4):** [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Tracking](tracking.md)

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
3. "Examples: Bello, Bickham Script, FS Shepton, FS Sammy, Mistral, Snell Roundhand, Zapfino" - A guide to type styles, Monotype [https://www.monotype.com/resources/guide-type-styles](https://www.monotype.com/resources/guide-type-styles)
4. "strangely shaped fonts (e.g., emulating handwriting or gothic style) have reduced legibility" - Legibility, Readability, and Comprehension: Making Users Read Your Words, Nielsen Norman Group [https://www.nngroup.com/articles/legibility-readability-comprehension/](https://www.nngroup.com/articles/legibility-readability-comprehension/)
5. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the letters "elcome" in Pacifico, Dancing Script, Great Vibes, Sacramento, Parisienne and Allura. Without tracking, all the letters touched. With `0.12em`, there were gaps between them in all six fonts
6. "The Arabic script is cursive, even in its printed form" - The Unicode Standard, Version 18.0, Chapter 9: West Asia-I, Arabic [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
7. "Ruq’ah is still commonly used in the region of the fertile crescent as the preferred hand for everyday use" - Arabic & Persian Layout Requirements, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
8. "A major typeface, which provides calligraphic styles for Chinese text. It shows notable handwriting features. Kai is commonly used in official documents and textbooks" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 2.1.5 Generic font families: generic(kai) [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#valdef-font-family-generic-kai)
9. The file gives the category as `HANDWRITING`, and the subsets as `cyrillic`, `cyrillic-ext`, `latin`, `latin-ext`, `menu` and `vietnamese` - METADATA.pb for Pacifico, Google Fonts [https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/METADATA.pb](https://raw.githubusercontent.com/google/fonts/main/ofl/pacifico/METADATA.pb)
10. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 5.2 Matching font styles [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-style-matching](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-style-matching)
11. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: one line with "Welcome", مرحبا and नमस्ते, set in Pacifico from Google Fonts, with only Pacifico in the list of fonts. Seven other handwriting fonts from Google Fonts had no shapes for the two words either: Allura, Caveat, Dancing Script, Great Vibes, Kaushan Script, Parisienne and Sacramento
