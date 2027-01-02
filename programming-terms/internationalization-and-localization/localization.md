---
term: Localization (l10n)
slug: localization
aliases:
  - l10n
keywords:
  - l10n
level: foundational
depth: deep
summary: Localization is the work of adapting a product to one particular language and place.
related:
  - internationalization
  - locale
  - text-expansion
  - collation
  - l1-speakers
contrasts_with:
  - internationalization
status: voice-passed
updated: 2027-01-02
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

It is often written "l10n", because there are 10 letters between the "l" and the "n".<sup>3</sup>

**Localization is easy to mix up with [internationalization](internationalization.md),** the work that makes a product able to be adapted. Designers and developers do the internationalization first, and mostly once. Translators and others then do the localization, for each language.<sup>4</sup>

Translation is only one part of localization.<sup>5</sup> These things can change too: the way dates and prices are written ([locale](locale.md)), the order of a list ([collation](collation.md)), the side where a line starts ([text direction](../../language-terms/writing-systems-and-scripts/text-direction.md)), and which part of a name comes first.<sup>6</sup> A picture can be misread, or give offence, in another culture.<sup>7</sup> Many of these habits are in [CLDR](cldr.md), a shared collection of data. People supply and check it for their own language.<sup>8</sup>

Supporting more than one [language](../../language-terms/linguistics/language.md) is not only about translating the words. It is also about testing the translated content with people who read the language, to make sure that it still makes sense.<sup>9</sup> <sup>10</sup> This matters even more when the text was translated automatically, because every word can be correct and the message can still be wrong.<sup>11</sup> <sup>12</sup>

For example, in 2020 the ACLU of Texas, a civil rights organization, checked the voting information that counties in Texas give in Spanish. One county used a translation tool that changed "Party Chair", the title of a person who leads a political party, to "Presidente de Fiesta".<sup>13</sup> "Fiesta" is a correct Spanish word for a party where people celebrate. A political party is a "partido".<sup>14</sup> Somebody who reads Spanish can notice this when they see the finished page.

People find more problems when they see the words in the product itself, on the real button or in the real error message, than when they read them in a list.<sup>15</sup> [L1 speakers](../../language-terms/linguistics/l1-speakers.md), the people who learned the language first, are good people to ask, if they also read it.

**When a translation is missing, people see something else.** Often it is the text in the main language of the product, which is called the fallback text. On GOV.UK, the website of the UK government, the Spanish list had no words for "blog post", so a Spanish page would show the English ones.<sup>16</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), localization (adapting a product to one language and place) is part of content, the words, pictures and formats in your product, and is related to the [components](../../design-terms/component.md) that hold them and to the people who read the language. It matters because somebody can open your product in their own language and find a label that is cut off, or one that says something you did not mean. So your team has to decide who reads the translated words on the finished screen, and who changes what they find. Then people can trust each label.

Say your shop in English adds Arabic. The components have passed the tests of internationalization. The team then takes these steps, for each language:

1. **Find two people who read Arabic.** The designer looks among customers and colleagues, or asks the company that translates. One person translates, and the other one reads the finished screens.<sup>17</sup> If you find only one person, let them do both. For a small language, start with its community ([endangered languages](../../language-terms/linguistics/endangered-language.md)). Agree on the time and the pay first.
2. **Decide what people see when a translation is missing.** The person who decides on the release chooses, such as a product manager. In a small team, the designer and the developer choose together:

   | What you can do | When it fits | What can go wrong |
   | --- | --- | --- |
   | Wait with the release | People need the text to pay, to agree to something or to stay safe | Everything else waits too |
   | Show another language | People can use the screen without this text | They may not be able to read it. Ask them which language to show |
   | Leave the part out, or link to it and name its language | It is an extra, such as news | People miss something, and do not know it. USAGov writes "en inglés" (in English) behind such links on its Spanish site<sup>18</sup> |

   To show another language, the developer looks for "fallback" in the documentation of your translation tool. The text needs the [language tag](language-tag.md) of the language that people really see, here `lang="en"`. The accessibility standard WCAG 2.2 requires this at Level AA, with a few exceptions.<sup>19</sup> On an Arabic page, it also needs `dir="ltr"`. The code sets both from the language that was used for this text. To test that, list the tags as the page on language tag shows: the English text stands there with `en` and `ltr`. When the translation is there, list them again: no `en` stands beside the Arabic text, and it starts on the right.

   <figure><img src="../../.gitbook/assets/localization-missing-translation.png" alt="Two copies of a box with an Arabic title and two Arabic buttons. The question between them is still in English. With nothing set, it says ?Delete 3 files, with the question mark at the beginning. With its own language and direction, it stands at the left and says Delete 3 files? with the question mark at the end."><figcaption><p>An English text in an Arabic box. The second box is right: the question mark is at the end, and the line starts on the left, as English does. Chrome 159 on a Mac, December 2026. Firefox 162 did the same.</p></figcaption></figure>

3. **Hand over the text.** The writer adds a note to each text in the list: where it stands, and which meaning a word such as "party" has. A missing note can lead to a wrong translation.<sup>20</sup> The developer then sends the list to the translator, with each message whole<sup>21</sup> and with the names that only a screen reader says.
4. **Test what you can without reading Arabic.** The designer and the developer put the translation into a test version. First they check the names that only a screen reader says, in the way that the page on [pseudolocalization](pseudolocalization.md), a test with fake text, shows. Here, each one is in Arabic, apart from the names of brands and the texts that step 2 lets you show in another language. Then they use the tests on these pages:

   | You can see | The page with the test | Only a reader can say |
   | --- | --- | --- |
   | Is a label cut off, also above or below? | [Text expansion](text-expansion.md), [Truncation](truncation.md), [Line height](../../design-terms/typography/line-height.md) | Is the line broken in a good place? |
   | Are all forms of a message with a number in the list? | [ICU](icu.md) | Is each sentence right? |
   | In an Arabic list, do Arabic names stand before "Anna"?<sup>22</sup> | The page on collation | Do people find a name where they look? |
   | Do text fields and shortcuts work? | [Input method editor](input-method-editor.md), [Keyboard layout](keyboard-layout.md) | Can people type as they do every day? |
   | Do the text, pictures and arrows stand as on the Arabic card? | Internationalization | Is a line with two languages in order? |
   | Is there an empty box? | [Tofu](../fonts/tofu.md) | Does the text look right? |

5. **Let the reader use the product.** The designer writes a few tasks, such as "buy a cup", and sits beside the reader.<sup>23</sup> Ask what each label, button and error message tells them, and whether people would say it like this.
6. **Repair what the reader found,** and show it to them again:

   | What the reader found | Who changes it |
   | --- | --- |
   | A word that is wrong, or that nobody would say | The translator |
   | The right word, with no room for it | The designer, who changes the component |
   | A wrong date, price or order | The developer |
   | A sentence in pieces | The writer and the developer make it one message |

The language is ready when the reader can do every task, and your team sees no reason to stop the release. New text later goes through steps 3 to 6.

### Common mistake

**Taking every English word on the screen for a missing translation.** The developer looks first. For a date, a number or a time such as "2 hours ago", start on the page about locale, because software writes them. For other words, search the list of texts. A word without a translation goes to the translator, and a word that has one goes to the developer, unless the translation is the same word, such as "Download" in German. A word that is not in the list has to be added first. Pseudolocalization finds many such words before the translation starts. Names of brands and people can stay.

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

<summary>To fit the translated text: what can change in length, height or direction? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface, such as a button. Let it grow with its text, because the translation may be longer than the label it was drawn for
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. A translation can need more of it, and you can see marks that are cut off without reading the language
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Arabic and Hebrew start on the right, so in those versions labels and icons change places, and the arrow for "next" points the other way
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. A translation can also be shorter or taller, so test for all three
* [Truncation](truncation.md): cutting text short to fit. It can hide the very words that somebody translated, so make it the last choice

</details>

<details>

<summary>To test the translation: who reads it before everybody else does? (3)</summary>

* [Endangered language](../../language-terms/linguistics/endangered-language.md): a language that fewer and fewer people use or pass on. Ask its community about the spelling and the words, and agree with them on how you may use what they give you
* [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md): the people who learned a language first. Ask the ones who also read it, because they can notice a label that nobody would say
* [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md): the people who learned a language after their first. Some of them will read your translation too, and they can show you which words are hard to understand

</details>

<details>

<summary>To decide what people see when a translation is missing: can they read it? (2)</summary>

* [Language tag](language-tag.md): a short code that says which language a text is in. A text that is still in English on a French page needs `en`, so that a screen reader can say it in English
* [Lexifier](../../language-terms/linguistics/lexifier.md): the language that most words of a pidgin or creole come from. It looks like the obvious language to show, and many readers may not understand it

</details>

<details>

<summary>To adapt more than the words: what else do readers expect to change? (6)</summary>

* [CLDR](cldr.md): a shared collection of data about languages. It has the date and number formats of many languages, so nobody has to translate those by hand
* [Collation](collation.md): the rules for putting text in order. Sort a list again after it is translated, because the words have changed and the rules may be different too
* [ICU](icu.md): ready-made code that many products use to write dates, numbers and messages. A message with a number in it may need more versions in the translation than in English
* [Input method editor (IME)](input-method-editor.md): software that lets people choose the character they mean, as many people do for Japanese. Test every text field with one, because Enter can send a message that is not finished
* [Keyboard layout](keyboard-layout.md): the setting that decides which character each key gives. A shortcut that is one key on one layout can need two on another, so check shortcuts on the layouts your readers use
* [Locale](locale.md): a code for a language, and often a place. English for the United States (`en-US`) and for the United Kingdom (`en-GB`) are two locales, and their dates are written differently

</details>

<details>

<summary>To add a language: what does a new one bring with it? (4)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. Show it in the language menu, so that readers can find the version you made for them
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. A new one can also bring another script, another direction and other fonts
* [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md): the rules one language has for using a script, such as its spelling. "Color" and "colour" are both right in English, so decide which one each version uses
* [Tofu](../fonts/tofu.md): the empty box that stands for a character with no shape in the font. A translation can be right and still show as boxes, and you can see that without reading the language

</details>

<details>

<summary>Backlinks: 15 pages that link to Localization (l10n)</summary>

**Internationalization & localization terms (4):** [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Pseudolocalization](pseudolocalization.md)

**Writing systems & script terms (1):** [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md)

**Language & linguistic terms (9):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Autonym](../../language-terms/linguistics/autonym.md) · [Exonym](../../language-terms/linguistics/exonym.md) · [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) · [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md) · [Language](../../language-terms/linguistics/language.md) · [Language family](../../language-terms/linguistics/language-family.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Sign language](../../language-terms/linguistics/sign-language.md)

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
5. "Often thought of only as a synonym for translation of the user interface and documentation, localization is often a substantially more complex issue" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
6. "Yao Ming (family name Yao, given name Ming)" - Personal names around the world, W3C Internationalization [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names). "name ordering" is in a list of what localization can change - Localization vs. Internationalization, W3C [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
7. "Text and graphics containing references to objects, actions or ideas which, in a given culture, may be subject to misinterpretation or viewed as insensitive" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
8. "Contribute as an individual (vetter) for your language by setting up an account" - Unicode CLDR Project [https://cldr.unicode.org/](https://cldr.unicode.org/)
9. "Where needed, we also undertake community focus-group testing to ensure messages are well understood" - Translation service, NSW Multicultural Health Communication Service, New South Wales Government, Australia [https://www.mhcs.health.nsw.gov.au/translation-1](https://www.mhcs.health.nsw.gov.au/translation-1)
10. "Linguistic validation should be performed by native speakers of the language" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
11. "But they should not rely solely on automatic machine translation services or computer-aided technology. All translations should be checked by a competent human translator" - Introduction to translation technology, Digital.gov, U.S. government (about government agencies) [https://digital.gov/resources/introduction-to-translation-technology](https://digital.gov/resources/introduction-to-translation-technology)
12. "Of all major adequacy errors, 30% were fully comprehensible, thus fully misleading the reader to accept the incorrect information" (an adequacy error is a wrong meaning; the study tested English reviews translated into Croatian and Serbian) - Relations between comprehensibility and adequacy errors in machine translation output, Maja Popović, CoNLL 2020 [https://aclanthology.org/2020.conll-1.19.pdf](https://aclanthology.org/2020.conll-1.19.pdf)
13. "Refugio County uses a translation tool that translates Party Chair to Presidente de “Fiesta” instead of “Partido.”" - Texas Counties Put on Notice for Violations of Voting Rights Act Requirements, ACLU of Texas, September 2, 2020 [https://www.aclutx.org/press-releases/texas-counties-put-notice-violations-voting-rights-act-requirements/](https://www.aclutx.org/press-releases/texas-counties-put-notice-violations-voting-rights-act-requirements/)
14. "fiesta" for "a social event at which a group of people meet to talk, eat, drink, dance, etc., often in order to celebrate a special occasion", and "partido" for "an organization of people with particular political beliefs" - Party, English-Spanish, Cambridge Dictionary [https://dictionary.cambridge.org/dictionary/english-spanish/party](https://dictionary.cambridge.org/dictionary/english-spanish/party)
15. "Performing linguistic validation in the context of the user's experience catches more problems than doing it at the resource level" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
16. "the translation for ‘blog_post’ is missing" and "we would instead fall back on the English as a back-up" - How we improved translations on GOV.UK, Inside GOV.UK, 9 February 2022 [https://insidegovuk.blog.gov.uk/2022/02/09/how-we-improved-translations-on-gov-uk/](https://insidegovuk.blog.gov.uk/2022/02/09/how-we-improved-translations-on-gov-uk/)
17. "Consider whether to use the same translation supplier or engage a third-party reviewer to ensure objective validation" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
18. "The USAGov en Español website indicates that a link is pointing to English-only text by adding "en inglés" in parentheses at the end of the link" - Top 10 best practices for multilingual websites, Digital.gov, U.S. government [https://digital.gov/resources/top-10-best-practices-for-multilingual-websites/](https://digital.gov/resources/top-10-best-practices-for-multilingual-websites/)
19. "The human language of each passage or phrase in the content can be programmatically determined except for proper names, technical terms, words of indeterminate language" and some other words - Understanding Success Criterion 3.1.2: Language of Parts (Level AA), W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html)
20. "Mistranslation, possibly due to lack of contextual comments" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
21. "there is also a risk that the translator struggles to identify the beginning and end of such messages, especially if the strings are not supplied to the translator together and in order" - Working with Composite Messages, W3C Internationalization [https://www.w3.org/International/articles/composite-messages/](https://www.w3.org/International/articles/composite-messages/)
22. Our test, December 2026: in Chrome 159 and Firefox 162, the order for `ar` and `ar-EG` was أحمد, then ياسمين, then Anna, then Zlatan. For English and German, and without a language, the names in Latin letters came first. The rules for Arabic say so: "reorder Arab" - collation data for Arabic, Unicode CLDR [https://github.com/unicode-org/cldr/blob/main/common/collation/ar.xml](https://github.com/unicode-org/cldr/blob/main/common/collation/ar.xml)
23. "A product team member who works side-by-side with the reviewer" - How to perform localization testing, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing](https://learn.microsoft.com/en-us/globalization/testing/how-to-perform-localization-testing)
