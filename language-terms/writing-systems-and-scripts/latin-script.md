---
term: Latin script
slug: latin-script
aliases:
  - Roman script
  - Roman alphabet
level: foundational
depth: core
summary: >-
  The Latin script is used to write a wide variety of languages all over the
  world.
related:
  - alphabet
  - cyrillic
  - greek-script
  - diacritic
  - orthography
  - complex-text-layout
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
  - title: Unicode Basic Latin code chart (U+0000)
    url: https://www.unicode.org/charts/PDF/U0000.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Latin script

## Definition

The Latin [script](script.md) is used to write a wide variety of languages all over the world.<sup>1</sup> It is an [alphabet](alphabet.md), with separate symbols for consonants and vowels, and its letters come in uppercase and lowercase pairs.<sup>2</sup>

For example, the Vietnamese phrase Tiếng Việt ("Vietnamese") extends the basic letters with stacked accent marks, one of countless ways [languages](../linguistics/language.md) adapt the script to their own sounds.

The Latin alphabet descends from the one the Etruscans adopted from a Western variant of the classical [Greek](greek-script.md) alphabet.<sup>3</sup>

{% hint style="info" %}
This glossary doesn't cover every Latin script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Latin script profile

These properties of the Latin script apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Latin script                                                                                                                         |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| [Autonym](../linguistics/autonym.md) | Latin                                                                                                                                |
| Languages                            | English, Spanish, French, Vietnamese, Turkish, Yoruba, and hundreds of others                                                        |
| Letter case                          | Bicameral: uppercase and lowercase pairs ([case conversion](../../programming-terms/internationalization-and-localization/case-mapping.md) is locale-sensitive, for example Turkish dotted and dotless i)             |
| [Marks](mark.md)                     | [Diacritics](diacritic.md) (acute, grave, circumflex, tilde, cedilla, and others), available both precomposed and as [combining marks](../../programming-terms/text-in-software/combining-mark.md) |
| Numerals                             | European digits 0 to 9 (shared "common" digits, not unique to the Latin script)                                                      |
| Script type                          | [Alphabet](alphabet.md)                                                                                                              |
| [Symbols](symbol.md)                 | Letters for consonants and vowels (the basic 26), extended per language with accented and additional letters                         |

### Latin script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Latin script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Latin script                                                                                                                                                                                                                                          | Design systems                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                             | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>4</sup>                                                                                                                                                         |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                              | A standard, non-complex script that needs no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual analysis to shape, so almost every font and tool handles it<sup>5</sup>. See the OpenType and Text shaping rows below                                                                                                                                                                                    |
| [Diacritics](diacritic.md)                                                                    | Accents and other marks extend the basic letters; they exist both as precomposed letters and as combining marks positioned on a base                                                                                                                                      | Only a small fraction of Latin-written languages use just the basic 26 letters,<sup>6</sup> so ship the accented and additional letters your languages need; the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) position combining marks at render time |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                         |
| Letter case                                                                                   | Letters come in uppercase and lowercase pairs, and case conversion follows rules that depend on the language, not just the letter                                                                                                                                         | Case conversion is locale-sensitive (for example Turkish dotted and dotless i), so use locale-aware case mapping, not a naive per-character upper or lower                                                                                                                                                                                                                     |
| [Ligature](../../programming-terms/fonts/ligature.md)                                         | Optional typographic ligatures such as fi and fl are an aesthetic choice, not a requirement of the script; the [OpenType](../../programming-terms/fonts/opentype.md) standard ligatures (`liga`) feature supplies them<sup>7</sup>                                        | A free styling choice: enable them for polish, but nothing breaks without them                                                                                                                                                                                                                                                                                                 |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional ligatures or localized forms; no mandatory shaping features                         | Confirm the font includes any features your languages rely on (accent composition, localized forms), but no special shaping is required. See the Text shaping row below                                                                                                                                                                                                        |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>8</sup>                                                                                                                                                                                                                             | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                               |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                    | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                                                                                                           |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Basic Latin, [U+0000 to U+007F](https://www.unicode.org/charts/PDF/U0000.pdf) (plus Latin-1 Supplement, Latin Extended-A and B, and more)                                                                                                                                 | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) across the blocks your languages need, not just Basic Latin                                                                                                                                                                                                                |

### In practice

* **Cover the languages, not just the alphabet:** confirm the font ships the accented and additional letters and combining [diacritics](diacritic.md) your languages need, not only the basic 26. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not "The quick brown fox":** type a word that stacks diacritics, such as Tiếng Việt, and a word that tests casing, such as Istanbul in Turkish, and confirm the marks position and the case converts correctly. Tool support varies, so test early.
* **Check the orthography, not just the script, before reusing symbols across languages:** two languages can share the Latin script and still differ in which letters they use and how they case them. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions, including casing rules, as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Abjad](abjad.md) · [Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Ascender](../../design-terms/typography/ascender.md) · [Autonym](../linguistics/autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Cyrillic script](cyrillic.md) · [Descender](../../design-terms/typography/descender.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Diacritic](diacritic.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Greek script](greek-script.md) · [Hanging baseline](hanging-baseline.md) · [Hebrew script](hebrew-script.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Kerning](../../design-terms/typography/kerning.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Left-to-right](left-to-right.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Line height](../../design-terms/typography/line-height.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Measure](../../design-terms/typography/measure.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Readability](../../design-terms/typography/readability.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Tone mark](tone-mark.md) · [Tracking](../../design-terms/typography/tracking.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [x-height](../../design-terms/typography/x-height.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans)
* Foundations: [Unicode Basic Latin code chart (U+0000)](https://www.unicode.org/charts/PDF/U0000.pdf)

### Sources

1. The Latin script is used to write a wide variety of languages all over the world - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. Latin letters come in uppercase and lowercase pairs - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. The Latin alphabet is derived from the alphabet used by the Etruscans, who had adopted a Western variant of the classical Greek alphabet - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
4. This annex describes specifications for the positioning of characters in text containing characters flowing from right to left, such as Arabic or Hebrew - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. In this document, "standard" refers to any non-complex script, that is, any script that does not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
6. Only a small fraction of the languages written with the Latin script can be written entirely with the basic set of 26 uppercase and 26 lowercase Latin letters - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
7. The Standard Ligatures (liga) feature replaces a sequence of glyphs with a single glyph which is preferred for typographic purposes; for example, the glyph for ffl replaces the sequence of glyphs f f l - Registered features, k-o (OpenType 1.9.1), Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko#liga](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#liga)
8. The Latin script is written in linear sequence from left to right - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
