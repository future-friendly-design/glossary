---
term: Exonym
slug: exonym
aliases: []
level: intermediate
depth: deep
summary: >-
  An exonym is a name that outsiders use for a group of people, a language, a script or a place, instead of the name used by the people themselves.
related:
  - autonym
  - language
  - localization
  - cldr
  - iso-639
  - component
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Glossary of Terms for the Standardization of Geographical Names (United Nations)
    url: https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf
    type: authority
  - title: 'Tłı̨chǫ Resources (Government of Northwest Territories)'
    url: https://gnwt.ca/arts-culture-and-languages/indigenous-languages/tlicho-resources
    type: authority
child_of: language
contrasts_with:
  - autonym
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Exonym

## Definition

An exonym is a name that outsiders use for a group of people, a language, a script or a place, instead of the name used by the people themselves.<sup>1</sup> <sup>2</sup>

One [language](language.md) can have many exonyms, because other languages each have their own word for it. For example, the language that its speakers call "Deutsch" is "German" in English, "allemand" in French<sup>3</sup> and "saksa" in Finnish.<sup>4</sup> Places have exonyms too. Warsaw is the English exonym for Warszawa.<sup>5</sup>

The name that people use for themselves is the [autonym](autonym.md). An autonym written in another [script](../writing-systems-and-scripts/script.md), a set of symbols used to write languages, is still an autonym. Moskva is the official way to write Москва in Latin letters, so it is not an exonym.<sup>6</sup> The English name Moscow is one.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), an exonym is part of content, what people read, hear or watch in your product, and is related to the language of that content and to search. An exonym, the name that outsiders use for a language or a place, matters most when a product shows that name to somebody who does not speak the language. The name can be in a form, a translation tool, a search box or on a map. The reader needs the word they already know, so the right exonym depends on the language of the page.

When the language of the page changes, many exonyms on it change too. In a translation tool, the label 日本語 (Japanese) helps people who cannot read 日本語.<sup>7</sup> The word in brackets is the exonym, and on a French page it becomes "japonais".<sup>8</sup> The new word is often longer or shorter (see [text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md)), so the [component](../../design-terms/component.md) that holds the label needs room for each language of the product.

Search depends on the same names. People may type "German", "allemand" or "Deutsch", the [autonym](autonym.md) that its own speakers use, and all three have to lead to one language.

An exonym can also go out of date, when the people it names want another name. Tłı̨chǫ is a language of the Northwest Territories in Canada, and the territorial government calls "Dogrib" its historic English exonym, a name that some speakers use too.<sup>9</sup> The [ISO 639-3](iso-639.md) list of language codes used "Dogrib" as the main name until 2024. The main name is now "Tlicho", without the marks in Tłı̨chǫ.<sup>10</sup> But [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), a shared collection of language data that many products use, still had "Dogrib" for English in version 49.1.<sup>11</sup> So a product that takes its names from CLDR can go on showing the older name until a [localization](../../programming-terms/internationalization-and-localization/localization.md) team corrects it.

### Do and don't

| Do | Don't |
| --- | --- |
| In a form that asks about languages, show the name of each one in the language of the page. Japanese is "Japanese" on an English page and "japonais" on a French one. Both words are exonyms. | Leave the exonyms in English on every page. |
| Let search find a language by its autonym and by its exonyms. | Show "no results" because somebody typed an exonym from another language. |
| Ask which name a community prefers, because some exonyms are offensive to the people they name.<sup>12</sup> Write the answer in your [documentation](../../design-terms/design-systems/documentation.md), with the date and who told you. | Assume that a name in a standard is the preferred one. SIL, which looks after ISO 639-3, says that its reference names do not imply this.<sup>13</sup> |
| Update an exonym when the people it names want another name, even if your data source still has the old one. | Copy exonyms once and never look at them again. |
| Use a code as the ID for a language in your data. | Use an exonym as the ID, because the name can change. |

### Common mistake

Using one list of language names for two different jobs. A team builds a language picker, the menu that changes the language of the page, and fills it with autonyms. Then they use the same list in a profile form that asks "Which languages do you speak?". Somebody who fills in the form in French now has to find Japanese under 日本語, which they may not be able to read. The W3C, which writes standards for the web, separates the two jobs. It says that a list inside a form should be all in the language of the page.<sup>14</sup>

Ask what the person is choosing. If they are choosing the language they want to read, show autonyms. If they are answering a question about languages, show the names in the language of the page.

***

## References

**Parent:** [Language](language.md)

### Related terms and mentions

<details>

<summary>To choose which name to show: which one fits the reader and the community? (5)</summary>

* [Autonym](autonym.md): the name people use for their own language. Show it when somebody chooses the language they want to read. In a form that asks about languages, show each name as it is in the language of the form, such as "Japanese" in English
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Its components can show exonyms, and many of these names change with the language of the page
* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write down which name a community prefers, with the date and who told you
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. Exonyms have to be translated for every language of the product, and autonyms do not
* [Script](../writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Moskva is Москва written in Latin letters, and still an autonym, so the script does not show whether a name is an exonym

</details>

<details>

<summary>To find the names and store them: which name does the data give, and is it the right one? (2)</summary>

* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): a shared collection of language data. It is a good place to start, but it can still have an older name: version 49.1 used "Dogrib" as the English name of the Tłı̨chǫ language
* [ISO 639](iso-639.md): the standard for language codes. Use the code as the ID in your data, because a name can change

</details>

<details>

<summary>To fit the names on the screen: how long is each one in another language? (2)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a language picker. Leave room for the exonym in brackets, as in 日本語 (Japanese), because the exonym changes with the language of the page
* [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md): the growth in space that translated text needs. "German" is "allemand" in French, which is longer, so do not make a language picker only as wide as the names in one language

</details>

<details>

<summary>Backlinks: 3 pages that link to Exonym</summary>

**Language & linguistic terms (3):** [Autonym](autonym.md) · [L1 speakers (first language)](l1-speakers.md) · [Language](language.md)

</details>

### Further learning

* Foundations: [Glossary of Terms for the Standardization of Geographical Names (United Nations)](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
* Foundations: [Tłı̨chǫ Resources (Government of Northwest Territories)](https://gnwt.ca/arts-culture-and-languages/indigenous-languages/tlicho-resources)

## Cited sources

1. "EXONYMS are terms applied to ethnic groups by people of a different ethnic identity" - Indigenous Peoples: Terminology, Towson University Libraries [https://towson.libguides.com/indigenous-peoples/terminology](https://towson.libguides.com/indigenous-peoples/terminology)
2. "differing in its form from the name used in the official language or languages of the area where the geographical feature is situated" - Glossary of Terms for the Standardization of Geographical Names, United Nations Group of Experts on Geographical Names [https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
3. `"de": "allemand"` - CLDR 49.1, language names in French, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fr/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fr/languages.json)
4. `"de": "saksa"` - CLDR 49.1, language names in Finnish, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fi/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fi/languages.json)
5. "Warsaw is the English exonym for Warszawa" - Glossary of Terms for the Standardization of Geographical Names, United Nations Group of Experts on Geographical Names [https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
6. "The officially romanized endonym Moskva for Москва is not an exonym" - Glossary of Terms for the Standardization of Geographical Names, United Nations Group of Experts on Geographical Names [https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf](https://unstats.un.org/unsd/ungegn/pubs/documents/Glossary_of_terms_rev.pdf)
7. "using the language of the current page, so that users can tell what the native word means" and "names in the language of the current page should really be translated for every page where they appear" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
8. `"ja": "japonais"` - CLDR 49.1, language names in French, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fr/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/fr/languages.json)
9. "Speakers may refer to Tłı̨chǫ itself, Tłı̨chǫ Yatıì, or its historic English exonym Dogrib" - Tłı̨chǫ Resources, Government of Northwest Territories [https://gnwt.ca/arts-culture-and-languages/indigenous-languages/tlicho-resources](https://gnwt.ca/arts-culture-and-languages/indigenous-languages/tlicho-resources). The spelling Tłı̨chǫ follows the community's own site, the Tłı̨chǫ History Project [https://www.tlichohistory.ca/en](https://www.tlichohistory.ca/en)
10. The page records change request 2019-052, adopted on 3 April 2024, which changed the reference name from "Dogrib" to "Tlicho" - 639 Identifier Documentation: dgr, SIL Global [https://iso639-3.sil.org/code/dgr](https://iso639-3.sil.org/code/dgr). The request asked for "Tłı̨chǫ" and says that it "is the name used for the Dogrib language by native speakers of the language" [https://iso639-3.sil.org/sites/iso639-3/files/change_requests/2019/2019-052.pdf](https://iso639-3.sil.org/sites/iso639-3/files/change_requests/2019/2019-052.pdf)
11. `"dgr": "Dogrib"` - CLDR 49.1, language names in English, Unicode CLDR Project [https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/en/languages.json](https://github.com/unicode-org/cldr-json/blob/49.1.0/cldr-json/cldr-localenames-full/main/en/languages.json)
12. "Be aware that in some cases exonyms are considered slurs" - Indigenous Peoples: Terminology, Towson University Libraries [https://towson.libguides.com/indigenous-peoples/terminology](https://towson.libguides.com/indigenous-peoples/terminology)
13. "does not imply it is to be preferred in any application to any other name" - ISO 639-3 Downloads, SIL Global [https://iso639-3.sil.org/code_tables/download_tables](https://iso639-3.sil.org/code_tables/download_tables)
14. "if you are filling in a form and selecting your country of residence or language from a list, then the selection list should be all in the language of the current page" - Using select to link to localized content, W3C Internationalization [https://www.w3.org/International/questions/qa-navigation-select](https://www.w3.org/International/questions/qa-navigation-select)
