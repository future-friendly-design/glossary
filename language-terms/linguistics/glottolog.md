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
  - iso-639
  - dialect
  - language-family
  - unesco-atlas-of-the-worlds-languages-in-danger
status: voice-passed
updated: 2026-12-28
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

Every entry has its own ID, called a glottocode. For example, English is `stan1293`,<sup>2</sup> and Canadian English has a code of its own, `cana1268`.<sup>3</sup> A glottocode always has eight characters. The first four are lower-case letters or digits, and the last four are digits.<sup>4</sup> [ISO 639-3](iso-639.md), the standard set of three-letter language codes, has one code for English, `eng`, and no separate code for a [dialect](dialect.md).

Glottolog arranges its entries as a family tree, based on research into how languages are related.<sup>5</sup> Each [language family](language-family.md) has a glottocode too. Glottolog also lists works that describe a [language](language.md), such as grammars, dictionaries and word lists.<sup>6</sup> The [Max Planck Institute for Evolutionary Anthropology](https://www.eva.mpg.de/), a research institute in Germany, runs it.<sup>7</sup> Anyone can read it without paying, and its licence, Creative Commons Attribution 4.0, lets you reuse the data if you give credit.<sup>8</sup>

It is often compared with [Ethnologue](ethnologue.md), which is where people look for the number of people who use a language.

### Why it matters in design systems

A code such as `en` names a whole language, and sometimes a [design system](../../design-terms/design-system.md) has to name something smaller. Glottolog, a catalogue of languages and dialects, is language data that researchers keep outside the design system. It reaches two parts inside: the code, where its IDs can label a dialect, and typography, where the books it lists help a team check a font. It matters when a product holds content in a dialect, or in a language that few design resources mention.

Take a website with recorded stories, some of them in a [dialect](dialect.md), the form of a language that one group of people uses. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) tells software which language each recording is in. It can name some regional forms, such as `en-CA` for English in Canada, but many dialects have no code to put there. The team can add a second field for the glottocode. A filter, which is a [component](../../design-terms/component.md), can use that field, and then people can find the stories told in their own dialect.

For typography, a team can start with the books that Glottolog lists. They include grammars and dictionaries of the world's lesser-known languages.<sup>9</sup> A grammar or a dictionary can show the [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing the language, and so the letters and marks to look for when the team checks the [font coverage](../../programming-terms/fonts/font-coverage.md). A letter that the font lacks can show in another font, or as an empty box if no font has it.<sup>10</sup>

Take Guató, a language of Brazil. [Hyperglot](https://hyperglot.rosettatype.com/), a database for checking which languages a font supports,<sup>11</sup> lists the letters that Guató needs, such as `ẽ` and `ỹ`. Glottolog is one of the four sources of that entry. But the entry is still marked as preliminary, and it does not say which source gave the letters.<sup>12</sup> So the team has to confirm the letters with people who read Guató.

### Do and don't

| Do | Don't |
| --- | --- |
| Keep a glottocode in a field of its own. | Put a glottocode in the `lang` attribute, alone or joined straight to a tag, as in `en-cana1268`. The HTML standard says that the value there has to be a [language tag](../../programming-terms/internationalization-and-localization/language-tag.md).<sup>13</sup> |
| Say in your [documentation](../../design-terms/design-systems/documentation.md) where each fact came from, with the version, such as Glottolog 5.4. | Take an entry or a code as proof that a language exists. Ethnologue once listed a language called Yarsun, and Glottolog's editors say there is not enough evidence that it was ever a separate language.<sup>14</sup> ISO 639-3 still has an active code for it, `yrs`.<sup>15</sup> |
| Expect the family tree to change in a later version. | Treat its family tree as final. The editors say that it can change as research continues.<sup>16</sup> |
| Check what Glottolog says about a dialect with people who use it. Ask them too when another catalogue disagrees. | Rely on its list of dialects alone. The editors say that it has many errors they have not been able to correct yet.<sup>17</sup> |
| Look up two more things separately: the [script](../writing-systems-and-scripts/script.md) that the language is written in, and the [locale](../../programming-terms/internationalization-and-localization/locale.md), the code that sets how dates and numbers are written for the reader. | Expect a glottocode to say how text should look, or how dates and numbers are written. |

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To understand what it lists: is this entry a language, a dialect or a family? (2)</summary>

* [Dialect](dialect.md): a form of a language that one group of people uses. Glottolog gives many of them an ID, but its editors say that its list of dialects has many errors, so check with people who use the dialect
* [Language family](language-family.md): a group of languages that developed from the same earlier one. The family tree in Glottolog can change as research continues, so write down the version you used

</details>

<details>

<summary>To check a fact in another source: how many people use the language, and is it at risk? (3)</summary>

* [Ethnologue](ethnologue.md): a catalogue of living languages. Go there for the number of people who use a language. The pages that are free to read give only a wide range
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work on endangered languages. Glottolog uses it as one source for its status labels, so the two are not always separate evidence
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels of risk. Glottolog uses other labels, such as "shifting", so store the name of the scale beside each label

</details>

<details>

<summary>To label and record the language: which code or note goes where? (6)</summary>

* [Component](../../design-terms/component.md): a reusable piece of a design system, such as a filter. It can sort recordings by dialect only if the data has a field for the Glottolog ID
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. When it has to label a dialect, plan a field for the Glottolog ID beside the language tag
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. You can reuse Glottolog's data there if you give credit. Write down the version too
* [ISO 639](iso-639.md): the standard for language codes. Its three-letter set, ISO 639-3, has one code for English, and Glottolog also has IDs for many dialects of English
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): the code that goes in the `lang` attribute of a web page. A Glottolog ID never goes there, so keep it in a field of its own
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language and a place. It sets how dates and numbers look, and a Glottolog ID does not

</details>

<details>

<summary>To plan the written text: how is the language written, and does the font have every symbol? (3)</summary>

* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Use the grammars and dictionaries that Glottolog lists to find out which ones the language needs
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. A grammar or a dictionary listed in Glottolog can show them, but confirm the letters with people who read the language
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. A Glottolog ID does not say which one a text uses, so look it up separately

</details>

<details>

<summary>Backlinks: 9 pages that link to Glottolog</summary>

**Language & linguistic terms (8):** [Dialect](dialect.md) · [Ethnologue](ethnologue.md) · [ISO 639](iso-639.md) · [Language](language.md) · [Language family](language-family.md) · [Pidgin](pidgin.md) · [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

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
8. "is licensed under a Creative Commons Attribution 4.0 International License" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
9. "provides a comprehensive collection of bibliographical data for the world's lesser known languages. It provides access to 471,399 references of descriptive works such as grammars, dictionaries, word lists, texts etc" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
10. "a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of “missing glyph” character will be rendered by the user agent". A user agent is software such as a browser - CSS Fonts Module Level 3, section 2, W3C [https://www.w3.org/TR/css-fonts-3/#typography-background](https://www.w3.org/TR/css-fonts-3/#typography-background)
11. "a database and tools for detecting language support in fonts" - Hyperglot, Rosetta Type [https://github.com/rosettatype/hyperglot](https://github.com/rosettatype/hyperglot)
12. The entry has `ẽ` and `ỹ` in its base letters, and four sources, one of them "Glottolog. (n.d.)". It is marked "validity: preliminary" - Guató, Hyperglot, Rosetta Type [https://github.com/rosettatype/hyperglot/blob/master/lib/hyperglot/data/gta.yaml](https://github.com/rosettatype/hyperglot/blob/master/lib/hyperglot/data/gta.yaml)
13. "Its value must be a valid BCP 47 language tag, or the empty string" - HTML Standard, WHATWG: The lang and xml:lang attributes [https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes](https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes)
14. "Yarsun was once claimed by Ethnologue to be an Austronesian language of northern New Guinea" and "recent research provided insufficient evidence that such a language ever existed in the sense of being distinct from every other language" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
15. The page lists "Yarsun [yrs]" with the status "Active" - 639 Identifier Documentation: yrs, SIL Global [https://iso639-3.sil.org/code/yrs](https://iso639-3.sil.org/code/yrs)
16. "the classifications are subject to change as scholarship and interest in those languages increase" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
17. "contains numerous errors and inconsistencies which we are aware of, but have not yet had the resources to systematically correct" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
