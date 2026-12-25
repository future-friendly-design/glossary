---
term: Pidgin
slug: pidgin
aliases:
  - pidgin language
level: intermediate
depth: core
summary: >-
  A pidgin is a simplified contact language that develops so speakers of
  different languages can communicate, and that nobody speaks as a native
  language.
related:
  - creole
  - lexifier
  - l2-speakers
status: voice-passed
version_added: 0.1
updated: 2026-06-19T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)'
    url: https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr
    type: authority
license: CC-BY-4.0
tags:
  - language-linguistics
---

# Pidgin

## Definition

A pidgin is a simplified contact language that develops so speakers of different languages can communicate, and that nobody speaks as a native language.<sup>1</sup><sup>2</sup> It has a reduced grammar and a limited vocabulary drawn mostly from a [lexifier](lexifier.md), it is used only in restricted settings such as trade or labour, and it is learned only as a [second language](l2-speakers.md). The absence of [native speakers](l1-speakers.md) is the line that separates it from a [creole](creole.md): if children grow up speaking a pidgin as their first [language](language.md) and it grows a full grammar, it has become a creole.<sup>3</sup>

### Why it matters in design systems

The word "simplified" invites a wrong inference: that a pidgin, or the creole it may become, is a broken or lesser form not worth real support. Getting this right has two design consequences. First, terminology and respect: describe these as contact languages and full languages, never as "broken English" or "broken French." Second, scope: a pidgin is genuinely limited (restricted contexts, no native speakers), so it rarely needs its own [locale](../../programming-terms/internationalization-and-localization/locale.md) or content pipeline, whereas the moment it creolizes it becomes a first language that does. Track a language's status and stage, because that, not a guess about "how simple it looks," is what tells you whether it needs full locale, [font](../../programming-terms/fonts/font.md), and content support.

### Example

A trade pidgin lets merchants from different language backgrounds bargain over goods without either side learning the other's full language. If a community's children later grow up speaking that pidgin as their first language, it stops being a pidgin and becomes a [creole](creole.md).

***

### Related terms and mentions

[Creole](creole.md) · [Font](../../programming-terms/fonts/font.md) · [L1 speakers](l1-speakers.md) · [L2 speakers](l2-speakers.md) · [Language](language.md) · [Lexifier](lexifier.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Language & linguistics](./)

### Further reading

* Foundations: [JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)

### Sources

1. A pidgin "is a grammatically simplified form of contact language that develops between two or more groups of people that do not have a language in common"; it "is not the native language of any singular speech community, but can be learned as a second language." [Pidgin (Wikipedia)](https://en.wikipedia.org/wiki/Pidgin)
2. A pidgin is "A simplified version of some language, often augmented by features from other languages." "Unlike creoles, pidgins do not have native speakers." [JPCL Glossary of Pidgin and Creole Terms: Pidgin (Ohio State)](https://linguistics.osu.edu/jpcl/resources/glossary/terms-pr)
3. "Pidgins can become creole languages when a generation of children learn a pidgin as their first language, a process that regularizes speaker-dependent variation in grammar." [Pidgin (Wikipedia)](https://en.wikipedia.org/wiki/Pidgin)
