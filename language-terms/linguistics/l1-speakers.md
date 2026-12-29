---
term: L1 speakers (first language)
slug: l1-speakers
aliases:
  - L1 speakers
  - first-language speakers
  - native speakers
  - mother-tongue speakers
  - L1
  - first language
  - mother tongue
  - native language
keywords:
  - L1 speakers
  - first-language speakers
  - native speakers
  - mother-tongue speakers
  - L1
  - first language
  - mother tongue
  - native language
level: foundational
depth: deep
summary: "The L1 speakers of a language are the people who learned it as a first language, usually in early childhood."
related:
  - l2-speakers
  - language
  - ethnologue
  - endangered-language
  - macrolanguage
  - exonym
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: "Mother tongue of person (Statistics Canada)"
    url: https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023
    type: authority
  - title: "Ethnologue: Methodology"
    url: https://www.ethnologue.com/methodology/
    type: authority
child_of: language
contrasts_with:
  - l2-speakers
license: CC-BY-4.0
tags:
  - language-linguistics
---

# L1 speakers (first language)

## Definition

The L1 speakers of a language are the people who learned it as a first language, usually in early childhood.<sup>1</sup>

L1 is short for "first language". The L stands for "language", and the 1 for "first". For example, someone raised speaking Spanish at home is an L1 speaker of Spanish, whatever other [languages](language.md) they learn later. A first language can also be a [sign language](sign-language.md).

L1 speakers are also called native speakers. People often say "mother tongue" or "native language" for a first language, but a census can define "mother tongue" in its own way.<sup>2</sup>

A person can have more than one L1. [Statistics Canada](https://www.statcan.gc.ca/en/start), for example, counts two or more mother tongues when a person learned the languages at the same time at home, before starting school, and still understands them.<sup>3</sup> People who learned a language after their first are its [L2 speakers](l2-speakers.md). One person can be an L1 speaker of one language and an L2 speaker of another.

L1 says when somebody learned a language. It does not say that they can read it, because some people learned to read in another language.<sup>4</sup> For example, somebody in Egypt may grow up with Egyptian Arabic, which is not known to be taught in schools,<sup>5</sup> and read Standard Arabic, which is used for teaching.<sup>6</sup>

Speaker numbers do not all count the same people. Statistics Canada publishes one number for the people who have a language as their mother tongue. It publishes another number for everybody who says that they can hold a conversation in that language.<sup>7</sup> The second number includes L2 speakers. [Ethnologue](ethnologue.md), a catalogue of living languages, gives the two groups separately when it has the data.<sup>8</sup> The number of L1 speakers and the number of all speakers can be far apart. Swahili, for example, has more L2 speakers than L1 speakers.<sup>9</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), testing with L1 speakers (people who learned a language first) is part of checking that a language works in your product, and is related to the [fonts](../../programming-terms/fonts/font.md), the [components](../../design-terms/component.md) and the words in them. It matters because L1 speakers who read the language can see what somebody who does not read it may miss: a [mark](../writing-systems-and-scripts/mark.md), such as an accent, in the wrong place, a line that breaks where it should not, or a label that nobody would say. So your team has to decide who tests each language on the finished screen. Look for people who learned the language first and also read it.

Supporting more than one language is not only about translating the words. It is also about testing the translated content with people who read the language, to make sure that it still makes sense.<sup>10</sup> This matters even more when the text was translated automatically, because every word can be correct and the message can still be wrong.<sup>11</sup> The page on [localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md), adapting a product to a language and a place, has a real example in Spanish.

Take [Thai](../writing-systems-and-scripts/thai-script.md), which is written without spaces between words. Software can use a dictionary to find where a word ends,<sup>12</sup> and a line may still break in the wrong place. Somebody who does not read Thai may see nothing wrong. An L1 speaker who reads Thai can show you the word that was cut in two.

Show people whole words in real components, and ask about three things:

* **The font:** Is every part of each word there, and is each mark in the right place?
* **The component:** Does the text fit, and does each line break where it should?
* **The words:** Would people really say this on a button or in an error message?

When the problem is in a shared component, fix it there, so that every product can get the fix. When it is in the font, you may need to choose another font. To see what else a written language needs, follow the steps in [Trace a language's requirements](language.md#trace-a-languages-requirements).

If the language is a sign language and your product has signed videos, ask deaf people who grew up with it to work on them with you and to check the signing.<sup>13</sup> If the language is not written and your product has audio in it, ask L1 speakers to listen to it.

Some people have two first languages. If a form asks for a first language, as a census does, let people give more than one, and show the [names of the languages](exonym.md) in the language of the page.

Your product team may also use speaker numbers when it plans. Check who a number counts. A number that counts only L1 speakers leaves out everybody who learned the language later.

### Do and don't

| Do | Don't |
| --- | --- |
| Ask L1 speakers who read the language to check translated text on the finished screen. If you cannot find any, ask other people who read the language well. | Treat a translation as finished when nobody who reads the language well has seen it on the finished screen. |
| Let people give more than one first language. | Build a form that expects everybody to have one L1. |
| Write down whether a number counts L1 speakers (first language), L2 speakers (a language learned later) or both, with its source and its year. Keep that note in your [documentation](../../design-terms/design-systems/documentation.md). | Quote a "number of speakers" on its own, or compare two numbers that count different people. |

### Common mistake

Assuming that people want to read their first language. If a product sets its language from an answer about mother tongue, it can show somebody a page they cannot read well. Ask which language the person wants to read, hear or watch. In the language picker, the menu that changes the language of the page, show each language under the name its own speakers use, which is its [autonym](autonym.md), together with its name in the language of the page. Let people change the choice at any time.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Mother tongue: at [Statistics Canada](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023), which uses it for the language and not for its speakers, and counts only people who still understand the language
* Native speakers: in a [glossary of pidgin and creole terms](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr) from Ohio State University

### Related terms and mentions

<details>

<summary>To test a language with people who know it: is it right on the finished screen? (8)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Test it with real words in the language, because a line can break in the wrong place
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. A fault in its font or its labels reaches every product that uses it, so test before you publish
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. It can have every shape and still show a word wrongly, so ask somebody who reads the language to look at real words
* [L2 speakers (second language)](l2-speakers.md): the people who learned a language after their first. Test with them too, because they can show you which words are hard to understand
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. An automatic translation can have correct words and a wrong message, so ask L1 speakers who read the language what each label tells them
* [Mark](../writing-systems-and-scripts/mark.md): a symbol that is added to another symbol, such as an accent. It can sit in the wrong place, so ask people to look at whole words and not at single symbols
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. It can be somebody's first language, so ask deaf people who grew up with it to check a signed video
* [Thai script](../writing-systems-and-scripts/thai-script.md): written without spaces between words, so a line can break inside a word. Ask somebody who reads Thai to check the lines

</details>

<details>

<summary>To ask people about their languages: which name do you show, and where? (2)</summary>

* [Autonym](autonym.md): the name people use for their own language. Use it, together with the name in the language of the page, in the list where people choose the language they want to read, and let them change their choice at any time
* [Exonym](exonym.md): the name that outsiders use for a language. In a form that asks which languages people know, show the names in the language of the page, which are often exonyms

</details>

<details>

<summary>To see whether children are still learning the language: will there be new L1 speakers? (2)</summary>

* [Endangered language](endangered-language.md): a language at risk of falling out of use. One sign is that fewer children learn it, so do not judge the risk from the number of L1 speakers alone
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels of risk. They depend on which generations still speak the language, and not on how many people do

</details>

<details>

<summary>To check a speaker number: who does it count? (3)</summary>

* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write down whether a number counts L1 speakers, L2 speakers or both, with the source and the year
* [Ethnologue](ethnologue.md): a catalogue of living languages, with speaker numbers. It gives L1 and L2 speakers separately when it has the data, so check which number you are reading. The free version gives only a wide range
* [Macrolanguage](macrolanguage.md): a group of close languages with a code for the group, while each language keeps its own. Check whether a number for "Arabic" means the group or one language

</details>

<details>

<summary>Backlinks: 9 pages that link to L1 speakers (first language)</summary>

**Language & linguistic terms (8):** [Creole](creole.md) · [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [L2 speakers (second language)](l2-speakers.md) · [Language](language.md) · [Pidgin](pidgin.md) · [Sign language](sign-language.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

**Internationalization & localization terms (1):** [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

</details>

### Further learning

* Foundations: [Mother tongue of person (Statistics Canada)](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
* Foundations: [Ethnologue: Methodology](https://www.ethnologue.com/methodology/)

## Cited sources

1. "Mother tongue refers to the first language learned at home in childhood and still understood by the person at the time the data was collected" - Mother tongue of person, Statistics Canada, standard approved April 14, 2026 [https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
2. "If the person no longer understands the first language learned, the mother tongue is the second language learned" and "however, the definitions differ" - Mother tongue of person, Statistics Canada, standard approved April 14, 2026 [https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
3. "A person has two or more mother tongues only if those languages were learned at the same time at home before the person started school, and are still understood" - Mother tongue of person, Statistics Canada, standard approved April 14, 2026 [https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
4. "the speakers may possess literacy, but not in their own tongue" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
5. "It is not known to be taught in schools" - Egyptian Arabic, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/language/arz/](https://www.ethnologue.com/language/arz/)
6. "It is used as a language of instruction in education" - Standard Arabic, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/language/arb/](https://www.ethnologue.com/language/arb/)
7. "Mother tongue refers to the first language learned in childhood that is still understood. Knowledge of a language refers to whether a person reported they could conduct a conversation in the language" - Indigenous language families in Canada: New reports from the 2021 Census of Population, The Daily, Statistics Canada, March 31, 2025 [https://www150.statcan.gc.ca/n1/daily-quotidien/250331/dq250331a-eng.htm](https://www150.statcan.gc.ca/n1/daily-quotidien/250331/dq250331a-eng.htm)
8. "broken down into first and second language users when the data are available" - Methodology, Ethnologue, SIL Global, read December 28, 2026 [https://www.ethnologue.com/methodology/](https://www.ethnologue.com/methodology/)
9. "has more second-language speakers than native ones" - The story of how Kiswahili became Africa’s most spoken language, John M. Mugane, The Conversation, February 2022 [https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259](https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259)
10. "Linguistic validation should be performed by native speakers of the language" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
11. "Of all major adequacy errors, 30% were fully comprehensible, thus fully misleading the reader to accept the incorrect information" (an adequacy error is a wrong meaning; the study tested English reviews translated into Croatian and Serbian) - Relations between comprehensibility and adequacy errors in machine translation output, Maja Popović, CoNLL 2020 [https://aclanthology.org/2020.conll-1.19.pdf](https://aclanthology.org/2020.conll-1.19.pdf)
12. "using dictionaries of words for languages that do not use spaces, such as Thai" - Unicode Standard Annex #14: Unicode Line Breaking Algorithm [https://www.unicode.org/reports/tr14/](https://www.unicode.org/reports/tr14/)
13. "it is important for sign language work to be done with leadership of deaf native sign language users" - WFD and WASLI Statement on Use of Signing Avatars, 2018 [https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf](https://wfdeaf.org/wp-content/uploads/WFD-and-WASLI-Statement-on-Avatar-FINAL-14032018-Updated-14042018.pdf)
