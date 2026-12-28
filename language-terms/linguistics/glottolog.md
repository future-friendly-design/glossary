---
term: Glottolog
slug: glottolog
aliases: []
level: foundational
depth: core
summary: >-
  Glottolog is a free online catalogue of the world's languages, dialects and language families, run by the Max Planck Institute for Evolutionary Anthropology, a research institute in Germany.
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

Glottolog is a free [online catalogue](https://glottolog.org/) of the world's languages, dialects and language families,<sup>1</sup> run by the [Max Planck Institute for Evolutionary Anthropology](https://www.eva.mpg.de/), a research institute in Germany.<sup>2</sup>

Every entry has its own ID, called a glottocode. For example, English is `stan1293`,<sup>3</sup> and Canadian English has a code of its own, `cana1268`.<sup>4</sup> A glottocode is always four lower-case letters or digits, followed directly by four digits.<sup>5</sup> [ISO 639-3](iso-639.md), the standard set of three-letter language codes, has one code for English, `eng`, and no separate code for a [dialect](dialect.md).

Glottolog arranges most of its entries in family trees, based on research into how [languages](language.md) are related.<sup>6</sup> Each [language family](language-family.md) has a glottocode too. Glottolog also lists works that describe a language, such as grammars, dictionaries and word lists,<sup>7</sup> above all for lesser-known languages.<sup>8</sup> Anyone can read it without paying, and its licence, Creative Commons Attribution 4.0, lets you reuse the data if you give credit.<sup>9</sup>

Glottolog also gives many languages a label for how [endangered](endangered-language.md) they are, such as "threatened" or "shifting".<sup>10</sup> Many of these labels came from older catalogues, such as the [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md), so a label can be out of date.<sup>11</sup>

It is often compared with [Ethnologue](ethnologue.md), which is where people look for the number of people who use a language.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), Glottolog is part of the research behind language support, and is related to the content people search and the [fonts](../../programming-terms/fonts/font.md) that show it. It matters because it has an ID for many [dialects](dialect.md). With those IDs, your team can label a story or a lesson so that people can find it in their own dialect, and not only in their language.

Say your website has recorded stories, and your team wants people to be able to filter them by dialect. Each recording already has a [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), a short code such as `en` for English. But ISO 639-3 has no separate code for a dialect,<sup>12</sup> and only some dialects have another code that fits in a language tag.<sup>13</sup> So your team adds a second field to each recording and puts the glottocode there. The filter [component](../../design-terms/component.md) can use that field, and people can find the stories told in their own dialect.

Glottolog can also help when you need a font for a language that your team does not know. It tells you which grammars and dictionaries have been written, and then you look for the book. A book like that can show you the [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing the language, and which [symbols](../writing-systems-and-scripts/symbol.md) and [marks](../writing-systems-and-scripts/mark.md) it uses. But some books use a spelling that only linguists use, so ask people who read the language to confirm what you find.

Then check that your font has them all, which is called checking its [font coverage](../../programming-terms/fonts/font-coverage.md). If a symbol or mark is missing, people may see it in a [different font](../../programming-terms/fonts/fallback-font.md), or see an [empty box](../../programming-terms/fonts/tofu.md) if the browser finds no font that has it.<sup>14</sup> Last, ask people who read the language to read real words in the font. The font can have every symbol, and some of them can still be [joined](../writing-systems-and-scripts/joining.md) or [placed wrongly](../../programming-terms/text-shaping-and-layout/text-shaping.md), because of the font or the software.

If you are adding a language to your product, the font is only one part. For the rest, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

### Do and don't

| Do | Don't |
| --- | --- |
| Keep a glottocode in a field of its own. | Put a glottocode in the `lang` attribute, alone or joined straight to a tag, as in `en-cana1268`. The HTML standard says that the value there has to be a valid [language tag](../../programming-terms/internationalization-and-localization/language-tag.md),<sup>15</sup> and a glottocode is not in the list of codes for one. The page shows no error. |
| Say in your [documentation](../../design-terms/design-systems/documentation.md) where each fact came from, with the version, such as Glottolog 5.4. | Take an entry or a code as proof that a language exists. Ethnologue once listed a language called Yarsun, and Glottolog's editors say there is not enough evidence that it was ever a separate language.<sup>16</sup> ISO 639-3 still has an active code for it, `yrs`.<sup>17</sup> |
| Expect the family tree to change in a later version. | Treat its family tree as final. The editors say that it can change as research continues.<sup>18</sup> |
| Check what Glottolog says about a dialect with people who use it. Ask them too when another catalogue disagrees. | Rely on its list of dialects alone. The editors say that it has many errors they have not been able to correct yet.<sup>19</sup> |
| Look up two more things separately: the [script](../writing-systems-and-scripts/script.md) or scripts that the language is written in, and the [locale](../../programming-terms/internationalization-and-localization/locale.md), the code that sets how dates and numbers are written for the reader. | Expect a glottocode to say how text should look, or how dates and numbers are written. |

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To understand what it lists: is this entry a language, a dialect or a family? (2)</summary>

* [Dialect](dialect.md): a form of a language that one group of people uses. Glottolog gives many of them an ID, called a glottocode, but its editors say that its list of dialects has many errors, so check with people who use the dialect
* [Language family](language-family.md): a group of languages that developed from the same earlier one. The family tree in Glottolog can change as research continues, so write down the version you used

</details>

<details>

<summary>To check a fact in another source: how many people use the language, and is it at risk? (4)</summary>

* [Endangered language](endangered-language.md): a language at risk of falling out of use. Check a label from Glottolog with the community before you show it, because it can be old
* [Ethnologue](ethnologue.md): a catalogue of living languages. Go there for the number of people who use a language. Its free version gives only a wide range
* [UNESCO Atlas of the World's Languages in Danger](unesco-atlas-of-the-worlds-languages-in-danger.md): a reference work on endangered languages. Glottolog uses it as one source for its status labels, so the two are not always separate evidence
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels of risk. Glottolog uses other labels, such as "shifting", so store the name of the scale beside each label

</details>

<details>

<summary>To label and record the language: which code or note goes where? (6)</summary>

* [Component](../../design-terms/component.md): a reusable piece of a design system, such as a filter. It can filter recordings by dialect only if the data says which dialect each one is in, for example with a glottocode
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. When it has to label a dialect, plan a field for the glottocode beside the language tag
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. You can reuse Glottolog's data there if you give credit. Write down the version too
* [ISO 639](iso-639.md): the standard for language codes. Its three-letter set, ISO 639-3, has one code for English, and Glottolog also has IDs for many dialects of English
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): the code that goes in the `lang` attribute of a web page. A glottocode is not a language tag, so keep it in a field of its own
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code for a language, and often a place. It sets how dates and numbers look, and a glottocode does not

</details>

<details>

<summary>To plan the written text: how is the language written? (5)</summary>

* [Joining](../writing-systems-and-scripts/joining.md): a script rule that connects letters, as in Arabic. A font can have every symbol and still not join them, so test real words
* [Mark](../writing-systems-and-scripts/mark.md): a symbol that goes with another symbol, and can change its sound or meaning. Look for the marks in a grammar or a dictionary too, and not only for the other symbols
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. A grammar or a dictionary listed in Glottolog can show them, but confirm the symbols with people who read the language
* [Script](../writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. A glottocode does not say which one a text uses, so look it up separately
* [Symbol](../writing-systems-and-scripts/symbol.md): one element of a script. Each script has its own name for its symbols, so ask for all of them, and not only for the letters

</details>

<details>

<summary>To choose a font: does it have every symbol, and what happens if it does not? (5)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when your main font has no shape for a character. Choose one yourself for a language that your font does not cover, or the device chooses
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Glottolog does not say which one to use, so find out which symbols the language needs before you choose
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Use the grammars and dictionaries that Glottolog lists to find out which ones the language needs
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. When a word looks wrong, find out whether the font or the software is the cause
* [Tofu](../../programming-terms/fonts/tofu.md): the empty box that people see when no font has the shape. Look for it on another device than your own, because yours may have a font that others do not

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
2. "Glottolog is an initiative of the Max Planck Institute for Evolutionary Anthropology, Leipzig" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
3. "Glottocode: stan1293 ISO 639-3: eng" - English, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/stan1293](https://glottolog.org/resource/languoid/id/stan1293)
4. "Glottocode: cana1268" - Canadian English, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/cana1268](https://glottolog.org/resource/languoid/id/cana1268)
5. "consisting of four alphanumeric characters (i.e. lowercase letters or decimal digits) and four decimal digits" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
6. "The languoids are organized via a genealogical classification (the Glottolog tree) that is based on available historical-comparative research" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
7. "references of descriptive works such as grammars, dictionaries, word lists, texts etc" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
8. "provides a comprehensive collection of bibliographical data for the world's lesser known languages. It provides access to 471,399 references of descriptive works such as grammars, dictionaries, word lists, texts etc" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
9. "is licensed under a Creative Commons Attribution 4.0 International License" - Glottolog 5.4 [https://glottolog.org/](https://glottolog.org/)
10. The table of labels includes "threatened" and "shifting" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
11. "Originally, most of the endangerment assessments were aggregated from The Catalogue of Endangered Languages (ELCat), UNESCO Atlas of the World's Languages in Danger and Ethnologue" - GlottoScope, Glottolog 5.4 [https://glottolog.org/langdoc/status](https://glottolog.org/langdoc/status)
12. "The dialects of a language are included within the denotation represented by the identifier for that language" - Scope of denotation for language identifiers, ISO 639-3, SIL Global [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
13. The registry has an entry with "Type: variant", "Subtag: scouse" and "Prefix: en", for the English of Liverpool - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
14. "a user agent may use a system font fallback procedure to locate an appropriate font that does. If no appropriate font can be found, some form of “missing glyph” character will be rendered by the user agent". A user agent is software such as a browser - CSS Fonts Module Level 3, section 2, W3C [https://www.w3.org/TR/css-fonts-3/#typography-background](https://www.w3.org/TR/css-fonts-3/#typography-background)
15. "Its value must be a valid BCP 47 language tag, or the empty string" - HTML Standard, WHATWG: The lang and xml:lang attributes [https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes](https://html.spec.whatwg.org/multipage/dom.html#the-lang-and-xml:lang-attributes)
16. "Yarsun was once claimed by Ethnologue to be an Austronesian language of northern New Guinea" and "recent research provided insufficient evidence that such a language ever existed in the sense of being distinct from every other language" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
17. The page lists "Yarsun [yrs]" with the status "Active" - 639 Identifier Documentation: yrs, SIL Global [https://iso639-3.sil.org/code/yrs](https://iso639-3.sil.org/code/yrs)
18. "the classifications are subject to change as scholarship and interest in those languages increase" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
19. "contains numerous errors and inconsistencies which we are aware of, but have not yet had the resources to systematically correct" - About Languoids, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
