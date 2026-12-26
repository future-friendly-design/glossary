---
term: Matra
slug: matra
aliases:
  - dependent vowel
keywords:
  - dependent vowel
level: advanced
depth: core
summary: >-
  A matra is a mark added to a consonant in a Brahmic script to write the vowel
  that goes with it.
related:
  - mark
  - reordering
  - conjunct
  - reph
  - complex-text-layout
  - abugida
  - brahmic-scripts
  - devanagari
  - unicode
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Matra

## Definition

A matra is a mark added to a consonant in a [Brahmic script](brahmic-scripts.md) to write the vowel that goes with it.

For example, the i-matra in [Devanagari](devanagari.md) `कि` (ki) is typed after `क` but displays to its left.

### Why it matters in design systems

A matra is a kind of [mark](mark.md): it attaches to a consonant rather than standing on its own. In an [abugida](abugida.md) such as Devanagari, each consonant already carries a built-in vowel, and a matra changes it to a different one. A matra can sit to the left, right, above, or below the consonant.

"Matra" is the word from the Devanagari tradition. [Unicode](../../programming-terms/text-in-software/unicode.md) calls the same thing a dependent vowel.<sup>1</sup> Other Brahmic scripts have their own names for it.

For software, the key point is order. A matra is typed after its consonant but may display before it, so the program laying out the text has to move it into the right visual spot. That [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) is a hallmark of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): typed order cannot be assumed to equal display order.<sup>2</sup>

***

### Related terms and mentions

[Abugida](abugida.md) · [Alphasyllabary](alphasyllabary.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Mark](mark.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Reph](reph.md) · [Script](script.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Virama](virama.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

### Sources

1. "A dependent vowel in an Indic script." - Unicode Glossary: Matra [https://www.unicode.org/glossary/#matra](https://www.unicode.org/glossary/#matra)
2. "a CV syllable with a dependent vowel is always encoded as a consonant letter C followed by a vowel sign V in the memory representation" ... "When the dependent vowel Ivs is used to override the inherent vowel of a syllable, it is always written to the extreme left of the orthographic syllable." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
