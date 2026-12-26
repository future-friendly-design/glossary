---
term: Canadian Aboriginal Syllabics script
slug: canadian-aboriginal-syllabics
aliases:
  - CAS
  - UCAS
  - Cree syllabics
keywords:
  - CAS
  - UCAS
  - Cree syllabics
level: advanced
depth: core
summary: >-
  Canadian Aboriginal Syllabics is a script used to write several Indigenous
  languages of Canada.
related:
  - syllabary
  - abugida
  - featural-alphabet
  - hangul
  - endangered-language
status: voice-passed
version_added: 0.1
updated: 2026-07-08T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Noto Sans Canadian Aboriginal (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Canadian+Aboriginal
    type: design-tool
  - title: Unicode Unified Canadian Aboriginal Syllabics code chart (U+1400)
    url: https://www.unicode.org/charts/PDF/U1400.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Canadian Aboriginal Syllabics script

## Definition

Canadian Aboriginal Syllabics is a [script](script.md) used to write several Indigenous languages of Canada. It is a [syllabary](syllabary.md) that unifies the local syllabaries of those [languages](../linguistics/language.md) into a single repertoire,<sup>1</sup> and its distinctive feature is orientation: a consonant's symbol points a different way for each following vowel, down for /e/, up for /i/, right for /o/, and left for /a/.<sup>2</sup> Because the orientation of a symbol systematically encodes the vowel, it is often described as [featural](featural-alphabet.md), and it works much like an [abugida](abugida.md). The syllabics were invented in the late 1830s by the missionary James Evans for the Algonquian languages,<sup>3</sup> and the communities who use them have carried and extended the script since.

For example, the consonant p is a chevron: ᐱ (pi) points up, ᐯ (pe) points down, ᐸ (pa) points left, and ᐳ (po) points right.

{% hint style="info" %}
This glossary doesn't cover every Canadian Aboriginal Syllabics property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Canadian Aboriginal Syllabics profile

These properties of Canadian Aboriginal Syllabics apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Canadian Aboriginal Syllabics                                                                                                                                                |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | No single autonym: the script is shared across many languages, each with its own name for it                                                                                 |
| Languages                            | Cree, Ojibwe, Inuktitut, and other Algonquian, Inuit, and Athabaskan (Dene) languages                                                                                        |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                                            |
| [Marks](mark.md)                     | None (vowel-modified forms are separate symbols, not a base plus a combining mark)                                                                                           |
| Numerals                             | Common ASCII digits                                                                                                                                                          |
| Script type                          | [Syllabary](syllabary.md) (often described as a featural syllabary or featural [abugida](abugida.md))                                                                        |
| [Symbols](symbol.md)                 | Syllabic symbols, each a consonant plus a vowel (or a standalone vowel), where the symbol's orientation shows the vowel; separate final and standalone-consonant symbols too |

### Canadian Aboriginal Syllabics rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Canadian Aboriginal Syllabics, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Canadian Aboriginal Syllabics                                                                                                                                                                                                                                                                     | Design systems                                                                                                                                                                                                                                                                      |
| --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                     | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>4</sup>                                                              |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required: each syllable is its own precomposed symbol, not a base plus a [combining mark](../../programming-terms/text-in-software/combining-mark.md)<sup>5</sup>                                                                                                                                             | So there is no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping; see the OpenType and Text shaping rows below                                                                                                                                                                                       |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Canadian Aboriginal](https://fonts.google.com/noto/specimen/Noto+Sans+Canadian+Aboriginal) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                              |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional [ligatures](../../programming-terms/fonts/ligature.md); no mandatory shaping features                                                                                    | Confirm the font includes any features your languages rely on, but no special shaping is required. See the Text shaping row below                                                                                                                                                   |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)                                                                                                                                                                                                                                                                                 | Left-aligned text as the default                                                                                                                                                                                                                                                    |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms, reordering, or mandatory mark positioning                                                                                                            | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Unified Canadian Aboriginal Syllabics, [U+1400 to U+167F](https://www.unicode.org/charts/PDF/U1400.pdf) (plus Extended and Extended-A)                                                                                                                                                                            | The primary user community spans several Indigenous groups across Canada,<sup>6</sup> and the symbols spread across a base block and extensions, so confirm [font coverage](../../programming-terms/fonts/font-coverage.md) for the specific language, not just the common Cree set |
| Vowel by orientation                                                                          | A consonant's symbol rotates or reflects to show the following vowel (down for /e/, up for /i/, right for /o/, left for /a/); each resulting syllable is a separate symbol                                                                                                                                        | Orientation carries meaning, so never rotate, flip, or mirror these glyphs for effect: a mirrored ᐱ (pi) is not a styled p, it is ᐯ (pe), a different syllable                                                                                                                      |

### In practice

* **Cover the specific language, not "syllabics" in general:** confirm the font carries the symbols that language uses across the base and Extended blocks, not just the common Cree set. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Never rotate or mirror the glyphs for style:** orientation encodes the vowel, so a flipped or turned symbol becomes a different syllable. Test with a real word and confirm each symbol points the right way.
* **Check the orthography, and which writing system a community uses:** several of these languages are also written in the [Latin script](latin-script.md), and each has its own conventions, so do not assume one system or one language's symbols. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes, and defer to the community.
* **If a rule above is not documented, you may be the source:** for an [endangered](../linguistics/endangered-language.md) or under-resourced language the conventions may not be in any library yet. Capture them with fluent speakers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Abugida](abugida.md) · [Arabic script](arabic-script.md) · [Autonym](../linguistics/autonym.md) · [Bidirectional text](bidirectional-text.md) · [Character](../../programming-terms/text-in-software/character.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Endangered language](../linguistics/endangered-language.md) · [Featural script](featural-alphabet.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Kerning](../../design-terms/typography/kerning.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Macrolanguage](../linguistics/macrolanguage.md) · [Mark](mark.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Design tools: [Noto Sans Canadian Aboriginal (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Canadian+Aboriginal)
* Foundations: [Unicode Unified Canadian Aboriginal Syllabics code chart (U+1400)](https://www.unicode.org/charts/PDF/U1400.pdf)

### Sources

1. The characters in the Unified Canadian Aboriginal Syllabics block are a unification of various local syllabaries of Canada into a single repertoire based on character appearance - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
2. Typically the shape points down when the consonant is combined with the vowel /e/, up when combined with the vowel /i/, right when combined with the vowel /o/, and left when combined with the vowel /a/ - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
3. The syllabics were invented in the late 1830s by James Evans for Algonquian languages - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. Vowel length and labialization modify the character series through the addition of various marks (for example, U+143E ᐾ CANADIAN SYLLABICS PWII). Such modified characters are considered unique syllables. They are not decomposed into base characters and one or more diacritics - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
6. The primary user community for this script consists of several aboriginal groups throughout Canada, including Algonquian, Inuktitut, and Athapascan language families - The Unicode Standard, Version 18.0, Chapter 20: Americas [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-20/)
