---
term: ICU
slug: icu
aliases:
  - International Components for Unicode
  - ICU4C
  - ICU4J
keywords:
  - International Components for Unicode
  - ICU4C
  - ICU4J
level: advanced
depth: deep
summary: ICU is a widely used collection of ready-made code that products reuse to handle text and local conventions in many languages, such as formatting a date or sorting a list.
related:
  - cldr
  - collation
  - segmentation
  - locale
  - localization
  - internationalization
child_of: internationalization
contrasts_with:
  - cldr
status: voice-passed
updated: 2027-01-01
contributors:
  - sam-gordashko
further_reading:
  - title: "Formatting Messages (ICU User Guide)"
    url: https://unicode-org.github.io/icu/userguide/format_parse/messages/
    type: code
  - title: "ICU: International Components for Unicode"
    url: https://icu.unicode.org/
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# ICU

## Definition

ICU is a widely used collection of ready-made code that products reuse to handle text and local conventions in many languages, such as formatting a date or sorting a list.<sup>1</sup>

ICU stands for International Components for Unicode. It is [a project of the Unicode Consortium](https://icu.unicode.org/), the nonprofit organization that also looks after [Unicode](../text-in-software/unicode.md), the standard that gives every [character](../text-in-software/character.md) a number.<sup>2</sup>

For example, an app has a date to show. It gives ICU the date and a [locale](locale.md), a short code for a language, and often a place. For `fr-CA`, ICU hands back "3 avril 2026". It does more jobs of this kind:

| Job | What ICU does |
| --- | --- |
| Dates, numbers, money, and times such as "2 hours ago" | Writes them the way the locale expects, so nobody types or translates them<sup>3</sup> |
| Sorted lists | Compares two texts by the rules of a language, which is called [collation](collation.md)<sup>4</sup> |
| Words and lines | Finds where a word ends, and where a line may break, which is called [segmentation](../text-in-software/segmentation.md)<sup>5</sup> |
| Messages with a number | Picks the right version of a sentence, such as "1 item" or "2 items"<sup>6</sup> |

**ICU is easy to mix up with [CLDR](cldr.md).** ICU is the code, and CLDR is the data that it reads. For "3 avril 2026", CLDR holds the word "avril" and the order of the parts. ICU takes the date and the locale, and writes the text. Chrome and Firefox have ICU inside, and a website can use it for dates, numbers and lists.<sup>7</sup> For messages, a website needs extra code, such as FormatJS.<sup>8</sup>

Designers and writers meet the name ICU in messages. Here is one in the ICU style, for a shopping cart:

```
{count, plural,
  one {# item in your cart}
  other {# items in your cart}
}
```

`count` is the number that the product knows. `one` and `other` are names for two forms, and `#` is the place where the number goes. For 3, people see "3 items in your cart".

How many forms there are depends on the [language](../../language-terms/linguistics/language.md). CLDR has the rules:<sup>9</sup>

| Language | Forms | Which numbers use them |
| --- | --- | --- |
| Japanese | 1 | `other`: every number |
| English | 2 | `one`: 1. `other`: the rest, also 0 and 1.5 |
| French | 3 | `one`: 0, 1 and 1.5. `many`: whole millions, such as 1,000,000. `other`: the rest |
| Arabic | 6 | `zero`: 0. `one`: 1. `two`: 2. `few`: 3 to 10, and also 103 to 110, 203 to 210 and so on. `many`: 11 to 99, and also 111 to 199, 211 to 299 and so on. `other`: the rest, such as 100, 101, 102 and 1.5 |

This is what the forms look like for "hours":

<figure><img src="../../.gitbook/assets/icu-hours-in-arabic.png" alt="Two rows of six labels, for 0, 1, 2, 3, 11 and 100 hours. In English, only 1 hour has another word, and every label has a number. In Arabic, the labels for 1 and 2 are a single word each, with no number, and the label for 3 has another word than the ones for 0, 11 and 100."><figcaption><p>Hours in English and in Arabic, with the name of the form below each one. In Arabic, 1 and 2 have no digit at all. Chrome 159 on a Mac, December 2026. Firefox 162 wrote the same.</p></figcaption></figure>

A newer way to write messages, MessageFormat 2.0, has been stable in CLDR since March 2025.<sup>10</sup> In ICU, parts of it are still a preview.<sup>11</sup> A message written in it looks different, and the forms are the same.<sup>12</sup>

ICU is one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other languages and places.<sup>13</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), ICU is part of the code behind your [components](../../design-terms/component.md), and is related to content, the words in your product, and to [localization](localization.md), the work of adapting a product to one language and place. It matters because a label with a number needs two versions in English, and can need six in Arabic. So your team has to decide who writes all the versions of a message with a number in it, and how that message reaches the translator. Then people read a correct sentence for every number.

Say your cart has a label, "3 items in your cart", and the product adds French and Arabic. The team takes these steps:

1. **Write whole sentences.** The writer writes one full sentence for each English form, as in the message above. If an empty cart needs other words, the writer adds one more line to the message: `=0 {Your cart is empty}`. An equals sign means exactly this number.
2. **Send it as one message.** The developer puts all the versions into one message. Then one translator sees them together, and can move the number to another place in the sentence.<sup>14</sup> The writer adds a note: what is counted, and where people see it.
3. **Translate every form.** The translator writes as many forms as the language has, and not as many as English. Some translation tools can fill in the right number of forms. In Crowdin, its help page says, the translator clicks "Copy Source" for this.<sup>15</sup> The developer checks this before the work starts, in the tool that your translators use.
4. **Draw one component, with one place for the whole sentence.** The designer does not put the number in a box of its own, because in Arabic it can be missing. The designer draws the longest version, and the one for an empty cart. The page on [text expansion](text-expansion.md) says how much room to leave.
5. **Test the numbers.** CLDR has a [list of the forms of each language](https://www.unicode.org/cldr/charts/49/supplemental/language_plural_rules.html), with the numbers that use each one. For each form under "cardinal", the numbers for counting, the developer shows the label with the first two whole numbers, and with one above 20 if there is one.<sup>16</sup> Leave out numbers that your product never shows, such as 1,000,000, and add 1.5 if it has halves. Somebody who reads the language says whether each sentence is right.

If a form is missing, ICU uses `other`, and no error appears. In our test, an Arabic message with only `one` and `other` gave the wrong form for 2 and for 3.<sup>17</sup> So a test with only 1 and 100 finds nothing.

### Common mistake

**Asking in the code whether the number is 1.** Many products have a rule such as this: if the number is 1, show "hour", and otherwise show "hours". It is right in English. In French, 0 takes the same form as 1: "0 heure", and not "0 heures".<sup>18</sup> In Arabic, the rule finds two of the six forms. The number belongs in the message, where the translator can write each form. For the same reason, write the form `one` there, and not `=1`. The form `one` is for 0, 1 and 1.5 in French, and `=1` is only for 1.<sup>19</sup> Use the equals sign only for a sentence that is different, as for the empty cart.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* International Components for Unicode: the full name, on the [project's own site](https://icu.unicode.org/)

### Related terms and mentions

<details>

<summary>To use it in a product: which jobs can it do for you? (4)</summary>

* [Collation](collation.md): the rules for putting text in order. ICU can sort a list of names the way its readers usually expect, when it knows their locale
* [Grapheme](../text-in-software/grapheme.md): the smallest unit of writing that a writing system treats as different from any other. For a list of Slovak names, ICU can make the headings, with CH after H, when the developer gives it the language
* [Locale](locale.md): a code for a language, and often a place. ICU needs one with every date, number or list. With the wrong one, a reader can take 3 April for March 4
* [Segmentation](../text-in-software/segmentation.md): dividing text into characters, words or sentences. ICU can find where a Thai word ends, which a search for spaces cannot do

</details>

<details>

<summary>To write a message that people can translate: what goes into it? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. Let it hold one whole message, because a sentence built from separate pieces cannot be put in another order
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there that every message with a number has all its forms, so that nobody adds an "s" in the code
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Arabic can need six versions of a message with a number in it, so do not plan for only two
* [Localization (l10n)](localization.md): adapting a product to one language and place. The translator writes every form of the message, and somebody who reads the language checks them on the finished screen
* [Text expansion](text-expansion.md): the growth of translated text. The forms of one message can have different lengths, so leave room for the longest one

</details>

<details>

<summary>To find the cause of a mistake: is it the code or something else? (3)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. If the text itself looks wrong, look at the encoding and the font, and not at the formats in ICU
* [CLDR](cldr.md): the shared data that ICU reads. Check first that the product asked for the right locale. If it did, and only the name of a month is wrong, look at the data in CLDR
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Storing text with it does not write a date the way a reader expects. That is a job for code such as ICU

</details>

<details>

<summary>Backlinks: 10 pages that link to ICU</summary>

**Internationalization & localization terms (5):** [CLDR](cldr.md) · [Collation](collation.md) · [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Localization (l10n)](localization.md)

**Writing systems & script terms (2):** [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Text shaping & layout terms (1):** [Complex text layout](../text-shaping-and-layout/complex-text-layout.md)

**Text encoding & character terms (2):** [Grapheme](../text-in-software/grapheme.md) · [Segmentation](../text-in-software/segmentation.md)

</details>

### Further learning

* Code & specs: [Formatting Messages (ICU User Guide)](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
* Foundations: [ICU: International Components for Unicode](https://icu.unicode.org/)

## Cited sources

1. "ICU is a mature, widely used set of C/C++ and Java libraries providing Unicode and Globalization support for software applications" - ICU: International Components for Unicode, What is ICU? [https://icu.unicode.org/](https://icu.unicode.org/)
2. "Unicode ICU Technical Committee", "Responsible for the ICU (International Components for" Unicode) project, and "The Unicode Consortium is a non-profit corporation" - The Unicode Consortium [https://www.unicode.org/consortium/consort.html](https://www.unicode.org/consortium/consort.html)
3. "Format numbers, dates, times and currency amounts according the conventions of a chosen locale. This includes translating month and day names into the selected language" - ICU: International Components for Unicode, What is ICU? [https://icu.unicode.org/](https://icu.unicode.org/). For times: "language-sensitive relative time formatting" - Intl.RelativeTimeFormat, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat). Our test, December 2026: Chrome 159 and Firefox 162 wrote 0, 1, 2, 3, 11 and 100 hours in English, German, Arabic and Japanese, with the right form for each number in the rules of CLDR
4. "Compare strings according to the conventions and standards of a particular language, region or country" - ICU: International Components for Unicode, What is ICU? [https://icu.unicode.org/](https://icu.unicode.org/)
5. "Locate the positions of words, sentences, paragraphs within a range of text, or identify locations that would be suitable for line wrapping when displaying the text" - ICU: International Components for Unicode, What is ICU? [https://icu.unicode.org/](https://icu.unicode.org/)
6. "Use a "plural" argument to select sub-messages based on a numeric value, together with the plural rules for the specified language" - Formatting Messages, ICU User Guide [https://unicode-org.github.io/icu/userguide/format_parse/messages/](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
7. The source code of Firefox 162 has ICU 78.3 [https://github.com/mozilla-firefox/firefox/blob/FIREFOX_162_0_2_RELEASE/intl/icu/source/common/unicode/uvernum.h](https://github.com/mozilla-firefox/firefox/blob/FIREFOX_162_0_2_RELEASE/intl/icu/source/common/unicode/uvernum.h), and the source code of Chrome 159 has ICU 78.2 [https://chromium.googlesource.com/chromium/deps/icu/+/d3c612f4414600bd06a68db89944df130b5bc248/README.chromium](https://chromium.googlesource.com/chromium/deps/icu/+/d3c612f4414600bd06a68db89944df130b5bc248/README.chromium). Websites use it through "the ECMAScript Internationalization API, which provides language sensitive string comparison, number formatting, date and time formatting, and more" - Intl, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl)
8. "ICU Message syntax" is the way FormatJS, a set of code for web pages, writes its messages [https://formatjs.github.io/docs/core-concepts/icu-syntax/](https://formatjs.github.io/docs/core-concepts/icu-syntax/). In our test, December 2026, neither Chrome 159 nor Firefox 162 had a part of its own for messages (`Intl.MessageFormat`)
9. The rows for Japanese, English, French and Arabic, under "cardinal" - Language Plural Rules, CLDR 49 charts [https://www.unicode.org/cldr/charts/49/supplemental/language_plural_rules.html](https://www.unicode.org/cldr/charts/49/supplemental/language_plural_rules.html). Our test, December 2026: Chrome 159 and Firefox 162 chose these forms for the numbers in the table
10. "MessageFormat has advanced from Final Candidate to Stable" - CLDR 47 Release Note, March 2025 [https://cldr.unicode.org/downloads/cldr-47](https://cldr.unicode.org/downloads/cldr-47)
11. "C++ and Java implementations of the CLDR MessageFormat 2.0 specification have been updated to CLDR 49. Some of the API remains in technology preview" - ICU 79 [https://unicode-org.github.io/icu/download/79.html](https://unicode-org.github.io/icu/download/79.html)
12. Messages there choose "using CLDR's plural rules" too - Unicode Technical Standard #35, version 49, Part 9: MessageFormat [https://www.unicode.org/reports/tr35/tr35-79/tr35-messageFormat.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-messageFormat.html)
13. "The software internationalization development process uses libraries (such as the International Components for Unicode (ICU) libraries)" - Introduction to ICU, ICU User Guide [https://unicode-org.github.io/icu/userguide/icu/](https://unicode-org.github.io/icu/userguide/icu/)
14. "Keeping these choices together in one message pattern string facilitates translation in context, by one single translator" and "translators move around the variable elements according to the grammar of the target language" - Formatting Messages, ICU User Guide [https://unicode-org.github.io/icu/userguide/format_parse/messages/](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
15. "Just click Copy Source, and the source string will be copied to the translation field with the number of plural categories right for the current target language" - ICU Message Syntax, Crowdin, read 30 December 2026 [https://support.crowdin.com/icu-message-syntax/](https://support.crowdin.com/icu-message-syntax/). We did not try it
16. Our test, December 2026, in Chrome 159 and Firefox 162, with the rules of the languages that each browser knows, 217 and 187. These numbers found each form that was missing, and code that only asks whether the number is 1. In ICU 78.1, a Welsh message without `many` was wrong for 6, and a Russian one with `=1` in place of `one` was wrong for 21
17. Our test, December 2026, with ICU 78.1 on a Mac. The same message with all six forms chose `two` for 2 and `few` for 3
18. Our test, December 2026: Chrome 159 and Firefox 162 wrote "0 heure", "1 heure" and "2 heures" for `fr-CA`, with the words from CLDR
19. "Don't use =1 in place of one. one doesn't always mean 1 but rather means singular, which can match to more than number 1 in certain locales" - ICU Message syntax, FormatJS [https://formatjs.github.io/docs/core-concepts/icu-syntax/](https://formatjs.github.io/docs/core-concepts/icu-syntax/). Our test, December 2026: in French, Chrome 159, Firefox 162 and ICU 78.1 chose `one` for 0, 1 and 1.5
