---
term: Language family
slug: language-family
aliases: []
level: foundational
depth: deep
summary: A language family is a group of languages that all developed from the same earlier language, called their proto-language.
related:
  - language
  - macrolanguage
  - iso-639
  - dialect
  - glottolog
status: voice-passed
updated: 2026-12-30
contributors:
  - sam-gordashko
further_reading:
  - title: 'Glottolog: Language families'
    url: https://glottolog.org/glottolog/family
    type: authority
child_of: language
contrasts_with:
  - macrolanguage
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Language family

## Definition

A language family is a group of languages that all developed from the same earlier language, called their proto-language.<sup>1</sup>

For example, Hindi, Russian, Spanish and English all belong to the Indo-European family.<sup>2</sup> They sound very different today, but they share a common ancestor.

A family is about history. A [macrolanguage](macrolanguage.md) is a much closer group, whose languages also count as one [language](language.md) for some uses. A [dialect](dialect.md) is smaller again, because it is a variety of one language. Over time, dialects can grow so far apart that they become separate languages, and that is one way a family grows.<sup>3</sup>

Some languages have no known relatives. They are called isolates,<sup>4</sup> and Basque is one example.<sup>5</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a language family is part of the research behind language support (the work that lets people use a product in their own language), and is related to the languages in your product and to the translation of its text. A language family is like a map of how languages are related. The map is most useful to a design system when a team works with many languages at once, such as a long list of languages or a set of translations.

The map shows history, and not how a language is written. Hindi and Urdu are both in the Indo-European family,<sup>6</sup> so a team that supports Hindi may expect Urdu to be a small step. But Hindi is written in [Devanagari](../writing-systems-and-scripts/devanagari.md),<sup>7</sup> and Urdu in the [Arabic script](../writing-systems-and-scripts/arabic-script.md),<sup>8</sup> so a [font](../../programming-terms/fonts/font.md) chosen for Hindi may not work for Urdu. The Arabic script runs from right to left,<sup>9</sup> so most of the page has to be mirrored, and its components have to work in both directions. English and Spanish, two more languages of the family, use the [Latin script](../writing-systems-and-scripts/latin-script.md) and may be able to share a font, while a font for Russian has to cover [Cyrillic](../writing-systems-and-scripts/cyrillic.md).<sup>10</sup> One family can use many [scripts](../writing-systems-and-scripts/script.md), so the script has to be looked up for each language.

The family can help with translation. Translation software for a language with little data can improve when it also learns from a similar language that has more.<sup>11</sup> The same family is a natural place to look for such a language. The text on the screen still needs a check by somebody who reads the language, because every word can be correct and the message can still be wrong, as the page on [localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) shows.

The family can also help to group a long list. [Glottolog](glottolog.md), a free online catalogue of languages, places most languages in a family tree, so an archive or a library site can let people who study languages filter by family. In a language picker, people look for their own language. Some lists put a shared name first, such as "Kurdish (Sorani)",<sup>12</sup> so that related languages sit together.<sup>13</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Give each [writing system](../writing-systems-and-scripts/writing-system.md) of a language its own row in your list of supported languages, with its [text direction](../writing-systems-and-scripts/text-direction.md), [font coverage](../../programming-terms/fonts/font-coverage.md) and [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md). | Plan the work for a language from the needs of another one in its family. |
| Ask people which other language they want to see when theirs is not available. | Show a language from the same family and expect them to read it. |
| Say where a classification comes from, because researchers still revise the families.<sup>14</sup> | Present a family tree as settled fact. |

### Common mistake

Thinking that two languages are related because they share a script. Japanese and Mandarin Chinese both use [Han characters](../writing-systems-and-scripts/han-characters.md), but they belong to different families.<sup>15</sup>

Look up the family and the script separately. The family tells you about the history of a language, and the script and the rules for writing the language tell you what the screen has to show.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To tell it apart from other ways to group languages: is it about history, or about something else? (3)</summary>

* [Agglutinative language](agglutinative-language.md): a language that builds words by adding small parts. The name is about how words are built and not about history, so do not guess the length of words from the family
* [Dialect](dialect.md): a form of a language that one group of people uses. It is much smaller than a family: one form of a single language
* [Macrolanguage](macrolanguage.md): a group of close languages with one code for the whole group. The languages of a family can be much further apart, and in both cases one translation may not serve them all

</details>

<details>

<summary>To look up a family: where do the names and the codes come from? (2)</summary>

* [Glottolog](glottolog.md): a free catalogue that places most languages in a family tree. When you let people filter by family, take the names from it, and say which version you used
* [ISO 639](iso-639.md): the standard for language codes. Its largest set, ISO 639-3, has none for a family, so do not look for one there. Another set, ISO 639-5, has codes for families

</details>

<details>

<summary>To check what the screen has to show: which script does each language use? (6)</summary>

* [Arabic script](../writing-systems-and-scripts/arabic-script.md): used to write Urdu, among others. Urdu is in the same family as English, and its layout runs from right to left
* [Cyrillic script](../writing-systems-and-scripts/cyrillic.md): used to write Russian, among others. Russian and English are in the same family, and one font may not cover both
* [Devanagari script](../writing-systems-and-scripts/devanagari.md): used to write Hindi, among others. Hindi and Urdu are in the same family and may need different fonts
* [Han characters script](../writing-systems-and-scripts/han-characters.md): used in both Chinese and Japanese. The two languages are in different families, so a shared script does not prove that languages are related
* [Latin script](../writing-systems-and-scripts/latin-script.md): used to write English and Spanish, among others. They may be able to share a font, but check the letters, marks and punctuation of each one
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Look it up separately from the family, because the family says nothing about what the screen has to show

</details>

<details>

<summary>To plan each language: what goes in your list for it? (7)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Plan each language on its own, because one family can need several fonts and both text directions
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Choose it by script and language, and not by language family
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check it for each language, even when two of them are closely related
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to one language and place. Translation software may do better when it learns from a related language, and people still have to test the result
* [Text direction](../writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Text can run in different directions in two languages of one family
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Text in Hindi and Urdu needs much more of it than text in English, so test with real words
* [Writing system](../writing-systems-and-scripts/writing-system.md): a script together with the orthography of one language. Give each writing system its own row in your list of supported languages, because a language can have more than one

</details>

<details>

<summary>Backlinks: 13 pages that link to Language family</summary>

**Language & linguistic terms (8):** [Agglutinative language](agglutinative-language.md) · [Dialect](dialect.md) · [Ethnologue](ethnologue.md) · [Glottolog](glottolog.md) · [ISO 639](iso-639.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Macrolanguage](macrolanguage.md)

**Writing systems & script terms (5):** [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Latin script](../writing-systems-and-scripts/latin-script.md)

</details>

### Further learning

* Foundations: [Glottolog: Language families](https://glottolog.org/glottolog/family)

## Cited sources

1. "A language family is a set of languages that descended from one single ancestral language and are therefore genealogically related. The ancestral language is often referred to as the protolanguage of that family." - Language Families, Olga Krasnoukhova, The SAGE Encyclopedia of Human Communication Sciences and Disorders (submitted manuscript, Leiden University) [https://hdl.handle.net/1887/3166339](https://hdl.handle.net/1887/3166339)
2. Hindi, Urdu, Russian, Spanish and English are each listed under Indo-European, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/indo1319](https://glottolog.org/resource/languoid/id/indo1319)
3. "the dialects would diverge to a degree that they are no longer mutually intelligible, thus starting to be separate languages" - Language Families, Olga Krasnoukhova, The SAGE Encyclopedia of Human Communication Sciences and Disorders (submitted manuscript, Leiden University) [https://hdl.handle.net/1887/3166339](https://hdl.handle.net/1887/3166339)
4. "A language which, by this principle, does not belong to the same family as any other language is also called an isolate." - Glottolog 5.4, About languoids [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
5. Basque is listed with no family above it, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/basq1248](https://glottolog.org/resource/languoid/id/basq1248)
6. Hindi and Urdu are both listed under Indo-European, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/indo1319](https://glottolog.org/resource/languoid/id/indo1319)
7. "The Devanagari script is used for writing classical Sanskrit and its modern historical derivative, Hindi." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
8. "has been extended to represent a number of other languages, such as Persian, Urdu, Pashto, Sindhi, and Uyghur" - The Unicode Standard, Version 18.0, Chapter 9: Middle East-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
9. "The Arabic script is written from right to left." - The Unicode Standard, Version 18.0, Chapter 9: Middle East-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
10. "Russian is written with a subset of the Cyrillic script" - Internationalization Glossary: script, W3C [https://www.w3.org/TR/i18n-glossary/](https://www.w3.org/TR/i18n-glossary/)
11. "the proposed similar-language regularization method improves over other adaptation methods". The method trains on "both a LRL of interest and a similar high-resourced language" (LRL means low-resourced language) - Rapid Adaptation of Neural Machine Translation to New Languages, Graham Neubig and Junjie Hu, 2018 [https://arxiv.org/abs/1808.04189](https://arxiv.org/abs/1808.04189)
12. "Kurdish (Sorani)" - Language/Locale Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/languagelocale-names](https://cldr.unicode.org/translation/displaynames/languagelocale-names)
13. "puts the family name first so it will be grouped in a menu together with other languages of the same family" - Language/Locale Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/languagelocale-names](https://cldr.unicode.org/translation/displaynames/languagelocale-names)
14. "the classifications are subject to change as scholarship and interest in those languages increase" - Glottolog 5.4, About languoids [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
15. Japanese is listed under Japonic, and Mandarin Chinese under Sino-Tibetan, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/nucl1643](https://glottolog.org/resource/languoid/id/nucl1643) and [https://glottolog.org/resource/languoid/id/mand1415](https://glottolog.org/resource/languoid/id/mand1415)
