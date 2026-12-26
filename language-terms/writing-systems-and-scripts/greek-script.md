---
term: Greek script
slug: greek-script
aliases:
  - greek
  - greek alphabet
keywords:
  - greek
  - greek alphabet
level: foundational
depth: core
summary: The Greek script is used to write the Greek language.
related:
  - alphabet
  - latin-script
  - cyrillic
  - diacritic
  - font-coverage
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Standard Scripts (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/standard
    type: code
  - title: Noto Sans (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans
    type: design-tool
  - title: Unicode Greek and Coptic code chart (U+0370)
    url: https://www.unicode.org/charts/PDF/U0370.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Greek script

## Definition

The Greek [script](script.md) is used to write the Greek language. It is an [alphabet](alphabet.md) with separate letters for consonants and vowels, and it strongly influenced the development of the [Latin](latin-script.md) and [Cyrillic](cyrillic.md) scripts.<sup>1</sup>

For example, άσπρος ("white") shows the two forms of lowercase sigma, σ in the middle of the word and ς at its end, above the accented vowel ά.

{% hint style="info" %}
This glossary doesn't cover every Greek script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Greek script profile

These properties of the Greek script apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Greek script                                                                                                                                                    |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | Ελληνικό αλφάβητο                                                                                                                                               |
| Languages                            | Greek                                                                                                                                                           |
| Letter case                          | Bicameral (uppercase and lowercase)<sup>2</sup>                                                                                                                 |
| [Marks](mark.md)                     | Modern Greek uses two diacritics, the tonos (stress accent) and the dialytika (diaeresis); classical (polytonic) spelling adds more accents and breathing marks |
| Numerals                             | Common ASCII digits (Greek also has a traditional system that uses letters as numbers)                                                                          |
| Script type                          | [Alphabet](alphabet.md)                                                                                                                                         |
| [Symbols](symbol.md)                 | Separate letters for consonants and vowels, in uppercase and lowercase                                                                                          |

### Greek script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Greek script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Greek script                                                                                                                                                                                                                                                      | Design systems                                                                                                                                                                                                                                |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                         | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup>                        |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                                          | A standard left-to-right script, with no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping<sup>4</sup>. See the OpenType and Text shaping rows below                                          |
| [Diacritics](diacritic.md)                                                                    | Modern (monotonic) Greek marks the stressed vowel with the tonos, and classical (polytonic) spelling uses several marks;<sup>5</sup> monotonic Greek also uses the dialytika, which shows that two adjacent vowel letters are read separately rather than as a digraph<sup>6</sup>    | Cover the accented vowels, not just the bare letters; [uppercasing](../../programming-terms/internationalization-and-localization/case-mapping.md) drops most accents, so drop nothing by hand and let locale-aware case mapping decide, or the text is misspelled                                                             |
| Final sigma                                                                                   | The lowercase sigma is written ς at the end of a word and σ elsewhere<sup>7</sup>                                                                                                                                                                                                     | A spelling rule, not a style choice: lowercasing Σ must choose ς at a word's end, so use locale-aware case mapping (for example [ICU](../../programming-terms/internationalization-and-localization/icu.md)), not a naive per-character lower |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                        |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md) or localized forms; no mandatory shaping features                                     | Confirm the font includes any features your languages rely on (accent composition, localized forms), but no special shaping is required. See the Text shaping row below                                                                       |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>8</sup>                                                                                                                                                                                                                                         | Left-aligned text as the default                                                                                                                                                                                                              |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                                | Any tool renders the script correctly as long as the font is present                                                                                                                                                                          |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Greek and Coptic, [U+0370 to U+03FF](https://www.unicode.org/charts/PDF/U0370.pdf) (plus Greek Extended, U+1F00 to U+1FFF, for polytonic spelling)                                                                                                                                    | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, including Greek Extended if you set polytonic text                                                                          |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships both cases AND the accented vowels (with the tonos), not just the bare letters. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Do not treat Greek letters as Latin lookalikes:** Α (Greek alpha) and A (Latin A) are different [characters](../../programming-terms/text-in-software/character.md) with different [code points](../../programming-terms/text-in-software/code-point.md), even when they share a shape. Matching, sorting, or de-duplicating on the shape breaks, and mixing the two invites spoofed text, so validate and compare by script, not by appearance.
* **Mind case and the final sigma when you transform text:** uppercasing Greek drops most accents and turns ς into Σ, and lowercasing Σ should choose ς at the end of a word. Use locale-aware case mapping from a library such as [ICU](../../programming-terms/internationalization-and-localization/icu.md), not a naive per-character upper or lower, and pull the conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a language or a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Ascender](../../design-terms/typography/ascender.md) · [Autonym](../linguistics/autonym.md) · [Bidirectional text](bidirectional-text.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Cyrillic script](cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Diacritic](diacritic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Hebrew script](hebrew-script.md) · [ICU](../../programming-terms/internationalization-and-localization/icu.md) · [Kerning](../../design-terms/typography/kerning.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans)
* Foundations: [Unicode Greek and Coptic code chart (U+0370)](https://www.unicode.org/charts/PDF/U0370.pdf)

### Sources

1. The Greek script is used for writing the Greek language. The Greek script had a strong influence on the development of the Latin, Cyrillic, and Coptic scripts - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. Greek letters come in uppercase and lowercase pairs - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Greek is one of the standard (non-complex) scripts, which do not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
5. Stressed syllables carry a tonos diacritic ... In polytonic Greek, stressed syllables are identified using one of 3 diacritics: oxia (called tonos in monotonic Greek), varia, or perispomeni - Greek (r12a script notes) [https://r12a.github.io/scripts/grek/el.html](https://r12a.github.io/scripts/grek/el.html)
6. Monotonic Greek on occasion uses a dialytika diacritic to indicate that two adjacent vowel letters don't form a digraph - Greek (r12a script notes) [https://r12a.github.io/scripts/grek/el.html](https://r12a.github.io/scripts/grek/el.html)
7. they represent different forms taken on by the character when it appears in the final position of a word. Examples include U+03C2 ς GREEK SMALL LETTER FINAL SIGMA used in a final position ... when performing lowercasing, the final form needs to be generated based on the context - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
8. The Greek script is written in linear sequence from left to right - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
