---
term: L2 speakers (second language)
slug: l2-speakers
aliases:
  - L2 speakers
  - second-language speakers
  - non-native speakers
  - L2
  - second language
  - non-native speaker
  - ESL
keywords:
  - L2 speakers
  - second-language speakers
  - non-native speakers
  - L2
  - second language
  - non-native speaker
  - ESL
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
updated: 2027-01-02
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

# L2 speakers (second language)

## Definition

L2 speakers are people who use a language that they learned after their first language or languages.

L2 is short for "second language". The L stands for "language", and the 2 for "second", or later. For example, many people have English as an L2, because they learned it later, at school or for work. The term covers any [language](language.md) that is not a person's first,<sup>1</sup> so a third or a fourth language counts too. For deaf people who use a [sign language](sign-language.md), the written language around them is often a second language.<sup>2</sup> People who learned a language as a first language are its [L1 speakers](l1-speakers.md).

L2 says when somebody learned a language. It does not say how well they use it. In British Columbia, for example, many people have become highly proficient adult speakers of their First Nation's language after growing up with English as their mother tongue.<sup>3</sup>

A language can have more L2 speakers than L1 speakers, as Swahili does.<sup>4</sup> So a number that counts only L1 speakers can leave out most of the people who use a language.

When people read, long sentences and paragraphs can be even more confusing for L2 speakers than for others.<sup>5</sup> When people speak, software that turns speech into text can make more errors for L2 speakers than for L1 speakers. A study from 2021 tested three such tools on recordings in Swedish. When people read sentences aloud, all three made more errors for L2 speakers. In conversation, only one of the three was clearly worse for them.<sup>6</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), designing for L2 speakers (people who use a language that they learned later) is part of content, the words in your product, and is related to the [components](../../design-terms/component.md) that hold the words and to [readability](../../design-terms/typography/readability.md). It matters because some of the people who use your components may read the words in a language that they learned later, also when your product has only one language. They may know most of the words on a form, and then one word stops them, or leads them to the wrong answer. So your team has to decide which words to use, how to keep them as real text, so that people can copy them into a translation tool, and which size, [line length](../../design-terms/typography/line-length.md) and spacing make longer text comfortable to read.

Labels are short, so there is little text around a word to help. The digital team at the [UK Home Office](https://www.gov.uk/government/organisations/home-office) gives the example of "maintenance". In the UK, it can mean money that supports a person. More often, it means work that keeps something in good condition.<sup>7</sup> Somebody who knows only the meaning about work may give the wrong answer. When the question is about money, the word "money" is simpler, and it translates more accurately.<sup>8</sup>

When a label like this is part of a shared component, the team that looks after the component can change the word once. Each form shows the new word after it starts to use the new version of the component.

The Home Office team saw some people copy questions from a form into a translation tool.<sup>9</sup> That is far easier when the question is real text that people can select, and not a picture of text. In the code, give the page the right [language tag](../../programming-terms/internationalization-and-localization/language-tag.md), a short code for its language, because translation tools can use it.<sup>10</sup>

Keep sentences and paragraphs short too. Longer text also has to be comfortable to read, and the page on readability can help you choose the line length and the spacing. The page on [font size](../../design-terms/typography/font-size.md#check-a-size-with-people-who-read-the-language) says how to check the size.

If your product is translated, test the translated words with people who read that language, L2 speakers too. Every word can be correct and the message can still be wrong. The page on [localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md), which is adapting a product to a language and a place, has an example.

Think about speaking as well as reading. If people can speak to your product instead of typing, test that with L2 speakers, and let people correct the words that come out wrong.

### Do and don't

| Do | Don't |
| --- | --- |
| Use literal words. An idiom is a phrase whose meaning is not in its words, and an L2 speaker may read it word by word. If you need idioms or specialist terms, explain them. WCAG 2.2, the web [accessibility](../../design-terms/design-systems/accessibility.md) standard, requires a way to find the meaning at Level AAA, the strictest of its three levels.<sup>11</sup> | Use jokes, idioms or cultural references in a label, an error message or an instruction. |
| Keep words as real text that people can select, so that L2 speakers can copy them into a translation tool. WCAG requires text instead of images of text at Level AA, with a few exceptions.<sup>12</sup> | Put a heading, a price or an instruction inside a picture. |
| Write as clearly and simply as the subject allows. When people need more than nine years of school to read a text, WCAG requires extra help or a simpler version at Level AAA.<sup>13</sup> <sup>14</sup> The rule helps people with reading disabilities,<sup>15</sup> and it may help L2 speakers too. Also check whether your organization has its own rule for plain language, as the [Government of Canada](https://www.canada.ca/en.html) does for its web content.<sup>16</sup> | Treat simple wording as a replacement for [localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md), which is adapting a product to a language and a place. L2 speakers may still need the text in their own language. |

### Common mistake

Trusting a readability score, a number for how hard the words and sentences are. The tools that give the score measure things like the length of words, and they cannot tell you whether your readers will understand the text.<sup>17</sup> "Wear and tear" is three short words, but when the Home Office tested it in a passport service, people thought that it did not apply to them, because their passports were not torn.<sup>18</sup> Use a score that was made for the language of the text, and only to find sentences that are too long. Then watch people who read the language as an L2 use the real form.

***

## References

**Parent:** [Language](language.md)

**Also called:**

* Second-language speakers: in an [article about Swahili](https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259)
* Non-native speakers: in [writing tips from the UK Home Office](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)

### Related terms and mentions

<details>

<summary>To make text easier to understand: are the words and the layout clear? (6)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. Some rules of WCAG 2.2, the web accessibility standard, also help L2 speakers, such as using real text and not pictures of text
* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Its text is short, so one unclear word can stop a person who reads in a second language
* [Design system](../../design-terms/design-system.md): a set of related systems for design decisions. Choose plain words for its labels and error messages, because every product uses them again
* [Font size](../../design-terms/typography/font-size.md): the number that sets how large text is. Choose the smallest one with people who read the language, L2 speakers too
* [Line length](../../design-terms/typography/line-length.md): how long a line of text is. Long lines are harder to follow, so check it wherever people read more than a label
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
* [Ethnologue](ethnologue.md): a catalogue of living languages, with speaker numbers. It gives L1 and L2 speakers separately when it has the data. If you use only the L1 number, you may miss many people who could use your product. The free version gives only a wide range
* [L1 speakers (first language)](l1-speakers.md): the people who learned a language first. L1 and L2 say when somebody learned a language, and not how well they read it
* [Pidgin](pidgin.md): a new language that forms between groups who share no language. At first, everybody who uses it is an L2 speaker
* [Sign language](sign-language.md): a language that uses the hands, arms, face and body. The written language in captions is often a second language for people who sign, so captions do not replace signed video

</details>

<details>

<summary>Backlinks: 7 pages that link to L2 speakers (second language)</summary>

**Language & linguistic terms (5):** [Ethnologue](ethnologue.md) · [L1 speakers (first language)](l1-speakers.md) · [Language](language.md) · [Pidgin](pidgin.md) · [Sign language](sign-language.md)

**Typography (1):** [Readability](../../design-terms/typography/readability.md)

**Internationalization & localization terms (1):** [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md)

</details>

### Further learning

* Foundations: [Understanding Success Criterion 3.1.5: Reading Level (W3C)](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
* Foundations: [Canada.ca Content Style Guide](https://design.canada.ca/style-guide/)
* Resource library: [8 tips for writing for non-native English speakers (Home Office Digital)](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)

## Cited sources

1. "a language that a person can speak that is not the first language they learned naturally as a child" - Second language, Cambridge Dictionary [https://dictionary.cambridge.org/dictionary/english/second-language](https://dictionary.cambridge.org/dictionary/english/second-language)
2. "Written text, such as that found in captions, is often a second language" - Understanding SC 1.2.6: Sign Language (Prerecorded), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html](https://www.w3.org/WAI/WCAG22/Understanding/sign-language-prerecorded.html)
3. "many individuals in B.C. have become highly proficient adult speakers of their language even though English was their mother tongue as children" - Report on the Status of B.C. First Nations Languages, fourth edition, First Peoples' Cultural Council, 2022 [https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf](https://fpcc.ca/wp-content/uploads/2023/02/FPCC-LanguageReport-23.02.14-FINAL.pdf)
4. "has more second-language speakers than native ones" - The story of how Kiswahili became Africa’s most spoken language, John M. Mugane, The Conversation, February 2022 [https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259](https://theconversation.com/the-story-of-how-swahili-became-africas-most-spoken-language-177259)
5. "For those whose first language isn’t English, long sentences and paragraphs can be even more confusing" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
6. "Word Error Rates increase (to almost the double rate) with L2 speakers for read sentences" and "with the spontaneous speech dataset, we found that the performance of two ASRs (Google and Huggingface) deteriorates to similar levels for both native and non-natives speakers", and Table 2, where the word error rates for read sentences are 0.162, 0.111 and 0.522 for native speakers and 0.325, 0.410 and 0.593 for the others, and "the only statistically significant result is observed in the transcriptions generated by the Microsoft ASR" for conversations - "You don’t understand me!": Comparing ASR results for L1 and L2 speakers of Swedish, Ronald Cumbal and others, Interspeech 2021 (copy on arXiv, 2024) [https://arxiv.org/html/2405.13379v1](https://arxiv.org/html/2405.13379v1)
7. "In the UK it can refer to money used to support someone. More often it describes the work needed to keep something in good condition" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
8. "Using the word ‘money’ instead of ‘maintenance’ is not only simpler English, but will translate more accurately" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
9. "We’ve observed some users copying questions into a translator when they don’t confidently understand what is being asked" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
10. "Translation tools can use the language attributes to recognize pages or sections of text in a particular language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
11. "A mechanism is available for identifying specific definitions of words or phrases used in an unusual or restricted way, including idioms and jargon" - Success Criterion 3.1.3 Unusual Words (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#unusual-words](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#unusual-words)
12. "If the technologies being used can achieve the visual presentation, text is used to convey information rather than images of text" - Success Criterion 1.4.5 Images of Text (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#images-of-text](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#images-of-text)
13. "supplemental content, or a version that does not require reading ability more advanced than the lower secondary education level, is available" - Success Criterion 3.1.5 Reading Level (Level AAA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#reading-level](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#reading-level)
14. "Lower secondary education 7-9 years of school" - Understanding Success Criterion 3.1.5: Reading Level (Level AAA), W3C [https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
15. "This success criterion helps people with reading disabilities while also allowing authors to publish difficult or complex web content" - Understanding Success Criterion 3.1.5: Reading Level (Level AAA), W3C [https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)
16. "You must use plain language, as this is a requirement of the Directive on the Management of Communications" - Canada.ca Content Style Guide, Government of Canada [https://design.canada.ca/style-guide/](https://design.canada.ca/style-guide/)
17. "Readability tools are based on algorithms that measure things like word length. These tools cannot tell you if your audience will find your content easy to understand and use" - Canada.ca Content Style Guide, Government of Canada [https://design.canada.ca/style-guide/](https://design.canada.ca/style-guide/)
18. "users thought the phrase didn’t apply to their passports as they weren’t torn" - 8 tips for writing for non-native English speakers, Home Office Digital (UK government), December 29, 2015 [https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/](https://hodigital.blog.gov.uk/2015/12/29/tips-for-writing-for-non-native-english-speakers/)
