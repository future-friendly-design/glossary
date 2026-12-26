---
term: UNESCO endangerment scale
slug: unesco-endangerment-scale
aliases:
  - degree of endangerment
  - UNESCO language vitality scale
level: intermediate
depth: deep
summary: "The UNESCO endangerment scale is a set of six named levels that describe how far a language is still being passed on from one generation to the next."
related:
  - endangered-language
  - unesco-atlas-of-the-worlds-languages-in-danger
  - l1-speakers
status: voice-passed
version_added: 0.1
updated: 2026-12-26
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

It is used to describe an [endangered language](endangered-language.md), and it runs from safe to extinct. These are the levels as UNESCO's Atlas defined them in 2010:<sup>2</sup>

| Level | Who uses the language |
| --- | --- |
| Safe | All generations speak it, and it is passed on without a break. |
| Vulnerable | Most children or families, but not all, speak it as their first language, sometimes only in some settings, such as at home. |
| Definitely endangered | Children no longer learn it at home as their mother tongue. The youngest speakers are of the parents' generation. |
| Severely endangered | Only grandparents and older generations speak it. The parents may understand it. |
| Critically endangered | The youngest speakers are of the great-grandparents' generation, and they do not use it every day. |
| Extinct | Nobody can speak or remember it. |

You may meet two of these levels under older names. The scale comes from a report that a group of experts wrote for UNESCO in 2003, which calls vulnerable "unsafe" and definitely endangered "definitively endangered".<sup>3</sup>

To look up the level a language was given in 2010, use the [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md).

### Why it matters in design systems

The six levels of the UNESCO endangerment scale, from safe to extinct, leave the report they came from and turn up in products, on maps, in filters and in plans. Their connection to a [design system](../../design-terms/design-system.md) is strongest when you show a language's status to people, or when you use it to help decide what to build. It affects:

* **Status labels and filters.** A label [component](../../design-terms/component.md) that says "Extinct" speaks to the people whose language it is. The editors of UNESCO's 2010 Atlas met objections to that word from people who are bringing their languages back.<sup>4</sup> The First Peoples' Cultural Council in British Columbia used "sleeping" for the pentl’ach language when it had no active speakers.<sup>5</sup>
* **Maps and charts.** The Atlas marks the levels on its maps with colours.<sup>6</sup> Somebody who cannot tell two of the colours apart cannot tell the levels apart either, unless the map shows them in another way too.
* **Language data.** Catalogues use different scales. [Glottolog](glottolog.md), a free catalogue, sorts languages with labels such as threatened, shifting and nearly extinct. Most of its ratings first came from three sources, the Atlas among them, and others were added later.<sup>7</sup> If your [source of truth](../../design-terms/source-of-truth.md) stores only the label, it can mix two scales.
* **Research and planning.** A shared set of words lets a team, a funder and a community talk about the same situation in the [documentation](../../design-terms/design-systems/documentation.md) for a project.

### Do and don't

Only the row about colour holds a requirement. The others are advice.

| Do | Don't |
| --- | --- |
| Write the level, the name of the scale, the source and the year together. | Write "endangered" with no source, or work out a level yourself. |
| Show the level in words as well as colour. WCAG 2.2, the web [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires at Level A that colour is not the only cue.<sup>8</sup> | Use a scale from green to red with no text. |
| Ask the community how it describes its own language, and use that word. | Correct a community with a label from a database. |

### Common mistake

Reading the scale as a ranking of which languages deserve support. A level describes one thing, whether the language is passed on. The experts behind it listed nine factors to look at together, among them where people use the language, how it does in new media, and what the community feels about it. They warned that none of the factors should be used alone.<sup>9</sup> A language called "vulnerable" may need a keyboard more urgently than its label suggests, and a "critically endangered" one may have a class full of new learners. Use the level to understand a situation, then ask the community what would help.

***

### Related terms and mentions

These terms help with the next question you may have:

* **To understand what the levels describe** (what puts a language at risk?): [Endangered language](endangered-language.md) · [L1 speakers](l1-speakers.md)
* **To look up a level** (what does each source say?): [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [Glottolog](glottolog.md)
* **To show and store a level** (where did the label come from?): [Component](../../design-terms/component.md) · [Source of truth](../../design-terms/source-of-truth.md) · [Documentation](../../design-terms/design-systems/documentation.md)

This page is part of [Language & linguistics](./).

<details>

<summary>Backlinks: 9 pages that link to UNESCO endangerment scale</summary>

**Language & linguistic terms (4):** [Endangered language](endangered-language.md) · [Glottolog](glottolog.md) · [L1 speakers](l1-speakers.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

**Design systems (5):** [Accessibility](../../design-terms/design-systems/accessibility.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Documentation](../../design-terms/design-systems/documentation.md) · [Source of truth](../../design-terms/source-of-truth.md)

</details>

### Further reading

* Foundations: [Language Vitality and Endangerment (UNESCO, 2003)](https://ich.unesco.org/doc/src/00120-EN.pdf)
* Resource library: [GlottoScope (Glottolog)](https://glottolog.org/langdoc/status)

### Sources

1. "Six degrees of endangerment may be distinguished with regards to Intergenerational Language Transmission" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
2. "The language is spoken by all generations", "Most, but not all, children or families of a particular community speak their parental language", "The youngest speakers are in the great-grandparental generation, and the language is not used for everyday interactions" and "There is no one who can speak or remember the language" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
3. "Unsafe (4): Most but not all children or families of a particular community speak their language as their first language" and "Definitively endangered (3): The language is no longer being learned as the mother tongue by children in the home" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
4. "our team has met with objections to the term 'extinct'" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
5. "pentl’ach was listed as a “sleeping” language, a language with no active speakers" - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
6. "languages are plotted using a colour-coded system showing the degree of endangerment" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
7. The page's table lists "threatened", "shifting", "moribund" and "nearly extinct". "Originally, most of the endangerment assessments were aggregated from The Catalogue of Endangered Languages (ELCat), UNESCO Atlas of the World's Languages in Danger and Ethnologue. Over time, assessments from other sources were included as well" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
8. "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element" - Success Criterion 1.4.1 Use of Color (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color)
9. "Taken together, these nine factors are especially useful for characterizing a language’s overall sociolinguistic situation" and "none of these factors should be used alone. A language that is ranked highly according to one criterion may deserve immediate and urgent attention due to other factors" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
