---
term: Noto fonts
slug: noto-fonts
aliases:
  - Google Noto
  - Noto
keywords:
  - Google Noto
  - Noto
level: intermediate
depth: core
summary: >-
  The Noto fonts are a collection of free fonts, directed by Google, that aims
  to provide a font for every script in Unicode.
related:
  - tofu
  - font
  - font-coverage
  - fallback-font
  - font-subsetting
  - unicode
child_of: font
status: voice-passed
updated: 2026-12-29
contributors:
  - sam-gordashko
further_reading:
  - title: SIL Open Font License
    url: https://openfontlicense.org/
    type: code
  - title: Noto Fonts (project site)
    url: https://notofonts.github.io/
    type: authority
license: CC-BY-4.0
tags:
  - reference-sources
---

# Noto fonts

## Definition

The Noto fonts are a collection of free [fonts](font.md), directed by Google, that aims to provide a font for every script in Unicode.<sup>1</sup> <sup>2</sup>

A font is the file that holds the shapes software uses to show text.

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) and rules used to write one or more [languages](../../language-terms/linguistics/language.md), such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) or [Ethiopic](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). [Unicode](../text-in-software/unicode.md) is the standard that aims to give every [character](../text-in-software/character.md) in every script its own number. Each font has [glyphs](glyph.md) for some of those characters.

### Why it matters in design systems

You have probably seen a row of empty boxes where words should be. Each box appears when no available font has a glyph for a character. The boxes are nicknamed [tofu](tofu.md), and the Noto project says its name is short for "no tofu".<sup>3</sup>

So Noto is a natural place to look when a product has to show a script that its [brand](../../design-terms/design-tokens/brand.md) font does not cover.

The counts in the table are the project's own, read in December 2026.

| Question                | Answer                                                                                                                                                                                           |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| What is in it?          | Fonts in several [weights](font-weight.md) and widths (some families may have only one), in styles with and without the small finishing strokes called serifs, and in other styles.<sup>4</sup>                                                      |
| How much does it cover? | More than 1,000 languages and over 150 [scripts](../../language-terms/writing-systems-and-scripts/script.md), which the project calls writing systems.<sup>5</sup>                                                                                                                              |
| Who makes it?           | Type designers and font companies, working with Google. Google sets the direction and makes the final design decisions.<sup>6</sup>                                                                                                                      |
| What is the licence?    | The SIL Open Font License, version 1.1.<sup>7</sup> It lets you use, change and share the fonts, and include them inside a product you sell, as long as the copyright notice and the licence go with them. The fonts may not be sold on their own.<sup>8</sup> |
| Is it one font file?    | No. There are more glyphs in Noto than one font can hold, so it is split into many families, such as Noto Sans Ethiopic for Ethiopic and Noto Sans Devanagari for Devanagari.<sup>9</sup>   |

That last row shapes how Noto is used. You do not add "Noto" to a product. You add the families for the scripts you support, and you list them in order after your main font, as [fallback fonts](fallback-font.md). For example, `font-family: "Noto Sans", "Noto Sans Ethiopic", "Noto Sans Devanagari", sans-serif`. With that list, and with the fonts loaded, the Amharic word ሰላም ("selam", "peace") and the Hindi word हिन्दी ("Hindi") are each shown in a Noto font, and not in whatever font the device happens to have. Figma, a design tool, also shows a character in a Noto font when the font in the design does not have it.<sup>10</sup>

Noto has limits, and three of them matter when you choose it.

**Covering a script is not the same as being the typeface its readers prefer.** A [typeface](typeface.md) is the design of a script's symbols and [marks](../../language-terms/writing-systems-and-scripts/mark.md), and many scripts have long traditions with several styles of their own. Noto is designed to look consistent across scripts.<sup>11</sup> Readers of each living language review the designs,<sup>12</sup> and Google makes the final decisions. A community may read more comfortably in a typeface made by its own designers, or may expect a style Noto does not offer. Ask people who read the script before you settle on it.

**The goal is not finished.** The project intends to support every script in Unicode, and that takes time.<sup>13</sup> Unicode keeps growing, and version 18.0 alone added three scripts,<sup>14</sup> so a newly added script may not have a Noto family yet. Check that the family for your script exists and has glyphs for the characters your languages need, which is its [font coverage](font-coverage.md).

**Having every character is not the same as showing the text correctly.** Many scripts need their glyphs connected, stacked or moved, and that depends on instructions inside the font<sup>15</sup> and on the software following them.<sup>16</sup> The project keeps a public list of reported problems in its fonts.<sup>17</sup> Test a real word in each script you ship, and have someone who reads it check the result.

Because the collection is large, load only the families you need. If a family is cut down further to make its file smaller, which is called [font subsetting](font-subsetting.md), check that the cut did not remove characters your readers will type.

***

## References

**Parent:** [Font](font.md)

### Related terms and mentions

<details>

<summary>To choose the families you need: which scripts do you have to show? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has a family of its own, Noto Sans Arabic, so adding "Noto Sans" alone does not give you Arabic
* [Brand](../../design-terms/design-tokens/brand.md): a brand's font may not cover every script. Noto can fill the gap, and the two have to look good in one line
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): has its own family, Noto Sans Devanagari, for languages such as Hindi
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): has its own family, Noto Sans Ethiopic, for languages such as Amharic
* [Language](../../language-terms/linguistics/language.md): Noto covers more than 1,000 languages. Look for the family by the script your language is written in
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Noto is split into families by script, so list your scripts first
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. A family for your script can still lack a character that your language needs, so check

</details>

<details>

<summary>To add Noto to a product: what do you set up? (4)</summary>

* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. List the Noto families as fallbacks, after your main font
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. Load only the families you need before you cut one down, and check that the copy covers the characters people type
* [Font weight](font-weight.md): how thick the strokes are. Some Noto families may have only one weight, so check each family for the weights your styles use
* [Tofu](tofu.md): the empty box people see when no available font has a shape for a character. Add the Noto family for the script that the boxes belong to

</details>

<details>

<summary>To check whether Noto is right for your readers: what can it not promise? (8)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. A newly added one may not be in Noto yet, so check the ones your languages need
* [Font coverage](font-coverage.md): the characters a font has shapes for. Check it in the family you add, because the collection is not finished
* [Glyph](glyph.md): the shape a font holds for a character. A font can have them all, and a word can still look wrong, so test real words
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. Look at where the marks sit in a real word, with somebody who reads the script
* [SIL fonts](sil.md): free fonts from SIL Global, under the same licence. They are made around the needs of particular communities, so compare them for your language
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. A community may expect a form that Noto does not show
* [Typeface](typeface.md): the design that a font carries. Noto aims to look consistent across scripts, and readers may prefer one made by their own designers
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It keeps growing, so a new script can be in it before Noto has a font

</details>

<details>

<summary>Backlinks: 41 pages that link to Noto fonts</summary>

**Font terms (9):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [GSUB](gsub.md) · [SIL fonts](sil.md) · [Tofu](tofu.md) · [Typeface](typeface.md)

**Writing systems & script terms (25):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Typography (2):** [Figure styles](../../design-terms/typography/figure-styles.md) · [Line height](../../design-terms/typography/line-height.md)

**Text shaping & layout terms (1):** [Shaping engine](../text-shaping-and-layout/shaping-engine.md)

**Text encoding & character terms (3):** [Combining mark](../text-in-software/combining-mark.md) · [Plane / Basic Multilingual Plane](../text-in-software/plane-bmp.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Code & specs: [SIL Open Font License](https://openfontlicense.org/)
* Foundations: [Noto Fonts (project site)](https://notofonts.github.io/)

## Cited sources

1. "We do intend to support all scripts encoded by Unicode" "Google provides the direction, planning, and final aesthetic decisions" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
2. "Noto is a collection of high-quality fonts for all modern and ancient languages" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
3. "The name is also short for “no tofu,” as the project aims to eliminate the tofu-like blank rectangles that appear when no font is available for your text" - Homepage, Noto fonts documentation (the Noto project) [https://notofonts.github.io/noto-docs/website/homepage/](https://notofonts.github.io/noto-docs/website/homepage/)
4. "Noto is a collection of high-quality fonts with multiple weights and widths in sans, serif, mono, and other styles" - Noto dashboard, Noto Fonts project site [https://notofonts.github.io/](https://notofonts.github.io/)
5. "in more than 1,000 languages and over 150 writing systems" - Noto dashboard, Noto Fonts project site [https://notofonts.github.io/](https://notofonts.github.io/)
6. "We work together with font foundries, design houses, and talented designers" "Google provides the direction, planning, and final aesthetic decisions" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
7. "This Font Software is licensed under the SIL Open Font License, Version 1.1" - fonts/LICENSE, notofonts.github.io repository [https://github.com/notofonts/notofonts.github.io/blob/main/fonts/LICENSE](https://github.com/notofonts/notofonts.github.io/blob/main/fonts/LICENSE)
8. "The OFL allows the licensed fonts to be used, studied, modified and redistributed freely as long as they are not sold by themselves. The fonts, including any derivative works, can be bundled, embedded, redistributed and/or sold with any software" "provided that each copy contains the above copyright notice and this license" - SIL Open Font License, official text, Preamble and Permission & Conditions [https://openfontlicense.org/open-font-license-official-text/](https://openfontlicense.org/open-font-license-official-text/)
9. "A single file is not possible, because there are many more glyphs in Noto than can fit into a single font" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
10. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
11. "Noto provides pan-language harmony, yet maintains authenticity" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
12. "We then work with reviewers who are native readers of the languages" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
13. "That takes time and the ordering is based on a complex changing mix of factors" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
14. "The new additions include three new scripts" - Unicode 18.0.0, The Unicode Consortium [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
15. "many other features are used to activate capabilities that are required for correct display of text; for example, required ligatures for Arabic script, or positioning of mark glyphs" - OpenType specification overview (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/overview](https://learn.microsoft.com/en-us/typography/opentype/spec/overview)
16. "In all cases, the text-processing client is responsible for applying, combining, and arbitrating among features and rendering the result" - Registered features, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags](https://learn.microsoft.com/en-us/typography/opentype/spec/featuretags)
17. "See the reported issues in Noto fonts and report new issues" - Noto dashboard, Noto Fonts project site [https://notofonts.github.io/](https://notofonts.github.io/)
