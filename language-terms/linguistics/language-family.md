---
term: Language family
slug: language-family
aliases: []
level: foundational
depth: core
summary: >-
  A language family is a group of languages that all descend from a single
  common ancestor, called its proto-language.
related:
  - macrolanguage
  - iso-639-3
  - dialect
  - glottolog
status: voice-passed
version_added: 0.1
updated: 2026-06-19T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Glottolog: Language families'
    url: https://glottolog.org/glottolog/family
    type: authority
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Language family

## Definition

A language family is a group of languages that all descend from a single common ancestor, called its proto-language.<sup>1</sup> It is a grouping by shared history, not by how the languages are written: members can use completely different scripts. Distinguish it from a [macrolanguage](macrolanguage.md), which gathers closely related varieties treated as one language, and from a [dialect](dialect.md), which is a variety of a single [language](language.md). Some languages are isolates, like Basque, with no known relatives and so no family.<sup>2</sup>

### Why it matters in design systems

The mistake is to treat family membership as a unit of support, as if "we handle Indo-European" meant anything for rendering. A family tells you about descent, not about what a language needs on screen: related languages routinely use different [scripts](../writing-systems-and-scripts/script.md), directions, and [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md), so two members can share nothing that matters for your [fonts](../../programming-terms/fonts/font.md) or layout. The largest families by number of languages include Atlantic-Congo (the core of what is often called Niger-Congo), Austronesian, Sino-Tibetan, and Indo-European,<sup>3</sup><sup>4</sup> but that scale is genealogical, not typographic. Plan [font coverage](../../programming-terms/fonts/font-coverage.md) and shaping per script and per language, and treat the family only as coarse background, never as the axis your support matrix is built on.

### Example

English, Hindi, Russian, and Spanish all belong to the Indo-European family, yet English and Spanish are written in the [Latin script](../writing-systems-and-scripts/latin-script.md), Russian in [Cyrillic](../writing-systems-and-scripts/cyrillic.md), and Hindi in [Devanagari](../writing-systems-and-scripts/devanagari.md). Shared ancestry, three different rendering problems.

***

### Related terms and mentions

[Agglutinative language](agglutinative-language.md) · [Creole](creole.md) · [Cyrillic](../writing-systems-and-scripts/cyrillic.md) · [Devanagari](../writing-systems-and-scripts/devanagari.md) · [Dialect](dialect.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glottolog](glottolog.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Lexifier](lexifier.md) · [Macrolanguage](macrolanguage.md) · [Script](../writing-systems-and-scripts/script.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Language & linguistics](./)

### Further reading

* Foundations: [Glottolog: Language families](https://glottolog.org/glottolog/family)

### Sources

1. "a group of languages related through descent from a common ancestor, called the proto-language of that family" [Language family (Wikipedia)](https://en.wikipedia.org/wiki/Language_family)
2. Language isolates "cannot be proven to be genealogically related to any other modern language"; Basque is the classic example. [Language family (Wikipedia)](https://en.wikipedia.org/wiki/Language_family)
3. Largest families by number of languages in Glottolog 5.3 (2026), not counting sign languages, pidgins, and unclassifiable languages: Atlantic-Congo 1,408; Austronesian 1,276; Indo-European 586; Sino-Tibetan 519. [Language family (Wikipedia)](https://en.wikipedia.org/wiki/Language_family)
4. The Atlantic-Congo languages "form the core of the" Niger-Congo family hypothesis. [Atlantic-Congo languages (Wikipedia)](https://en.wikipedia.org/wiki/Atlantic%E2%80%93Congo_languages)
