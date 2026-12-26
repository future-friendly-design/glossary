---
term: Conjunct
slug: conjunct
aliases:
  - conjunct consonant
  - ligature consonant
keywords:
  - conjunct consonant
  - ligature consonant
level: advanced
depth: core
summary: >-
  A conjunct is a combined consonant cluster glyph in Indic scripts, formed when
  consonants join without a vowel between them.
related:
  - matra
  - reph
  - shirorekha
  - stacking-script
  - complex-text-layout
  - virama
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Conjunct

## Definition

A conjunct is a combined consonant cluster [glyph](../../programming-terms/fonts/glyph.md) in Indic scripts, formed when consonants join without a vowel between them.

For example, in [Devanagari](devanagari.md), क (ka) plus a [virama](virama.md) plus ष (sha) forms the single conjunct क्ष (kṣa).

### Why it matters in design systems

In [scripts](script.md) like Devanagari, when two or more consonants meet with no vowel between them (the absence is marked by a [virama](virama.md), the [mark](mark.md) that cancels a consonant's built-in vowel), they typically merge into a single conjunct form instead of standing as separate letters.<sup>1</sup>

To a [font](../../programming-terms/fonts/font.md), that merge is often drawn by rendering the first consonant in a reduced half-form and attaching the next, sometimes stacking them vertically. A [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) selects which conjuncts form through [OpenType](../../programming-terms/fonts/opentype.md) rules,<sup>2</sup> and which clusters join depends on the [language](../linguistics/language.md) and the font.<sup>3</sup>

So for a [design system](../../design-terms/design-system.md), a font that contains the consonants is necessary but not sufficient. Producing the right conjunct needs the cluster forms and the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) logic to pick them, which is why conjuncts are a core piece of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) and not something an app can fake by placing glyphs in typed order.

***

### Related terms and mentions

[Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](devanagari.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Language](../linguistics/language.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Mark](mark.md) · [Matra](matra.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Reph](reph.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Virama](virama.md) · [Warang Citi script](warang-citi.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

### Sources

1. "Consonant conjuncts (aka 'conjuncts') - Ligatures of two or more consonants." ... "Halant (Virama) - The character used after a consonant to “strip” it of it's inherent vowel." - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
2. "Apply OpenType GSUB font features to get the correct glyph shape" ... "Apply feature 'cjct' to substitute conjunct forms." - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
3. "Under normal circumstances, a consonant cluster is depicted with a conjunct glyph if such a glyph is available in the current font." ... "Not every writing system that employs this script uses all of these forms" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
