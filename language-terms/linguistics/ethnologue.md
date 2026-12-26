---
term: Ethnologue
slug: ethnologue
aliases:
  - 'Ethnologue: Languages of the World'
keywords:
  - 'Ethnologue: Languages of the World'
level: foundational
depth: deep
summary: >-
  Ethnologue is a reference work, published by SIL Global, that catalogues the living languages of the world.
related:
  - language
  - glottolog
  - iso-639-3
  - l1-speakers
  - l2-speakers
  - unesco-atlas-of-the-worlds-languages-in-danger
  - sil
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Ethnologue
    url: https://www.ethnologue.com/
    type: authority
  - title: Picking the Right Language Identifier (Unicode CLDR)
    url: https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code
    type: authority
child_of: language
contrasts_with:
  - glottolog
license: CC-BY-4.0
tags:
  - language-linguistics
  - reference-sources
---

# Ethnologue

## Definition

Ethnologue is a reference work, published by [SIL Global](../../programming-terms/fonts/sil.md), that catalogues the living languages of the world.<sup>1</sup>

People open it to find out where a [language](language.md) is spoken and how many people speak it. It is a website and a set of books. The first edition came out in 1951, and a new one is now published every year.<sup>2</sup>

Ethnologue is closely tied to [ISO 639-3](iso-639-3.md), the standard set of three-letter language codes, which SIL also looks after. When that set began, most of the living languages it added to the older code lists came from Ethnologue.<sup>3</sup>

It is often compared with [Glottolog](glottolog.md). Ethnologue is where you look for speakers and places. Glottolog is free, and is where you look for dialects, language families and books about a language.

### Why it matters in design systems

Ethnologue, a catalogue of the living languages of the world, matters most at the start of a project, when a team is deciding which languages to support and looks up who speaks them and where. What the team reads there can affect many later steps.

A number of speakers can put a language on the team's list. The language then leads to a code, a translation and a [script](../writing-systems-and-scripts/script.md), and the script leads to a font. If the number did not mean what the team thought, all of that work may be for the wrong language. Some numbers count only [L1 speakers](l1-speakers.md), who learned the language first, as children. Others include [L2 speakers](l2-speakers.md), who learned it later.

The code can go wrong too, because two languages can share a name. The team behind [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data, tells people to check a code against its Ethnologue entry and other sources before they use it.<sup>4</sup> The code for a web page is a [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), which may be shorter than the code in Ethnologue.

A number from Ethnologue can also change, because a new edition comes out every year. So a number in your [documentation](../../design-terms/design-systems/documentation.md) needs its edition and year beside it, or it will be hard to check later. Some of the information may need a paid subscription. In October 2019, SIL, which publishes Ethnologue, announced that people without one would see only limited information on each page.<sup>5</sup> Check what is free today.

### Do and don't

| Do | Don't |
| --- | --- |
| Compare a speaker number from Ethnologue with a second source, such as a census. The CLDR team calls Ethnologue a great source to use with some caution, because many of its population figures are out of date or not well supported.<sup>6</sup> | Treat a speaker number as the number of people who will use your product. |
| Write the edition and the year beside the number, and say whether it counts L1 speakers, L2 speakers or both. | Write "according to Ethnologue" with no year. |
| Ask speakers which language and which script they want to read on a screen. | Choose a script or a [locale](../../programming-terms/internationalization-and-localization/locale.md), the code that sets how dates and numbers are written, from a number in Ethnologue. |
| Use the number to ask better questions. | Use a small number as the reason to leave a community out. |

All of this is advice, not a requirement of a standard.

### Common mistake

Choosing the language with the most speakers as the language of the interface. The CLDR team gives Egypt as an example. In Ethnologue, the language with the largest population there is Egyptian Arabic, with the code `arz`. For the text of an interface or a document, the CLDR team says to use Standard Arabic, and its tag is `ar`.<sup>7</sup>

Ethnologue focuses on the languages people speak as their first language, and an interface is mostly written.<sup>8</sup> So ask two questions. Which language do people here speak, and which language do they read and write? A voice assistant may need the first answer, and a form needs the second.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To read a speaker number: who was counted, and can you trust it? (3)</summary>

* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write the edition and the year beside every speaker number, because a new edition comes out each year
* [L1 speakers](l1-speakers.md): the people who learned a language first. The language with the most of them may not be the one people read and write
* [L2 speakers](l2-speakers.md): the people who learned a language later. Check whether a number includes them before you compare two languages

</details>

<details>

<summary>To check a fact in another catalogue: do the sources agree? (2)</summary>

* [Glottolog](glottolog.md): a free catalogue of languages, dialects and families. Go there for dialects, language families and books about a language, and to Ethnologue for speakers and places
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work on endangered languages. Use it to see how a language was described in 2010, and not for how things are today

</details>

<details>

<summary>To go from a name to a product: which code, script, font and formats go with the language? (6)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. Its team tells people to check a code in Ethnologue and in other sources before they use it, because two languages can share a name
* [ISO 639-3](iso-639-3.md): the standard set of three-letter language codes. Two languages can share a name, so check that the code is for the language you mean
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): the code for the language of a web page. It can be shorter than the three-letter code in Ethnologue, so look the tag up and do not copy the Ethnologue code into it
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place, which sets how dates and numbers are written. A speaker number does not tell you which one to choose
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Ask speakers which one they want to read on a screen, because a speaker number does not say
* [SIL fonts](../../programming-terms/fonts/sil.md): fonts from SIL Global, the organization that also publishes Ethnologue. It has free fonts for many scripts, so look there when your font is missing symbols that a language needs

</details>

<details>

<summary>Backlinks: 12 pages that link to Ethnologue</summary>

**Language & linguistic terms (6):** [Glottolog](glottolog.md) · [ISO 639-3](iso-639-3.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language](language.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

**Design systems (1):** [Documentation](../../design-terms/design-systems/documentation.md)

**Font terms (1):** [SIL fonts](../../programming-terms/fonts/sil.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [Ethnologue](https://www.ethnologue.com/)
* Foundations: [Picking the Right Language Identifier (Unicode CLDR)](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)

## Cited sources

1. "is the comprehensive reference work that catalogs all known living languages" - Ethnologue, SIL Global [https://www.sil.org/resources/publications/ethnologue](https://www.sil.org/resources/publications/ethnologue)
2. "The first edition in 1951 was 10 mimeographed pages" and "Today Ethnologue is published annually in three volumes" - Ethnologue, SIL Global [https://www.sil.org/resources/publications/ethnologue](https://www.sil.org/resources/publications/ethnologue)
3. "The large number of living languages in the initial inventory of ISO 639-3 beyond those already included in ISO 639-2 was derived primarily from Ethnologue (15th edition)" - About ISO 639-3, SIL Global [https://iso639-3.sil.org/about](https://iso639-3.sil.org/about)
4. "Click on the Ethnologue link and you get to the corresponding Ethnologue entry" and "Check Glottolog, Wikipedia and other web sources" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
5. "The site will pivot from “All information for a limited number of pages” to “Limited information for all pages”" - Ethnologue Launches Complimentary Access for Contributors as it Changes Access Model, Gary Simons (SIL), LINGUIST List 30.4081, 28 October 2019 [https://linguistlist.org/issues/30/4081/](https://linguistlist.org/issues/30/4081/)
6. "The Ethnologue is a great source of information, but it must be approached with a certain degree of caution. Many of the population figures are out of date or not well substantiated" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
7. "it would be a mistake to look at the Ethnologue entry for Egypt and conclude that the right language subtag for the Arabic used in Egypt is ‘arz’, which has the largest population. Instead, the right code is ‘ar’, Standard Arabic, which would be the one used for document and UI translation" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
8. "The Ethnologue also focus on native, spoken languages, whereas CLDR and many other systems are focused on written language" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
