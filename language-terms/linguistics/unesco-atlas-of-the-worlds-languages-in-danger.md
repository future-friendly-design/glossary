---
term: UNESCO Atlas of the World's Languages in Danger
slug: unesco-atlas-of-the-worlds-languages-in-danger
aliases:
  - Atlas of the World's Languages in Danger
keywords:
  - Atlas of the World's Languages in Danger
level: foundational
depth: deep
summary: "The UNESCO Atlas of the World's Languages in Danger is a reference work that lists endangered languages and languages it considers recently extinct, maps where they are or were spoken, and gives each one a level of risk."
related:
  - ethnologue
  - glottolog
  - endangered-language
  - unesco-endangerment-scale
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Atlas of the World's Languages in Danger, third edition (UNESCO, 2010, copy on Wikimedia Commons)"
    url: https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf
    type: authority
  - title: "GlottoScope (Glottolog)"
    url: https://glottolog.org/langdoc/status
    type: resource
child_of: endangered-language
contrasts_with:
  - unesco-endangerment-scale
license: CC-BY-4.0
tags:
  - language-linguistics
  - reference-sources
---

# UNESCO Atlas of the World's Languages in Danger

## Definition

The UNESCO Atlas of the World's Languages in Danger is a reference work that lists endangered languages and languages it considers recently extinct, maps where they are or were spoken, and gives each one a level of risk.<sup>1</sup>

You open it to look up one [language](language.md) or one region. The third edition, from 2010, covers about 2,500 languages. Its online version added other names, countries, numbers of speakers, sources and the [ISO 639-3](iso-639-3.md) code, a standard three-letter code for each language.<sup>2</sup>

The levels come from the [UNESCO endangerment scale](unesco-endangerment-scale.md), and that page explains what each one means. The Atlas leaves out languages at the "safe" level.<sup>3</sup>

The online Atlas is no longer at its old UNESCO address (checked December 26, 2026). The 2010 book can still be read in the copy linked under Further reading. In 2021 UNESCO launched another reference with a similar name, the World Atlas of Languages, which covers all languages and not only endangered ones.<sup>4</sup>

### Why it matters in design systems

A team that wants to add a language often starts by searching for facts about it, and copies what it finds into a plan or a spreadsheet. The UNESCO Atlas of the World's Languages in Danger matters most to a [design system](../../design-terms/design-system.md) at that point, when facts from a reference work become product data.

The name of a language can go from the Atlas into a list, and from the list onto a label that people read. That name may not be the [autonym](autonym.md), the name the community uses. Names also differ between sources, so a team that matches languages by name can add the same language twice. The three-letter code from ISO 639-3, the standard list of language codes, is a safer match.

A copied fact gets older while the community changes. An online reference can also move or close, as the online Atlas did, and then the fact is hard to check. So your [source of truth](../../design-terms/source-of-truth.md) needs the edition and the year beside each fact. Keep a copy of the fact in your [documentation](../../design-terms/design-systems/documentation.md), so that you still have it when a link breaks.

The Atlas can tell you other names for an [endangered language](endangered-language.md), where it is spoken and which sources to read next. Its regional chapters explain the history behind the entries. It cannot tell you which characters or fonts the language needs, and its maps do not show whether it has a written form.<sup>5</sup>

### Do and don't

This table is advice, not a requirement from a standard.

| Do | Don't |
| --- | --- |
| Look for a newer source than the UNESCO Atlas as well. [Glottolog](glottolog.md) is free, and it includes the Atlas among the sources for its own status labels.<sup>6</sup> [Ethnologue](ethnologue.md) is another catalogue. | Rely on one catalogue for a decision about a community's language. |
| Look for a report by the community or by an organization it leads. | Treat an international list as more correct than the people who speak the language. |
| Cite the edition of the Atlas, the year and the date you looked. | Write "according to UNESCO" with no date. |

### Common mistake

Quoting the Atlas as if it described today. Its editors wrote in 2010 that work to bring languages back had already gained strength in many places since the edition before.<sup>7</sup>

The pentl’ach language, from British Columbia in Canada, shows what a team can miss. The Atlas spells it Pentlatch and lists it as extinct since 1940.<sup>8</sup> The Qualicum First Nation, whose language it is, never accepted that it was gone, and in November 2023 pentl’ach was announced as a living language in British Columbia.<sup>9</sup> Because the spellings differ, a search for the name in the Atlas can miss the newer pages. Use a level as a dated fact, then look for what has happened since.

***

## References

**Parent:** [Endangered language](endangered-language.md)

### Related terms and mentions

<details>

<summary>To read the levels it gives: what do they mean, and are they still true? (4)</summary>

* [Ethnologue](ethnologue.md): a catalogue of living languages, with a new edition every year. Use it for newer facts about where a language is spoken and by how many people, and compare the numbers with a second source
* [Glottolog](glottolog.md): a free catalogue of languages. The Atlas is one of the sources for its status labels, so a label there may repeat an old level from the Atlas
* [Language](language.md): a system of words and grammar that a community uses. Ask the community before you call its language extinct. The Atlas lists the pentl’ach language as extinct. Its community never accepted that, and in 2023 the language was announced as living
* [UNESCO endangerment scale](unesco-endangerment-scale.md): the six levels that the Atlas uses. The Atlas does not list languages at the level "safe", so a language that is missing from it may be safe, or may have been missed

</details>

<details>

<summary>To match a language with your own data: which code and which name should you use? (2)</summary>

* [Autonym](autonym.md): the name people use for their own language. Show this one to people, because the Atlas may use another name
* [ISO 639-3](iso-639-3.md): a standard set of three-letter codes for languages. Match by code and not by name, because the name of one language can be spelled in different ways

</details>

<details>

<summary>To keep the facts you find: where will the team look when a link breaks? (3)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Keep every fact you use from the Atlas with its year, so that the team still has it, and knows its age, when a link breaks
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Copy each fact you use there, with the edition and the date you looked, because the online Atlas is no longer at its old address
* [Source of truth](../../design-terms/source-of-truth.md): the place a team trusts for the current version of something. Do not make a link to another organization's site your only record, because the page can disappear

</details>

<details>

<summary>Backlinks: 8 pages that link to UNESCO Atlas of the World's Languages in Danger</summary>

**Language & linguistic terms (4):** [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [Glottolog](glottolog.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Design systems (3):** [Design system](../../design-terms/design-system.md) · [Documentation](../../design-terms/design-systems/documentation.md) · [Source of truth](../../design-terms/source-of-truth.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [Atlas of the World's Languages in Danger, third edition (UNESCO, 2010, copy on Wikimedia Commons)](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
* Resource library: [GlottoScope (Glottolog)](https://glottolog.org/langdoc/status)

## Cited sources

1. "languages are plotted using a colour-coded system showing the degree of endangerment" and "those included here are only those that have died recently, within the past couple of generations" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
2. "includes the 2500 languages listed in this print version and provides for each of them additional data such as alternative names, countries, numbers of speakers, sources and corresponding ISO 639-3 codes" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
3. "Thus such languages are not indicated in this Atlas" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
4. "The World Atlas of Languages presents basic data on the existing 8,324 languages spoken or signed in the world, in use and not in use" - UNESCO launches the World Atlas of Languages to celebrate and protect linguistic diversity, UNESCO, November 2021 [https://www.unesco.org/en/articles/unesco-launches-world-atlas-languages-celebrate-and-protect-linguistic-diversity](https://www.unesco.org/en/articles/unesco-launches-world-atlas-languages-celebrate-and-protect-linguistic-diversity)
5. "With so many variables, it is not possible to present this information in graphically coded form" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
6. "Originally, most of the endangerment assessments were aggregated from The Catalogue of Endangered Languages (ELCat), UNESCO Atlas of the World's Languages in Danger and Ethnologue. Over time, assessments from other sources were included as well" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
7. "since the last edition, in many places, they have gained strength and second-language speakers" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
8. "two languages listed here are known to have become extinct within living memory: Pentlatch (1940) and Tsetsaut (c. 1930)" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
9. "On November 17, 2023, pentl’ach was officially announced as a living language in B.C." and "The community never accepted the language was gone" - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
