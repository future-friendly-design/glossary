---
term: Glottolog
slug: glottolog
aliases: []
level: foundational
depth: core
summary: >-
  Glottolog is a free online catalogue of the world's languages, dialects and language families.
related:
  - language
  - ethnologue
  - iso-639-3
  - dialect
  - language-family
  - unesco-atlas-of-the-worlds-languages-in-danger
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Glottolog
    url: https://glottolog.org/
    type: authority
  - title: About Languoids (Glottolog)
    url: https://glottolog.org/glottolog/glottologinformation
    type: authority
child_of: language
contrasts_with:
  - ethnologue
license: CC-BY-4.0
tags:
  - language-linguistics
  - reference-sources
---

# Glottolog

## Definition

Glottolog is a free online catalogue of the world's languages, dialects and language families.<sup>1</sup>

Every entry has its own ID, called a glottocode. For example, English is `stan1293`,<sup>2</sup> and Canadian English has a code of its own, `cana1268`.<sup>3</sup> A glottocode always has eight characters. The first four are lower-case letters or digits, and the last four are digits.<sup>4</sup> [ISO 639-3](iso-639-3.md), the standard set of three-letter language codes, has one code for English, `eng`, and no separate code for a [dialect](dialect.md).

Glottolog arranges its entries as a family tree, based on research into how languages are related.<sup>5</sup> Each [language family](language-family.md) has a glottocode too. Glottolog also lists works that describe a [language](language.md), such as grammars, dictionaries and word lists.<sup>6</sup> The Max Planck Institute for Evolutionary Anthropology, a research institute in Germany, runs it.<sup>7</sup>

It is often compared with [Ethnologue](ethnologue.md), which is where people look for the number of speakers.

### Why it matters in design systems

Glottolog helps most when a two-letter or three-letter language code is not exact enough, or when a team needs to learn about a language that few design resources mention. Here is what it can affect:

* **Labels on recordings and archives.** A voice assistant, an oral history site or a museum archive may need to say which dialect a recording is in. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), the code that tells a browser which language a text is in, can name some regional forms, such as `en-CA` for English as used in Canada. Glottocodes, the IDs that Glottolog gives to its entries, cover many more dialects, so store one beside the tag.
* **Research before you add a language.** The grammars and dictionaries it lists can show how a language is written, so you can check its [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing it, and your [font coverage](../../programming-terms/fonts/font-coverage.md) before you design. Glottolog pays special attention to lesser-known languages.<sup>8</sup>
* **Sources in your documentation.** Anyone can open a Glottolog page without paying, and its licence, Creative Commons Attribution 4.0, lets you reuse the data if you give credit.<sup>9</sup> That makes it easy to cite in your [documentation](../../design-terms/design-systems/documentation.md).
* **The decision about what counts as one language.** Catalogues do not always agree. Ethnologue once listed a language called Yarsun, and Glottolog's editors say there is not enough evidence that it was ever a separate language.<sup>10</sup> If two sources disagree about a language in your product, ask its speakers.

### Do and don't

| Do | Don't |
| --- | --- |
| Keep a glottocode in a field of its own. | Put a glottocode in the `lang` attribute. The value there has to be a language tag.<sup>11</sup> |
| Write the version you used, such as Glottolog 5.4. | Treat the family tree as final. The editors say that it can change as research continues.<sup>12</sup> |
| Check the name and the details of a dialect with people who speak it. | Rely on the list of dialects alone. The editors say that it has many errors they have not been able to correct yet.<sup>13</sup> |
| Look up the [script](../writing-systems-and-scripts/script.md) and the [locale](../../programming-terms/internationalization-and-localization/locale.md) separately. | Expect a glottocode to say how text should look, or how dates and numbers are written. |

The first row follows from the HTML standard. The other rows are advice.

***

### Related terms and mentions

These terms help with the next question you may have:

* **To understand what it lists** (is this entry a language, a dialect or a family?): [Dialect](dialect.md) · [Language family](language-family.md)
* **To find speaker numbers and levels of risk** (how many people use the language, and are children learning it?): [Ethnologue](ethnologue.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md)
* **To label the language in code** (which code goes in the page?): [ISO 639-3](iso-639-3.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md)
* **To plan the written text** (how is the language written, and does the font have every symbol?): [Orthography](../writing-systems-and-scripts/orthography.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md)

This page is part of [Language & linguistics](./).

<details>

<summary>Backlinks: 15 pages that link to Glottolog</summary>

**Language & linguistic terms (7):** [Dialect](dialect.md) · [Ethnologue](ethnologue.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Language family](language-family.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Writing systems & script terms (2):** [Orthography](../writing-systems-and-scripts/orthography.md) · [Script](../writing-systems-and-scripts/script.md)

**Design systems (1):** [Documentation](../../design-terms/design-systems/documentation.md)

**Font terms (1):** [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Internationalization & localization terms (3):** [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further reading

* Foundations: [Glottolog](https://glottolog.org/)
* Foundations: [About Languoids (Glottolog)](https://glottolog.org/glottolog/glottologinformation)

### Sources

1. "Glottolog provides a comprehensive catalogue of the world's languages, language families and dialects" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
2. "Glottocode: stan1293 ISO 639-3: eng" - English, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/stan1293](https://glottolog.org/resource/languoid/id/stan1293)
3. "Glottocode: cana1268" - Canadian English, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/cana1268](https://glottolog.org/resource/languoid/id/cana1268)
4. "consisting of four alphanumeric characters (i.e. lowercase letters or decimal digits) and four decimal digits" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
5. "The languoids are organized via a genealogical classification (the Glottolog tree) that is based on available historical-comparative research" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
6. "references of descriptive works such as grammars, dictionaries, word lists, texts etc" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
7. "Glottolog is an initiative of the Max Planck Institute for Evolutionary Anthropology, Leipzig" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
8. "Comprehensive reference information for the world's languages, especially the lesser known languages" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
9. "is licensed under a Creative Commons Attribution 4.0 International License" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
10. "Yarsun was once claimed by Ethnologue to be an Austronesian language of northern New Guinea" and "recent research provided insufficient evidence that such a language ever existed in the sense of being distinct from every other language" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
11. "Its value must be a valid BCP 47 language tag, or the empty string" - HTML Standard, WHATWG: The lang and xml:lang attributes [https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes](https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes)
12. "the classifications are subject to change as scholarship and interest in those languages increase" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
13. "contains numerous errors and inconsistencies which we are aware of, but have not yet had the resources to systematically correct" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
