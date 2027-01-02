---
term: Font
slug: font
aliases:
  - font file
keywords:
  - font file
level: foundational
depth: deep
summary: A font is a file that holds the shapes software uses to show text.
related:
  - typeface
  - glyph
  - font-coverage
  - fallback-font
  - font-weight
  - variable-font
child_of: typeface
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: '@font-face (MDN)'
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face
    type: code
  - title: Explore text properties (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: Glossary (Monotype)
    url: https://support.monotype.com/en/articles/8949273-glossary
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Font

## Definition

A font is a file that holds the shapes software uses to show text.<sup>1</sup>

A font carries the design of a [typeface](typeface.md), and each shape in the font is called a [glyph](glyph.md). For example, Noto Sans Bold is a font. Its glyphs are the bold shapes of the typeface [Noto Sans](noto-fonts.md). The regular shapes are in another font, Noto Sans Regular.<sup>2</sup>

A font is not the same thing as a typeface. The typeface is the design of each glyph which provides the visual identity to written content in a [design system](../../design-terms/design-system.md). The font is the file that delivers the typeface to a screen or a printer.<sup>3</sup> The two are easy to mix up, because tools often say "font" for both.

Fonts are usually organized into families of files, where each file holds one [font weight](font-weight.md) (like regular or bold) in one style (like upright or italic).<sup>4</sup> This is important to remember in design systems because each font file has to be loaded by the product and they are often licensed and priced independently. A [variable font](variable-font.md) is an exception, a single file that can hold a range of weights. Its italic, if it has one, can be in a second file. A font licence is permission to use specific font files under specific conditions, so licences are written about fonts, not typefaces.<sup>5</sup> The most common format for font files is called [OpenType](opentype.md).

A font has glyphs for some [characters](../text-in-software/character.md) and not for others. A character is one unit of text, such as a letter or a [digit](../../language-terms/writing-systems-and-scripts/digit.md). The set of characters a font has glyphs for is called its [font coverage](font-coverage.md). When the text needs a character the font has no glyph for, software looks for one in another font, called a [fallback font](fallback-font.md). If no font has one, software usually shows an empty box called [tofu](tofu.md).

<figure><img src="../../.gitbook/assets/tofu-selam.png" alt="The Amharic word ሰላም shown twice: correctly on the left, and as three empty rectangles on the right."><figcaption><p>Left: the Amharic word ሰላም in Kefa, a font that has Ethiopic shapes. Right: the same three characters in Arial, a font that has none, with no other font to use, so each one appears as an empty box, which is called tofu.</p></figcaption></figure>

Fun fact: a single font can hold at most 65,535 shapes,<sup>6</sup> and [Unicode](../text-in-software/unicode.md), the standard list of the world's characters, lists 172,808 characters as of version 18.0.<sup>7</sup> So no single font has a separate shape for every character, and a product in many [languages](../../language-terms/linguistics/language.md) may need several fonts.

### Why it matters in design systems

If we zoom out to look at a design system, a font is part of the code that shows your text, and is related to [typography](../../terms/typography.md) and to the languages you support. It matters because software can only show text with the fonts that it has. So your team has to decide which font files the product loads: which weights, which styles, and for which [scripts](../../language-terms/writing-systems-and-scripts/script.md). Then people see your words in the shapes that your team chose.

Say your design uses Noto Sans in regular and bold. The designer lists the two fonts, and a developer loads both files. Then the product adds [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md). Noto Sans has no Arabic letters,<sup>2</sup> so the designer chooses Noto Sans Arabic, in the same two weights. Now the list has four files, and one more weight can mean two more. People download the files that their page uses, so more weights can make a page slower to load. So before adding a weight, the designer asks whether one on the list can do the job.

The person who gets the new files reads their licence: does it allow use in your design tool, and on your website or in your app?<sup>8</sup> Many free fonts have the SIL Open Font License, and the page on [SIL fonts](sil.md) has a table for it.

It's important to remember that each language has different requirements for the [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../../language-terms/writing-systems-and-scripts/mark.md) its [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) needs, even when two languages share the same script! Vietnamese and English both use the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), but Vietnamese also needs [tone marks](../../language-terms/writing-systems-and-scripts/tone-mark.md) placed on top of other marks, as in ễ.<sup>9</sup>

So it's important to check that the font you are using supports all the languages required by your system, and you define fallback fonts as needed.

### Common mistake

**Leaving out the bold or italic file.** When a design asks for a bold or an italic that the product never loaded, the browser often fakes it. It thickens the regular shapes, which is called [faux bold](faux-bold.md),<sup>10</sup> or slants them, which is called [faux italic](faux-italic.md).<sup>11</sup> The fake usually does not look as good as the real font,<sup>12</sup> and in some scripts it can make the text harder to read.<sup>13</sup> So a developer loads a font for every weight and style that the design uses, or a variable font that holds them. Where a script has no italic, the team chooses another way to show [emphasis](../../design-terms/design-tokens/emphasis.md).

### In practice

* **Write down the files, not only the name.** The name of a typeface in a [token](../../design-terms/design-token.md) or a [brand](../../design-terms/design-tokens/brand.md) guide does not say which files ship. List each font file your product loads: which weight, which style, which scripts.
* **Choose a font for every script you ship.** If you do not choose, the device chooses for you. On a website, a developer puts the fonts in order in the [CSS](../css.md), the code that styles web pages. Japanese, Korean, Simplified Chinese and Traditional Chinese each need their own list of fonts, because their readers can expect different shapes for the same character.
* **Do not take Figma's font menu for the list of your product.** Figma, a design tool, comes with many fonts, such as those from Google Fonts, but the product loads only the files that a developer adds. Any other font has to be installed on each designer's computer, which does not work with ChromeOS or Linux, or uploaded to Figma. For the installed fonts, people who use Figma in a browser also need Figma's font installer.<sup>14</sup> Until then, a Figma file that uses the font shows a missing font icon in the left sidebar.<sup>15</sup>
* **Test real words with someone who reads the language.** A font can have a glyph for every character of a word, and the word can still look wrong. Many scripts also need instructions inside the font, which tell software how to combine or stack the glyphs, and a font can lack them.<sup>16</sup> Following these instructions is called [text shaping](../text-shaping-and-layout/text-shaping.md), and only a reader of the language can tell you whether it came out right.

***

## References

**Parent:** [Typeface](typeface.md)

**Also called:**

* Font file: a longer name that makes clear you mean the file and not the design, as in [Monotype's glossary](https://support.monotype.com/en/articles/8949273-glossary)

### Related terms and mentions

<details>

<summary>To choose fonts for all of your languages: what does each language need? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used for Arabic, Urdu and other languages. Many fonts for English have no letters of it, so the product often loads another font
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. A font can have 0 to 9 and not ० to ९, and then those come from another font
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it for each language, and with the text that people type in, such as names
* [Language](../../language-terms/linguistics/language.md): two languages can share a script and need different symbols. A font made for Arabic may not have every letter that Urdu needs
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the script of English, Vietnamese and many other languages. A font made for English may not have the marks that Vietnamese needs
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. A font may hold one script or several, so list the scripts you need before you choose fonts
* [Typeface](typeface.md): the design that a font carries. One drawn for Latin may have nothing for Thai, so choose a typeface for each script
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. With every symbol in the font, Vietnamese may still need a larger line height than French

</details>

<details>

<summary>To find a font for a new script: where do you look? (2)</summary>

* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Look here when your main font has no shapes for a script
* [SIL fonts](sil.md): free fonts from SIL Global. Look here when a language needs symbols that most fonts leave out

</details>

<details>

<summary>To find out why text looks wrong: is it the font? (7)</summary>

* [Fallback font](fallback-font.md): the font software uses when the main one is not available or has no shape for a character. If one word looks heavier or larger, it may be in this font
* [Faux bold](faux-bold.md): bold that software imitates when it has no bold font. Check whether the bold file was loaded
* [Faux italic](faux-italic.md): italic that software imitates by slanting the regular shapes, when it has no italic font. Fonts for Japanese almost never have one
* [Reordering](../text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. With most fonts, the software does this, so a new font does not fix a wrong order
* [Shaping engine](../text-shaping-and-layout/shaping-engine.md): the software that follows the instructions in a font. Different tools can use different ones, so the same font can look right in one tool and wrong in another
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. When no shape is missing and the word still looks wrong, look here
* [Tofu](tofu.md): the empty box people see when no available font has a shape for a character. Find out which script it belongs to, and add a font for that script

</details>

<details>

<summary>To look inside a font file: does it have what your text needs? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The font has a list that says which shape to start with for each character it covers
* [Glyph](glyph.md): one of the shapes in the file. A letter can need several of them, as in Arabic, where its shape depends on the letters beside it
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A font can have shapes for all the base letters of a language and none for its marks
* [OpenType](opentype.md): the most widely used format for font files. The format does not tell you which scripts the font has shapes for
* [OpenType features](opentype-features.md): named instructions in a font file, such as the one for digits that line up in a column. Not every font has every feature, so check before you design with one
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Together, your fonts need a shape for every symbol that your languages use
* [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md): a mark that shows the tone of a syllable. In Vietnamese it can sit on top of another mark, so check that the two do not overlap
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It has more characters than one font can hold shapes for, so you may need several fonts

</details>

<details>

<summary>To plan your font files: which ones does the product have to load? (6)</summary>

* [CSS](../css.md): the code that styles web pages. It holds the list of fonts for each language, and the browser usually takes the first one that has a shape for the character
* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. Without a bold or an italic file, a browser fakes it, so decide for each script what shows it
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file, so that a page can appear sooner. The copy can lack shapes that the full font has, so test it with real text
* [Font weight](font-weight.md): how thick the strokes are. Each weight is usually a file of its own, so every weight in the design can be one more file to load
* [Typography](../../terms/typography.md): the work of deciding how written text looks. Every weight and style that the design uses can add a font file, so decide on a few
* [Variable font](variable-font.md): one file that holds a range of styles, such as weights. It can take the place of several files, but it is larger than one ordinary font file

</details>

<details>

<summary>To write down which fonts you use: where does it go, and what does a name leave out? (4)</summary>

* [Brand](../../design-terms/design-tokens/brand.md): its guide names a typeface, and not the files. Write down which weights, styles and scripts the product loads
* [Design system](../../design-terms/design-system.md): names the typeface, and also has to say which weights, styles and files the product needs
* [Design token](../../design-terms/design-token.md): a design decision with a name. It can hold the name of a font family, and software then has to find a font file that matches the name
* [Theme](../../design-terms/theme.md): can give one token another typeface for each language. The product then needs the font files of each typeface

</details>

<details>

<summary>To replace a font: what else in the design can change? (4)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. Each font has numbers of its own, so a centred label may move
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. Most kerning is stored in the font, so the gaps can change although nobody touched a setting
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. The old value may be too tight for a font with taller shapes, or with marks that reach further
* [x-height](../../design-terms/typography/x-height.md): the height of the short lowercase letters. The new font can look bigger or smaller at the same font size

</details>

<details>

<summary>Backlinks: 133 pages that link to Font</summary>

**Font terms (18):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Faux italic](faux-italic.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [GPOS](gpos.md) · [GSUB](gsub.md) · [Ligature](ligature.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (47):** [Abjad](../../language-terms/writing-systems-and-scripts/abjad.md) · [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Conjunct](../../language-terms/writing-systems-and-scripts/conjunct.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Featural script](../../language-terms/writing-systems-and-scripts/featural-alphabet.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md) · [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Reph](../../language-terms/writing-systems-and-scripts/reph.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Virama](../../language-terms/writing-systems-and-scripts/virama.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md)

**Language & linguistic terms (14):** [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [SILICON](../../language-terms/linguistics/silicon.md) · [UNESCO Atlas of the World's Languages in Danger](../../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md)

**Typography (19):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Kerning](../../design-terms/typography/kerning.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (3):** [Composite token](../../design-terms/design-tokens/composite-token.md) · [Option token](../../design-terms/design-tokens/option-token.md) · [Token type](../../design-terms/design-tokens/token-type.md)

**Design systems (4):** [Component anatomy](../../design-terms/design-systems/component-anatomy.md) · [Design element](../../design-terms/design-systems/design-element.md) · [Handoff](../../design-terms/design-systems/handoff.md) · [Text style](../../design-terms/design-systems/text-style.md)

**Programming Terms (1):** [CSS](../css.md)

**Internationalization & localization terms (8):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [CLDR](../internationalization-and-localization/cldr.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Language tag](../internationalization-and-localization/language-tag.md) · [Locale](../internationalization-and-localization/locale.md) · [Pseudolocalization](../internationalization-and-localization/pseudolocalization.md) · [Text expansion](../internationalization-and-localization/text-expansion.md)

**Text shaping & layout terms (4):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md) · [Reordering](../text-shaping-and-layout/reordering.md) · [Shaping engine](../text-shaping-and-layout/shaping-engine.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (13):** [Character](../text-in-software/character.md) · [Character encoding](../text-in-software/character-encoding.md) · [Code point](../text-in-software/code-point.md) · [Code unit](../text-in-software/code-unit.md) · [Combining mark](../text-in-software/combining-mark.md) · [Enclosing mark](../text-in-software/enclosing-mark.md) · [Full-width](../text-in-software/full-width.md) · [Grapheme](../text-in-software/grapheme.md) · [Plane / Basic Multilingual Plane](../text-in-software/plane-bmp.md) · [Spacing combining mark](../text-in-software/spacing-combining-mark.md) · [Surrogate pair](../text-in-software/surrogate-pair.md) · [Unicode](../text-in-software/unicode.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (2):** [Reference sources](../../terms/reference-sources.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [@font-face (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Glossary (Monotype)](https://support.monotype.com/en/articles/8949273-glossary)

## Cited sources

1. "A font provides a resource containing the visual representation of characters" - CSS Fonts Module Level 3, W3C Recommendation: 1. Introduction [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
2. Our own check, December 2026: the files NotoSans-Regular.ttf and NotoSans-Bold.ttf, version 2.015, both have the family name "Noto Sans", and their full names are "Noto Sans Regular" and "Noto Sans Bold". Neither has a glyph from U+0620 to U+064A, the basic Arabic letters and marks [https://fonts.google.com/noto/specimen/Noto+Sans](https://fonts.google.com/noto/specimen/Noto+Sans)
3. "font refers to the physical embodiment (whether it’s a case of metal pieces or a computer file) while typeface refers to the design (the way it looks)" - Glossary: Font, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
4. "A font resource without variation-related tables provides data for a single font face" - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
5. "A font license (also known as EULA or end-user license agreement) is a legally binding document authorizing you to use font software under pre-defined conditions" - Glossary: Font license, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
6. "uint16 numGlyphs The number of glyphs in the font" - maxp: Maximum Profile, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/maxp](https://learn.microsoft.com/en-us/typography/opentype/spec/maxp) (a uint16 is a 16-bit number, and the largest 16-bit number is 65,535)
7. "Unicode 18.0 adds 13,007 characters, for a total of 172,808 characters" - Unicode 18.0.0, The Unicode Consortium [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
8. "A production font is a font that is utilized for a purpose described by a license that you hold for the font. For example, this could be a font that is utilized under a desktop license, on a web page, or within a software application" - Glossary: Production font, Monotype [https://support.monotype.com/en/articles/8949273-glossary](https://support.monotype.com/en/articles/8949273-glossary)
9. "A mark-to-mark attachment positions one mark relative to another, as when positioning tone marks with respect to vowel diacritical marks in Vietnamese" - GPOS: Glyph Positioning Table, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/gpos](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos)
10. "bold faces are often synthesized by user agents for faces that lack actual bold faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
11. "If no italic or oblique face is available, oblique faces can be synthesized by rendering non-obliqued faces with an artificial obliquing operation" - CSS Fonts Module Level 3, W3C Recommendation: 3.4. Font style: the font-style property [https://www.w3.org/TR/css-fonts-3/#font-style-prop](https://www.w3.org/TR/css-fonts-3/#font-style-prop)
12. "Synthesis is a fallback strategy because the end result, while perhaps better than nothing at all, does not meet the level of quality of a face designed for the purpose" - CSS Fonts Module Level 4, W3C Working Draft, 2.8 Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
13. "Fonts used for Chinese, Japanese, Korean and other logographic scripts tend not to include these variants and synthesizing them might impede the legibility or change the meaning of the text" - font-synthesis, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)
14. "By default, Figma includes Google fonts and Apple fonts in files. You can access additional fonts by installing them on your computer" "Uploading a font to your account makes them available in any file you view or edit" "If you access Figma via your web browser, you must install the Figma font installer" "Figma does not support additional fonts for computers running ChromeOS or Linux" - Add a font to Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956894-Add-a-font-to-Figma](https://help.figma.com/hc/en-us/articles/360039956894-Add-a-font-to-Figma)
15. "A missing font icon appears in the left sidebar of a Figma Design file if you don’t have access to a font being used" - Missing font alert in Figma Design, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956994-Missing-font-alert-in-Figma-Design](https://help.figma.com/hc/en-us/articles/360039956994-Missing-font-alert-in-Figma-Design)
16. "Some legacy fonts may include a given character in the character map but lack the shaping information" - CSS Fonts Module Level 3, W3C Recommendation: 5.2. Matching font styles [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
