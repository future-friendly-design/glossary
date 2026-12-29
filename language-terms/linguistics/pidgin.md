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
updated: 2026-12-29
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

A pidgin is a new language that forms when groups of people who share no language need to communicate, and that starts as nobody's first language.<sup>1</sup> <sup>2</sup> At first it usually has a small vocabulary and a simple grammar.<sup>3</sup>

For example, merchants who speak different [languages](language.md) can bargain in a trade pidgin without learning each other's language. Each of them learns the pidgin as a [second language](l2-speakers.md) and speaks another language at home. Most of its words usually come from one language, which linguists call its [lexifier](lexifier.md). A pidgin can be [signed](sign-language.md) too.<sup>4</sup> Some researchers use the word "pidgin" for International Sign, which deaf people from different countries may use when they meet.<sup>5</sup>

A pidgin can change over time. Some stay small, and others grow until people use them in almost every part of life. Linguists call those expanded pidgins.<sup>6</sup> Nigerian Pidgin, spoken in Nigeria, and Tok Pisin, spoken in Papua New Guinea, are two of them. Their grammar is complex,<sup>7</sup> and both have people who learned them as a first language.<sup>8</sup> <sup>9</sup>

Linguists do not agree on where a pidgin ends and a [creole](creole.md) begins. Many say that a creole has [native speakers](l1-speakers.md), the people who learn a language from early childhood, and that a pidgin does not.<sup>10</sup> Nigerian Pidgin and Tok Pisin do not fit neatly on either side. [Glottolog](glottolog.md), a catalogue of languages, has a group for pidgins,<sup>11</sup> but it lists both of them with the languages that people have as a first language.<sup>12</sup> <sup>13</sup>

Nigerian Pidgin and Tok Pisin are written in the [Latin script](../writing-systems-and-scripts/latin-script.md).<sup>14</sup> Nigerian Pidgin can use ẹ́ and ọ́, with a dot below and an [accent](../writing-systems-and-scripts/diacritic.md) above.<sup>15</sup> Many pidgins do not have a [standard spelling](../writing-systems-and-scripts/orthography.md) yet.<sup>16</sup> Nigerian Pidgin has none that everybody accepts: English "thing" is often written `thing`, but `tin` is possible too.<sup>17</sup> Tok Pisin has competing spellings, and one of them is widely used.<sup>18</sup>

A pidgin can also have more than one name. The name that people use for their own language is its [autonym](autonym.md). A 2013 atlas of pidgins and creoles lists two autonyms for Nigerian Pidgin, "Broken" and "Pidgin".<sup>19</sup> A language academy adopted the name `Naijá` in 2009, when it also proposed a shared spelling.<sup>20</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a pidgin is part of language support (the work that lets people use a product in their own language, or in another language they know), and is related to the content, the [fonts](../../programming-terms/fonts/font.md) that have to show its spelling, and the [language tags](../../programming-terms/internationalization-and-localization/language-tag.md) in the code, the short codes that say which language a text is in. It matters because your team may have to choose how each word is spelled. If every writer chooses their own spelling, people can see the same word spelled in two ways.

So before your team writes the text of your product in a pidgin, such as the label text on a button, choose one spelling for each word, together with people who read and write the pidgin. Then use that spelling everywhere. This matters most for a pidgin that people use every day, as many do in Nigeria and Papua New Guinea.

In 2017, the BBC started a [news service in Pidgin](https://www.bbc.com/pidgin) for West and Central Africa. The BBC's own report said that the language had no standardized written form.<sup>21</sup> If the pidgin that you add has no standard spelling either, write down each spelling that you choose, such as `thing` or `tin`. But the search in your product should also find the other spellings, because people may type them.

Your spelling also tells you what the font needs. If your spelling uses ẹ́ or ọ́, check that both [marks](../writing-systems-and-scripts/mark.md) on the letter, the dot and the accent, show in your font. This is part of checking its [font coverage](../../programming-terms/fonts/font-coverage.md). If the font does not have the shapes for one of these letters and its marks, that letter may appear in [another font](../../programming-terms/fonts/fallback-font.md),<sup>22</sup> and stand out from the rest of the word. Then ask people who read the pidgin whether real words look right, because a mark can sit in the wrong place.

You also need a name for the language picker, the [component](../../design-terms/component.md) where people choose their language. Nigerian Pidgin has several names. The name in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of facts about languages, is `Naijíriá Píjin`.<sup>23</sup> Ask speakers which name to show.

In the code, Nigerian Pidgin has its own language tag, `pcm`,<sup>24</sup> so do not label the text as English. Test the dates too. In our test, Firefox 162 wrote a date in Nigerian Pidgin, but Chrome 159 wrote it in English (both browsers set to English, on a Mac, December 2026). If a browser that you support writes English, a developer can add the names of the months. CLDR has them for Nigerian Pidgin.<sup>25</sup>

For the other things a new language needs, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

### Do and don't

| Do | Don't |
| --- | --- |
| Ask speakers of the pidgin which name to show in the picker, before you show any. They may use more than one autonym. | Take the name from a data file or a textbook without asking. |
| Keep a list of the spellings you chose for the pidgin, and use those spellings everywhere, such as on buttons, in labels and on help pages. | Let each writer choose their own spelling. |

### Common mistake

Reading "pidgin" as "poor English" or "a broken version of another language", and leaving the language out for that reason. In a product for Nigeria, that can leave out a language many people speak every day. The word tells you how a language began, not how people use it now. An expanded pidgin can need the same support as any other language: a language tag, a place in the language picker, tested fonts and content written by its speakers. Look at who uses it and for what.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To tell it apart from similar terms: does it have native speakers, and where do its words come from? (3)</summary>

* [Creole](creole.md): a language that formed when groups came into contact, and that became the native language of a community. The line between a pidgin and a creole is not clear, so do not decide from the name whether a language needs support
* [Lexifier](lexifier.md): the language that most words of a pidgin come from. English is the lexifier of Nigerian Pidgin, and that does not make Nigerian Pidgin "broken English"
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. Some researchers call International Sign a pidgin. The World Federation of the Deaf says that national sign languages stay the most important ones in the lives of deaf people

</details>

<details>

<summary>To understand who speaks it: is it a first or a second language for them? (3)</summary>

* [Glottolog](glottolog.md): a catalogue of languages. It lists Nigerian Pidgin and Tok Pisin with the languages that people have as a first language, and not in its group for pidgins, so the word "Pidgin" in a name does not tell you how a language is used today
* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first, as children. Nigerian Pidgin and Tok Pisin have them, although many linguists say that a pidgin does not
* [L2 speakers (second language)](l2-speakers.md): the people who learned a language after their first. At first, everybody who uses a pidgin is one of them

</details>

<details>

<summary>To add a pidgin to a product: which name and code will you use, and in which formats? (6)</summary>

* [Autonym](autonym.md): the name people use for their own language. Speakers can use more than one, such as "Broken" and "Pidgin" in Nigeria, so ask before you choose
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It gives a name for Nigerian Pidgin, but check that name with speakers
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. Give the pidgin its own option there, and do not put it under English
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Plan for a pidgin that people use every day as for any other language
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Nigerian Pidgin is `pcm`, so do not label its text as English
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that names a language and often a place, so that software can write dates and numbers. `pcm` can be used as one, but in our test only one of two browsers wrote a date in Nigerian Pidgin, so test yours

</details>

<details>

<summary>To write and show the text: which spelling will you use, and does the font have shapes for the symbols and marks? (7)</summary>

* [Diacritic](../writing-systems-and-scripts/diacritic.md): a small mark added to a symbol. The dot and the accent in ẹ́ are two of them, so check that the font shows both
* [Fallback font](../../programming-terms/fonts/fallback-font.md): a font that software uses when your main font is not available, or has no shape for a character. Choose one that has the letters and marks of Nigerian Pidgin, such as ẹ́, because a font that the device picks can look different from your main font
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Test it with real words, because Nigerian Pidgin can be written with a dot below and an accent above some letters
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. For Nigerian Pidgin, check ẹ́ and ọ́, which a font made for English may not have
* [Latin script](../writing-systems-and-scripts/latin-script.md): the script of Nigerian Pidgin, and of English. A font made for English may still lack ẹ́ and ọ́, so check both
* [Mark](../writing-systems-and-scripts/mark.md): a symbol that is added to another symbol. A letter of Nigerian Pidgin can have one below and one above, so check that both show and are in the right place
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. A pidgin may have none that everybody accepts, so choose your spellings with speakers, keep a list of them, and let search find the other spellings

</details>

<details>

<summary>Backlinks: 5 pages that link to Pidgin</summary>

**Language & linguistic terms (5):** [Creole](creole.md) · [L2 speakers (second language)](l2-speakers.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Sign language](sign-language.md)

</details>

### Further learning

* Foundations: [JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
* Foundations: [Nigerian Pidgin (Atlas of Pidgin and Creole Language Structures)](https://apics-online.info/surveys/17)

## Cited sources

1. "a means of communication among people who do not speak the same language" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
2. "Pidgins do not have native speakers" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
3. "a very restricted lexicon, no inflectional morphology, no functional categories and a highly variable word order" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
4. "Pidgin Sign Languages, like spoken Pidgin languages, are by definition not full-fledged languages" - Glottolog information, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
5. "The small number of empirical studies published to date variously call IS a pidgin" - Introduction: To International Sign or not to International Sign?, Rachel Rosenstock and Jemina Napier, International Sign: Linguistic, Usage, and Status Issues, Gallaudet University Press [https://ssl.gallaudet.edu/gupress/excerpts/ISIGN.pdf](https://ssl.gallaudet.edu/gupress/excerpts/ISIGN.pdf)
6. "It is used in almost all domains of every-day life" and "the best known expanded pidgins are West African Pidgin English and Tok Pisin" - Expanded pidgin, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-df](https://linguistics.osu.edu/jpcl/resources/glossary/terms-df)
7. "Examples include Bislama and Tok Pisin (in Melanesia) and Nigerian and Cameroon Pidgin Englishes. Structurally, these are as complex as ‘creoles’" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
8. "For several generations, Nigerian Pidgin has been the first language, or one of the first languages, learned by millions of people" - Survey chapter: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/17](https://apics-online.info/surveys/17)
9. "there is now a considerable population of first language speakers" - Survey chapter: Tok Pisin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/22](https://apics-online.info/surveys/22)
10. "Unlike creoles, pidgins do not have native speakers." - Pidgin, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
11. "also includes the following non-genealogical trees : Sign Language Unclassifiable Pidgin" - Glottolog information, Glottolog 5.4 [https://glottolog.org/glottolog/glottologinformation](https://glottolog.org/glottolog/glottologinformation)
12. "Spoken L1 Language: Nigerian Pidgin" - Nigerian Pidgin, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/nige1257](https://glottolog.org/resource/languoid/id/nige1257)
13. "Spoken L1 Language: Tok Pisin" - Tok Pisin, Glottolog 5.4 [https://glottolog.org/resource/languoid/id/tokp1240](https://glottolog.org/resource/languoid/id/tokp1240)
14. `<language type="pcm" scripts="Latn"/>` and `<language type="tpi" scripts="Latn"/>` - supplemental data, which lists the scripts of each language, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/supplemental/supplementalData.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/supplemental/supplementalData.xml)
15. "eéẹ{ẹ́}" and "oóọ{ọ́}" - Nigerian Pidgin locale data (`pcm.xml`), main exemplar characters, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/pcm.xml)
16. "languages that do not have a standardized and normalized orthography yet, which is the case for many creoles and pidgins" - Modeling Orthographic Variation Improves NLP Performance for Nigerian Pidgin, 2024 [https://arxiv.org/html/2404.18264v1](https://arxiv.org/html/2404.18264v1)
17. "English ‘thing’ is often written as Pidgin thing , although a non-English spelling ( tin ) is also possible" and "Nigerian Pidgin is a predominantly spoken language, without a normalized orthography in place" - Modeling Orthographic Variation Improves NLP Performance for Nigerian Pidgin, 2024 [https://arxiv.org/html/2404.18264v1](https://arxiv.org/html/2404.18264v1)
18. "the existence of competing systems from the government and different missions has led to some confusion" and "whose orthography in his pioneering dictionary (1971) is widely used" - Survey chapter: Tok Pisin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/22](https://apics-online.info/surveys/22)
19. "Autoglossonyms: Broken, Pidgin" - Structure dataset 17: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/17](https://apics-online.info/contributions/17)
20. "the Naijá Langwej Akedemi (NLA) proposed a harmonized orthography for writing the language and adopted Naijá as the name for the language that was hitherto known as Nigerian Pidgin" - Naijá, Language Varieties, Charlene Junko Sato Center, University of Hawaiʻi [https://hawaii.edu/satocenter/langnet/definitions/naija.html](https://hawaii.edu/satocenter/langnet/definitions/naija.html)
21. "A new language service for digital platforms in English-based Pidgin for West and Central Africa" and "it does not currently have a standardised written form" - BBC starts Pidgin digital service for West Africa audiences, BBC News, 21 August 2017 [https://www.bbc.com/news/world-africa-40975399](https://www.bbc.com/news/world-africa-40975399)
22. "a user agent may use a system font fallback procedure to locate an appropriate font that does" - CSS Fonts Module Level 3, W3C Recommendation [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
23. "Naijíriá Píjin" - Nigerian Pidgin locale data (`pcm.xml`), Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/pcm.xml)
24. "Subtag: pcm Description: Nigerian Pidgin" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
25. `<month type="1">Jénúári</month>` - Nigerian Pidgin locale data (`pcm.xml`), names of months, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/pcm.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/pcm.xml)
