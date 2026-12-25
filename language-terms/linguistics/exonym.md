---
term: Exonym
slug: exonym
aliases: []
level: intermediate
depth: core
summary: >-
  An exonym is the name outsiders use for a language, place, or people,
  different from the name that group uses for itself.
related:
  - autonym
  - localization
  - cldr
  - iso-639-3
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: UNGEGN Glossary of Terms for the Standardization of Geographical Names
    url: >-
      https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf
    type: authority
  - title: Endonym and exonym (Wikipedia)
    url: https://en.wikipedia.org/wiki/Endonym_and_exonym
    type: authority
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Exonym

## Definition

An exonym is the name outsiders use for a language, place, or people, different from the name that group uses for itself.<sup>1</sup><sup>2</sup> It is the flip side of an [autonym](autonym.md), also called an endonym, which is the name a group uses for itself.<sup>3</sup>

### Why it matters in design systems

English speakers say "German," "Finnish," and "Japanese"; the speakers themselves say "Deutsch," "suomi," and "日本語." The practical rule is the one the [autonym](autonym.md) entry makes: a [language](language.md) picker should show each language by its autonym, not its English exonym, so a user spots their language at a glance. It also matters because some exonyms are dated or politically loaded, and a community may prefer not to be labelled by one, so treat the choice of name as a respect decision sourced from a maintained dataset like [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), not an English default hardcoded into the interface.

### Example

"German" is the exonym English speakers use for the language its own speakers call "Deutsch."

***

### Related terms and mentions

[Autonym](autonym.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Language & linguistics](./)

### Further reading

* Foundations: [UNGEGN Glossary of Terms for the Standardization of Geographical Names](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
* Foundations: [Endonym and exonym (Wikipedia)](https://en.wikipedia.org/wiki/Endonym_and_exonym)

### Sources

1. An exonym is "a foreign-established, non-native name" for a group of people, a place, a language, or a dialect. [Endonym and exonym (Wikipedia)](https://en.wikipedia.org/wiki/Endonym_and_exonym)
2. For place names, an exonym is a "Name used in a specific language for a →geographical feature situated outside the area where that language is widely spoken, and differing in its form from the respective →endonym(s)". [UNGEGN Glossary of Terms for the Standardization of Geographical Names](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
3. "An endonym or autonym is a common, self-chosen, native name for a group of people, an individual person of that group, a geographical place, a language or a dialect." [Endonym and exonym (Wikipedia)](https://en.wikipedia.org/wiki/Endonym_and_exonym)
