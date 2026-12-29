---
term: Localization (l10n)
slug: localization
aliases:
  - l10n
keywords:
  - l10n
level: foundational
depth: core
summary: Localization is the work of adapting a product to one particular language and place.
related:
  - internationalization
  - locale
  - text-expansion
  - collation
  - l1-speakers
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: Localization (MDN)
    url: https://developer.mozilla.org/en-US/docs/Glossary/Localization
    type: code
  - title: Localization vs. Internationalization (W3C)
    url: https://www.w3.org/International/questions/qa-i18n
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Localization (l10n)

## Definition

Localization is the work of adapting a product to one particular language and place.<sup>1</sup> For example, the English word "views" under a photo is "consultations" in the French version of the same product.<sup>2</sup>

It is often written "l10n", because there are 10 letters between the l and the n.<sup>3</sup>

Localization is the second half of a pair. The first half is [internationalization](internationalization.md), the design and development work that makes a product able to be adapted at all. The two are usually done by different people at different times: designers and developers internationalize a product first, so that translators and localizers, the people who do the adapting, can then localize it.<sup>4</sup>

Supporting more than one [language](../../language-terms/linguistics/language.md) is not only about translating the words. It is also about testing the translated content with people who read the language, to make sure that it still makes sense.<sup>5</sup> <sup>6</sup> This matters even more when the text was translated automatically, because every word can be correct and the message can still be wrong.<sup>7</sup> <sup>8</sup>

For example, in 2020 the ACLU of Texas, a civil rights organization, checked the voting information that counties in Texas give in Spanish. One county used a translation tool that changed "Party Chair", the title of a person who leads a political party, to `Presidente de Fiesta`.<sup>9</sup> `Fiesta` is a correct Spanish word for a party where people celebrate. A political party is a `partido`.<sup>10</sup> The county's elections page now says `partido` (checked December 28, 2026).<sup>11</sup>

A list of translated words does not show this kind of mistake well. People find more problems when they see the words in the product itself, on the real button or in the real error message.<sup>12</sup> [L1 speakers](../../language-terms/linguistics/l1-speakers.md), the people who learned the language first, are good people to ask, if they also read it.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), localization (adapting a product to one language and place) is part of content, the words, pictures and formats in your product, and is related to the [components](../../design-terms/component.md) that hold them and to the people who read the language. It matters because somebody can open your product in their own language and find a label that is cut off, or one that says something you did not mean. So your team has to decide how each component makes room for the translated words, and who reads those words on the finished screen before the product goes out.

Most people meet localization as a language menu. You choose another language, and the words change. That makes it look like translation, and translation is only one part of it.<sup>13</sup>

A language and a place come with habits that readers there expect a product to follow, and many of them are not words at all. Software looks many of them up with a [locale](locale.md), a short code for a language, and often a place.<sup>14</sup> Here is some of what changes from one language and place to the next:

| What changes | An example |
| ------------ | ---------- |
| How a date is written | The date 03/04/02 is read month first in the United States, day first in most of Europe, and year first in Japan<sup>15</sup> |
| The order of a sorted list (see [collation](collation.md)) | Swedish sorts ä as a letter of its own, after z. German can sort it with a<sup>16</sup> |
| The direction of the text | English is written left to right. Arabic and Hebrew are written right to left.<sup>17</sup> Most of the layout is then mirrored to match, as [text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) explains<sup>18</sup> |
| How a person's name is ordered | In the Chinese name Yao Ming, the family name, Yao, comes first<sup>19</sup> |
| Pictures and icons | An image or icon can be misread, or give offence, in another culture<sup>20</sup> |
| Money and typing | The currency can change, and so can the [keyboard layout](keyboard-layout.md), the setting that decides which character each key gives<sup>21</sup> |

Nobody has to work these conventions out again for each product. Many of them are gathered in [CLDR](cldr.md), a shared collection of language and regional information that operating systems and programs read.<sup>22</sup> It is built by contributors, and a person can sign up to supply and check the information for their own language.<sup>23</sup> So a language community does not have to wait for a company to describe its conventions. It can supply them itself.<sup>24</sup>

For a design system, localization is where earlier decisions are tested. A localizer can change the words. A localizer usually cannot make a button wider, turn a sentence around that was glued together from pieces, or move an icon to the other side of its label, because those things were fixed when the component was designed and built. How easy a product is to localize depends on the internationalization done before it.<sup>25</sup>

That gives designers three jobs here, even though they are not the ones translating. The first is to build components that can take what a localizer hands back: longer and shorter text (see [text expansion](text-expansion.md)), taller text, text in the other direction. The second is to hand over text that can be translated well. Keep each message whole, because when a sentence is split into pieces a translator may not be able to tell where a message begins and ends.<sup>26</sup>

The third is to help test the translation before the product goes out. Show the finished screens to people who read the language, and ask what each label, button and error message tells them. Then the team acts on the answers. A translator changes a word that says the wrong thing. A designer changes a component that has no room for the right word. When an English word has two meanings, as "party" does, write a note for the translator that says which one you mean, because a missing note can lead to a wrong translation.<sup>27</sup>

***

## References

**Also called:**

* l10n: the short form, also used by the [W3C](https://www.w3.org/International/questions/qa-i18n), which writes standards for the web

### Related terms and mentions

<details>

<summary>To get ready for translators: what has to be done before they start? (3)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there how each component handles longer, shorter and taller text, because a translator cannot change the design of a component
* [Internationalization (i18n)](internationalization.md): the design and development work that comes first. A translator cannot repair a sentence that was built from separate pieces of text, so write whole sentences from the start
* [Pseudolocalization](pseudolocalization.md): a test that swaps your text for a fake translation. It shows labels with too little room before anybody has translated a word

</details>

<details>

<summary>To fit the translated text: what can change in length or direction? (4)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Let it grow with its text, because the translation may be longer than the label it was drawn for
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Arabic and Hebrew start on the right, so in those versions labels and icons change places, and the arrow for "next" points the other way
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. A translation can also be shorter or taller, so test for all three
* [Truncation](truncation.md): cutting text short to fit. It can hide the very words that somebody translated, so make it the last choice

</details>

<details>

<summary>To test the translation: who reads it before everybody else does? (2)</summary>

* [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md): the people who learned a language first. Ask the ones who also read it, because they can notice a label that nobody would say
* [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md): the people who learned a language after their first. Some of them will read your translation too, and they can show you which words are hard to understand

</details>

<details>

<summary>To adapt more than the words: what else do readers expect to change? (5)</summary>

* [CLDR](cldr.md): a shared collection of data about languages. It has the date and number formats of many languages, so nobody has to translate those by hand
* [Collation](collation.md): the rules for putting text in order. Sort a list again after it is translated, because the words have changed and the rules may be different too
* [ICU](icu.md): ready-made code that many products use to write dates, numbers and messages. A message with a number in it may need more versions in the translation than in English
* [Keyboard layout](keyboard-layout.md): the setting that decides which character each key gives. A shortcut that is one key on one layout can need two on another, so check shortcuts on the layouts your readers use
* [Locale](locale.md): a code for a language, and often a place. English for the United States (`en-US`) and for the United Kingdom (`en-GB`) are two locales, and their dates are written differently

</details>

<details>

<summary>To choose the language: what does a new one bring with it? (3)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. Show it in the language menu, so that readers can find the version you made for them
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. A new one can also bring another script, another direction and other fonts
* [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md): the rules one language has for using a script, such as its spelling. "Color" and "colour" are both right in English, so decide which one each version uses

</details>

<details>

<summary>Backlinks: 14 pages that link to Localization (l10n)</summary>

**Internationalization & localization terms (4):** [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Pseudolocalization](pseudolocalization.md)

**Writing systems & script terms (1):** [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md)

**Language & linguistic terms (8):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Autonym](../../language-terms/linguistics/autonym.md) · [Exonym](../../language-terms/linguistics/exonym.md) · [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) · [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md) · [Sign language](../../language-terms/linguistics/sign-language.md)

**Design tokens (1):** [Spacing](../../design-terms/design-tokens/spacing.md)

</details>

### Further learning

* Code & specs: [Localization (MDN)](https://developer.mozilla.org/en-US/docs/Glossary/Localization)
* Foundations: [Localization vs. Internationalization (W3C)](https://www.w3.org/International/questions/qa-i18n)

## Cited sources

1. "Localization refers to the adaptation of a product, application or document content to meet the language, cultural and other requirements of a specific target market (a locale)" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
2. Table row "French consultations 2.6", in a table introduced as "comparative lengths of the word Flickr used for 'views' as a ratio" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
3. "Localization is sometimes abbreviated as l10n because there are ten letters between the "L" and the "N" in the English word" - Internationalization Glossary, W3C Group Note: Localization [https://www.w3.org/TR/i18n-glossary/#dfn-localisation](https://www.w3.org/TR/i18n-glossary/#dfn-localisation)
4. "Designers and developers internationalize products, so that they can be easily localized by translators and localizers" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
5. "Where needed, we also undertake community focus-group testing to ensure messages are well understood" - Translation, NSW Multicultural Health Communication Service, New South Wales Government, Australia [https://www.mhcs.health.nsw.gov.au/translation-1](https://www.mhcs.health.nsw.gov.au/translation-1)
6. "Linguistic validation should be performed by native speakers of the language" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
7. "But they should not rely solely on automatic machine translation services or computer-aided technology. All translations should be checked by a competent human translator" - Introduction to translation technology, Digital.gov, U.S. government (about government agencies) [https://digital.gov/resources/introduction-to-translation-technology](https://digital.gov/resources/introduction-to-translation-technology)
8. "Of all major adequacy errors, 30% were fully comprehensible, thus fully misleading the reader to accept the incorrect information" (an adequacy error is a wrong meaning; the study tested English reviews translated into Croatian and Serbian) - Relations between comprehensibility and adequacy errors in machine translation output, Maja Popović, CoNLL 2020 [https://aclanthology.org/2020.conll-1.19.pdf](https://aclanthology.org/2020.conll-1.19.pdf)
9. "Refugio County uses a translation tool that translates Party Chair to Presidente de “Fiesta” instead of “Partido.”" - Texas Counties Put on Notice for Violations of Voting Rights Act Requirements, ACLU of Texas, September 2, 2020 [https://www.aclutx.org/press-releases/texas-counties-put-notice-violations-voting-rights-act-requirements/](https://www.aclutx.org/press-releases/texas-counties-put-notice-violations-voting-rights-act-requirements/)
10. "fiesta" for "a social event at which a group of people meet to talk, eat, drink, dance, etc., often in order to celebrate a special occasion", and "partido" for "an organization of people with particular political beliefs" - Party, English-Spanish, Cambridge Dictionary [https://dictionary.cambridge.org/dictionary/english-spanish/party](https://dictionary.cambridge.org/dictionary/english-spanish/party)
11. "REFUGIO COUNTY PARTY CHAIRS" and "(PARTIDO DEMOCRÁTICO)" - Elections, Refugio County, Texas, read December 28, 2026 [https://www.co.refugio.tx.us/page/refugio.Elections](https://www.co.refugio.tx.us/page/refugio.Elections)
12. "Performing linguistic validation in the context of the user's experience catches more problems than doing it at the resource level" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
13. "Often thought of only as a synonym for translation of the user interface and documentation, localization is often a substantially more complex issue" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
14. "An identifier (such as a language tag) for a set of international preferences" - Internationalization Glossary, W3C Group Note: Locale [https://www.w3.org/TR/i18n-glossary/#dfn-locale](https://www.w3.org/TR/i18n-glossary/#dfn-locale)
15. "The format MM/DD/YY is unique to the United States (but sometimes used in Canada, too, which can obviously create some confusion there). Most of Europe uses DD/MM/YY. Japan uses YY/MM/DD" - Date formats, W3C Internationalization [https://www.w3.org/International/questions/qa-date-format](https://www.w3.org/International/questions/qa-date-format)
16. "Swedish treats ä as an individual letter, sorting it after z in the alphabet; German, however, sorts it either like ae or like other accented forms of a" - Unicode Technical Standard #10: Unicode Collation Algorithm, Version 18.0.0 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
17. "English and Portuguese are written from left to right with new lines added below the previous ones. Hebrew and Arabic are right-to-left languages with new lines again being added below the previous ones" - CSS logical properties and values, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
18. "the user interface for these languages should be mirrored to ensure the content is easy to understand" ... "Icons that communicate direction, like arrows, are mirrored" ... "What NOT to mirror" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
19. "Yao Ming (family name Yao, given name Ming)" - Personal names around the world, W3C Internationalization [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
20. "Text and graphics containing references to objects, actions or ideas which, in a given culture, may be subject to misinterpretation or viewed as insensitive" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
21. Localization "can entail customization related to: Numeric, date and time formats Use of currency Keyboard layout and usage" (the first items of a bulleted list) - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
22. "supplies key information and structures critical for programs and operating systems around the world to ensure that they feel natural, no matter which language users speak or where they live" - Unicode CLDR Project [https://cldr.unicode.org/](https://cldr.unicode.org/)
23. "Contribute as an individual (vetter) for your language by setting up an account" - Unicode CLDR Project [https://cldr.unicode.org/](https://cldr.unicode.org/)
24. "Other entities may apply to be recognized as a CLDR Organization." The examples include "Tribal governments" and "NGOs" - CLDR Organization, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/cldr-organization](https://cldr.unicode.org/index/survey-tool/cldr-organization)
25. "Internationalization significantly affects the ease of the product's localization" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
26. "there is also a risk that the translator struggles to identify the beginning and end of such messages, especially if the strings are not supplied to the translator together and in order" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
27. "Mistranslation, possibly due to lack of contextual comments" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
