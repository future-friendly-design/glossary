---
term: Virama
slug: virama
aliases:
  - halant
  - halanta
  - hasanta
  - pulli
keywords:
  - halant
  - halanta
  - hasanta
  - pulli
level: advanced
depth: core
summary: >-
  A virama is a mark in Brahmic scripts that cancels the vowel sound built into
  a consonant.
related:
  - mark
  - conjunct
  - reph
  - matra
  - complex-text-layout
  - abugida
  - brahmic-scripts
  - devanagari
  - font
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

# Virama

## Definition

A virama is a mark in [Brahmic scripts](brahmic-scripts.md) that cancels the vowel sound built into a consonant.

For example, in [Devanagari](devanagari.md) `क` (ka) plus a virama gives `क्` (a bare k); `क्` plus `त` (ta) then forms the conjunct `क्त` (kta).

### Why it matters in design systems

A virama is a kind of [mark](mark.md). In an [abugida](abugida.md), each consonant carries a built-in vowel, and the virama (called halant in Hindi) strips that vowel to leave a bare consonant. In scripts such as Devanagari it also does double duty: placed between two consonants, it asks the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) software to join them into a [conjunct](conjunct.md) form.<sup>1</sup> Depending on the [font](../../programming-terms/fonts/font.md) and context, the virama may show as a small visible stroke or be absorbed into the combined conjunct shape. That makes it the small but pivotal control behind much Devanagari conjunct formation and [reordering](../../programming-terms/text-shaping-and-layout/reordering.md).

***

### Related terms and mentions

[Abugida](abugida.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [Font](../../programming-terms/fonts/font.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Mark](mark.md) · [Matra](matra.md) · [Nukta](nukta.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Reph](reph.md) · [Script](script.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

### Sources

1. "Halant (Virama) - The character used after a consonant to "strip" it of it's inherent vowel." ... "A syllable containing halant characters may be shaped with no visible halant signs by using different consonant forms or conjuncts instead." - Microsoft: Developing OpenType Fonts for Devanagari Script [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
