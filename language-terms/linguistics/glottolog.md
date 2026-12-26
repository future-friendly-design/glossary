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

Glottolog, a free catalogue of the world's languages, dialects and language families, helps most when a two-letter or three-letter language code is not exact enough, or when a team needs to learn about a language that few design resources mention.

A voice assistant, an oral history site or a museum archive may have a recording in a dialect, the form of a language that one group of people uses. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), the code that tells a browser which language a text is in, can name some regional forms, such as `en-CA` for English as used in Canada. Glottocodes, the IDs that Glottolog gives to its entries, cover many more dialects. So the recording may need a glottocode as well as a language tag, and the product's data needs one more field to hold it. With that field, the product can let people filter the recordings by dialect.

Glottolog can also be the first step towards a font. It lists grammars and dictionaries, and those can show how a language is written. The rules for writing it, its [orthography](../writing-systems-and-scripts/orthography.md), tell you which symbols the text needs. Then you can check your [font coverage](../../programming-terms/fonts/font-coverage.md), which is whether your font has them all. Glottolog pays special attention to lesser-known languages.<sup>8</sup>

A mistake in a catalogue can also end up in a product. Ethnologue once listed a language called Yarsun, and Glottolog's editors say there is not enough evidence that it was ever a separate language.<sup>9</sup> So your [documentation](../../design-terms/design-systems/documentation.md) should say where each fact came from. A fact from Glottolog is easy to check, because anyone can open its pages without paying. Its licence, Creative Commons Attribution 4.0, lets you reuse the data if you give credit.<sup>10</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Keep a glottocode in a field of its own. | Put a glottocode in the `lang` attribute. The value there has to be a language tag.<sup>11</sup> |
| Write the version of Glottolog you used, such as Glottolog 5.4. | Treat its family tree as final. The editors say that it can change as research continues.<sup>12</sup> |
| Check what Glottolog says about a dialect with people who speak it. Ask them too when another catalogue disagrees. | Rely on its list of dialects alone. The editors say that it has many errors they have not been able to correct yet.<sup>13</sup> |
| Look up the [script](../writing-systems-and-scripts/script.md) and the [locale](../../programming-terms/internationalization-and-localization/locale.md) separately. | Expect a glottocode to say how text should look, or how dates and numbers are written. |

The first row follows from the HTML standard. The other rows are advice.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To understand what it lists: is this entry a language, a dialect or a family? (2)</summary>

* [Dialect](dialect.md): a form of a language that one group of people uses. Glottolog gives many of them an ID, but its editors say that its list of dialects has many errors, so check with speakers
* [Language family](language-family.md): a group of languages that developed from the same earlier one. The family tree in Glottolog can change as research continues, so write down the version you used

</details>

<details>

<summary>To check a fact in another source: how many people use the language, and is it at risk? (3)</summary>

* [Ethnologue](ethnologue.md): a catalogue of living languages. Go there for the number of speakers, and expect that some of its information may need a paid subscription
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work on endangered languages. Glottolog uses it as one source for its status labels, so the two are not always separate evidence
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels of risk. Glottolog uses other labels, such as "shifting", so store the name of the scale beside each label

</details>

<details>

<summary>To label and record the language: which code or note goes where? (4)</summary>

* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. You can reuse Glottolog's data there if you give credit. Write down the version too
* [ISO 639-3](iso-639-3.md): the standard set of three-letter language codes. It has one code for English, and Glottolog also has IDs for many dialects of English
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): the code that goes in the `lang` attribute of a web page. A Glottolog ID never goes there, so keep it in a field of its own
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place. It sets how dates and numbers look, and a Glottolog ID does not

</details>

<details>

<summary>To plan the written text: how is the language written, and does the font have every symbol? (3)</summary>

* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Use the grammars and dictionaries that Glottolog lists to find out which ones the language needs
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. A grammar or a dictionary listed in Glottolog can show them when nobody on your team reads the language
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. A Glottolog ID does not say which one a text uses, so look it up separately

</details>

<details>

<summary>Backlinks: 13 pages that link to Glottolog</summary>

**Language & linguistic terms (7):** [Dialect](dialect.md) · [Ethnologue](ethnologue.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Language family](language-family.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Design systems (1):** [Documentation](../../design-terms/design-systems/documentation.md)

**Font terms (1):** [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Internationalization & localization terms (3):** [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [Glottolog](https://glottolog.org/)
* Foundations: [About Languoids (Glottolog)](https://glottolog.org/glottolog/glottologinformation)

## Cited sources

1. "Glottolog provides a comprehensive catalogue of the world's languages, language families and dialects" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
2. "Glottocode: stan1293 ISO 639-3: eng" - English, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/stan1293](https://glottolog.org/resource/languoid/id/stan1293)
3. "Glottocode: cana1268" - Canadian English, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/cana1268](https://glottolog.org/resource/languoid/id/cana1268)
4. "consisting of four alphanumeric characters (i.e. lowercase letters or decimal digits) and four decimal digits" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
5. "The languoids are organized via a genealogical classification (the Glottolog tree) that is based on available historical-comparative research" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
6. "references of descriptive works such as grammars, dictionaries, word lists, texts etc" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
7. "Glottolog is an initiative of the Max Planck Institute for Evolutionary Anthropology, Leipzig" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
8. "Comprehensive reference information for the world's languages, especially the lesser known languages" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
9. "Yarsun was once claimed by Ethnologue to be an Austronesian language of northern New Guinea" and "recent research provided insufficient evidence that such a language ever existed in the sense of being distinct from every other language" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
10. "is licensed under a Creative Commons Attribution 4.0 International License" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
11. "Its value must be a valid BCP 47 language tag, or the empty string" - HTML Standard, WHATWG: The lang and xml:lang attributes [https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes](https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes)
12. "the classifications are subject to change as scholarship and interest in those languages increase" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
13. "contains numerous errors and inconsistencies which we are aware of, but have not yet had the resources to systematically correct" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
