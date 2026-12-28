---
term: Lexifier
slug: lexifier
aliases:
  - superstrate
keywords:
  - superstrate
level: advanced
depth: deep
summary: >-
  A lexifier is the language that most of the words in a pidgin or creole
  come from.
related:
  - language
  - creole
  - pidgin
  - language-family
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: JPCL Glossary of Pidgin and Creole Terms (Ohio State)
    url: https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl
    type: authority
  - title: Language Matching (Unicode CLDR)
    url: https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html
    type: authority
child_of: language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Lexifier

## Definition

A lexifier is the language that most of the words in a pidgin or creole come from.<sup>1</sup> <sup>2</sup>

For example, French is the lexifier of Haitian Creole,<sup>3</sup> and English is the lexifier of Nigerian Pidgin.<sup>4</sup> A [pidgin](pidgin.md) and a [creole](creole.md) are both [languages](language.md) that formed when groups who spoke different languages came into contact. The word "lexifier" is used for both.

A few pidgins and creoles draw heavily on two languages. Saramaccan, a creole spoken in Suriname, draws on English and Portuguese.<sup>5</sup> The words of a pidgin or a creole tend to come from the everyday speech of the people who used the lexifier when the new language formed, not from the standard French or English taught in schools today.<sup>6</sup>

The name comes from "lexicon", the word linguists use for the vocabulary of a language. It says where the words came from. It does not say that people who speak a pidgin or a creole can understand its lexifier, or that the two are written the same way. Some linguists call a lexifier the superstrate.<sup>7</sup>

### Why it matters in design systems

A team can meet the word "lexifier", or a description such as "an English-based creole", when it reads about a language that it plans to support. The word is background: it says which language most of the words came from, and no part of the interface changes because of it. What can go wrong is that somebody reads it as the language people will understand. Then it can lead to a wrong choice in the [design system](../../design-terms/design-system.md): which language the product shows when a translation is missing.

That language is called a fallback. Your team can choose it when it sets up a [locale](../../programming-terms/internationalization-and-localization/locale.md), a code that names a language and often a place, and people see the result in the text of a page, a button or a label. The lexifier often looks like the obvious choice, because the two languages share so many words. [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), the shared language data that many products use, has a list of which language to try next. For Haitian Creole it gives French,<sup>8</sup> and for Nigerian Pidgin it gives English.<sup>9</sup> So one missing translation into Haitian Creole can put a page in French in front of the reader. Only a minority of people in Haiti speak French, as the page on [creoles](creole.md) explains, so many readers may not understand the French text. When the team chooses a fallback that these readers know, the text on that page changes, so more of them can understand it. These two matches do not work in the other direction: a reader of French is not sent to Haitian Creole.<sup>10</sup>

The shared words also hide what is different, so a team that counts the two as one language may test only with text in the lexifier. A pidgin or a creole can have its own [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing a language. The word "creole" is créole in French and kreyòl in Haitian Creole,<sup>11</sup> so a spelling checker set to French can mark the correct word as a mistake. A different spelling can also need different symbols or marks. Haitian Creole uses `ò`,<sup>12</sup> which French spelling does not normally use,<sup>13</sup> so a [font](../../programming-terms/fonts/font.md) that was tested only with French text has not been tested for Haitian Creole.

### Do and don't

| Do | Don't |
| --- | --- |
| Ask speakers of the pidgin or creole which language they would like to see when theirs is missing. | Assume it is the lexifier, the language that most of the words came from. |
| Test fonts and spelling with real text in the pidgin or creole. | Count a test in the lexifier as a test of both. |

### Common mistake

Reading "French-based" as "French will do". Many creoles are described by their lexifier, as French-based or English-based, and that label can make a creole sound like a [dialect](dialect.md), a variety of that language. It describes the words and nothing else. CLDR does not always pick the lexifier either. Most words in Mauritian Creole come from French,<sup>14</sup> and CLDR, which calls the language Morisyen, gives English as its fallback.<sup>15</sup> What people can read depends on where they live and went to school, so ask them.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Superstrate, or lexical base: in a [glossary of pidgin and creole terms](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl) from Ohio State University

### Related terms and mentions

<details>

<summary>To understand the languages it gave words to: are they a version of it? (4)</summary>

* [Creole](creole.md): a language that formed when groups came into contact, and that became a community's native language. "French-based" says where the words came from, and not that people can read French
* [Dialect](dialect.md): a form of a language that one group of people uses. A creole is not a dialect of its lexifier, so do not list it as a version of that language
* [Language family](language-family.md): a group of languages that developed from the same earlier one. A lexifier gave another language most of its words, and that alone does not mean that somebody who reads one can read the other
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. English gave Nigerian Pidgin most of its words, but text in one is not text in the other

</details>

<details>

<summary>To choose what to show when a translation is missing: is the lexifier the right choice? (3)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It has a list of which language to try next, and that is not always the lexifier: the words of Mauritian Creole mostly come from French, and CLDR gives English
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there which language people see when theirs is missing, after you have asked them
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that names a language and often a place. Your team can choose a different fallback language from the one in the shared data

</details>

<details>

<summary>To check the text itself: do the spelling and the font fit the new language? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. A test with French does not cover Haitian Creole, which uses `ò`, a letter French does not normally use
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. The word "creole" is "créole" in French and "kreyòl" in Haitian Creole, so a French spelling checker can mark correct words as mistakes

</details>

<details>

<summary>Backlinks: 3 pages that link to Lexifier</summary>

**Language & linguistic terms (2):** [Creole](creole.md) · [Pidgin](pidgin.md)

**Writing systems & script terms (1):** [Orthography](../writing-systems-and-scripts/orthography.md)

</details>

### Further learning

* Foundations: [JPCL Glossary of Pidgin and Creole Terms (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
* Foundations: [Language Matching (Unicode CLDR)](https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html)

## Cited sources

1. "The language which appears to provide most of the lexicon to a pidgin." - Lexifier language, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
2. "the language from which a creole has evolved, having selected most of its vocabulary from it" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
3. "Major lexifier: French" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
4. "Major lexifier: English" - Structure dataset 17: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/17](https://apics-online.info/contributions/17)
5. "Major lexifiers: English, Portuguese" - Structure dataset 3: Saramaccan, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/3](https://apics-online.info/contributions/3)
6. "the protovariety identified as lexifier, which was typically nonstandard" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
7. "the superstrate , lexifier language or lexical base" - Dialect or language, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
8. "Haitian Creole French ht fr 20 →" - Language Matching, Unicode CLDR 48 [https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html](https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html)
9. "Nigerian Pidgin pcm en 20 →" - Language Matching, Unicode CLDR 48 [https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html](https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html)
10. "A → indicates that the distance is not symmetric: this is usually a fallback match." - Language Matching, Unicode CLDR 48 [https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html](https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html)
11. "Autoglossonym: kreyòl" and "French: créole haïtien" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
12. "oò {on}" - Haitian Creole locale data (`ht.xml`), main exemplar characters, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml)
13. "m n oô œ p" - French locale data (`fr.xml`), main exemplar characters, which list `ô` and not `ò`, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml)
14. "Mauritian, and Seychellois (lexified by French)" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
15. "Morisyen English mfe en 30 →" - Language Matching, Unicode CLDR 48 [https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html](https://www.unicode.org/cldr/charts/48/supplemental/language_matching.html)
