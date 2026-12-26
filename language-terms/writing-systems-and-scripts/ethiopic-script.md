---
term: Ethiopic script
slug: ethiopic-script
aliases:
  - ethiopic
  - ethiopic script
  - geez
  - fidel
keywords:
  - ethiopic
  - ethiopic script
  - geez
  - fidel
level: intermediate
depth: core
summary: >-
  Ethiopic is a script used to write Amharic, Tigrinya, Tigre, and other
  languages of Ethiopia and Eritrea, including the classical language Ge'ez.
related:
  - abugida
  - syllabary
  - font-coverage
  - complex-text-layout
  - segmentation
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Ethiopic Layout Requirements (W3C)
    url: https://www.w3.org/TR/elreq/
    type: code
  - title: Noto Sans Ethiopic (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Ethiopic
    type: design-tool
  - title: Unicode Ethiopic code chart (U+1200)
    url: https://www.unicode.org/charts/PDF/U1200.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Ethiopic script

## Definition

Ethiopic is a [script](script.md) used to write Amharic, Tigrinya, Tigre, and other languages of Ethiopia and Eritrea, including the classical language Ge'ez.<sup>1</sup> It is an [abugida](abugida.md) in which each consonant-and-vowel syllable is a single character whose shape is modified to show the vowel, so one consonant has a series of related forms, one per vowel.<sup>2</sup>

For example, ሰላም ("selam", "peace", a common greeting) is written with three of those syllable characters.

{% hint style="info" %}
This glossary doesn't cover every Ethiopic property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Ethiopic profile

These properties of Ethiopic apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Ethiopic                                                                                                     |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| [Autonym](../linguistics/autonym.md) | ግዕዝ                                                                                                          |
| Languages                            | Amharic, Tigrinya, Tigre, Oromo (formerly), Ge'ez, and others                                                           |
| Letter case                          | None (no uppercase and lowercase)                                                                            |
| [Marks](mark.md)                     | No separate vowel or [tone marks](tone-mark.md); the vowel is built into the letterform rather than added as a separate mark |
| Numerals                             | Ethiopic numerals ፩, ፪, ፫ … (a traditional system; European digits also common)                              |
| Script type                          | [Abugida](abugida.md)                                                                                        |
| [Symbols](symbol.md)                 | Consonant-and-vowel syllables, each a single character; one consonant has a form for each vowel              |

### Ethiopic rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Ethiopic, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Ethiopic                                                                                                                                                                                                                                                                                                                                              | Design systems                                                                                                                                                                                                                                                                                                                                   |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                                                                         | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup>                                                                                                                           |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                                                                                                                          | The structure to plan for is the syllable set: covering Ethiopic means supporting a large [character](../../programming-terms/text-in-software/character.md) set, hundreds of characters rather than a few dozen letters plus marks, and typing it means composing or selecting whole syllables; without the full set the text is simply missing characters. See the OpenType and Text shaping rows below |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Ethiopic](https://fonts.google.com/noto/specimen/Noto+Sans+Ethiopic) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping)                                                                           | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                           |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution and [kerning](../../design-terms/typography/kerning.md); because each consonant-and-vowel syllable is a single [precomposed character](../../programming-terms/text-in-software/precomposed-character.md), there are no mandatory shaping features | The work is coverage, not shaping: confirm the font carries the full syllable set (see the Unicode block row), but no special shaping is required. See the Text shaping row below                                                                                                                                                                |
| Syllable characters                                                                           | Each consonant-and-vowel is one character; the vowel is shown by modifying the consonant's shape, so one consonant has a series of forms<sup>4</sup>                                                                                                                                                                                                                  | Plan input and search around syllables, not letters; do not assume letter-by-letter input or vowels that detach from the consonant                                                                                                                                                                                                               |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>5</sup>                                                                                                                                                                                                                                                                                                                         | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                 |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per syllable character directly; there are no positional forms, [reordering](../../programming-terms/text-shaping-and-layout/reordering.md), or mandatory mark positioning                                                                                                                                      | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                                                                             |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Ethiopic, [U+1200 to U+137F](https://www.unicode.org/charts/PDF/U1200.pdf) (plus Ethiopic Supplement and the Ethiopic Extended blocks)                                                                                                                                                                                                                                | Ensure [font coverage](../../programming-terms/fonts/font-coverage.md) of the block and its extensions; the large syllable set means a partial subset drops real syllables                                                                                                                                                                       |
| [Word separation](../../programming-terms/text-in-software/segmentation.md)                   | Traditionally a wordspace mark separated words;<sup>6</sup> modern Amharic generally uses spaces, so segmentation depends on the text's conventions<sup>7</sup>                                                                                                                                                                                                       | Let [segmentation](../../programming-terms/text-in-software/segmentation.md) follow the text's convention rather than one fixed rule, and pull it from [locale](../../programming-terms/internationalization-and-localization/locale.md) data; search and line breaking depend on it                                                             |

### In practice

* **Cover the whole syllable set, not a subset:** because each consonant-and-vowel is its own character, Ethiopic runs to hundreds of characters, and a font that stops at a partial set drops real syllables. Confirm coverage for the languages you support. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Plan input and search around syllables, not letters:** text is composed of syllable characters, and word boundaries may use a wordspace mark or spaces, so do not assume letter-by-letter input or space-delimited words. Let [segmentation](../../programming-terms/text-in-software/segmentation.md) follow the text's convention, and pull it from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **Decide numerals per locale:** Ethiopic has its own numeral system as well as European digits, so choose which to show based on the language and context rather than defaulting to one.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Autonym](../linguistics/autonym.md) · [Bidirectional text](bidirectional-text.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hebrew script](hebrew-script.md) · [Kerning](../../design-terms/typography/kerning.md) · [Language](../linguistics/language.md) · [Left-to-right](left-to-right.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Tone mark](tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Ethiopic Layout Requirements (W3C)](https://www.w3.org/TR/elreq/)
* Design tools: [Noto Sans Ethiopic (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Ethiopic)
* Foundations: [Unicode Ethiopic code chart (U+1200)](https://www.unicode.org/charts/PDF/U1200.pdf)

### Sources

1. The Ethiopic, or Geʽez, script ... is widely used for writing the Ethiopian and Eritrean Semitic languages such as Tigré, Amharic and Tigrinya. It is also used for Gurage, Me'en, and most other languages of Ethiopia ... The Ethiopic (Geʽez) script was developed as the writing system of the Geʽez language - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
2. The script became an abugida when small changes were added to those shapes to indicate the following vowel sound. Each complete syllable is now represented by a single syllabic character in the Unicode repertoire - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Each consonant can be followed by one of 7 vowel sounds. The original consonant shape is known as the 'first order', and the other shapes constitute incremental orders - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
5. Ethiopic text runs left to right in horizontal lines - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
6. The traditional word separator is U+1361 ፡ ETHIOPIC WORDSPACE - The Unicode Standard, Version 18.0, Chapter 19: Africa [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
7. Modern Amharic generally uses spaces to separate words, but sometimes still uses the Ethiopic wordspace character, instead - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
