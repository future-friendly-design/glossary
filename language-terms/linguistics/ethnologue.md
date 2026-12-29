---
term: Ethnologue
slug: ethnologue
aliases:
  - 'Ethnologue: Languages of the World'
keywords:
  - 'Ethnologue: Languages of the World'
level: foundational
depth: core
summary: >-
  Ethnologue is a reference work, published by SIL Global, that catalogues the living languages of the world.
related:
  - language
  - glottolog
  - iso-639
  - l1-speakers
  - l2-speakers
  - unesco-atlas-of-the-worlds-languages-in-danger
  - sil
status: voice-passed
updated: 2026-12-29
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

Ethnologue is a reference work, published by [SIL Global](https://global.sil.org/), that catalogues the living languages of the world.<sup>1</sup>

People open it to find out where a [language](language.md) is used and how many people use it. It covers [sign languages](sign-language.md) as well as spoken ones.<sup>2</sup> It is a [website](https://www.ethnologue.com/) and a set of books. The first edition came out in 1951, and a new one is now published every year.<sup>3</sup> An entry can also say how a language is used, such as whether it is taught in schools.<sup>4</sup> Ethnologue also rates how [endangered](endangered-language.md) a language is.<sup>5</sup>

The website has a free version and a paid one, and they do not show the same information. The free version gives only a wide range for the number of people who use a language, such as 1 million to 1 billion. The complete entries need a paid subscription (checked December 28, 2026).<sup>6</sup>

Ethnologue is closely tied to [ISO 639-3](iso-639.md), the standard set of three-letter language codes, which SIL Global also looks after. That set started from older lists of codes, and most of the living languages added to them came from Ethnologue.<sup>7</sup>

It is often compared with [Glottolog](glottolog.md). Ethnologue is where you look for places and for the number of people who use a language. Glottolog is where you look for [dialects](dialect.md), [language families](language-family.md) and books about a language.

SIL Global is a faith-based nonprofit organization that used to be called SIL International.<sup>8</sup> It also makes free [fonts](../../programming-terms/fonts/font.md), many of them for languages that other fonts do not support well. These fonts have a page of their own, [SIL fonts](../../programming-terms/fonts/sil.md).

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), Ethnologue is part of the research behind language support, and is related to the content people read and the [language tags](../../programming-terms/internationalization-and-localization/language-tag.md) in the code, the short codes that say which language a text is in. It matters because one name, such as Arabic, can stand for several languages, and people may speak one of them and read another. So when your product adds a language, your team has to decide exactly which language the label text is written in, and which language tag that text gets. Ethnologue can help you tell the languages apart. It has an entry for each one, which says where it is used and by how many people,<sup>9</sup> though the free version gives only a wide range. When the text and its tag are right, people can read the labels, and a screen reader, software that reads a page aloud, can load the right pronunciation rules.<sup>10</sup>

A new language always changes the content. Some languages also need another font. When a language is written in a different [text direction](../writing-systems-and-scripts/text-direction.md) from the languages you already have, [component](../../design-terms/component.md) and page layouts change too. For text that runs from [right to left](../writing-systems-and-scripts/right-to-left.md) (RTL), most of these layouts have to be mirrored. So before your team starts that work, use Ethnologue to check exactly which language it is for.

Say your product team wants to add Arabic for people in Egypt. You open Ethnologue to see which languages are used there. It lists 21,<sup>11</sup> and in its entry for Egypt, Egyptian Arabic has the most people.<sup>12</sup> So Egyptian Arabic looks like the right language for your labels. But Ethnologue also says that Egyptian Arabic is not known to be taught in schools,<sup>13</sup> and that Standard Arabic is used for teaching.<sup>14</sup> So people in Egypt may speak Egyptian Arabic and read Standard Arabic.

The team behind [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of facts about languages, says to use Standard Arabic for the text in an interface, with the language tag `ar`.<sup>15</sup> A voice assistant is different. It has to understand the Arabic that people speak, so Egyptian Arabic may be the better choice there.

So Ethnologue can show you which languages to ask about, but not which one people want to read, hear or watch. Ask them before you decide. Some languages are written in more than one [script](../writing-systems-and-scripts/script.md), so ask about that too.

Ethnologue also does not show how much work a language is for your team. For a product in English, Arabic is usually a much bigger job than French. The [Arabic script](../writing-systems-and-scripts/arabic-script.md) runs from right to left. Most of its letters [join](../writing-systems-and-scripts/joining.md), so you need a font and software that can [join them](../../programming-terms/text-shaping-and-layout/text-shaping.md). To see what your language needs, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

You can also use Ethnologue to check a language code. Two languages can share a name, so open the entry for the code and make sure that it is the language you mean.<sup>16</sup> The codes there have three letters. If the language also has a two-letter code, use that one in the language tag.<sup>17</sup> Some languages use the code of a [larger group](macrolanguage.md), such as `zh` for Mandarin Chinese and `ar` for Standard Arabic.<sup>18</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Compare a number from Ethnologue with a second source, such as a census. The CLDR team calls Ethnologue a great source to use with some caution, because many of its population figures are out of date or not well supported.<sup>19</sup> | Treat the number as the number of people who will use your product, or use a small number as the reason to leave a community out. |
| In your [documentation](../../design-terms/design-systems/documentation.md), write the edition and the year beside the number. Say whether it counts [L1 speakers](l1-speakers.md) (who learned the language first), [L2 speakers](l2-speakers.md) (who learned it later) or both. Ethnologue gives the two groups separately when it has the data.<sup>20</sup> | Write "according to Ethnologue" with no year. |

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To read a number of speakers: who was counted, and can you trust it? (3)</summary>

* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write the edition and the year beside every number, because a new edition comes out each year
* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first. People may read and write in another language, so ask them which one
* [L2 speakers (second language)](l2-speakers.md): the people who learned a language later. Check whether a number includes them before you compare two languages

</details>

<details>

<summary>To check a fact in another catalogue: do the sources agree? (3)</summary>

* [Endangered language](endangered-language.md): a language at risk of falling out of use. Ethnologue gives a rating, but ask the community before you show one in a product
* [Glottolog](glottolog.md): a free catalogue of languages, dialects and families. Go there for dialects, language families and books about a language, and to Ethnologue for places and for the number of people who use a language
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work on endangered languages. Use it to see how a language was described in 2010, and not for how things are today

</details>

<details>

<summary>To go from a name to a product: which code and formats go with the language? (6)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. Its team tells people to check a code in Ethnologue and in other sources before they use it, because two languages can share a name
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Its components show text in every language of the product, so settle which language that text is in before you write the labels. In Egypt, Egyptian Arabic has the most people, but text is usually in Standard Arabic
* [ISO 639](iso-639.md): the standard for language codes. Ethnologue uses the codes of its three-letter set, ISO 639-3. Two languages can share a name, so check that the code is for the language you mean
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): the code for the language of a web page. It can be shorter than the three-letter code in Ethnologue, so look the tag up and do not copy the Ethnologue code into it
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language, and often a place, which sets how dates and numbers are written. A speaker number does not tell you which one to choose
* [Macrolanguage](macrolanguage.md): a group of close languages with one code for the group. Arabic is one. Ethnologue has an entry for Egyptian Arabic, `arz`, but text for people in Egypt is usually in Standard Arabic, and its tag is `ar`

</details>

<details>

<summary>To plan the work: what changes besides the content? (6)</summary>

* [Arabic script](../writing-systems-and-scripts/arabic-script.md): used to write Arabic and many other languages, from right to left. Read it before you plan the work, because the font, the line height, and the component and page layouts can all change
* [Component](../../design-terms/component.md): a reusable piece of a user interface. When a language is written in a different direction, check the layout of each one
* [Joining](../writing-systems-and-scripts/joining.md): a script rule that connects letters, as in Arabic. Test a real word, because a font can have every letter and still not join them
* [Right-to-left](../writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew, often called RTL. Read it when you add an RTL language, because Ethnologue does not show that most layouts then have to be mirrored
* [Text direction](../writing-systems-and-scripts/text-direction.md): the direction a script is read and written in. Check it before you plan the work, because a new direction changes component and page layouts too
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. Your design tools and your product both have to do it, so test the same words in each

</details>

<details>

<summary>To choose a font: which script do people read, and does the font have it? (3)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. The number of people who use a language says nothing about fonts, so check that yours has every symbol the language needs
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Ask speakers which one they want to read on a screen, because a speaker number does not say
* [SIL fonts](../../programming-terms/fonts/sil.md): fonts from SIL Global, the organization that also publishes Ethnologue. SIL has free fonts for many scripts, so look there when your font is missing symbols that a language needs

</details>

<details>

<summary>To know what you are looking up: is it a language, a dialect or a family? (3)</summary>

* [Dialect](dialect.md): a form of a language that one group of people uses. To look one up, start with Glottolog, which gives many of them an ID
* [Language family](language-family.md): a group of languages that developed from the same earlier one. For a family tree with an ID for each family, use Glottolog
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body instead of the voice. Ethnologue lists many of them as languages, so look it up by its own name, and not under the spoken language of the country

</details>

<details>

<summary>Backlinks: 8 pages that link to Ethnologue</summary>

**Language & linguistic terms (6):** [Glottolog](glottolog.md) · [ISO 639](iso-639.md) · [L1 speakers (first language)](l1-speakers.md) · [L2 speakers (second language)](l2-speakers.md) · [Language](language.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)

**Font terms (1):** [SIL fonts](../../programming-terms/fonts/sil.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [Ethnologue](https://www.ethnologue.com/)
* Foundations: [Picking the Right Language Identifier (Unicode CLDR)](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)

## Cited sources

1. "is the comprehensive reference work that catalogs all known living languages" - Ethnologue, SIL Global [https://www.sil.org/resources/publications/ethnologue](https://www.sil.org/resources/publications/ethnologue)
2. "This edition of Ethnologue lists 159 living sign languages" - Methodology, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/methodology/](https://www.ethnologue.com/methodology/)
3. "The first edition in 1951 was 10 mimeographed pages" and "Today Ethnologue is published annually in three volumes" - Ethnologue, SIL Global [https://www.sil.org/resources/publications/ethnologue](https://www.sil.org/resources/publications/ethnologue)
4. "Language development gives information about literacy rates, use in education" - Methodology, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/methodology/](https://www.ethnologue.com/methodology/)
5. "an estimate of the overall development versus endangerment of the language using the EGIDS scale" - Methodology, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/methodology/](https://www.ethnologue.com/methodology/)
6. "1M–1B people use this language" and "Upgrade to an Essentials or Standard subscription for unlimited access to Ethnologue’s complete collection of country and language profiles" - Egyptian Arabic, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/language/arz/](https://www.ethnologue.com/language/arz/)
7. "The large number of living languages in the initial inventory of ISO 639-3 beyond those already included in ISO 639-2 was derived primarily from Ethnologue (15th edition)" - About ISO 639-3, SIL Global [https://iso639-3.sil.org/about](https://iso639-3.sil.org/about)
8. "SIL Global (previously SIL International) is a global, faith-based nonprofit that works with local communities around the world to develop language solutions" - About, SIL Global [https://software.sil.org/about/](https://software.sil.org/about/)
9. "User population gives the number of people in the country who use this language" - Methodology, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/methodology/](https://www.ethnologue.com/methodology/)
10. "Screen readers can load the correct pronunciation rules." - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
11. "Explore Egyptian Arabic and 20 other languages used in Egypt" - Egyptian Arabic, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/language/arz/](https://www.ethnologue.com/language/arz/)
12. "it would be a mistake to look at the Ethnologue entry for Egypt and conclude that the right language subtag for the Arabic used in Egypt is ‘arz’, which has the largest population" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
13. "It is not known to be taught in schools" - Egyptian Arabic, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/language/arz/](https://www.ethnologue.com/language/arz/)
14. "It is used as a language of instruction in education" - Standard Arabic, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/language/arb/](https://www.ethnologue.com/language/arb/)
15. "the right code is ‘ar’, Standard Arabic, which would be the one used for document and UI translation" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
16. "There are many other cases where the same name is used for different languages" and "Click on the Ethnologue link and you get to the corresponding Ethnologue entry. Verify that is indeed the language" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
17. "Once you have the right three-letter code, you are still not done" and "Use the two-letter code if there is one" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
18. "Unicode language and locale identifiers always use the Macrolanguage to identify the predominant form. Thus the Macrolanguage subtag ‘zh’ (Chinese) is used instead of ‘cmn’ (Mandarin)" and "the right code is ‘ar’, Standard Arabic" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
19. "The Ethnologue is a great source of information, but it must be approached with a certain degree of caution. Many of the population figures are out of date or not well substantiated" - Picking the Right Language Identifier, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code](https://cldr.unicode.org/index/cldr-spec/picking-the-right-language-code)
20. "broken down into first and second language users when the data are available" - Methodology, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/methodology/](https://www.ethnologue.com/methodology/)
