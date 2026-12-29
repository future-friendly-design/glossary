---
term: UNESCO endangerment scale
slug: unesco-endangerment-scale
aliases:
  - degree of endangerment
  - UNESCO language vitality scale
  - endangerment levels
  - levels of endangerment
  - vulnerable language
  - EGIDS
keywords:
  - degree of endangerment
  - UNESCO language vitality scale
  - endangerment levels
  - levels of endangerment
  - vulnerable language
  - EGIDS
level: intermediate
depth: deep
summary: "The UNESCO endangerment scale is a set of six named levels that describe how far a language is still being passed on from one generation to the next."
related:
  - endangered-language
  - unesco-atlas-of-the-worlds-languages-in-danger
  - l1-speakers
  - language
  - glottolog
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: "Language Vitality and Endangerment (UNESCO, 2003)"
    url: https://ich.unesco.org/doc/src/00120-EN.pdf
    type: authority
  - title: "GlottoScope (Glottolog)"
    url: https://glottolog.org/langdoc/status
    type: resource
child_of: endangered-language
contrasts_with:
  - unesco-atlas-of-the-worlds-languages-in-danger
license: CC-BY-4.0
tags:
  - language-linguistics
---

# UNESCO endangerment scale

## Definition

The UNESCO endangerment scale is a set of six named levels that describe how far a language is still being passed on from one generation to the next.<sup>1</sup>

A group of experts made the scale for [UNESCO](https://www.unesco.org/en), the United Nations organization for education, science and culture, in a [report from 2003](https://ich.unesco.org/doc/src/00120-EN.pdf). The scale is used to say how [endangered](endangered-language.md) a [language](language.md) is, and it runs from safe to extinct. These are the levels as UNESCO's Atlas defined them in 2010:<sup>2</sup>

| Level | Who uses the language |
| --- | --- |
| Safe | All generations speak it, and it is passed on without a break. |
| Vulnerable | Most children or families, but not all, speak it as their [first language](l1-speakers.md), sometimes only in some settings, such as at home. |
| Definitely endangered | Children no longer learn it at home as their first language. The youngest speakers are in the generation of the children's parents. |
| Severely endangered | Only grandparents and older generations speak it. The parents may understand it. |
| Critically endangered | The youngest speakers are of the great-grandparents' generation, and they do not use it every day. |
| Extinct | Nobody can speak or remember it. |

You may meet two of these levels under older names. The 2003 report calls vulnerable "unsafe" and definitely endangered "definitively endangered". The report and the Atlas also describe a step just below safe, "stable yet threatened". The levels say "speak", but the report counts [sign languages](sign-language.md) as languages too.<sup>3</sup>

The levels describe one thing, whether the language is passed on. That is one of nine factors in the report. Others are where people use the language, whether they use it in new media, and what the community feels about it.<sup>4</sup> A level does not count speakers, and it does not say what the language needs in a product, such as a [keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md).

People do not all accept the word "extinct". The editors of the Atlas wrote in 2010 that people who are bringing their languages back had objected to the word, and that the word does not reflect the true situation of some languages.<sup>5</sup> The [First Peoples' Cultural Council](https://fpcc.ca/) in British Columbia, for example, uses "sleeping" for a language with no active speakers.<sup>6</sup>

Not every source uses this scale. [Glottolog](glottolog.md), a free catalogue, uses words of its own, such as "threatened" and "shifting".<sup>7</sup> Another scale, called EGIDS, was made from this one and two others, and has 13 levels. Its authors show which UNESCO level fits each of their own.<sup>8</sup>

To look up the level a language was given in 2010, use the [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), the UNESCO endangerment scale is part of the research behind language support (the work that lets people use a product in their own language), and is related to the [components](../../design-terms/component.md) that show a level of the scale, such as "vulnerable", in a label or a filter. It matters because a level can tell your team that a language is endangered. Then there may be few examples or templates to copy, so your team has to research what the language needs. The level tells you which generations still speak the language, and so whom you can ask. When only grandparents speak it, few people may be able to check your text.

The level does not do the research for you. To find out what a written language needs, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

If your product also shows the level, as a website about languages may do, people read it about their own language. The level may be out of date, or its name may be a word that their community does not use. Take pentl’ach, a language of the Qualicum First Nation in British Columbia, Canada. UNESCO's Atlas [lists it as extinct](unesco-atlas-of-the-worlds-languages-in-danger.md).<sup>9</sup> But the community never accepted that the language was gone, and in November 2023 it was announced as a living language in British Columbia.<sup>10</sup> A label that copies the Atlas would still say "extinct". So make sure that your team can change the text of the label, and ask the community which word to show.

A filter needs care too. If you mix Glottolog's words with UNESCO's levels in one filter, people cannot tell how the two compare, because "threatened" is not one of the six UNESCO levels. So use the words of only one source in each filter.

The same word can also come from two places. A source that Glottolog uses calls Wancho, a language of India, "vulnerable".<sup>11</sup> That is also the name of a UNESCO level, but this source is not UNESCO. So a label alone does not tell people which scale its word comes from.

So store the name of the scale, the source and the year beside each level, in your [source of truth](../../design-terms/source-of-truth.md), the place your team trusts for its facts.

### Do and don't

| Do | Don't |
| --- | --- |
| In your [documentation](../../design-terms/design-systems/documentation.md), write the level, the name of the scale, the source and the year together, such as "vulnerable, UNESCO endangerment scale, UNESCO Atlas, 2010". | Write "endangered" with no source, or work out a level yourself. |
| Show the level in words as well as colour, for example on a map. WCAG 2.2, the web [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires at Level A, the minimum level, that colour is not the only cue.<sup>12</sup> | Use a scale from green to red with no text. |
| Ask the community how it describes its own language, and show that word in your product. | Correct a community with a level from a database. |

### Common mistake

Reading the scale as a ranking of which languages deserve support. The experts who made the scale warned that none of the nine factors should be used alone.<sup>13</sup> A language called "vulnerable" may have no keyboard layout, so people cannot type it well. A "critically endangered" language may have a class full of new learners. The level tells you neither. Use the level to understand a situation, then ask the community what would help.

***

## References

**Parent:** [Endangered language](endangered-language.md)

### Related terms and mentions

<details>

<summary>To look up a level: what does it measure, and what does each source say? (5)</summary>

* [Glottolog](glottolog.md): a free catalogue of languages. It uses words of its own, such as "shifting", so do not mix them with UNESCO's levels
* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first, as children. The UNESCO scale looks at whether children still learn a language, and not at how many people speak it
* [Language](language.md): what a community uses to communicate, by speaking or signing. A level does not tell you what a language needs in your product, so follow the steps on that page
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. The 2003 report behind the scale counts sign languages too, but the Atlas leaves out almost all of them
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work that gives each language it lists a level of risk. The levels in the printed book are from 2010, so write the year beside them

</details>

<details>

<summary>To show and store a level: will people understand it, where did it come from, and what does the community need? (6)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, requires at Level A that colour is not the only cue. Words are a clear way to do that on a map
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a status label. Ask the community which word to show for the status of its language, because people who are bringing their language back have objected to "extinct"
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. If it has a status label for languages, say there which scale the label uses
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write the level, the name of the scale, the source and the year together
* [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md): decides which character appears when somebody presses a key. A level does not tell you whether a language has one, so ask the community
* [Source of truth](../../design-terms/source-of-truth.md): the place a team trusts for the current version of something. Store the name of the scale with each level, or two scales can get mixed

</details>

<details>

<summary>Backlinks: 4 pages that link to UNESCO endangerment scale</summary>

**Language & linguistic terms (4):** [Endangered language](endangered-language.md) · [Glottolog](glottolog.md) · [L1 speakers (first language)](l1-speakers.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

</details>

### Further learning

* Foundations: [Language Vitality and Endangerment (UNESCO, 2003)](https://ich.unesco.org/doc/src/00120-EN.pdf)
* Resource library: [GlottoScope (Glottolog)](https://glottolog.org/langdoc/status)

## Cited sources

1. "Six degrees of endangerment may be distinguished with regards to Intergenerational Language Transmission" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
2. "The language is spoken by all generations", "Stable yet threatened (5-)", "Most, but not all, children or families of a particular community speak their parental language", "The youngest speakers are in the great-grandparental generation, and the language is not used for everyday interactions" and "There is no one who can speak or remember the language" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
3. "Unsafe (4): Most but not all children or families of a particular community speak their language as their first language" and "Definitively endangered (3): The language is no longer being learned as the mother tongue by children in the home" and "Stable yet threatened (5-)" and "Throughout this document, the term language include sign language" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
4. "Taken together, these nine factors are especially useful for characterizing a language’s overall sociolinguistic situation" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
5. "our team has met with objections to the term 'extinct'" and "the bald term 'extinct' does not reflect the true situation for some languages" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
6. "pentl’ach was listed as a “sleeping” language, a language with no active speakers" - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
7. The page's table lists "threatened", "shifting", "moribund" and "nearly extinct" - GlottoScope, Glottolog 5.4, read December 28, 2026 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
8. "these three evaluative systems are aligned to form an amplified and elaborated evaluative scale of 13 levels, the E(xpanded) GIDS" and "The table also identifies the corresponding UNESCO (Brenzinger et al. 2003) endangerment/vitality category for each EGIDS level" - Assessing Endangerment: Expanding Fishman's GIDS, M. Paul Lewis and Gary F. Simons, Revue Roumaine de Linguistique, 2010 [https://www.lingv.ro/RRL%202%202010%20art01Lewis.pdf](https://www.lingv.ro/RRL%202%202010%20art01Lewis.pdf)
9. "two languages listed here are known to have become extinct within living memory: Pentlatch (1940) and Tsetsaut (c. 1930)" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
10. "The community never accepted the language was gone" and "On November 17, 2023, pentl’ach was officially announced as a living language in B.C." - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
11. "Source: Campbell, Lyle and Lee, Nala Huiying and Okura, Eve and Simpson, Sean and Ueki, Kaori 2022" and "Vulnerable" - Wancho Naga, Glottolog 5.4, read December 28, 2026 [https://glottolog.org/resource/languoid/id/wanc1238](https://glottolog.org/resource/languoid/id/wanc1238). Glottolog gives the title of that source as "The Catalogue of Endangered Languages (ElCat)" [https://glottolog.org/resource/reference/id/569683](https://glottolog.org/resource/reference/id/569683)
12. "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element" - Success Criterion 1.4.1 Use of Color (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color)
13. "none of these factors should be used alone. A language that is ranked highly according to one criterion may deserve immediate and urgent attention due to other factors" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
