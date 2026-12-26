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
  - iso-639-3
  - dialect
  - glottolog
status: voice-passed
version_added: 0.1
updated: 2026-12-26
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

For example, Hindi, Russian, Spanish and English all belong to the Indo-European family.<sup>2</sup> They sound and look very different today, but they share a common ancestor.

A family is about history. A [macrolanguage](macrolanguage.md) is a much closer group, whose languages also count as one [language](language.md) for some uses. A [dialect](dialect.md) is smaller again, because it is a variety of one language. Over time, dialects can grow so far apart that they become separate languages, and that is one way a family grows.<sup>3</sup>

Some languages have no known relatives. They are called isolates,<sup>4</sup> and Basque is one example.<sup>5</sup>

### Why it matters in design systems

A language family is like a map of how languages are related. Its relationships with a [design system](../../design-terms/design-system.md) are strongest when a team works with many languages at once, such as a long list of languages, a set of translations or a plan for which languages to support next. For example:

* **Search, filters and long lists.** On an archive or library site, people who study languages may want to browse by family. [Glottolog](glottolog.md), a free online catalogue of languages, places each language in a family tree, so the names for a filter can come from there. In a language picker, people look for their own language. Some lists put a shared name first, such as "Kurdish (Sorani)",<sup>6</sup> so that related languages sit together.<sup>7</sup>
* **Machine translation.** Translation software for a language with little data can improve when it also learns from a similar language that has more.<sup>8</sup> The same family is a natural place to look for one. The text on the screen still needs a check by somebody who uses the language.
* **Fonts and layout.** Check these language by language, because one family can use many [scripts](../writing-systems-and-scripts/script.md). In the Indo-European family, English and Spanish use the [Latin script](../writing-systems-and-scripts/latin-script.md) and may be able to share a [font](../../programming-terms/fonts/font.md). Russian needs a font for [Cyrillic](../writing-systems-and-scripts/cyrillic.md),<sup>9</sup> and Hindi needs one for [Devanagari](../writing-systems-and-scripts/devanagari.md).<sup>10</sup> Urdu is written in the [Arabic script](../writing-systems-and-scripts/arabic-script.md),<sup>11</sup> from right to left,<sup>12</sup> so the layout changes too. In a list of supported languages, give each language its own row, with its [writing system](../writing-systems-and-scripts/writing-system.md), [text direction](../writing-systems-and-scripts/text-direction.md), [font coverage](../../programming-terms/fonts/font-coverage.md) and [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md).

### Do and don't

This table is advice, not a requirement.

| Do | Don't |
| --- | --- |
| Ask people which other language they want to see when theirs is not available. | Show a related language and expect them to read it. |
| Say where a classification comes from, because researchers still revise the families.<sup>13</sup> | Present a family tree as settled fact. |

### Common mistake

Thinking that two languages are related because they share a script. Japanese and Mandarin Chinese are both written with [Han characters](../writing-systems-and-scripts/han-characters.md), but they belong to different families.<sup>14</sup>

Look up the family and the script separately. The family tells you about the history of a language, and the script tells you what the screen has to show.

***

### Related terms and mentions

These terms help with the next question you may have:

* **To tell it apart from similar terms** (how close are the languages?): [Macrolanguage](macrolanguage.md) · [Dialect](dialect.md) · [Language](language.md)
* **To check what the screen has to show** (which script does each language use?): [Script](../writing-systems-and-scripts/script.md) · [Writing system](../writing-systems-and-scripts/writing-system.md) · [Text direction](../writing-systems-and-scripts/text-direction.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)
* **To look up a family** (who are the relatives of this language?): [Glottolog](glottolog.md)
* **To see another way to group languages** (do they share a history, or only build words the same way?): [Agglutinative language](agglutinative-language.md)

This page is part of [Language & linguistics](./).

<details>

<summary>Backlinks: 19 pages that link to Language family</summary>

**Language & linguistic terms (7):** [Agglutinative language](agglutinative-language.md) · [Dialect](dialect.md) · [Glottolog](glottolog.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Macrolanguage](macrolanguage.md)

**Writing systems & script terms (8):** [Arabic script](../writing-systems-and-scripts/arabic-script.md) · [Cyrillic script](../writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../writing-systems-and-scripts/devanagari.md) · [Han characters script](../writing-systems-and-scripts/han-characters.md) · [Latin script](../writing-systems-and-scripts/latin-script.md) · [Script](../writing-systems-and-scripts/script.md) · [Text direction](../writing-systems-and-scripts/text-direction.md) · [Writing system](../writing-systems-and-scripts/writing-system.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Text shaping & layout terms (1):** [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

</details>

### Further reading

* Foundations: [Glottolog: Language families](https://glottolog.org/glottolog/family)

### Sources

1. "A language family is a set of languages that descended from one single ancestral language and are therefore genealogically related. The ancestral language is often referred to as the protolanguage of that family." - Language Families, Olga Krasnoukhova, The SAGE Encyclopedia of Human Communication Sciences and Disorders (submitted manuscript, Leiden University) [https://hdl.handle.net/1887/3166339](https://hdl.handle.net/1887/3166339)
2. Hindi, Urdu, Russian, Spanish and English are each listed under Indo-European, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/indo1319](https://glottolog.org/resource/languoid/id/indo1319)
3. "the dialects would diverge to a degree that they are no longer mutually intelligible, thus starting to be separate languages" - Language Families, Olga Krasnoukhova, The SAGE Encyclopedia of Human Communication Sciences and Disorders (submitted manuscript, Leiden University) [https://hdl.handle.net/1887/3166339](https://hdl.handle.net/1887/3166339)
4. "A language which, by this principle, does not belong to the same family as any other language is also called an isolate." - Glottolog 5.4, About languoids [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
5. Basque is listed with no family above it, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/basq1248](https://glottolog.org/resource/languoid/id/basq1248)
6. "Kurdish (Sorani)" - Language/Locale Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/languagelocale-names](https://cldr.unicode.org/translation/displaynames/languagelocale-names)
7. "puts the family name first so it will be grouped in a menu together with other languages of the same family" - Language/Locale Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/languagelocale-names](https://cldr.unicode.org/translation/displaynames/languagelocale-names)
8. "the proposed similar-language regularization method improves over other adaptation methods". The method trains on "both a LRL of interest and a similar high-resourced language" (LRL means low-resourced language) - Rapid Adaptation of Neural Machine Translation to New Languages, Graham Neubig and Junjie Hu, 2018 [https://arxiv.org/abs/1808.04189](https://arxiv.org/abs/1808.04189)
9. "Russian is written with a subset of the Cyrillic script" - Internationalization Glossary: script, W3C [https://www.w3.org/TR/i18n-glossary/](https://www.w3.org/TR/i18n-glossary/)
10. "The Devanagari script is used for writing classical Sanskrit and its modern historical derivative, Hindi." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
11. "has been extended to represent a number of other languages, such as Persian, Urdu, Pashto, Sindhi, and Uyghur" - The Unicode Standard, Version 18.0, Chapter 9: Middle East-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
12. "The Arabic script is written from right to left." - The Unicode Standard, Version 18.0, Chapter 9: Middle East-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/)
13. "the classifications are subject to change as scholarship and interest in those languages increase" - Glottolog 5.4, About languoids [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
14. Japanese is listed under Japonic, and Mandarin Chinese under Sino-Tibetan, read on 26 December 2026 - Glottolog 5.4 [https://glottolog.org/resource/languoid/id/nucl1643](https://glottolog.org/resource/languoid/id/nucl1643) and [https://glottolog.org/resource/languoid/id/mand1415](https://glottolog.org/resource/languoid/id/mand1415)
