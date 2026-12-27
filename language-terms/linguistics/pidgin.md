---
term: Pidgin
slug: pidgin
aliases:
  - pidgin language
keywords:
  - pidgin language
level: intermediate
depth: deep
summary: >-
  A pidgin is a new language that forms when groups of people who share no
  language need to communicate, and that starts as nobody's first language.
related:
  - language
  - creole
  - lexifier
  - l2-speakers
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)'
    url: https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr
    type: authority
  - title: 'Nigerian Pidgin (Atlas of Pidgin and Creole Language Structures)'
    url: https://apics-online.info/surveys/17
    type: authority
child_of: language
contrasts_with:
  - creole
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Pidgin

## Definition

A pidgin is a new language that forms when groups of people who share no language need to communicate, and that starts as nobody's first language.<sup>1</sup><sup>2</sup> At first it usually has a small vocabulary and a simple grammar.<sup>3</sup>

For example, merchants who speak different [languages](language.md) can bargain in a trade pidgin without learning each other's language. Each of them learns the pidgin as a [second language](l2-speakers.md) and speaks another language at home. Most of its words usually come from one language, which linguists call its [lexifier](lexifier.md).

A pidgin can change over time. Some stay small, and others grow until people use them in almost every part of life. Linguists call those expanded pidgins.<sup>4</sup> Nigerian Pidgin, spoken in Nigeria, and Tok Pisin, spoken in Papua New Guinea, are two of them. Their grammar is complex,<sup>5</sup> and both have people who learned them as a first language.<sup>6</sup><sup>7</sup>

Linguists do not agree on where a pidgin ends and a [creole](creole.md) begins. Many say that a creole has [native speakers](l1-speakers.md), the people who learn a language from early childhood, and that a pidgin does not.<sup>8</sup> Nigerian Pidgin and Tok Pisin do not fit neatly on either side.

### Why it matters in design systems

A pidgin, a new language for groups who do not share one, matters most to a [design system](../../design-terms/design-system.md) when a product serves a place where people use a pidgin every day, such as Nigeria or Papua New Guinea. A news site or a payment app there has to decide whether to offer the language, how to spell it and what to call it.

The spelling also affects which font you can use. In 2013, a survey of Nigerian Pidgin reported no widely accepted [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing a language.<sup>9</sup> Without one that everybody uses, a team has to choose which spelling to follow, and that spelling decides which symbols and marks the text needs. Those then decide what to look for in a [font](../../programming-terms/fonts/font.md). [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data, lists `ẹ́` and `ọ́` among the letters of Nigerian Pidgin, with a dot below and an accent above.<sup>10</sup> If your spelling uses these letters, choose a font that has both marks, and test that they are placed well. Checking that it has them is part of checking its [font coverage](../../programming-terms/fonts/font-coverage.md).

The name is a choice too. A language picker is the [component](../../design-terms/component.md) where people choose their language, and each language is easiest to find under its [autonym](autonym.md), the name its own speakers use. Nigerian Pidgin has more than one name. CLDR gives `Naijíriá Píjin`,<sup>11</sup> and a language academy adopted Naijá in 2009, when it also proposed a shared spelling.<sup>12</sup>

Behind the name, software needs a code. A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) is the short code that says which language a text is in, and Nigerian Pidgin has its own, `pcm`,<sup>13</sup> so its text should not be labelled as English. `pcm` can also be used as a [locale](../../programming-terms/internationalization-and-localization/locale.md), which tells software how to write things such as dates and numbers for the reader.

### Do and don't

| Do | Don't |
| --- | --- |
| Ask speakers of the pidgin which name to show in the picker. A survey in 2013 recorded two names that speakers of Nigerian Pidgin use, "Broken" and "Pidgin".<sup>14</sup> | Take the name from a data file or a textbook without asking. |
| Keep a list of the spellings you chose for the pidgin, and use those spellings in every button, label and help page. | Let each writer spell by ear. |

### Common mistake

Reading "pidgin" as "poor English" or "a broken version of another language", and leaving the language out for that reason. In a product for Nigeria, that can leave out a language many people speak every day. The word tells you how a language began, not how people use it now. An expanded pidgin can need the same support as any other language: a tag, a place in the picker, tested fonts and content written by its speakers. Look at who uses it and for what.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To tell it apart from similar terms: does it have native speakers, and where do its words come from? (2)</summary>

* [Creole](creole.md): a language that formed when groups came into contact, and that became the native language of a community. The line between a pidgin and a creole is not clear, so do not decide from the name whether a language needs support
* [Lexifier](lexifier.md): the language that most words of a pidgin come from. English is the lexifier of Nigerian Pidgin, and that does not make Nigerian Pidgin "broken English"

</details>

<details>

<summary>To understand who speaks it: is it a first or a second language for them? (2)</summary>

* [L1 speakers](l1-speakers.md): the people who learned a language first, as children. Nigerian Pidgin and Tok Pisin have them, although many linguists say that a pidgin does not
* [L2 speakers](l2-speakers.md): the people who learned a language after their first. At first, everybody who speaks a pidgin is one of them

</details>

<details>

<summary>To add a pidgin to a product: which name and code will you use, and in which formats? (6)</summary>

* [Autonym](autonym.md): the name people use for their own language. Speakers can use more than one, such as "Broken" and "Pidgin" in Nigeria, so ask before you choose
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It gives a name for Nigerian Pidgin, but check that name with speakers
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. Give the pidgin its own option there, and do not put it under English
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Plan for a pidgin that people use every day as for any other language
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Nigerian Pidgin is `pcm`, so do not label its text as English
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that tells software how to write dates and numbers. `pcm` can be used as one

</details>

<details>

<summary>To write and show the text: which spelling will you use, and does the font have shapes for the symbols and marks? (3)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Test it with real words, because Nigerian Pidgin has letters with a dot below and an accent above
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Nigerian Pidgin, check `ẹ́` and `ọ́`, which a font made for English may not have
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. A pidgin may have none that everybody accepts, so choose your spellings with speakers and keep a list of them

</details>

<details>

<summary>Backlinks: 12 pages that link to Pidgin</summary>

**Language & linguistic terms (5):** [Creole](creole.md) · [L2 speakers](l2-speakers.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Sign language](sign-language.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

</details>

### Further learning

* Foundations: [JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
* Foundations: [Nigerian Pidgin (Atlas of Pidgin and Creole Language Structures)](https://apics-online.info/surveys/17)

## Cited sources

1. "a means of communication among people who do not speak the same language" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
2. "Pidgins do not have native speakers" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
3. "a very restricted lexicon, no inflectional morphology, no functional categories and a highly variable word order" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
4. "It is used in almost all domains of every-day life" and "the best known expanded pidgins are West African Pidgin English and Tok Pisin" - Expanded pidgin, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-df](https://linguistics.osu.edu/jpcl/resources/glossary/terms-df)
5. "Examples include Bislama and Tok Pisin (in Melanesia) and Nigerian and Cameroon Pidgin Englishes. Structurally, these are as complex as ‘creoles’" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
6. "For several generations, Nigerian Pidgin has been the first language, or one of the first languages, learned by millions of people" - Survey chapter: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/17](https://apics-online.info/surveys/17)
7. "there is now a considerable population of first language speakers" - Survey chapter: Tok Pisin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/22](https://apics-online.info/surveys/22)
8. "Unlike creoles, pidgins do not have native speakers." - Pidgin, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
9. "there is no widely accepted orthography for Nigerian Pidgin" - Survey chapter: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/17](https://apics-online.info/surveys/17)
10. "eéẹ{ẹ́}" and "oóọ{ọ́}" - Nigerian Pidgin locale data (`pcm.xml`), main exemplar characters, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml)
11. "Naijíriá Píjin" - Nigerian Pidgin locale data (`pcm.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml)
12. "the Naijá Langwej Akedemi (NLA) proposed a harmonized orthography for writing the language and adopted Naijá as the name for the language that was hitherto known as Nigerian Pidgin" - Naijá, Language Varieties, Charlene Junko Sato Center, University of Hawaiʻi [https://hawaii.edu/satocenter/langnet/definitions/naija.html](https://hawaii.edu/satocenter/langnet/definitions/naija.html)
13. "Subtag: pcm Description: Nigerian Pidgin" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
14. "Autoglossonyms: Broken, Pidgin" - Structure dataset 17: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/17](https://apics-online.info/contributions/17)
