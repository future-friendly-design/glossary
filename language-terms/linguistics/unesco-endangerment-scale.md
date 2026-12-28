---
term: UNESCO endangerment scale
slug: unesco-endangerment-scale
aliases:
  - degree of endangerment
  - UNESCO language vitality scale
keywords:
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

It is used to say how [endangered](endangered-language.md) a language is, and it runs from safe to extinct. These are the levels as [UNESCO](https://www.unesco.org/en)'s Atlas defined them in 2010:<sup>2</sup>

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

Picture a list of languages in a product, with a small label beside each name. One label says "Extinct", and the people whose language it is can read it too. A label like that can come from the UNESCO endangerment scale. The levels it gives are language data, which means facts about languages that an organization outside the [design system](../../design-terms/design-system.md) keeps. When a product stores one of them, the level can become a word on a label, a colour on a map or a choice in a filter. So the scale matters when a product shows people the status of a language, or when a plan uses a level to help decide what to build.

Start with the word, which is part of the content. The editors of UNESCO's 2010 Atlas met objections to "extinct" from people who are bringing their languages back.<sup>4</sup> The Atlas lists the [pentl’ach language](unesco-atlas-of-the-worlds-languages-in-danger.md) as extinct. The [First Peoples' Cultural Council](https://fpcc.ca/) in British Columbia writes that it was listed as "sleeping", a language with no active speakers. In 2023, it was announced as a living language.<sup>5</sup> When a community uses another word for the status of its language, the label has to show that word. So the label [component](../../design-terms/component.md) cannot copy its text straight from the stored level. It needs a text of its own.

On a map, the level becomes a colour, as it does in the Atlas.<sup>6</sup> Somebody who cannot tell two of the colours apart cannot tell those two levels apart either, unless the map also shows the level in another way, such as in words.

In a filter, the level decides which languages are shown together. But catalogues do not all use the same scale. [Glottolog](glottolog.md), a free catalogue, has labels of its own, such as threatened, shifting and nearly extinct.<sup>7</sup> It labels Wancho, a language of India, "threatened". The source behind that label, the Catalogue of Endangered Languages, uses a third scale. It calls Wancho "vulnerable", and says that this is only "20 percent certain".<sup>8</sup> This is not the "vulnerable" of the UNESCO scale, because the third scale also counts speakers.<sup>9</sup> A product that stores only "threatened" loses the scale and the doubt, and its filter can group languages that were not measured in the same way. To prevent that, the [source of truth](../../design-terms/source-of-truth.md), the place your team trusts for its data, has to store the name of the scale, the source and the year with each level.

### Do and don't

| Do | Don't |
| --- | --- |
| In your [documentation](../../design-terms/design-systems/documentation.md), write the level, the name of the scale, the source and the year together, such as "vulnerable, UNESCO endangerment scale, UNESCO Atlas, 2010". | Write "endangered" with no source, or work out a level yourself. |
| Show the level in words as well as colour. WCAG 2.2, the web [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires at Level A, the first of its three levels, that colour is not the only cue.<sup>10</sup> | Use a scale from green to red with no text. |
| Ask the community how it describes its own language, and use that word. | Correct a community with a level from a database. |

### Common mistake

Reading the scale as a ranking of which languages deserve support. A level describes one thing, whether the language is passed on. The experts behind it listed nine factors to look at together, among them where people use the language, how it does in new media, and what the community feels about it. They warned that none of the factors should be used alone.<sup>11</sup> A language called "vulnerable" may need a keyboard more urgently than its label suggests, and a "critically endangered" one may have a class full of new learners. Use the level to understand a situation, then ask the community what would help.

***

## References

**Parent:** [Endangered language](endangered-language.md)

### Related terms and mentions

<details>

<summary>To look up a level: what does it measure, and what does each source say? (3)</summary>

* [Glottolog](glottolog.md): a free catalogue of languages. It has labels of its own, such as "shifting", so do not mix them with UNESCO's levels
* [L1 speakers](l1-speakers.md): the people who learned a language first, as children. The UNESCO scale looks at whether children still learn a language, and not at how many people speak it
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work that gives each language it lists a level of risk. The levels in the printed book are from 2010, so write the year beside them

</details>

<details>

<summary>To show and store a level: will people understand it, and where did it come from? (5)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. WCAG 2.2, the web accessibility standard, requires at Level A that colour is not the only sign, so write the level in words on a map
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a status label. Ask the community which word to show for the status of its language, because "extinct" can hurt people who are bringing their language back
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. If it has a status label for languages, say there which scale the label uses
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write the level, the name of the scale, the source and the year together
* [Source of truth](../../design-terms/source-of-truth.md): the place a team trusts for the current version of something. Store the name of the scale with each level, or two scales can get mixed

</details>

<details>

<summary>Backlinks: 4 pages that link to UNESCO endangerment scale</summary>

**Language & linguistic terms (4):** [Endangered language](endangered-language.md) · [Glottolog](glottolog.md) · [L1 speakers](l1-speakers.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

</details>

### Further learning

* Foundations: [Language Vitality and Endangerment (UNESCO, 2003)](https://ich.unesco.org/doc/src/00120-EN.pdf)
* Resource library: [GlottoScope (Glottolog)](https://glottolog.org/langdoc/status)

## Cited sources

1. "Six degrees of endangerment may be distinguished with regards to Intergenerational Language Transmission" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
2. "The language is spoken by all generations", "Most, but not all, children or families of a particular community speak their parental language", "The youngest speakers are in the great-grandparental generation, and the language is not used for everyday interactions" and "There is no one who can speak or remember the language" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
3. "Unsafe (4): Most but not all children or families of a particular community speak their language as their first language" and "Definitively endangered (3): The language is no longer being learned as the mother tongue by children in the home" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
4. "our team has met with objections to the term 'extinct'" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
5. "pentl’ach was listed as a “sleeping” language, a language with no active speakers" and "On November 17, 2023, pentl’ach was officially announced as a living language in B.C." - pentl’ach Language Reawakening, First Peoples' Cultural Council, November 30, 2023 [https://fpcc.ca/stories/pentlach-language/](https://fpcc.ca/stories/pentlach-language/)
6. "languages are plotted using a colour-coded system showing the degree of endangerment" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
7. The page's table lists "threatened", "shifting", "moribund" and "nearly extinct" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
8. "AES status: threatened", "Source: Campbell, Lyle and Lee, Nala Huiying and Okura, Eve and Simpson, Sean and Ueki, Kaori 2022" and "Vulnerable (20 percent certain, based on the evidence available)" - Wancho Naga, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/wanc1238](https://glottolog.org/resource/languoid/id/wanc1238). Glottolog gives the title of that source as "The Catalogue of Endangered Languages (ElCat)" [https://glottolog.org/resource/reference/id/569683](https://glottolog.org/resource/reference/id/569683)
9. "The Catalogue of Endangered Languages (ELCat) implements a metric of language vitality known as the Language Endangerment Index, or LEI", with four factors, among them "speaker numbers" and "intergenerational transmission" - Accessing the LEI using ELCat data, Gary Holton, January 25, 2019 [https://gmholton.github.io/elcat-data/ELCat.html](https://gmholton.github.io/elcat-data/ELCat.html)
10. "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element" - Success Criterion 1.4.1 Use of Color (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color)
11. "Taken together, these nine factors are especially useful for characterizing a language’s overall sociolinguistic situation" and "none of these factors should be used alone. A language that is ranked highly according to one criterion may deserve immediate and urgent attention due to other factors" - Language Vitality and Endangerment, UNESCO Ad Hoc Expert Group on Endangered Languages, 2003 [https://ich.unesco.org/doc/src/00120-EN.pdf](https://ich.unesco.org/doc/src/00120-EN.pdf)
