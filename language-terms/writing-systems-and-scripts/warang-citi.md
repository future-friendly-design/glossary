---
term: Warang Citi script
slug: warang-citi
aliases:
  - Varang Kshiti
  - Warang Kshiti
keywords:
  - Varang Kshiti
  - Warang Kshiti
level: advanced
depth: core
summary: >-
  Warang Citi is a script used to write the Ho language, a North Munda language
  of eastern India.
related:
  - alphabet
  - ol-chiki
  - wancho-script
  - devanagari
  - endangered-language
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Warang Citi (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Warang+Citi
    type: design-tool
  - title: Unicode Warang Citi code chart (U+118A0)
    url: https://www.unicode.org/charts/PDF/U118A0.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Warang Citi script

## Definition

Warang Citi is a [script](script.md) used to write the Ho language, a North Munda language of eastern India. It is a recently devised, left-to-right [alphabet](alphabet.md),<sup>1</sup> used for a [language](../linguistics/language.md) with an emergent literary tradition.<sup>2</sup> It was developed in the 1950s by Lako Bodra;<sup>3</sup> Bodra himself said he had found an alphabet created in the thirteenth century by a shaman, Dhawan Turi.<sup>4</sup>

For example, the script's own name 𑢹𑣗𑣁𑣜𑣊 𑣏𑣂𑣕𑣂 ("Warang Citi") is written left to right, each vowel and consonant its own full letter.

{% hint style="info" %}
This glossary doesn't cover every Warang Citi property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Warang Citi profile

These properties of Warang Citi apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Warang Citi                                                               |
| ------------------------------------ | ------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | 𑢹𑣗𑣁𑣜𑣊 𑣏𑣂𑣕𑣂                                                       |
| Languages                            | Ho                                                                        |
| Letter case                          | Bicameral (capital and small letters), unusual among the region's scripts |
| [Marks](mark.md)                     | Vowels are written as full letters, not dependent marks                   |
| Numerals                             | Warang Citi digits (U+118E0 to U+118E9), alongside common ASCII digits    |
| Script type                          | [Alphabet](alphabet.md)                                                   |
| [Symbols](symbol.md)                 | Full letters for consonants and vowels                                    |

### Warang Citi rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Warang Citi, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Warang Citi                                                                                                                                                                                                                                                                       | Design systems                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                     | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>5</sup>                                                                                                                                                                                  |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Little needed: a linear alphabet, rendered directly, with only a few [conjuncts](conjunct.md)<sup>6</sup> (no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md))                                                                                                                                                                                                                   | So there is no reordering, but confirm the few conjuncts your font offers; see the OpenType and Text shaping rows below                                                                                                                                                                                                                                                                                                          |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Warang Citi](https://fonts.google.com/noto/specimen/Noto+Sans+Warang+Citi) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                                                  |
| Letter case                                                                                   | It distinguishes capital and small letters (bicameral), unlike most scripts of the region<sup>7</sup>                                                                                                                                                                                             | Casing is real here, so confirm the font ships both the capital and small letters and that casing behaves as the community expects                                                                                                                                                                                                                                                                      |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md); no mandatory shaping features, since its few conjuncts are requested with a zero width joiner character                                                                    | Confirm the font includes any features your languages rely on, but no special shaping is required beyond the few conjuncts. See the Text shaping row below                                                                                                                                                                                                                                                                       |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)                                                                                                                                                                                                                                                                 | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                                                        |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Little needed: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places most glyphs directly and forms the few conjuncts; there are no positional forms, reordering, or mandatory mark positioning                                                                                            | Any tool renders most text correctly as long as the font is present, so test the few conjuncts                                                                                                                                                                                                                                                                                                                                    |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Warang Citi, [U+118A0 to U+118FF](https://www.unicode.org/charts/PDF/U118A0.pdf)                                                                                                                                                                                                                  | Ho has an emergent literary tradition and Warang Citi is a purpose-built community script, so fonts, a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md), and rendering for it are a concrete deliverable; a Latin or [Devanagari](devanagari.md) font will not render it, so confirm [font coverage](../../programming-terms/fonts/font-coverage.md) |

### In practice

* **Cover the script and give people a way to type it:** confirm the font ships the Warang Citi capital and small letters and digits, and pair it with a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) so the community can enter text. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Handle case, and test with a real word:** because the script is bicameral, confirm case behaves as the community expects, then set a real Ho word and confirm the letters render cleanly at your text sizes.
* **Check the orthography, and which script the community uses:** Ho is written in Warang Citi, Devanagari, Odia, and Latin in different places, so do not assume one script. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** for an [endangered](../linguistics/endangered-language.md) or under-resourced language the conventions may not be in any library yet. Capture them with fluent speakers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Alphabet](alphabet.md) · [Arabic script](arabic-script.md) · [Autonym](../linguistics/autonym.md) · [Bidirectional text](bidirectional-text.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](conjunct.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Devanagari script](devanagari.md) · [Endangered language](../linguistics/endangered-language.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hebrew script](hebrew-script.md) · [Kerning](../../design-terms/typography/kerning.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Mark](mark.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Wancho script](wancho-script.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Design tools: [Noto Sans Warang Citi (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Warang+Citi)
* Foundations: [Unicode Warang Citi code chart (U+118A0)](https://www.unicode.org/charts/PDF/U118A0.pdf)

### Sources

1. The Warang Citi script is a recently devised left-to-right alphabet - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
2. The script is used to write the Ho language, a North Munda language which has an emergent literary tradition - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
3. Among the Ho in the 1950s in Bihar, Lako Bodra, born into a wealthy family, studied in a Catholic school, became a catechist and devised a script called the Varang kshiti - Warang Citi, Atlas of Endangered Alphabets [https://www.endangeredalphabets.net/alphabets/warang-citi/](https://www.endangeredalphabets.net/alphabets/warang-citi/)
4. The Ho prophet claimed that the alphabet he found had been in fact created in the thirteenth century by a shaman named Dhawan Turi, whose visions he revisited in his own dreams - Warang Citi, Atlas of Endangered Alphabets [https://www.endangeredalphabets.net/alphabets/warang-citi/](https://www.endangeredalphabets.net/alphabets/warang-citi/)
5. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
6. Warang Citi has no regular system of conjuncts nor an explicit virama. However, a small number of conjunct forms are used; most of these represent doubled consonants - The Unicode Standard, Version 18.0, Chapter 13: South and Central Asia-II [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/)
7. Warang Citi is a casing script, written from left to right - Michael Everson, Final proposal for encoding the Warang Citi script in the SMP of the UCS (L2/12-118, N4259) [https://www.unicode.org/L2/L2012/12118-n4259-warang-citi.pdf](https://www.unicode.org/L2/L2012/12118-n4259-warang-citi.pdf)
