---
term: UNESCO Atlas of the World's Languages in Danger
slug: unesco-atlas-of-the-worlds-languages-in-danger
aliases:
  - Atlas of the World's Languages in Danger
keywords:
  - Atlas of the World's Languages in Danger
level: foundational
depth: core
summary: "The UNESCO Atlas of the World's Languages in Danger is an older reference work that lists endangered languages and languages it considers recently extinct, maps where they are or were spoken, and gives each one a level of risk."
related:
  - ethnologue
  - glottolog
  - endangered-language
  - unesco-endangerment-scale
status: voice-passed
updated: 2026-12-28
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

The UNESCO Atlas of the World's Languages in Danger is an older reference work that lists endangered languages and languages it considers recently extinct, maps where they are or were spoken, and gives each one a level of risk.<sup>1</sup> Its [third edition](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf) is from 2010, and we found no newer one (checked December 28, 2026). So what the Atlas says about a language may be out of date.

You open it to look up one [language](language.md) or one region. The third edition, published by [UNESCO](https://www.unesco.org/en), covers about 2,500 languages. Its online version added other names, countries, numbers of speakers, sources and the [ISO 639-3](iso-639.md) code, a standard three-letter code for each language.<sup>2</sup>

The levels come from the [UNESCO endangerment scale](unesco-endangerment-scale.md), and that page explains what each one means. The Atlas leaves out languages at the "safe" level,<sup>3</sup> and almost all [sign languages](sign-language.md).<sup>4</sup> Being in the Atlas does not always mean a high risk. For Canada, the Atlas lists every Indigenous language, because it says that even the largest can be seen as potentially vulnerable.<sup>5</sup> The editors also say that the word "extinct" does not show the true situation of some languages that people are bringing back.<sup>6</sup>

Newer catalogues can use the Atlas as a source. [Glottolog](glottolog.md), for example, took many of its labels for [endangered languages](endangered-language.md) from the Atlas and two other catalogues.<sup>7</sup>

The chapters on each region explain the history behind the entries. The maps do not show whether a language has a [written form](../writing-systems-and-scripts/writing-system.md),<sup>8</sup> but the chapters often discuss it. Look elsewhere for the [characters](../../programming-terms/text-in-software/character.md) and the [fonts](../../programming-terms/fonts/font.md) that a written language needs. If you are adding a language to your product, start with the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

The online Atlas is no longer at its old UNESCO address (checked December 26, 2026). You can still read [a copy of the 2010 book](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf). In 2021 UNESCO launched another reference with a similar name, the World Atlas of Languages, which has data on more than 8,000 languages, and not only on endangered ones.<sup>9</sup> UNESCO planned it as a larger version of this Atlas, but in February 2025 its website still called it a beta version, with data that was being checked.<sup>10</sup> A study from 2026 found it offline, and used the 2010 Atlas instead.<sup>11</sup> So this page links to the 2010 book.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), the UNESCO Atlas is part of the research behind language support, and is related to the content people read and the facts your team stores about [endangered languages](endangered-language.md). It matters because its levels are from 2010, and a newer source may still repeat them. Then a label in your product can tell people something about their own language that is not true today.

This can happen with pentl’ach, a language of the [Qualicum First Nation](https://www.qualicumfirstnation.com/pentlach-alphabet) in British Columbia, Canada. The Atlas lists it as extinct since 1940.<sup>12</sup> Glottolog says "extinct" too, and it names the editor of the Atlas and the year 2010 as its source.<sup>13</sup> If your team copies the label from Glottolog, your product will say the same.

But the community never accepted that the language was gone.<sup>14</sup> They are bringing it back, and in November 2023 it was announced as a living language in British Columbia.<sup>15</sup> Somebody from the community could open your product and read that their own language is extinct.

So write down where each status first came from, and the year. For pentl’ach, that is the Atlas and 2010, and not only Glottolog. Keep the source and the year in your [source of truth](../../design-terms/source-of-truth.md), the place your team trusts for its facts. Then you know which labels are old. Check them with the community before you show them, because a year beside the word "extinct" does not make it true.

Check the name too. The Atlas writes "Pentlatch", and a search for that can miss newer pages that use pentl’ach, the community's own name for the language. This kind of name is called an [autonym](autonym.md). To find the same language in another catalogue, use its ISO 639-3 code, which is `ptw`. SIL Global, the organization that looks after ISO 639-3, still says "Extinct" on its page for that code.<sup>16</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Expect some levels to be out of date. The editors wrote in 2010 that work to bring languages back had already gained strength in many places since the edition before.<sup>17</sup> | Quote a level as if it described today. |
| Look for a newer source too, and check where that source got its level. Glottolog is free, and it includes the Atlas among the sources for its own status labels.<sup>18</sup> [Ethnologue](ethnologue.md) is another catalogue. | Count the Atlas and Glottolog as two separate sources when one copied the other. |
| Look for a report by the community or by an organization it leads. | Treat an international list as more correct than the people who use the language. |
| Cite the edition of the Atlas, the year and the date you looked. Keep a copy of the fact in your [documentation](../../design-terms/design-systems/documentation.md), because a link can break, as the link to the online Atlas did. | Write "according to UNESCO" with no date. |

***

## References

**Parent:** [Endangered language](endangered-language.md)

### Related terms and mentions

<details>

<summary>To read the levels it gives: what do they mean, and are they still true? (5)</summary>

* [Ethnologue](ethnologue.md): a catalogue of living languages, with a new edition every year. Use it for newer facts about where a language is used and by how many people, and compare the numbers with a second source
* [Glottolog](glottolog.md): a free catalogue of languages. The Atlas is one of the sources for its status labels, so a label there may repeat an old level from the Atlas
* [Language](language.md): a system of words and grammar that a community uses. Ask the community before you call its language extinct. The Atlas lists the pentl’ach language as extinct. Its community never accepted that, and in 2023 the language was announced as living
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body instead of the voice. The Atlas leaves out almost all of them, so do not read "not listed" as "not at risk"
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six levels of risk, and the Atlas uses five of them. It does not list languages at the level "safe", so a language that is missing from it may be safe, may be a sign language, or may have been missed

</details>

<details>

<summary>To match a language with your own data: which code and which name should you use? (2)</summary>

* [Autonym](autonym.md): the name people use for their own language. Show this one to people, because the Atlas may use another name
* [ISO 639](iso-639.md): the standard for language codes. The online Atlas gave codes from its three-letter set, ISO 639-3. Match by code and not by name, because the name of one language can be spelled in different ways

</details>

<details>

<summary>To keep the facts you find: where will the team look when a link breaks? (3)</summary>

* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Keep every fact you use from the Atlas with its year, so that a label in the product does not show a level from 2010 as if it were from today
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Copy each fact you use there, with the edition and the date you looked, because the online Atlas is no longer at its old address
* [Source of truth](../../design-terms/source-of-truth.md): the place a team trusts for the current version of something. Do not make a link to another organization's site your only record, because the page can disappear

</details>

<details>

<summary>To show text in the language: what does the Atlas leave out? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The maps in the Atlas do not show whether a language is written, so ask the community if it is, and which symbols it uses. Then find the characters for each one
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. The Atlas does not help you choose one, so test yours with real words and with people who read the language
* [Writing system](../writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. The maps do not show whether a language has one, so ask the community before you plan the text

</details>

<details>

<summary>Backlinks: 5 pages that link to UNESCO Atlas of the World's Languages in Danger</summary>

**Language & linguistic terms (4):** [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [Glottolog](glottolog.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [Atlas of the World's Languages in Danger, third edition (UNESCO, 2010, copy on Wikimedia Commons)](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
* Resource library: [GlottoScope (Glottolog)](https://glottolog.org/langdoc/status)

## Cited sources

1. "languages are plotted using a colour-coded system showing the degree of endangerment" and "those included here are only those that have died recently, within the past couple of generations" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
2. "includes the 2500 languages listed in this print version and provides for each of them additional data such as alternative names, countries, numbers of speakers, sources and corresponding ISO 639-3 codes" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
3. "Thus such languages are not indicated in this Atlas" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
4. "Nor have we dealt with the issue of sign languages, with one notable exception in sub-Saharan Africa" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
5. "even the largest and most viable of Canada’s indigenous languages can be considered potentially vulnerable, and hence all Aboriginal languages are included in this Atlas" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
6. "we are pleased to acknowledge that the bald term ‘extinct’ does not reflect the true situation for some languages" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
7. "Originally, most of the endangerment assessments were aggregated from The Catalogue of Endangered Languages (ELCat), UNESCO Atlas of the World's Languages in Danger and Ethnologue" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
8. "With so many variables, it is not possible to present this information in graphically coded form" and "Literacy, however, figures prominently in the discussions by the regional editors in the different chapters of this volume" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
9. "The World Atlas of Languages presents basic data on the existing 8,324 languages spoken or signed in the world, in use and not in use" - UNESCO launches the World Atlas of Languages to celebrate and protect linguistic diversity, UNESCO, November 2021 [https://www.unesco.org/en/articles/unesco-launches-world-atlas-languages-celebrate-and-protect-linguistic-diversity](https://www.unesco.org/en/articles/unesco-launches-world-atlas-languages-celebrate-and-protect-linguistic-diversity)
10. "It was decided that the upscaling of UNESCO’s Atlas of the World’s Languages in Danger to the World Atlas of Languages was to be undertaken" and "The World Atlas of Languages is a beta version while data is being validated" - Introduction, UNESCO World Atlas of Languages (copy from February 14, 2025, in the Internet Archive) [https://web.archive.org/web/20250214233355/https://en.wal.unesco.org/about-unesco-wal/introduction](https://web.archive.org/web/20250214233355/https://en.wal.unesco.org/about-unesco-wal/introduction)
11. "the platform has been offline for maintenance since at least 2025" and "We therefore rely on the 2010 Atlas of the World’s Languages in Danger for statistics on intergenerational transmission" - What do we know about the language extinction rate?, Cambridge Prisms: Extinction, 2026 [https://doi.org/10.1017/ext.2026.10019](https://doi.org/10.1017/ext.2026.10019)
12. "two languages listed here are known to have become extinct within living memory: Pentlatch (1940) and Tsetsaut (c. 1930)" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
13. "AES status: extinct" and "Moseley, Christopher 2010" - Pentlatch, Glottolog 5.4, read December 28, 2026 [https://glottolog.org/resource/languoid/id/pent1242](https://glottolog.org/resource/languoid/id/pent1242). Christopher Moseley is the editor-in-chief of the Atlas
14. "The community never accepted the language was gone" and "initiated a focused effort to reawaken pentl’ach" - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
15. "On November 17, 2023, pentl’ach was officially announced as a living language in B.C." - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
16. The page lists "Pentlatch [ptw]" with the type "Extinct" - 639 Identifier Documentation: ptw, SIL Global [https://iso639-3.sil.org/code/ptw](https://iso639-3.sil.org/code/ptw)
17. "since the last edition, in many places, they have gained strength and second-language speakers" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
18. "Originally, most of the endangerment assessments were aggregated from The Catalogue of Endangered Languages (ELCat), UNESCO Atlas of the World's Languages in Danger and Ethnologue. Over time, assessments from other sources were included as well" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
