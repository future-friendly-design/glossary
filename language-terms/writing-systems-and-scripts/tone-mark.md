---
term: Tone mark
slug: tone-mark
aliases:
  - tone diacritic
keywords:
  - tone diacritic
level: intermediate
depth: core
summary: >-
  A tone mark is a diacritic that shows the pitch or tone of a syllable in tonal
  languages.
related:
  - diacritic
  - mark
  - orthography
  - line-height
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Diacritic (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diacritic
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Tone mark

## Definition

A tone mark is a diacritic that shows the pitch or tone of a syllable in tonal languages.

For example, in Hanyu Pinyin (Mandarin written in the Latin [alphabet](alphabet.md)), the tone marks in `mā`, `má`, `mǎ`, and `mà` spell four different words.

### Why it matters in design systems

A tone mark is a specialized kind of [diacritic](diacritic.md), used where the pitch of a syllable changes a word's meaning, as in Mandarin Chinese and Vietnamese.

Vietnamese can stack a tone mark on a vowel letter that already carries a diacritic, so one vowel may carry two diacritics at once.<sup>1</sup> That stack rises higher than a single accent, so it needs more room between lines. How many [marks](mark.md) pile on a letter is set by the [language](../linguistics/language.md)'s [orthography](orthography.md), not the shared [script](script.md), which is why the same Latin letters need more [line height](../../design-terms/typography/line-height.md) for Vietnamese, to leave room for the stacked marks.<sup>2</sup>

***

### Related terms and mentions

[Alphabet](alphabet.md) · [Armenian script](armenian-script.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [Cyrillic script](cyrillic.md) · [Diacritic](diacritic.md) · [Ethiopic script](ethiopic-script.md) · [Font](../../programming-terms/fonts/font.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Line height](../../design-terms/typography/line-height.md) · [Mark](mark.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](mongolian-script.md) · [Orthography](orthography.md) · [Script](script.md) · [Symbol](symbol.md) · [Thai script](thai-script.md) · [Wancho script](wancho-script.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Diacritic (Wikipedia)](https://en.wikipedia.org/wiki/Diacritic)

### Sources

1. "In the modern Vietnamese alphabet, there are 12 vowel letters and 5 tone marks" ... "U+1EA8 Ẩ LATIN CAPITAL LETTER A WITH CIRCUMFLEX AND HOOK ABOVE. Normalization Form D decomposes this combination into the combining character sequence" - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. "This can lead to very loose line heights if the bounding box is exceedingly tall. This mainly occurs in families featuring Vietnamese, Devanagari, Arabic, or other tall scripts." ... "typo/hheaAscender value should leave open room for stacked diacritics." - Google Fonts Guide: Vertical metrics [https://googlefonts.github.io/gf-guide/metrics.html](https://googlefonts.github.io/gf-guide/metrics.html)
