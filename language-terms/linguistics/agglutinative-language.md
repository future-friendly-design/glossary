---
term: Agglutinative language
slug: agglutinative-language
aliases: []
level: intermediate
depth: core
summary: >-
  An agglutinative language is a type of language that builds words by stringing
  together many separate word-parts, each carrying one clear piece of meaning.
related:
  - orthography
  - language-family
  - text-expansion
status: voice-passed
version_added: 0.1
updated: 2026-06-19T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: World Atlas of Language Structures (WALS)
    url: https://wals.info/
    type: authority
  - title: Agglutinative language (Wikipedia)
    url: https://en.wikipedia.org/wiki/Agglutinative_language
    type: authority
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Agglutinative language

## Definition

An agglutinative language is a type of [language](language.md) that builds words by stringing together many separate word-parts, each carrying one clear piece of meaning.<sup>1</sup> Each part, called a morpheme, stays recognizable and mostly unchanged, so grammar such as tense, number, case, and possession is added as a visible chain rather than folded into the word. This contrasts with fusional languages, where one ending bundles several meanings at once, and isolating languages, which use separate words instead of affixes. Turkish, Finnish, Hungarian, Japanese, and Swahili are commonly cited examples.

### Why it matters in design systems

The trap is designing layouts to the length of English text. Because an agglutinative language can pack a whole phrase of grammar into one long word, a single translated string can be far longer than its English source, a direct cause of [text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md). Interfaces that fit snugly in English then overflow, [truncate](../../programming-terms/internationalization-and-localization/truncation.md), or wrap badly in Turkish or Finnish. Build flexible containers rather than fixed widths, avoid stitching sentences together from fragments (agglutinative grammar will not line up with English word order), and test with real translations or [pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) before shipping.

### Example

The Turkish word "arabalarına" ("to your cars") stacks four parts: araba (car) + lar (plural) + ın (your) + a (to).<sup>2</sup><sup>3</sup>

***

### Related terms and mentions

[Language](language.md) · [Language family](language-family.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Language & linguistics](./)

### Further reading

* Foundations: [World Atlas of Language Structures (WALS)](https://wals.info/)
* Foundations: [Agglutinative language (Wikipedia)](https://en.wikipedia.org/wiki/Agglutinative_language)

### Sources

1. "An agglutinative language is a language in which words are made up of a linear sequence of distinct morphemes and each component of meaning is represented by its own morpheme." [Agglutinative Language (SIL Glossary of Linguistic Terms)](https://glossary.sil.org/term/agglutinative-language)
2. Turkish word formation example: araba (car) + lar (plural) + ın (your, said to one person) + a (dative: to) forms arabalarına (to your cars). [Turkish grammar (Wikipedia)](https://en.wikipedia.org/wiki/Turkish_grammar)
3. In the table of possessive forms of araba: "2nd singular arabana arabalarına". [araba (Wiktionary)](https://en.wiktionary.org/wiki/araba)
