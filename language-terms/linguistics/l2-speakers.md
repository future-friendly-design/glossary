---
term: L2 speakers
slug: l2-speakers
aliases:
  - second-language speakers
keywords:
  - second-language speakers
level: foundational
depth: deep
summary: "L2 speakers are people who use a language that they learned after their first language or languages."
related:
  - l1-speakers
  - language
  - ethnologue
  - pidgin
  - creole
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: "Understanding Success Criterion 3.1.5: Reading Level (W3C)"
    url: https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html
    type: authority
  - title: "Canada.ca Content Style Guide"
    url: https://design.canada.ca/style-guide/
    type: authority
  - title: "8 tips for writing for non-native English speakers (Home Office Digital)"
    url: https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/
    type: resource
child_of: language
contrasts_with:
  - l1-speakers
license: CC-BY-4.0
tags:
  - language-linguistics
---

# L2 speakers

## Definition

L2 speakers are people who use a language that they learned after their first language or languages.

L2 is short for "second language". For example, many people speak English as an L2 because they learned it for work, study or travel. The label covers any [language](language.md) that is not a person's first,<sup>1</sup> so a third or a fourth language counts too. People who learned a language as a first language are its [L1 speakers](l1-speakers.md).

L2 says when somebody learned a language. It does not say how well they use it. In British Columbia, for example, many people have become highly proficient adult speakers of their First Nation's language after growing up with English as their mother tongue.<sup>2</sup>

### Why it matters in design systems

Put yourself in front of a government form in a language you learned at school. You can read most of the words, and then one word stops you. You are reading as an L2 speaker, somebody who learned the language after their first. In a [design system](../../design-terms/design-system.md), this is where two parts meet. One is language, which means the languages and the people who use them. The other is content, which means the words, audio and video in a product. Thinking about L2 speakers helps a team decide which words to put on a label, a button or an error message. It matters when people read or say something in an L2 and then act on it.

The digital team at the [UK Home Office](https://www.gov.uk/government/organisations/home-office) gives the example of "maintenance". It can mean money that supports a person, or work that keeps something in good condition.<sup>3</sup> A label is short, so little around the word shows which meaning is right. An L2 speaker who knows only one of them may answer the wrong question. The word "money" is simpler, and it translates more accurately.<sup>4</sup> When a label like this sits in a shared [component](../../design-terms/component.md), one change of wording can reach every form that uses it.

Some people translate the text themselves. The same team saw people copy questions from a form into a translation tool.<sup>5</sup> That is far easier when the component holds real text, and not a picture of text. Long sentences and paragraphs can also be more confusing for people who read in a second language.<sup>6</sup> Line length and line spacing matter too, as [Readability](../../design-terms/typography/readability.md) explains.

Voice features can fail L2 speakers too. Some products use speech-to-text, software that turns what a person says into words on the screen. A study from 2024 tested three such systems on Swedish. When people read sentences aloud, all three made more errors for L2 speakers, and one made more than three times as many. In conversation, two of the three did about equally badly for both groups, and the third made more errors for L2 speakers.<sup>7</sup> When the words come out wrong, people need a way to correct them, such as a component that lets them edit the text.

Captions are often in a second language for people who use a [sign language](sign-language.md), so captions do not replace signed video.<sup>8</sup> And Swahili has more L2 speakers than [L1 speakers](l1-speakers.md), the people who learned it first,<sup>9</sup> so a team that counts only L1 speakers can miss most of the people who could use a product in Swahili.

### Do and don't

| Do | Don't |
| --- | --- |
| Use literal words, because an L2 speaker may read an idiom, a phrase whose meaning is not in its words, word by word. If you need idioms or specialist terms, explain them. WCAG 2.2, the web [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires a way to find the meaning at Level AAA, the strictest of its three levels.<sup>10</sup> | Use jokes, idioms or cultural references in a label, an error message or an instruction. |
| Keep words as real text, so that L2 speakers can copy them into a translation tool. WCAG requires text instead of images of text at Level AA, with a few exceptions.<sup>11</sup> | Put a heading, a price or an instruction inside a picture. |
| Write as clearly and simply as the subject allows. When a text needs more than nine years of school, WCAG requires extra help or a simpler version at Level AAA.<sup>12</sup> <sup>13</sup> The rule helps people with reading disabilities,<sup>14</sup> and it may help L2 speakers too. Plain language can also be a rule of its own, as it is for the [Government of Canada](https://www.canada.ca/en.html)'s web content.<sup>15</sup> | Treat simple wording as a replacement for [localization](../../programming-terms/internationalization-and-localization/localization.md). L2 speakers may still need the text in their own language. |

### Common mistake

Trusting a readability score. These tools measure things like the length of words, and they cannot tell you whether your readers will understand the text.<sup>16</sup> "Wear and tear" is three short words, but when the Home Office tested it in a passport service, people thought that it did not apply to them, because their passports were not torn.<sup>17</sup> Use a score to find long sentences. Then watch people who read the language as an L2 use the real form.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Second-language speakers: in an [article about Swahili](https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259), which has more of them than native speakers

### Related terms and mentions

<details>

<summary>To make text easier to understand: are the words and the layout clear? (4)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. Some rules of WCAG 2.2, the web accessibility standard, also help L2 speakers, such as using real text and not pictures of text
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Its text is short, so one unclear word can stop a person who reads in a second language
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Choose plain words for its labels and error messages, because every product uses them again
* [Readability](../../design-terms/typography/readability.md): how comfortably people can read a block of text. Check the length of the lines and the space between them, as well as the words

</details>

<details>

<summary>To help software help the reader: can the text be translated, read aloud and spoken? (3)</summary>

* [Dialect](dialect.md): a variety of a language that one group of people uses. Speech-to-text can make more errors for some dialects as well as for L2 speakers, so test it with both
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Set it for the page, so that software does not have to guess the language
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. Simple wording does not replace it, because people may still need the text in their own language

</details>

<details>

<summary>To know who your readers are: who learned the language later, and why? (5)</summary>

* [Creole](creole.md): a language that formed when groups came into contact, and that became a community's native language. People in Haiti grow up with Haitian Creole, and only a minority speak French, so a text in French is not enough
* [Ethnologue](ethnologue.md): a catalogue of living languages, with speaker numbers. Check whether a number includes L2 speakers. If it does not, you may miss many people who could use your product
* [L1 speakers](l1-speakers.md): the people who learned a language first. L1 and L2 say when somebody learned a language, and not how well they read it
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. At first, everybody who uses it is an L2 speaker
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. The written language in captions is often a second language for people who sign, so captions do not replace signed video

</details>

<details>

<summary>Backlinks: 6 pages that link to L2 speakers</summary>

**Language & linguistic terms (5):** [Ethnologue](ethnologue.md) · [L1 speakers](l1-speakers.md) · [Language](language.md) · [Pidgin](pidgin.md) · [Sign language](sign-language.md)

**Typography (1):** [Readability](../../design-terms/typography/readability.md)

</details>

### Further learning

* Foundations: [Understanding Success Criterion 3.1.5: Reading Level (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
* Foundations: [Canada.ca Content Style Guide](https://design.canada.ca/style-guide/)
* Resource library: [8 tips for writing for non-native English speakers (Home Office Digital)](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)

## Cited sources

1. "a language that a person can speak that is not the first language they learned naturally as a child" - Second language, Cambridge Dictionary [https://dictionary.cambridge.org/dictionary/english/second-language](https://dictionary.cambridge.org/dictionary/english/second-language)
2. "many individuals in B.C. have become highly proficient adult speakers of their language even though English was their mother tongue as children" - Report on the Status of B.C. First Nations Languages, fourth edition, First Peoples' Cultural Council, 2022 [https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf](https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf)
3. "In the UK it can refer to money used to support someone. More often it describes the work needed to keep something in good condition" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
4. "Using the word ‘money’ instead of ‘maintenance’ is not only simpler English, but will translate more accurately" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
5. "We’ve observed some users copying questions into a translator when they don’t confidently understand what is being asked" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
6. "For those whose first language isn’t English, long sentences and paragraphs can be even more confusing" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
7. "Word Error Rates increase (to almost the double rate) with L2 speakers for read sentences" and "with the spontaneous speech dataset, we found that the performance of two ASRs (Google and Huggingface) deteriorates to similar levels for both native and non-natives speakers", and Table 2, where the word error rates for read sentences are 0.162, 0.111 and 0.522 for native speakers and 0.325, 0.410 and 0.593 for the others, and "the only statistically significant result is observed in the transcriptions generated by the Microsoft ASR" for conversations - "You don’t understand me!": Comparing ASR results for L1 and L2 speakers of Swedish, Ronald Cumbal and others, 2024 [https://arxiv.org/html/2405.13379v1](https://arxiv.org/html/2405.13379v1)
8. "Written text, such as that found in captions, is often a second language" and "sign language interpretation provides richer and more equivalent access to synchronized media" - Understanding Success Criterion 1.2.6: Sign Language (Prerecorded), W3C [https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html](https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html)
9. "has more second-language speakers than native ones" - The story of how Kiswahili became Africa’s most spoken language, John M. Mugane, The Conversation, February 2022 [https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259](https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259)
10. "A mechanism is available for identifying specific definitions of words or phrases used in an unusual or restricted way, including idioms and jargon" - Success Criterion 3.1.3 Unusual Words (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#unusual-words](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#unusual-words)
11. "If the technologies being used can achieve the visual presentation, text is used to convey information rather than images of text" - Success Criterion 1.4.5 Images of Text (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#images-of-text](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#images-of-text)
12. "supplemental content, or a version that does not require reading ability more advanced than the lower secondary education level, is available" - Success Criterion 3.1.5 Reading Level (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#reading-level](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#reading-level)
13. "Lower secondary education 7-9 years of school" - Understanding Success Criterion 3.1.5: Reading Level (Level AAA), W3C [https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
14. "This success criterion helps people with reading disabilities while also allowing authors to publish difficult or complex web content" - Understanding Success Criterion 3.1.5: Reading Level (Level AAA), W3C [https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
15. "You must use plain language, as this is a requirement of the Directive on the Management of Communications" - Canada.ca Content Style Guide, Government of Canada [https://design.canada.ca/style-guide/](https://design.canada.ca/style-guide/)
16. "Readability tools are based on algorithms that measure things like word length. These tools cannot tell you if your audience will find your content easy to understand and use" - Canada.ca Content Style Guide, Government of Canada [https://design.canada.ca/style-guide/](https://design.canada.ca/style-guide/)
17. "users thought the phrase didn’t apply to their passports as they weren’t torn" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
