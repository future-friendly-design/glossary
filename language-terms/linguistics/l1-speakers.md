---
term: L1 speakers
slug: l1-speakers
aliases:
  - first-language speakers
  - native speakers
  - mother-tongue speakers
keywords:
  - first-language speakers
  - native speakers
  - mother-tongue speakers
level: foundational
depth: deep
summary: "The L1 speakers of a language are the people who learned it as a first language, usually in early childhood."
related:
  - l2-speakers
  - language
  - ethnologue
  - endangered-language
  - macrolanguage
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

# L1 speakers

## Definition

The L1 speakers of a language are the people who learned it as a first language, usually in early childhood.<sup>1</sup>

L1 is short for "first language". Mother tongue and native language are other names for it. For example, someone raised speaking Spanish at home is an L1 speaker of Spanish, whatever other [languages](language.md) they learn later. A first language can also be a [sign language](sign-language.md).

A person can have more than one L1. [Statistics Canada](https://www.statcan.gc.ca/en/start), for example, counts two or more mother tongues when a person learned the languages at the same time at home, before starting school, and still understands them.<sup>2</sup> People who learned a language after their first are its [L2 speakers](l2-speakers.md). One person can be an L1 speaker of one language and an L2 speaker of another.

### Why it matters in design systems

"What is your native language?" looks like a simple question to put on a form. But some people grew up with two, and if the form has room for only one, they have to leave the other out. A form is one place where your [design system](../../design-terms/design-system.md) has to plan for L1 speakers. The list of languages that your team supports is another, because speaker numbers do not all count the same people.

Start with the form. Statistics Canada plans for people with more than one first language. When somebody reports two, it can put the answer in a category for multiple responses, or look at each language separately.<sup>3</sup> To do something similar on your own form, change three things together:

* The field, or [component](../../design-terms/component.md), accepts more than one answer.
* The label or the help text says that people can give more than one.
* The code saves a list, and not a single answer.

Then look at your speaker numbers. Statistics Canada publishes one number for the people who learned a language first and still understand it. It publishes another for everyone who says that they can hold a conversation in it,<sup>4</sup> and that one includes L2 speakers. The two can be far apart. Swahili, for example, has more L2 speakers than L1 speakers.<sup>5</sup> If you count only its L1 speakers, you can miss most of the people who could use your product in Swahili. So find out who a number counts before you use it to choose which languages to support.

### Do and don't

| Do | Don't |
| --- | --- |
| Write down whether a number counts L1 speakers (first language), L2 speakers (a language learned later) or both, with its source and its year. Keep that note in your [documentation](../../design-terms/design-systems/documentation.md). | Quote a "number of speakers" on its own, or compare two numbers that count different people. |
| Let people give more than one first language. | Build a form that expects everybody to have one L1. |
| Ask people who read the language as their L1 to check translated text on the finished screen. | Treat a translation as finished when no L1 reader has seen it in place. |

### Common mistake

Assuming that a person's first language is the one they want to read. Some people who speak a language at home learned to read in another one.<sup>6</sup> If a product sets its language from an answer about mother tongue, it can hand somebody a page they cannot read well. Ask which language the person wants to read. Offer a list that shows each language under the name its own speakers use, which is its [autonym](autonym.md). Let people change the choice at any time. Reading can also be hard in any language, because some people find it hard to understand text even when it is clear and simple.<sup>7</sup>

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Mother tongue: at [Statistics Canada](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023), which uses it for the language and not for its speakers, and counts only people who still understand the language
* Native speakers: in a [glossary of pidgin and creole terms](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr) from Ohio State University

### Related terms and mentions

<details>

<summary>To find and check speaker numbers: who does a number count? (4)</summary>

* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Write down whether a number counts L1 speakers, L2 speakers or both, with the source and the year
* [Ethnologue](ethnologue.md): a catalogue of living languages, with speaker numbers. Check whether a number counts only the people who learned the language first
* [L2 speakers](l2-speakers.md): the people who learned a language after their first. A language can have few L1 speakers and many L2 speakers, so one number does not show who can use your product
* [Macrolanguage](macrolanguage.md): a group of close languages with a code for the group, while each language keeps its own. Check whether a number for "Arabic" means the group or one language

</details>

<details>

<summary>To see whether children are still learning the language: will there be new L1 speakers? (2)</summary>

* [Endangered language](endangered-language.md): a language at risk of falling out of use. One sign is that fewer children learn it, so the number of L1 speakers today does not show the risk
* [UNESCO endangerment scale](unesco-endangerment-scale.md): six named levels of risk. They depend on which generations still speak the language, and not on how many people do

</details>

<details>

<summary>To ask people about their languages: what does the form have to allow? (4)</summary>

* [Autonym](autonym.md): the name people use for their own language. Use it in the list where people choose the language they want to read, and let them change their choice at any time
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a form field. A question about first languages has to accept more than one answer
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Agree on the wording and the type of field for each question about language, so that every form asks it in the same way
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. It can be somebody's first language, so written text may not be enough

</details>

<details>

<summary>Backlinks: 7 pages that link to L1 speakers</summary>

**Language & linguistic terms (7):** [Creole](creole.md) · [Endangered language](endangered-language.md) · [Ethnologue](ethnologue.md) · [L2 speakers](l2-speakers.md) · [Language](language.md) · [Pidgin](pidgin.md) · [UNESCO endangerment scale](unesco-endangerment-scale.md)

</details>

### Further learning

* Foundations: [Mother tongue of person (Statistics Canada)](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
* Foundations: [Ethnologue: Methodology](https://www.ethnologue.com/methodology/)

## Cited sources

1. "Mother tongue refers to the first language learned at home in childhood and still understood by the person at the time the data was collected" - Mother tongue of person, Statistics Canada, standard approved April 14, 2026 [https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
2. "A person has two or more mother tongues only if those languages were learned at the same time at home before the person started school, and are still understood" - Mother tongue of person, Statistics Canada, standard approved April 14, 2026 [https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
3. "if the person reported two or more languages, they are classified using the appropriate 'multiple responses' category" and "'Mother tongue' may also be analyzed by looking at each language separately" - Mother tongue of person, Statistics Canada, standard approved April 14, 2026 [https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023](https://www23.statcan.gc.ca/imdb/p3Var.pl?Function=DEC&Id=34023)
4. "Mother tongue refers to the first language learned in childhood that is still understood. Knowledge of a language refers to whether a person reported they could conduct a conversation in the language" - Indigenous language speakers in Canada, The Daily, Statistics Canada, March 31, 2025 [https://www150.statcan.gc.ca/n1/daily-quotidien/250331/dq250331a-eng.htm](https://www150.statcan.gc.ca/n1/daily-quotidien/250331/dq250331a-eng.htm)
5. "has more second-language speakers than native ones" - The story of how Kiswahili became Africa’s most spoken language, John M. Mugane, The Conversation, February 2022 [https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259](https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259)
6. "the speakers may possess literacy, but not in their own tongue" - Atlas of the World's Languages in Danger, third edition, UNESCO Publishing, 2010 (copy on Wikimedia Commons) [https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf](https://upload.wikimedia.org/wikipedia/commons/2/25/ISBN_9789231040962_UNESCO_Atlas_of_the_world%27s_languages_in_danger_-_Third_edition_2010_-_187026eng.pdf)
7. "Even when content is presented clearly and simply, people who have low literacy levels and other difficulties can find it hard to understand text" - Canada.ca Content Style Guide, Government of Canada [https://design.canada.ca/style-guide/](https://design.canada.ca/style-guide/)
