---
term: Nukta
slug: nukta
aliases: []
level: advanced
depth: core
summary: >-
  A nukta is a dot-shaped mark added below a consonant in many Indic scripts to
  extend the script to sounds the base letters do not cover.
related:
  - matra
  - virama
  - diacritic
  - mark
  - combining-mark
  - devanagari
  - precomposed-character
  - normalization
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Nuqta (Wikipedia)
    url: https://en.wikipedia.org/wiki/Nuqta
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Nukta

## Definition

A nukta is a dot-shaped mark added below a consonant in many Indic scripts to extend the script to sounds the base letters do not cover.

For example, in [Devanagari](devanagari.md) `क` (ka) plus a nukta becomes `क़` (qa), a sound that mainly came in through loanwords.

### Why it matters in design systems

A nukta (the word means "dot") is a small [combining mark](../../programming-terms/text-in-software/combining-mark.md) that sits beneath a consonant and changes the sound it represents, letting an [abugida](abugida.md) such as Devanagari write extra sounds, many borrowed from other [languages](../linguistics/language.md), without inventing entirely new shapes. It belongs to the same family of attached marks as the vowel mark ([matra](matra.md)) and the vowel-killer ([virama](virama.md)). For software, two practical points follow. A base letter plus a nukta can often also be stored as a single [precomposed character](../../programming-terms/text-in-software/precomposed-character.md),<sup>1</sup> so the same word can exist in two forms that need [normalization](../../programming-terms/text-in-software/normalization.md) to match.<sup>2</sup> And the nukta is one more combining [mark](mark.md) that the software laying out the text has to position correctly, since the standard encodes it immediately after its consonant.<sup>3</sup>

***

### Related terms and mentions

[Abugida](abugida.md) · [Brahmic scripts](brahmic-scripts.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Devanagari script](devanagari.md) · [Diacritic](diacritic.md) · [Language](../linguistics/language.md) · [Mark](mark.md) · [Matra](matra.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Script](script.md) · [Symbol](symbol.md) · [Virama](virama.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Nuqta (Wikipedia)](https://en.wikipedia.org/wiki/Nuqta)

### Sources

1. "Many precomposed characters using a nukta diacritic in the Bangla/Bengali, Devanagari, Gurmukhi, or Odia/Oriya scripts, mostly consisting of additions to the core set of letters for those scripts." - Unicode Standard Annex #15: Unicode Normalization Forms [https://www.unicode.org/reports/tr15/](https://www.unicode.org/reports/tr15/)
2. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence." - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
3. "The nukta sign, which modifies a consonant form, is placed immediately after the consonant in the memory representation and is attached to that consonant in rendering." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
