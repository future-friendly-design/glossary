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
    url: https://www.unicode.org/cldr/charts/49/supplemental/language_matching.html
    type: authority
child_of: language
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Lexifier

## Definition

A lexifier is the language that most of the words in a pidgin or creole come from.<sup>1</sup> <sup>2</sup>

For example, French is the lexifier of Haitian Creole<sup>3</sup> and of Mauritian Creole,<sup>4</sup> and English is the lexifier of Nigerian Pidgin.<sup>5</sup> A [pidgin](pidgin.md) and a [creole](creole.md) are both [languages](language.md) that formed when groups who spoke different languages came into contact. The word "lexifier" is used for both.

A few pidgins and creoles take most of their words from two languages. For Saramaccan, a creole spoken in Suriname, they are English and Portuguese.<sup>6</sup> The words of a pidgin or a creole tend to come from the everyday speech of the people who used the lexifier when the new language formed, not from the standard French or English taught in schools today.<sup>7</sup>

The name comes from "lexicon", the word linguists use for the vocabulary of a language. It says where the words came from. Linguists do not agree on how much of the grammar came from the lexifier too.<sup>8</sup> The name does not say that people who speak a pidgin or a creole can understand its lexifier, or that the two are written the same way. A pidgin or a creole can have an [orthography](../writing-systems-and-scripts/orthography.md), or spelling rules, of its own. The word "creole" is `créole` in French and `kreyòl` in Haitian Creole.<sup>9</sup> Some linguists call a lexifier the superstrate.<sup>10</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a lexifier is part of language support (the work that lets people use a product in their own language, or in another language they know), and is related to the content and to the code that chooses which language to show when a translation is missing. It matters because a pidgin or a creole shares many words with its lexifier, the language that most of its words come from. That can make the lexifier look like the obvious language to show on a page that has no translation yet. But people who speak the pidgin or creole may not be able to read the lexifier. So your team has to decide which language people see on that page, and check that they can read it.

The language that a site shows when a translation is missing is called the fallback. Your team can choose it, with the people who will read it. If nobody chooses, the software may do it for you. [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) is a shared collection of facts about languages, and many products use it. It has a list of which language to try next. For Haitian Creole, the list gives French,<sup>11</sup> its lexifier. A site that follows the list, and has no text in Haitian Creole, can show the page in French. Only a minority of people in Haiti speak French, as the page on [creoles](creole.md) explains, so many readers may not understand it.

Text in the lexifier can mislead people on paper too. In Haiti, the labels on medicine are generally written in French. The linguist Michel DeGraff tells of a woman who misread a label in French. The label told her to take two `cuillères à café`, which means two teaspoons. She understood "two spoons of coffee".<sup>12</sup>

The list in CLDR does not always pick the lexifier. For Mauritian Creole, which has the [language tag](../../programming-terms/internationalization-and-localization/language-tag.md) `mfe`, it gives English,<sup>13</sup> and not French. So find out which language your site shows when a translation is missing, and ask speakers whether they can read it. If they cannot, ask a developer to set another fallback language for the [locale](../../programming-terms/internationalization-and-localization/locale.md), the code that stands for the pidgin or creole in the software. How to do that depends on the software. In i18next, for example, which is ready-made code for translations, the setting is called `fallbackLng`.<sup>14</sup> Text in the fallback language also needs the language tag of that language, so that a screen reader can load the right pronunciation rules.<sup>15</sup> If you use an automatic translation in place of a fallback, first test it with people who read the pidgin or creole. The page on [localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md), adapting a product to a language and a place, explains why.

To add any language to your product, including a pidgin or a creole, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

### Do and don't

| Do | Don't |
| --- | --- |
| Ask speakers of the pidgin or creole which language they would like to see when theirs is missing. | Assume it is the lexifier, the language that most of the words came from. |
| Leave out one translation in a test, and look at which language appears. | Expect every browser and app to follow the list in CLDR. |
| Test [fonts](../../programming-terms/fonts/font.md) and spelling with real text in the pidgin or creole. | Count a test in the lexifier as a test of both. |

### Common mistake

Reading "French-based" as "French will do". Many creoles are described by their lexifier, as French-based<sup>16</sup> or English-based, and that label can make a creole sound like a [dialect](dialect.md), a variety of that language. The label says where most of the words come from. It does not say what people can read, so ask them.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Superstrate, or lexical base: in a [glossary of pidgin and creole terms](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl) from Ohio State University

### Related terms and mentions

<details>

<summary>To understand the languages it gave words to: are they a version of it? (4)</summary>

* [Creole](creole.md): a language that formed when groups came into contact, and that became a community's native language. "French-based" says where the words came from, and not that people can read French
* [Dialect](dialect.md): a form of a language that one group of people uses. In general, linguists treat a creole as a language of its own, so do not list it as a version of its lexifier
* [Language family](language-family.md): a group of languages that developed from the same earlier one. Glottolog puts Haitian Creole in the same family as French, and that does not mean that somebody who reads one of the two can read the other
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. English gave Nigerian Pidgin most of its words, but text in one is not text in the other

</details>

<details>

<summary>To choose what to show when a translation is missing: is the lexifier the right choice? (5)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It has a list of which language to try next, and that is not always the lexifier: the words of Mauritian Creole mostly come from French, and CLDR gives English
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Decide there which language people see when theirs is missing, after you have asked them
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. When a page shows text in the fallback language, give that text the tag of the fallback language, and not the tag of the pidgin or creole
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that names a language and often a place. Your team can choose a different fallback language from the one in the shared data
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. An automatic translation can have every word right and still say the wrong thing, so test it with people who read the pidgin or creole before you use it in place of a fallback

</details>

<details>

<summary>To check the text itself: do the spelling and the font fit the new language? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. A test with French does not cover Haitian Creole, which uses `ò`, a letter French does not normally use
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. The word "creole" is "créole" in French and "kreyòl" in Haitian Creole, so a French spelling checker can mark correct words as mistakes

</details>

<details>

<summary>Backlinks: 4 pages that link to Lexifier</summary>

**Language & linguistic terms (2):** [Creole](creole.md) · [Pidgin](pidgin.md)

**Writing systems & script terms (1):** [Orthography](../writing-systems-and-scripts/orthography.md)

**Internationalization & localization terms (1):** [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

</details>

### Further learning

* Foundations: [JPCL Glossary of Pidgin and Creole Terms (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
* Foundations: [Language Matching (Unicode CLDR)](https://www.unicode.org/cldr/charts/49/supplemental/language_matching.html)

## Cited sources

1. "The language which appears to provide most of the lexicon to a pidgin." - Lexifier language, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
2. "the language from which a creole has evolved, having selected most of its vocabulary from it" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
3. "Major lexifier: French" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
4. "Mauritian, and Seychellois (lexified by French)" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
5. "Major lexifier: English" - Structure dataset 17: Nigerian Pidgin, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/17](https://apics-online.info/contributions/17)
6. "Major lexifiers: English, Portuguese" - Structure dataset 3: Saramaccan, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/3](https://apics-online.info/contributions/3)
7. "the protovariety identified as lexifier, which was typically nonstandard" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
8. "even a great deal of its grammar, often with some modification" and "The claim that a creole has typically inherited its grammar from sources other than its lexifier" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
9. "Autoglossonym: kreyòl" and "French: créole haïtien" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
10. "the superstrate , lexifier language or lexical base" - Language vs. dialect, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
11. "Haitian Creole French ht fr 20 →" - Language Matching, Unicode CLDR 49 [https://www.unicode.org/cldr/charts/49/supplemental/language_matching.html](https://www.unicode.org/cldr/charts/49/supplemental/language_matching.html)
12. "Professor Michel DeGraff, a linguist at the Massachusetts Institute of Technology" and "DeGraff recounted a story of one woman whose health was put at risk because she misread the French instructions on how to take her medicine" and "The label prescribed two cuillères à café, which she took to mean “two spoons of coffee” instead of two teaspoonfuls of the medicine" and "Documents including birth certificates, land deeds, and pharmaceutical labels are generally written in French." - A Creole Call for Localization, MultiLingual, September/October 2020 [https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/](https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/)
13. "Morisyen English mfe en 30 →" - Language Matching, Unicode CLDR 49 [https://www.unicode.org/cldr/charts/49/supplemental/language_matching.html](https://www.unicode.org/cldr/charts/49/supplemental/language_matching.html)
14. "If you cannot provide the preferred language for a user, you can specify another language as a fallback.", "fallback depending on user language" and "fallbackLng" - Fallback, i18next documentation [https://www.i18next.com/principles/fallback](https://www.i18next.com/principles/fallback)
15. "Screen readers can load the correct pronunciation rules." - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
16. "Morisyen, a French-based Creole" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
