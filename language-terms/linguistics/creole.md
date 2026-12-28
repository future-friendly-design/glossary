---
term: Creole
slug: creole
aliases:
  - creole language
keywords:
  - creole language
level: intermediate
depth: deep
summary: >-
  A creole is a language that formed when groups who spoke different
  languages came into contact, and that became the native language of a
  community.
related:
  - language
  - pidgin
  - lexifier
  - l1-speakers
  - language-family
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: 'JPCL Glossary of Pidgin and Creole Terms: Creole (Ohio State)'
    url: https://linguistics.osu.edu/jpcl/resources/glossary/terms-ac
    type: authority
  - title: 'Haitian Creole (Atlas of Pidgin and Creole Language Structures)'
    url: https://apics-online.info/surveys/49
    type: authority
child_of: language
contrasts_with:
  - pidgin
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Creole

## Definition

A creole is a language that formed when groups who spoke different languages came into contact, and that became the native language of a community.<sup>1</sup> <sup>2</sup> It took much of its vocabulary from one of those languages,<sup>3</sup> or sometimes from two.<sup>4</sup>

Haitian Creole is one example. Its speakers call it kreyòl, and most of its words come from French.<sup>5</sup> It is still a different [language](language.md) from French, with its own grammar and spelling. The language that gave a creole most of its words is called its [lexifier](lexifier.md).

A creole is a full language. Its words and grammar can say everything its [native speakers](l1-speakers.md), the people who grew up with it, need to say.<sup>6</sup>

Linguists do not agree on where a [pidgin](pidgin.md) ends and a creole begins. A pidgin also forms when groups share no language, but it starts out small, with no native speakers. In an older, common view, a pidgin becomes a creole when children grow up speaking it,<sup>7</sup> and Tok Pisin, spoken in Papua New Guinea, is given as an example.<sup>8</sup> Some linguists doubt that creoles began as pidgins, because the history of the European colonies, where many creoles formed, does not support it.<sup>9</sup> One of them says that neither Tok Pisin nor Nigerian Pidgin should be called a creole.<sup>10</sup>

Not every language that came from contact is a creole. Michif is the official language of the Métis Nation. One variety, called Heritage Michif or Southern Michif, combines French nouns with the grammar of nēhiyawēwin (Cree).<sup>11</sup> Linguists call this variety a mixed language.<sup>12</sup>

"Creole" is a word for groups of people too, and that use is the older one.<sup>13</sup>

### Why it matters in design systems

A creole belongs to the language part of a [design system](../../design-terms/design-system.md): the languages that a product supports, and the people who use them. Most of its words come from another language, which the product may already have. But a creole is sometimes taken for a mere version of that language, and translating it can seem less urgent.<sup>14</sup> It is a language of its own, and three other parts of the system have to show that. The language picker, the [component](../../design-terms/component.md) where people change the language of a website or an app, needs an entry for it. The content needs text in it. The code needs its [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), the short code that tells software which language a text is in. This matters when a product has to reach people in the language they grew up with, such as a health service, a school website or an emergency alert.

The website of the United Nations in Haiti has all three. Its picker lists `Français`, `English` and `Kreyòl` side by side.<sup>15</sup> Somebody who chooses `Kreyòl` gets a page in Haitian Creole with the tag `ht`,<sup>16</sup> the code for that language.<sup>17</sup> The tag tells a screen reader, software that reads a page aloud, that the text is not French. The tag `fr-HT` would mean French as used in Haiti. The [United States Environmental Protection Agency](https://www.epa.gov/) lists two choices as well, `Français` and `Kreyòl ayisyen`.<sup>18</sup> The second is the [autonym](autonym.md) of Haitian Creole, its name in the language itself.

The new text brings its own spelling, and the spelling leads to the font. Haitian Creole has had an official [orthography](../writing-systems-and-scripts/orthography.md), the rules for writing a language, since 1979, and it is based on sounds.<sup>19</sup> The shared language data called [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) lists `è` and `ò` among its letters.<sup>20</sup> French spelling does not normally use `ò`,<sup>21</sup> so a [font](../../programming-terms/fonts/font.md) that worked for French still needs a check, in every weight.

Dates need a check too. The code `ht`, or `ht-HT` with Haiti added,<sup>22</sup> can also be used as a [locale](../../programming-terms/internationalization-and-localization/locale.md), which tells software which version of a text to show and how to write things such as dates. But version 48 of CLDR has no names of months in Haitian Creole.<sup>23</sup> In a test in December 2026, Chrome and Firefox were asked for a date in `ht`, and both gave an English one. So a page in Haitian Creole can show an English date, unless the team supplies the names of the months itself.

### Do and don't

| Do | Don't |
| --- | --- |
| Give text in a creole its own language tag, such as `ht` for Haitian Creole. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires the main language of a page to be in the code at Level A,<sup>24</sup> and the language of each passage at Level AA, with a few exceptions such as proper names.<sup>25</sup> | Label Haitian Creole as French. A screen reader, software that reads a page aloud, uses the label to load its pronunciation rules,<sup>26</sup> so it may read Haitian Creole as if it were French. |
| List a creole under the name its speakers use. | Put it under another language in the picker, as if it were a version of that language. |
| Use the official spelling of the creole where there is one, and ask speakers to review your text. | Make up spellings from the rules of its lexifier. |

### Common mistake

Sending only French to Haiti and counting Haitian Creole as covered. Both are official languages there, and the 1987 constitution calls Creole the common language that unites all Haitians.<sup>27</sup> Only a minority of people in Haiti speak French,<sup>28</sup> so a health notice in French does not reach most of the people it is for. Before you choose a language for a place, ask which one people there grew up with, not only which ones are official.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To tell it apart from similar terms: how did it start, and where do its words come from? (3)</summary>

* [L1 speakers](l1-speakers.md): the people who learned a language first, as children. Creoles have them. Some may read another language more easily, so ask which one they want to read
* [Lexifier](lexifier.md): the language that most words of a creole come from. French is the lexifier of Haitian Creole, but text in French does not reach most people in Haiti
* [Pidgin](pidgin.md): a language that starts with no native speakers. Linguists do not agree on where a pidgin ends and a creole begins, so ask the community what it calls its language

</details>

<details>

<summary>To add a creole to a product: which name and code will you use? (6)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. A screen reader may read Haitian Creole as if it were French when the text is labelled as French
* [Autonym](autonym.md): the name people use for their own language. List Haitian Creole as `Kreyòl ayisyen`, and not as a kind of French
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. Give the creole an entry of its own there, also when the picker already lists its lexifier
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Plan for a creole as for any other language, with its own name, code, spelling and tested fonts
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Haitian Creole is `ht`, and `fr-HT` means French as used in Haiti
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that names a language and often a place. A creole needs one of its own, so that its text is stored apart from the text of its lexifier. For `ht`, software may still write dates in English, so test them

</details>

<details>

<summary>To write and show the text: which spelling will you use, and does the font fit it? (3)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It lists the letters of Haitian Creole, so you can use it to check a font. Version 48 has no names of months for it, so check the dates too
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Check every weight for the symbols and marks of the creole, such as `è` and `ò` in Haitian Creole
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. Haitian Creole has had an official one since 1979, so do not make up spellings from French

</details>

<details>

<summary>Backlinks: 4 pages that link to Creole</summary>

**Language & linguistic terms (4):** [L2 speakers](l2-speakers.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Pidgin](pidgin.md)

</details>

### Further learning

* Foundations: [JPCL Glossary of Pidgin and Creole Terms: Creole (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-ac)
* Foundations: [Haitian Creole (Atlas of Pidgin and Creole Language Structures)](https://apics-online.info/surveys/49)

## Cited sources

1. "creoles and pidgins are new language varieties that developed out of contacts between colonial nonstandard varieties of a European language and several non-European languages" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
2. "The fundamental difference between Creole languages and Pidgins is that Creole languages have native speakers." - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
3. "the language from which a creole has evolved, having selected most of its vocabulary from it" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
4. "Major lexifiers: English, Portuguese" - Structure dataset 3: Saramaccan, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/contributions/3](https://apics-online.info/contributions/3)
5. "Autoglossonym: kreyòl" and "Major lexifier: French" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
6. "like those of any native language, large enough to meet all the communicative needs of its speakers" - Creole, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-ac](https://linguistics.osu.edu/jpcl/resources/glossary/terms-ac)
7. "The classical view that creolisation is a process that takes place when a Pidgin becomes the mother tongue of its speakers" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
8. "before it develops into a Creole, as in the case of Tok Pisin in New Guinea. However, a Pidgin does not always develop into a Creole." - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
9. "creoles evolved from erstwhile pidgins has been questioned, on the grounds that it is not supported by the history of colonization" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
10. "it should not be extended to expanded pidgins such as Melanesian pidgins and Nigerian and Cameroon Pidgin Englishes" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
11. "the historical and official language of the Métis Nation" and "Also known as Southern Michif, this language combines French nouns and nēhiyawēwin grammar" - Language, Métis National Council [https://www.metisnation.ca/what-we-do/culture-heritage-and-language/language/](https://www.metisnation.ca/what-we-do/culture-heritage-and-language/language/)
12. "Michif is not a creole language. Michif is not a pidgin language. Michif is a mixed language" - Survey chapter: Michif, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/75](https://apics-online.info/surveys/75)
13. "coined in Latin America for locally born people of nonindigenous stock in the late sixteenth century and used in reference to a ‘corrupted’ variety of Portuguese spoken in Senegal in the late seventeenth century" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
14. "creoles may be characterized as mere dialects of their European counterparts" and "generally muffles the urgency for creole translation" - A Creole Call for Localization, MultiLingual, September/October 2020 [https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/](https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/)
15. "Français English Kreyòl" - language picker, Nasyonzini Ayiti (United Nations in Haiti), checked 28 December 2026 [https://haiti.un.org/ht](https://haiti.un.org/ht)
16. `lang="ht"` - in the code of the page, Nasyonzini Ayiti (United Nations in Haiti), checked 28 December 2026 [https://haiti.un.org/ht](https://haiti.un.org/ht)
17. "Subtag: ht Description: Haitian Description: Haitian Creole" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
18. "Français Kreyòl ayisyen" - Ressources environnementales en français, list of languages on the page, United States Environmental Protection Agency, updated 4 August 2026 [https://www.epa.gov/lep/french](https://www.epa.gov/lep/french)
19. "opened up to Creole in 1979" and "Since that date, Creole has had an official orthography with a phonological basis" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
20. "eè {en}" and "oò {on}" - Haitian Creole locale data (`ht.xml`), main exemplar characters, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml)
21. "m n oô œ p" - French locale data (`fr.xml`), main exemplar characters, which list `ô` and not `ò`, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/fr.xml)
22. `language type="ht"` and `territory type="HT"` - locale data for Haitian Creole in Haiti (`ht_HT.xml`, beside `ht.xml` for the language alone), Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/ht_HT.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/ht_HT.xml)
23. `language type="ht"` - Haitian Creole locale data (`ht.xml`), which holds the name of the language, its letters and a few symbols for numbers, and nothing for dates, Unicode CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/ht.xml)
24. "can be programmatically determined" - Success Criterion 3.1.1 Language of Page (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page)
25. "each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
26. "Screen readers can load the correct pronunciation rules." - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
27. "All Haitians are united by a common language: Creole. Creole and French are the official languages of the Republic" - Constitution of Haiti, 1987, Article 5, English translation, Political Database of the Americas, Georgetown University [https://pdba.georgetown.edu/Constitutions/Haiti/haiti1987.html](https://pdba.georgetown.edu/Constitutions/Haiti/haiti1987.html)
28. "Whereas all Haitians can speak Creole, only a minority of the population" and "actually speak French" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
