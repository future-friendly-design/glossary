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

A creole is a language that formed when groups who spoke different languages came into contact, and that became the native language of a community.<sup>1</sup> <sup>2</sup> It took much of its vocabulary from one of those [languages](language.md),<sup>3</sup> or sometimes from two.<sup>4</sup>

Haitian Creole is one example. Its [autonym](autonym.md), the name that its own speakers use, is kreyòl, and most of its words come from French.<sup>5</sup> It is still a different language from French, with its own grammar. It is written in the [Latin script](../writing-systems-and-scripts/latin-script.md),<sup>6</sup> and has had its own official [orthography](../writing-systems-and-scripts/orthography.md), or spelling rules, since 1979.<sup>7</sup> It uses `ò`,<sup>8</sup> which French normally does not.<sup>9</sup> The language that gave a creole most of its words is called its [lexifier](lexifier.md).

A creole is a full language. Its words and grammar can say everything its [native speakers](l1-speakers.md), the people who grew up with it, need to say.<sup>10</sup> Still, a creole is sometimes taken for a version of its lexifier,<sup>11</sup> also by some of the people who speak it.<sup>12</sup> Linguists debate this, but in general they treat creoles as languages of their own.<sup>13</sup>

Linguists do not agree on where a [pidgin](pidgin.md) ends and a creole begins. A pidgin also forms when groups share no language, but it starts out small, with no native speakers. In an older, common view, a pidgin becomes a creole when children grow up speaking it,<sup>14</sup> and Tok Pisin, spoken in Papua New Guinea, is given as an example.<sup>15</sup> Some linguists doubt that creoles began as pidgins, because the history of the European colonies, where many creoles formed, does not support it.<sup>16</sup> One of them says that neither Tok Pisin nor Nigerian Pidgin should be called a creole.<sup>17</sup>

Not every language that came from contact is a creole. Michif is the official language of the Métis Nation. One variety, called Heritage Michif or Southern Michif, combines French nouns with the grammar of nēhiyawēwin (Cree).<sup>18</sup> Linguists call this variety a mixed language.<sup>19</sup>

"Creole" is a word for groups of people too, and that use is the older one.<sup>20</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a creole is part of language support (the work that lets people use a product in their own language), and is related to the [components](../../design-terms/component.md), the [fonts](../../programming-terms/fonts/font.md) and the [language tags](../../programming-terms/internationalization-and-localization/language-tag.md) in the code, the short codes that say which language a text is in. It matters because a creole needs a name and a language tag of its own, and sometimes another font, even when your product already has the language that most of its words come from. For example, if text in Haitian Creole has the tag for French, a screen reader, software that reads a page aloud, may read it as if it were French.<sup>21</sup> If your font was chosen for French and has no shape for `ò`, that letter may appear in another font.<sup>22</sup> So when your product offers a creole, your team has to decide three things: which name people see in the menu where they choose a language, which language tag the text gets, and which font to use.

Somebody who reads only Haitian Creole cannot use a page in French. So when your site has to reach people in the language they grew up with, such as for a health service or an emergency alert, plan for the creole as a language of its own. The website of the [United Nations in Haiti](https://haiti.un.org/ht) does this. Its language picker, the component where people change the language of the site, lists `Français`, `English` and `Kreyòl` side by side.<sup>23</sup> `Kreyòl` is the autonym of Haitian Creole, so its speakers can find their language in the list. When they select it, a page in Haitian Creole opens. In the code, that page has the language tag `ht`,<sup>24</sup> <sup>25</sup> and not the tag for French. So a screen reader that has pronunciation rules for Haitian Creole can load them,<sup>26</sup> and people hear the page read as Haitian Creole.

When you add a creole to your own site, check two things:

* **The font:** Check that it has a shape for every [symbol](../writing-systems-and-scripts/symbol.md) the creole uses, such as letters, and for every [mark](../writing-systems-and-scripts/mark.md), such as the accent on `ò`. This is called checking its [font coverage](../../programming-terms/fonts/font-coverage.md). Check every [weight](../../programming-terms/fonts/font-weight.md) you use. Then ask people who read the creole whether real words look right.
* **The dates:** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) is a shared collection of facts about languages, and software can take the names of months from it. Version 49.1 has no names of months for Haitian Creole.<sup>27</sup> In our test, we asked Chrome 159 and Firefox 162 for a date in Haitian Creole. Neither of them had date formats for it, so each one used its own language,<sup>28</sup> which was English (on a Mac, December 2026). A developer may have to add the names of the months, with help from people who use the creole.

For the other things a new language needs, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

### Do and don't

| Do | Don't |
| --- | --- |
| Give text in a creole its own language tag, such as `ht` for Haitian Creole. The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires the main language of a page to be in the code at Level A,<sup>29</sup> and the language of each passage at Level AA, with a few exceptions such as proper names.<sup>30</sup> | Label Haitian Creole as French. A screen reader can use the label to load its pronunciation rules,<sup>31</sup> so it may load the French ones. |
| List a creole under the name its speakers use. | List it as a version of another language. |
| Use the official spelling of the creole where there is one, and ask people who read the creole to review your text. | Make up spellings from the rules of its lexifier. |

### Common mistake

Sending only French to Haiti and counting Haitian Creole as covered. Both are official languages there, and the 1987 constitution calls Haitian Creole the common language that unites all Haitians.<sup>32</sup> Only a minority of people in Haiti speak French,<sup>33</sup> so a health notice in French does not reach most of the people it is for. Before you choose a language for a place, ask which language people there want to read, and not only which languages are official.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To tell it apart from similar terms: how did it start, and where do its words come from? (3)</summary>

* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first, as children. Creoles have them. Some may read another language more easily, so ask which language they want to read
* [Lexifier](lexifier.md): the language that most words of a creole come from. French is the lexifier of Haitian Creole, but text in French does not reach most people in Haiti
* [Pidgin](pidgin.md): a language that starts with no native speakers. Linguists do not agree on where a pidgin ends and a creole begins, so do not decide from the word whether a language needs support

</details>

<details>

<summary>To add a creole to a product: which name and code will you use? (6)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. A screen reader may read Haitian Creole as if it were French when the text is labelled as French
* [Autonym](autonym.md): the name people use for their own language. List Haitian Creole as `Kreyòl`, and not as a kind of French. CLDR has the longer `Kreyòl Ayisyen`, which can help when your picker has more than one creole
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. Give the creole an entry of its own there, also when the picker already lists its lexifier
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Plan for a creole as for any other language, with its own name, code, spelling and tested fonts
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Haitian Creole is `ht`, and `fr-HT` means French as used in Haiti
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a code that names a language and often a place. Give the creole a locale of its own, so that software can keep translations into the creole apart from translations into its lexifier. For `ht`, software may write dates in another language, so test them

</details>

<details>

<summary>To write and show the text: which spelling will you use, and does the font fit it? (8)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It lists the letters of Haitian Creole, so you can use it to check a font. Version 49.1 has no names of months for it, so check the dates too
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Check every weight for the symbols and marks of the creole, such as `è` and `ò` in Haitian Creole
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A font chosen for French may not have `ò`, so check it before you use the font for Haitian Creole
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Each weight is usually a font file of its own, so `ò` can be in the regular file and missing from the bold one
* [Latin script](../writing-systems-and-scripts/latin-script.md): the script of Haitian Creole, and of French. Sharing a script does not mean sharing every symbol, so look for `ò` in the font
* [Mark](../writing-systems-and-scripts/mark.md): a symbol that is added to another symbol, such as the accent on `ò`. A font can have `o` and not `ò`, so check each letter together with its mark
* [Orthography](../writing-systems-and-scripts/orthography.md): the rules one language has for using a script. Haitian Creole has had an official one since 1979, so do not make up spellings from French
* [Symbol](../writing-systems-and-scripts/symbol.md): an individual visual element that makes up a script. Two languages can share a script and use different symbols: Haitian Creole uses `ò`, and French normally does not

</details>

<details>

<summary>Backlinks: 4 pages that link to Creole</summary>

**Language & linguistic terms (4):** [L2 speakers (second language)](l2-speakers.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Pidgin](pidgin.md)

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
6. `<language type="ht" scripts="Latn"/>` - supplemental data, which lists the scripts of each language, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/supplemental/supplementalData.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/supplemental/supplementalData.xml)
7. "opened up to Creole in 1979" and "Since that date, Creole has had an official orthography with a phonological basis" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
8. "eè {en}" and "oò {on}" - Haitian Creole locale data (`ht.xml`), main exemplar characters, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ht.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ht.xml)
9. "m n oô œ p" - French locale data (`fr.xml`), main exemplar characters, which list `ô` and not `ò`, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/fr.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/fr.xml)
10. "like those of any native language, large enough to meet all the communicative needs of its speakers" - Creole, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-ac](https://linguistics.osu.edu/jpcl/resources/glossary/terms-ac)
11. "creoles may be characterized as mere dialects of their European counterparts" and "generally muffles the urgency for creole translation" - A Creole Call for Localization, MultiLingual, September/October 2020 [https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/](https://multilingual.com/issues/sept-oct-2020/a-creole-call-for-localization/)
12. "in many places where these varieties coexist with their lexifiers, their speakers do not think they speak a separate language, only a different variety" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
13. "This issue is still being debated but pidgins and creoles are, in general, considered independent linguistic systems." - Language vs. dialect, JPCL Glossary of Pidgin and Creole Terms, Ohio State University [https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl](https://linguistics.osu.edu/jpcl/resources/glossary/terms-gl)
14. "The classical view that creolisation is a process that takes place when a Pidgin becomes the mother tongue of its speakers" - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
15. "before it develops into a Creole, as in the case of Tok Pisin in New Guinea. However, a Pidgin does not always develop into a Creole." - The Acquisition of Creole Languages: How Children Surpass their Input (excerpt), Dany Adone, Cambridge University Press [https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf](https://assets.cambridge.org/97805211/99650/excerpt/9780521199650_excerpt.pdf)
16. "creoles evolved from erstwhile pidgins has been questioned, on the grounds that it is not supported by the history of colonization" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
17. "it should not be extended to expanded pidgins such as Melanesian pidgins and Nigerian and Cameroon Pidgin Englishes" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
18. "the historical and official language of the Métis Nation" and "Also known as Southern Michif, this language combines French nouns and nēhiyawēwin grammar" - Language, Métis National Council [https://www.metisnation.ca/what-we-do/culture-heritage-and-language/language/](https://www.metisnation.ca/what-we-do/culture-heritage-and-language/language/)
19. "Michif is not a creole language. Michif is not a pidgin language. Michif is a mixed language" - Survey chapter: Michif, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/75](https://apics-online.info/surveys/75)
20. "coined in Latin America for locally born people of nonindigenous stock in the late sixteenth century and used in reference to a ‘corrupted’ variety of Portuguese spoken in Senegal in the late seventeenth century" - Pidgin and Creole Languages, Salikoko S. Mufwene, International Encyclopedia of the Social & Behavioral Sciences, 2015 [https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf](https://mufwene.uchicago.edu/publications/CREOLES%20AND%20PIDGINS%20-%20IESBS%202015.pdf)
21. "Screen readers can load the correct pronunciation rules." - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
22. "a user agent may use a system font fallback procedure to locate an appropriate font that does" - CSS Fonts Module Level 3, W3C Recommendation [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
23. "Français English Kreyòl" - language picker, Nasyonzini Ayiti (United Nations in Haiti), checked 28 December 2026 [https://haiti.un.org/ht](https://haiti.un.org/ht)
24. `lang="ht"` - in the code of the page, Nasyonzini Ayiti (United Nations in Haiti), checked 28 December 2026 [https://haiti.un.org/ht](https://haiti.un.org/ht)
25. "Subtag: ht Description: Haitian Description: Haitian Creole" - Language Subtag Registry, IANA [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
26. "Both assistive technologies and conventional user agents can render text more accurately when the language of the web page is identified. Screen readers can load the correct pronunciation rules." - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
27. `language type="ht"` - Haitian Creole locale data (`ht.xml`), which holds the name of the language, its letters and a few symbols for numbers, and nothing for dates, Unicode CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ht.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ht.xml)
28. "or the runtime doesn't have a locale that matches the request, then the runtime's default locale is used" - Intl, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl)
29. "can be programmatically determined" - Success Criterion 3.1.1 Language of Page (Level A), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-page)
30. "each passage or phrase in the content can be programmatically determined except for proper names" - Success Criterion 3.1.2 Language of Parts (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#language-of-parts)
31. "Screen readers can load the correct pronunciation rules." - Understanding Success Criterion 3.1.1: Language of Page, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)
32. "All Haitians are united by a common language: Creole. Creole and French are the official languages of the Republic" - Constitution of Haiti, 1987, Article 5, English translation, Political Database of the Americas, Georgetown University [https://pdba.georgetown.edu/Constitutions/Haiti/haiti1987.html](https://pdba.georgetown.edu/Constitutions/Haiti/haiti1987.html)
33. "Whereas all Haitians can speak Creole, only a minority of the population" and "actually speak French" - Survey chapter: Haitian Creole, Atlas of Pidgin and Creole Language Structures Online, 2013 [https://apics-online.info/surveys/49](https://apics-online.info/surveys/49)
