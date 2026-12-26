---
term: Dialect
slug: dialect
aliases:
  - language variety
level: foundational
depth: deep
summary: A dialect is a variety of a language that one group of people uses, such as people from the same region, age group or social class.
related:
  - language
  - macrolanguage
  - language-family
  - autonym
  - orthography
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Language varies (Essentials of Linguistics)
    url: https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/
    type: authority
  - title: 'ISO 639-3: Scope of denotation'
    url: https://iso639-3.sil.org/about/scope
    type: authority
child_of: language
contrasts_with:
  - language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Dialect

## Definition

A dialect is a variety of a language that one group of people uses, such as people from the same region, age group or social class.<sup>1</sup>

For example, British English and American English are two dialects of English, and each has smaller dialects within it. The same machine is a "lift" in one and an "elevator" in the other.<sup>2</sup> Dialects can differ in their words, their grammar and their pronunciation. Everybody who uses a [language](language.md) uses some dialect of it.<sup>3</sup> Linguists often say "variety" instead, because many people hear "dialect" as a judgement.<sup>4</sup>

No single test separates a dialect from a language. Swedish and Norwegian speakers generally understand each other, yet people call them two separate languages. Speakers of different varieties of Chinese often cannot understand each other, yet people often call these varieties dialects.<sup>5</sup> The name people use usually depends on social and political reasons more than linguistic ones.<sup>6</sup>

### Why it matters in design systems

A dialect can change a word, a spelling or a sound while the language stays the same. The relationships with a [design system](../../design-terms/design-system.md) are strongest when people read, search or speak in their own words. For example:

* **Interface text and the style guide.** Some dialects have their own spelling rules, which are part of their [orthography](../writing-systems-and-scripts/orthography.md). British English has "colour" and American English has "color".<sup>7</sup> Which one a button or label uses is a content decision for each [locale](../../programming-terms/internationalization-and-localization/locale.md), a code for a language and a location, such as `en-GB` or `en-US`.
* **The language picker component.** If you offer only one kind of French, the option can say "French". If you offer two, name both, such as "French (Canada)" and "French (France)".<sup>8</sup> Longer names need room in the [component](../../design-terms/component.md).
* **Speech-to-text.** A voice assistant can work well for one dialect and badly for another. A 2020 study tested five speech-to-text systems on recorded interviews in the United States. They made about 35 errors in every 100 words for the 73 Black speakers, and about 19 for the 42 white speakers.<sup>9</sup> The Black speakers used African American Vernacular English to varying degrees, and the researchers suggest that the systems had trouble with its sounds more than its words or grammar.<sup>10</sup> Sounds that tell words apart are called [phonemes](phoneme.md).
* **The data behind the interface.** [ISO 639-3](iso-639-3.md), a standard list of language codes, gives no code to a dialect, because the code for a language covers its dialects.<sup>11</sup> Some varieties that people call dialects, such as Cantonese (`yue`), count as languages in that list, so they do have one.<sup>12</sup> A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), the code that labels a text with its language, can add a region, as in `en-GB`. It can also name some dialects, as in `en-scouse` for the English of Liverpool.<sup>13</sup>

### Do and don't

This table is advice, not a requirement.

| Do | Don't |
| --- | --- |
| Choose one spelling and one set of words for each locale, and record the choice in your [documentation](../../design-terms/design-systems/documentation.md). | Mix "colour" and "color" in the text of one interface. |
| Let search find the same thing under different words, such as "lift" and "elevator". | Show "no results" because somebody used the word from their own dialect. |
| Test voice features with speakers of different dialects. | Test only with the voices on your team. |
| Ask the community whether they call it a language or a dialect. | Decide from a map, or from how similar the two look. |

### Common mistake

Treating one dialect as the correct language and the others as mistakes. The "standard" form of a language is a dialect too. It has more social prestige, and it is not better as a language.<sup>14</sup> The linguist Max Weinreich made a saying about this well known: "a language is a dialect with an army and navy".<sup>15</sup> It means that power often decides what gets called a language.

In a product, this can look like a form that marks a local word as a spelling error, or a picker that puts a community's language under the heading "Dialects". Both can tell people that the way they speak is wrong. When you choose one form for your own text, call it a choice and not the correct form.

***

### Related terms and mentions

[Autonym](autonym.md) · [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md) · [Documentation](../../design-terms/design-systems/documentation.md) · [Endangered language](endangered-language.md) · [Glottolog](glottolog.md) · [ISO 639-3](iso-639-3.md) · [Language](language.md) · [Language family](language-family.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Lexifier](lexifier.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Macrolanguage](macrolanguage.md) · [Ol Chiki script](../writing-systems-and-scripts/ol-chiki.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Phoneme](phoneme.md) · [Language & linguistics](./)

### Further reading

* Foundations: [Language varies (Essentials of Linguistics)](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
* Foundations: [ISO 639-3: Scope of denotation](https://iso639-3.sil.org/about/scope)

### Sources

1. "it simply identifies any sub-variety of a language such as might be based on geographic region, age, gender, social class, time period, or the like" - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
2. "UK (US elevator)" - Cambridge Dictionary: lift [https://dictionary.cambridge.org/dictionary/english/lift](https://dictionary.cambridge.org/dictionary/english/lift)
3. "everyone has a dialect" - Language varies, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
4. "The term variety doesn’t have those same negative social connotations as dialect" - Language varies, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
5. "different varieties of Chinese are popularly regarded as "dialects," though their speakers cannot understand each other, but speakers of Swedish and Norwegian, which are regarded as separate "languages," generally understand each other" - Resolution on the Oakland "Ebonics" Issue, Linguistic Society of America, 1997 [https://web.stanford.edu/~rickford/ebonics/LSAResolution.html](https://web.stanford.edu/~rickford/ebonics/LSAResolution.html)
6. "The distinction between "languages" and "dialects" is usually made more on social and political grounds than on purely linguistic ones." - Resolution on the Oakland "Ebonics" Issue, Linguistic Society of America, 1997 [https://web.stanford.edu/~rickford/ebonics/LSAResolution.html](https://web.stanford.edu/~rickford/ebonics/LSAResolution.html)
7. "UK (US color)" - Cambridge Dictionary: colour [https://dictionary.cambridge.org/dictionary/english/colour](https://dictionary.cambridge.org/dictionary/english/colour)
8. "when there is only one variant of French shown in a menu, it is fine to just list the language" and "when there are multiple variants, it is clearer to show the variant information" - Language/Locale Names, Unicode CLDR [https://cldr.unicode.org/translation/displaynames/languagelocale-names](https://cldr.unicode.org/translation/displaynames/languagelocale-names)
9. "to transcribe structured interviews conducted with 42 white speakers and 73 black speakers" and "an average word error rate (WER) of 0.35 for black speakers compared with 0.19 for white speakers" - Racial disparities in automated speech recognition, Proceedings of the National Academy of Sciences, 2020 [https://doi.org/10.1073/pnas.1915768117](https://doi.org/10.1073/pnas.1915768117)
10. "dozens of black individuals who speak African American Vernacular English (AAVE)" "to varying degrees" and "the systems are confused by the phonological, phonetic, or prosodic characteristics of African American Vernacular English rather than the grammatical or lexical characteristics" - Racial disparities in automated speech recognition, Proceedings of the National Academy of Sciences, 2020 [https://doi.org/10.1073/pnas.1915768117](https://doi.org/10.1073/pnas.1915768117)
11. "The dialects of a language are included within the denotation represented by the identifier for that language." - Scope of denotation for language identifiers, ISO 639-3, SIL [https://iso639-3.sil.org/about/scope](https://iso639-3.sil.org/about/scope)
12. "Chinese is a macrolanguage." The page lists Mandarin Chinese (`cmn`) and Yue Chinese (`yue`), the code used for Cantonese, as individual languages - 639 Identifier Documentation: zho, SIL [https://iso639-3.sil.org/code/zho](https://iso639-3.sil.org/code/zho)
13. "English Liverpudlian dialect known as ‘Scouse’" - The entry for the variant `scouse`, IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
14. "a so-called ‘standard language’ is not better in any linguistic way; it’s just the dialect that has more social prestige associated with it" - Language varies, Essentials of Linguistics, 2nd edition [https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/](https://ecampusontario.pressbooks.pub/essentialsoflinguistics2/chapter/10-2-language-varies/)
15. "The witticism was popularized by the sociolinguist and Yiddish scholar Max Weinreich" - A language is a dialect with an army and navy (Wikipedia) [https://en.wikipedia.org/wiki/A\_language\_is\_a\_dialect\_with\_an\_army\_and\_navy](https://en.wikipedia.org/wiki/A_language_is_a_dialect_with_an_army_and_navy)
