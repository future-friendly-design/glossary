---
term: Cyrillic script
slug: cyrillic
aliases:
  - Cyrillic script
keywords:
  - Cyrillic script
level: foundational
depth: core
summary: >-
  Cyrillic is a script used to write Russian, Bulgarian, Serbian, and many other
  languages of Eastern Europe, the Caucasus, and northern and central Asia.
related:
  - alphabet
  - latin-script
  - greek-script
  - font-coverage
  - opentype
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
  - title: Unicode Cyrillic code chart (U+0400)
    url: https://www.unicode.org/charts/PDF/U0400.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Cyrillic script

## Definition

Cyrillic is a [script](script.md) used to write Russian, Bulgarian, Serbian, and many other languages of Eastern Europe, the Caucasus, and northern and central Asia.<sup>1</sup> It is an [alphabet](alphabet.md) with separate letters for consonants and vowels, derived from the [Greek](greek-script.md) script. <sup>2</sup>

For example, the Russian word мир ("world") is written with Cyrillic letters, each one standing for a sound.

The term "Cyrillic" honours the Byzantine brothers Cyril and Methodius,<sup>3</sup> though the details of its early history have been lost.<sup>4</sup>

{% hint style="info" %}
This glossary doesn't cover every Cyrillic property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Cyrillic profile

These properties of Cyrillic apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Cyrillic                                                                                                                  |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | Кириллица                                                                                                                 |
| Languages                            | Russian, Ukrainian, Bulgarian, Serbian, Mongolian, and many others                                                        |
| Letter case                          | Bicameral (uppercase and lowercase)<sup>5</sup>                                                                           |
| [Marks](mark.md)                     | No combining vowel or [tone marks](tone-mark.md); an optional stress [accent](diacritic.md) (acute) appears mainly in dictionaries and learning materials |
| Numerals                             | Common ASCII digits (an archaic Cyrillic numeral system also exists)                                                      |
| Script type                          | [Alphabet](alphabet.md)                                                                                                   |
| [Symbols](symbol.md)                 | Separate letters for consonants and vowels, in uppercase and lowercase                                                    |

### Cyrillic rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Cyrillic, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Cyrillic                                                                                                                                                                                                                                                  | Design systems                                                                                                                                                                                                         |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                             | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>6</sup> |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                              | A standard left-to-right script, with no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping<sup>7</sup>. See the OpenType and Text shaping rows below                   |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                 |
| Localized forms                                                                               | Some letters take language-specific shapes,<sup>8</sup> which the [OpenType](../../programming-terms/fonts/opentype.md) localized-forms (`locl`) feature selects using the text's declared language<sup>9</sup>                                                           | "Supports Cyrillic" is not a single guarantee; declare each content language so Russian, Serbian, and Bulgarian get their own letterforms, or the text can read as foreign to a native reader                          |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and localized forms (see the Localized forms row above); no mandatory shaping features           | Confirm the font includes any features your languages rely on, but no special shaping is required. See the Text shaping row below                                                                                      |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>10</sup>                                                                                                                                                                                                                            | Left-aligned text as the default                                                                                                                                                                                       |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                    | Any tool renders the script correctly as long as the font is present                                                                                                                                                   |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Cyrillic, [U+0400 to U+04FF](https://www.unicode.org/charts/PDF/U0400.pdf) (plus Cyrillic Supplement and the Cyrillic Extended blocks)                                                                                                                                    | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, including the Supplement and Extended blocks                                                         |

### In practice

* **Cover the script before you commit a typeface:** confirm the font ships both cases AND the localized forms for the specific languages you support, since Russian, Serbian, and Bulgarian differ in both their letterforms and, for some languages, the specific letters they use. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Declare the language so the right letterforms appear:** the per-language shapes are selected from the text's language, so tag content with its language and use a font that carries the [OpenType](../../programming-terms/fonts/opentype.md) localized forms; do not assume one Cyrillic rendering fits Russian, Serbian, and Bulgarian alike. Pull the conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **Do not treat Cyrillic letters as Latin lookalikes:** а (Cyrillic) and a (Latin) are different [characters](../../programming-terms/text-in-software/character.md) with different [code points](../../programming-terms/text-in-software/code-point.md), even when they share a shape. Matching, sorting, or de-duplicating on the shape breaks, and mixing the two invites spoofed text, so validate and compare by script, not by appearance.
* **If a rule above is not documented, you may be the source:** the conventions for a language or a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Ascender](../../design-terms/typography/ascender.md) · [Autonym](../linguistics/autonym.md) · [Bidirectional text](bidirectional-text.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Diacritic](diacritic.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Greek script](greek-script.md) · [Hebrew script](hebrew-script.md) · [Kerning](../../design-terms/typography/kerning.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Legibility](../../design-terms/typography/legibility.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Mongolian script (traditional)](mongolian-script.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Tone mark](tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Writing system](writing-system.md) · [x-height](../../design-terms/typography/x-height.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans)
* Foundations: [Unicode Cyrillic code chart (U+0400)](https://www.unicode.org/charts/PDF/U0400.pdf)

### Sources

1. Cyrillic has traditionally been used for writing various Slavic languages, among which Russian is predominant ... In the nineteenth and early twentieth centuries, Cyrillic was extended to write the non-Slavic minority languages of Russia and neighboring countries ... These letters are used in alphabets for Turkic languages such as Azerbaijani, Bashkir, Kazakh, and Tatar; for Caucasian languages such as Abkhasian, Avar, and Chechen; and for Uralic languages such as Mari, Khanty, and Kildin Sami - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. The Cyrillic script is one of several scripts that were ultimately derived from the Greek script - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. The script is named in honor of the two Byzantine brothers, Saints Cyril and Methodius, who created the earlier Glagolitic alphabet. Modern scholars believe that Cyrillic was developed and formalized by early disciples of Cyril and Methodius - Cyrillic (r12a script notes) [https://r12a.github.io/scripts/cyrl/ru.html](https://r12a.github.io/scripts/cyrl/ru.html)
4. The details of the history of that development and of the relationship between early forms of writing systems for Slavic languages have been lost - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
5. Cyrillic letters have uppercase and lowercase pairs - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
6. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
7. Cyrillic is one of the standard (non-complex) scripts, which do not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
8. For example, several letters in the Bulgarian and Serbian alphabets have forms distinct from their Russian counterparts and from each other - Registered features, k-o (OpenType 1.9.1), Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl)
9. This feature enables localized forms of glyphs to be substituted for default forms ... Language tagging or similar metadata indicating the language of the text should be used to select the most appropriate language system table within the font's GPOS or GSUB table - Registered features, k-o (OpenType 1.9.1), Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#locl)
10. The Cyrillic script is written in linear sequence from left to right - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
