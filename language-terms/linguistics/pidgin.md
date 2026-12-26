---
term: Pidgin
slug: pidgin
aliases:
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
version_added: 0.1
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

A pidgin can change over time. Some stay small, and others grow until people use them in almost every part of life. Linguists call those expanded pidgins.<sup>4</sup> Nigerian Pidgin, spoken in Nigeria, and Tok Pisin, spoken in Papua New Guinea, are two of them. Their grammar is as complex as the grammar of a creole,<sup>5</sup> and both have people who learned them as a first language.<sup>6</sup><sup>7</sup>

Linguists do not agree on where a pidgin ends and a [creole](creole.md) begins. Many draw the line at [native speakers](l1-speakers.md), the people who learn a language from early childhood. In that view, a creole has them and a pidgin does not,<sup>8</sup> so Nigerian Pidgin and Tok Pisin do not fit neatly on either side. The same view holds that a pidgin becomes a creole when children grow up speaking it.<sup>9</sup> One linguist gives Tok Pisin as an example, and adds that not every pidgin becomes a creole.<sup>10</sup> Another says that Tok Pisin and Nigerian Pidgin should not be called creoles.<sup>11</sup>

### Why it matters in design systems

A pidgin starts as a shared language between groups who have none in common. The relationships between a pidgin and the parts of a [design system](../../design-terms/design-system.md) are strongest when a product serves a place where people use a pidgin every day, such as Nigeria or Papua New Guinea. A news site or a payment app there has to decide whether to offer the language, what to call it and how to spell it. For example:

* **The language picker.** A picker is the [component](../../design-terms/component.md) where people choose their language. Each language is easiest to find under its [autonym](autonym.md), the name its own speakers use. [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data, gives `Naijíriá Píjin` for Nigerian Pidgin.<sup>12</sup> In 2009 a language academy, the Naijá Langwej Akedemi, adopted a different name, Naijá, and proposed a shared spelling.<sup>13</sup> When there are several names, ask speakers which one to show.
* **Language tags and locales.** A [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) is the short code that says which language a text is in. Nigerian Pidgin has its own, `pcm`,<sup>14</sup> so its text does not have to be stored as a kind of English. The same code can be used as a [locale](../../programming-terms/internationalization-and-localization/locale.md), which tells software how to write things such as dates and numbers for the reader.
* **Spelling in buttons, labels and help text.** In 2013, a survey of Nigerian Pidgin reported no widely accepted [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing a language.<sup>15</sup> Without one that everybody uses, a team has to choose its spellings and write them down.
* **Font coverage.** CLDR lists `ẹ́` and `ọ́` among the letters of Nigerian Pidgin, with a dot below and an accent above.<sup>16</sup> Check that your [font](../../programming-terms/fonts/font.md) has both marks and places them well. That is part of [font coverage](../../programming-terms/fonts/font-coverage.md).

### Do and don't

This table is advice, not a requirement from a standard.

| Do | Don't |
| --- | --- |
| Ask speakers which name to show in the picker. A survey in 2013 recorded two names that speakers of Nigerian Pidgin use, "Broken" and "Pidgin".<sup>17</sup> | Take the name from a data file or a textbook without asking. |
| Keep a list of the spellings you chose, and use it in every button, label and help page. | Let each writer spell by ear. |

### Common mistake

Reading "pidgin" as "poor English" or "a broken version of another language", and leaving the language out for that reason. In a product for Nigeria, that can leave out a language many people speak every day. The word tells you how a language began, not how people use it now. An expanded pidgin can need the same support as any other language: a tag, a place in the picker, tested fonts and content written by its speakers. Look at who uses it and for what.

***

### Related terms and mentions

[Autonym](autonym.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Component](../../design-terms/component.md) · [Creole](creole.md) · [Design system](../../design-terms/design-system.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language](language.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Lexifier](lexifier.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Orthography](../writing-systems-and-scripts/orthography.md) · [Sign language](sign-language.md) · [Language & linguistics](./)

### Further reading

* Foundations: [JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
* Foundations: [Nigerian Pidgin (Atlas of Pidgin and Creole Language Structures)](https://apics-online.info/surveys/17)

### Sources

1. "a means of communication among people who do not speak the same language" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
2. "Pidgins do not have native speakers" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
3. "a very restricted lexicon, no inflectional morphology, no functional categories and a highly variable word order" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
4. "It is used in almost all domains of every-day life" and "the best known expanded pidgins are West African Pidgin English and Tok Pisin" - Expanded pidgin, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-df](https://linguistics.osu.edu/jpcl/resources/glossary/terms-df)
5. "Examples include Bislama and Tok Pisin (in Melanesia) and Nigerian and Cameroon Pidgin Englishes. Structurally, these are as complex as ‘creoles’" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
6. "For several generations, Nigerian Pidgin has been the first language, or one of the first languages, learned by millions of people" - Survey chapter: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/17](https://apics-online.info/surveys/17)
7. "there is now a considerable population of first language speakers" - Survey chapter: Tok Pisin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/22](https://apics-online.info/surveys/22)
8. "Unlike creoles, pidgins do not have native speakers." - Pidgin, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
9. "The classical view that creolisation is a process that takes place when a Pidgin becomes the mother tongue of its speakers" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
10. "before it develops into a Creole, as in the case of Tok Pisin in New Guinea. However, a Pidgin does not always develop into a Creole." - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
11. "it should not be extended to expanded pidgins such as Melanesian pidgins and Nigerian and Cameroon Pidgin Englishes" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
12. "Naijíriá Píjin" - Nigerian Pidgin locale data (`pcm.xml`), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml)
13. "the Naijá Langwej Akedemi (NLA) proposed a harmonized orthography for writing the language and adopted Naijá as the name for the language that was hitherto known as Nigerian Pidgin" - Naijá, Language Varieties, Charlene Junko Sato Center, University of Hawaiʻi [https://hawaii.edu/satocenter/langnet/definitions/naija.html](https://hawaii.edu/satocenter/langnet/definitions/naija.html)
14. "Subtag: pcm Description: Nigerian Pidgin" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
15. "there is no widely accepted orthography for Nigerian Pidgin" - Survey chapter: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/17](https://apics-online.info/surveys/17)
16. "eéẹ{ẹ́}" and "oóọ{ọ́}" - Nigerian Pidgin locale data (`pcm.xml`), main exemplar characters, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/pcm.xml)
17. "Autoglossonyms: Broken, Pidgin" - Structure dataset 17: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/17](https://apics-online.info/contributions/17)
