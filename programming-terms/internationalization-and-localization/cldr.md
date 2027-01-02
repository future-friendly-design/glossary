---
term: CLDR
slug: cldr
aliases: [Common Locale Data Repository, "Common Locale Data & Rules", Unicode CLDR]
keywords:
  - Common Locale Data Repository
  - Common Locale Data & Rules
  - Unicode CLDR
tags: [i18n-engineering]
level: advanced
depth: deep
summary: CLDR is a shared public collection of data that records how different languages and places write things such as dates, numbers and sorted lists, so that software can look those conventions up instead of every product working them out.
related: [icu, locale, language-tag, collation, internationalization]
child_of: internationalization
contrasts_with: [icu]
status: voice-passed
updated: 2027-01-02
contributors: [sam-gordashko]
further_reading:
  - title: "Unicode CLDR Project"
    url: https://cldr.unicode.org/
    type: authority
license: CC-BY-4.0
---

# CLDR

## Definition

CLDR is a shared public collection of data that records how different languages and places write things such as dates, numbers and sorted lists, so that software can look those conventions up instead of every product working them out.<sup>1</sup>

It is a [project of the Unicode Consortium](https://cldr.unicode.org/), the nonprofit organization that also looks after [Unicode](../text-in-software/unicode.md).<sup>2</sup> The letters stand for Common Locale Data & Rules.<sup>3</sup> A [locale](locale.md) is a short code for a language, and often a place, such as `en-CA`.

For example, a list of files on a phone shows dates and sizes, and is sorted. Change the phone's [language](../../language-terms/linguistics/language.md), and all three can change. They usually come from CLDR.<sup>4</sup>

CLDR also has the names of languages, countries and months, the rules for "1 day" and "2 days", and the main [characters](../text-in-software/character.md) that a language uses. It has more for some languages than for others. Version 49, from October 2026, had enough for a whole product in 100 languages, and only basic data in 73 more.<sup>5</sup>

**CLDR is easy to mix up with [ICU](icu.md).** CLDR is the data, and ICU is ready-made code that reads it. For "3 avril 2026", CLDR holds the word "avril" and the order of the parts. ICU takes the date and the locale, and writes the text. Browsers and phones have CLDR inside, and often ICU too,<sup>6</sup> so most teams use CLDR and never open it.

A language can have a code and still have little or nothing in CLDR, and a browser can hold less than CLDR does. Cree shows both. It is not one entry, but a group of languages with a code each.<sup>7</sup> In version 49.1:

| Language | Its name in English | Names of months and days |
| --- | --- | --- |
| Swampy Cree, `csw` | Yes | Yes<sup>8</sup> |
| Plains Cree, `crk` | Yes | No<sup>9</sup> |
| Sebat Bet Gurage, `sgw`, a language of Ethiopia | No | No<sup>10</sup> |

And this is what two browsers showed when we asked for the name of each language and for a date:

<figure><img src="../../.gitbook/assets/cldr-two-browsers.png" alt="Two tables. In Chrome 159, the names are csw, crk and sgw, and each date is Friday, April 3, 2026. In Firefox 162, the name of Swampy Cree and its date are in syllabics, the name of Plains Cree is in English, and Sebat Bet Gurage is sgw. The last two dates are in English."><figcaption><p>Chrome shows a code in place of each name, and writes each date in the language of the browser, here English. Firefox has Swampy Cree. On a Mac, December 2026.</p></figcaption></figure>

**How a language gets into CLDR.** People who use the language supply the data and check it, on a website called the [Survey Tool](https://cldr.unicode.org/index/survey-tool). It is usually open once a year.<sup>11</sup> Anyone can look, and you need an account to propose something.<sup>12</sup> Native speakers can get a guest account.<sup>13</sup> A new language is added only when somebody promises to supply its data.<sup>14</sup> If the basic data does not come, CLDR can take the language out again.<sup>15</sup> When people disagree, they vote. All guests together have one vote, and the vote of an organization counts four times as much. A tribal government, a university or an NGO, an organization that does not belong to a government, can apply to be one.<sup>16</sup>

What a community enters once can reach every product that uses the data. But data alone does not put a language on everybody's phone. A browser can leave data out, as Chrome does with Swampy Cree. And people also need a [keyboard layout](keyboard-layout.md) to type, and a [font](../fonts/font.md) with a shape for every character ([font coverage](../fonts/font-coverage.md)). The page on [endangered languages](../../language-terms/linguistics/endangered-language.md) has the other steps in order.

CLDR is one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other languages and places.<sup>17</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), CLDR is part of the data behind your [components](../../design-terms/component.md), and is related to locales and to the languages you support. It matters because a date, or a language picker (the menu that changes the language of a website or an app), can show a code, or another language, when the data is missing, and no error appears. So your team has to decide what your product shows when CLDR, or a browser, has no name or date format for a language. Then people find their language in the picker, and can read every date.

Say your product adds Plains Cree. The words are translated. But in Chrome the picker shows `crk`, and in Chrome and Firefox the dates are in the language of the browser, such as English. The developer tells you, "CLDR has its name in English, and no dates. And Chrome leaves out the name." The team takes these steps:

1. **Ask which language it is.** The designer asks the people who will use the product which Cree language they read, and in which [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages. Cree is written in [syllabics](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) and in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). The [Language Subtag Registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry) has the code.
2. **See what is missing.** The developer opens each browser that you support, and its console, a place to run code. There, the developer pastes these two lines, with the code of your language in the first:

   ```js
   tag = "crk";
   new Intl.DisplayNames(tag, { type: "language" }).of(tag) + " / " + new Intl.DateTimeFormat(tag, { dateStyle: "full" }).format() + " / " + new Intl.RelativeTimeFormat(tag).format(-2, "hour")
   ```

   The name, the date and "2 hours ago" have to be in the language. A code such as "M04" or "-2 h" means that the words are missing. If one part is wrong, check the language code in the first line. If that is right, the browser has no data for that part. In Firefox set to English, `crk` gave "Plains Cree", and the rest in English.

3. **Take the name from the community,** and not from the browser. Ask how they write the name of their language ([autonym](../../language-terms/linguistics/autonym.md)). The developer saves it with the translations of your product.
4. **If a date or a time was wrong in any browser, choose together with the community.** Each way works in every browser, whatever is missing:

   | What people see | What the developer does |
   | --- | --- |
   | The month as a word, in their language | Saves the names of the months and the days, the order of day, month and year, and the words for times such as "2 hours ago", with your translations. The community supplies them all |
   | Only digits, as in 2026-04-03 | Writes this form for every reader of the language. W3C says that it cannot be misread, and that it is less friendly.<sup>18</sup> The words for times such as "2 hours ago" still come from your translations |
   | The date in another language that they read, such as French | Asks the software only for that language, `fr-CA`, and first tests it as in step 2. The date then needs the [language tag](language-tag.md) `fr-CA`. A list of two languages can fail: with `["pa", "hi"]`, Punjabi and then Hindi, Chrome wrote "M04", and no Hindi.<sup>19</sup> |

   The developer uses the saved words only for this language.

5. **Look at the finished screen.** The designer does this in each browser, with somebody who reads the language. No code stands in the place of a name, each date is the one that you chose, and a time such as "2 hours ago" is in words. If the developer writes a test in code, it does not expect one exact text from CLDR, because the data changes with new versions.

### Common mistake

**Correcting a wrong date by hand, on one screen.** The next screen still has the mistake. First the developer checks which locale the code passes to the software that writes the date. If that is right, somebody who reads the language compares the date with [the data](https://www.unicode.org/cldr/charts/49/summary/root.html). Choose the language there first, because the link opens "Root", which is not a language. If the data is wrong, [tell CLDR](https://cldr.unicode.org/requesting_changes), and it can be repaired for everybody.<sup>20</sup> If the data is right, the browser may have an older copy of it. In our test, Firefox 162 still wrote January in Kikuyu, a language of Kenya, with the older name.<sup>21</sup> Then the developer saves the right words for every screen, as in step 4.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* Common Locale Data & Rules: the full name on the [project's own site](https://cldr.unicode.org/)
* Common Locale Data Repository: the older full name, still on the page of the [Unicode Consortium](https://www.unicode.org/consortium/consort.html)

### Related terms and mentions

<details>

<summary>To find out why a date or a list looks wrong: where do you look first? (4)</summary>

* [Collation](collation.md): the rules for putting text in order. CLDR can hold more than one set for a language, as it does for Spanish, so check which set your product asks for
* [Grapheme](../text-in-software/grapheme.md): the smallest unit of writing that a writing system treats as different from any other. In Slovak, "ch" can be one, so the headings in CLDR have CH, and a list that takes the first character of each name shows C
* [ICU](icu.md): ready-made code that reads CLDR. When the locale is right, a wrong month name is a question about the data, in CLDR or in the copy that the browser has. A product that ignores the reader's language is a question about the code
* [Locale](locale.md): a code for a language, and often a place, such as `en-US`. Check which one the product asked for, because the right format for the wrong place looks like a mistake in the data

</details>

<details>

<summary>To see if a language is ready: does CLDR have it? (7)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. CLDR has it for many languages, so look there before you type one into a language picker
* [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md): used to write Cree, Inuktitut and other languages. CLDR has the names of the months for Swampy Cree and not for Plains Cree, so check each language by itself
* [ISO 639](../../language-terms/linguistics/iso-639.md): the standard for language codes. A language with a code can have no name in CLDR, and then software may show the code where its name should be
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. When one is not in CLDR, each product has to supply its formats itself. People who speak it can propose the data
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write languages all over the world, and Cree too. The names of the months for Swampy Cree in CLDR are in syllabics, so ask readers of Cree in Latin letters for theirs
* [Macrolanguage](../../language-terms/linguistics/macrolanguage.md): a group of close languages with a code of its own. `cr` stands for all of Cree, so ask which language of the group your readers use before you look in CLDR
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. CLDR can have a language in one script and not in the other, so ask which one your readers use

</details>

<details>

<summary>To choose what people see when data is missing: which parts of the product change? (3)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. A language picker or a date field can show a code when CLDR has no name, so write in its specification what it shows then
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide once what stands in for a missing date format, so that every product does the same for that language
* [Language tag](language-tag.md): a short code for the language of a text. When a date is in French on a page in Cree, it needs a tag of its own, or a screen reader can read it by the wrong rules

</details>

<details>

<summary>To bring a language to a phone: what is needed besides the data? (5)</summary>

* [Endangered language](../../language-terms/linguistics/endangered-language.md): a language at risk of falling out of use. That page lists what people need, from the spelling to the form field, so check it before you promise that CLDR is enough
* [Font](../fonts/font.md): the file that holds the shapes. CLDR can have the names of a language, and people still cannot read them when no font on their device has the characters
* [Font coverage](../fonts/font-coverage.md): the characters that a font has shapes for. CLDR can have the name of a month, and people still see boxes if no font has its characters
* [Font subsetting](../fonts/font-subsetting.md): making a smaller copy of a font file. The lists of characters in CLDR help to choose what to keep, and that page has the steps
* [Keyboard layout](keyboard-layout.md): the rules for which character each key gives. For most languages, the support for typing is missing or not good enough, so ask people how they type today

</details>

<details>

<summary>To tell it apart from Unicode: what does each one hold? (2)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. Unicode lists the characters, and CLDR says how a language uses them to write a date or a number
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Software can store text in a language because of Unicode, and still have no date format for it because CLDR does not have the language

</details>

<details>

<summary>Backlinks: 48 pages that link to CLDR</summary>

**Internationalization & localization terms (7):** [Collation](collation.md) · [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Keyboard layout](keyboard-layout.md) · [Language tag](language-tag.md) · [Locale](locale.md) · [Localization (l10n)](localization.md)

**Writing systems & script terms (26):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (11):** [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Exonym](../../language-terms/linguistics/exonym.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Font terms (2):** [Font coverage](../fonts/font-coverage.md) · [Font subsetting](../fonts/font-subsetting.md)

**Text encoding & character terms (2):** [Grapheme](../text-in-software/grapheme.md) · [Unicode](../text-in-software/unicode.md)

</details>

### Further learning

* Foundations: [Unicode CLDR Project](https://cldr.unicode.org/)

## Cited sources

1. "Formatting dates, numbers, currencies, and units of measurement is far more complicated across different languages and regions than most people recognize. Part of the goal of CLDR is to provide the foundation for APIs that handle that complexity without developers needing to know about 100+ languages" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
2. "Unicode CLDR Technical Committee", "Responsible for the Unicode CLDR Project, the Common Locale Data Repository, and related" work, and "The Unicode Consortium is a non-profit corporation" - The Unicode Consortium [https://www.unicode.org/consortium/consort.html](https://www.unicode.org/consortium/consort.html)
3. "Replaced the backronym for CLDR "Common Locale Data Repository (CLDR)" → "Common Locale Data & Rules (CLDR)"" - CLDR 49 Release Note, 22 October 2026 [https://cldr.unicode.org/downloads/cldr-49](https://cldr.unicode.org/downloads/cldr-49)
4. "all of these are usually supplied by CLDR" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
5. 100 languages at the level "Modern", "Suitable for full UI internationalization", 12 at "Moderate", and 73 at "Basic", "Suitable for locale selection, eg. choice of language on mobile phone" - CLDR 49 Release Note, 22 October 2026 [https://cldr.unicode.org/downloads/cldr-49](https://cldr.unicode.org/downloads/cldr-49)
6. "CLDR is incorporated into all modern operating systems and browsers", "Most developers will use CLDR indirectly, via a set of software libraries" and "an application uses an operating system service (eg, to format a date), which calls an ICU library (Unicode’s production code for C, C++, Java, and Rust), which then uses CLDR" - Unicode CLDR Project: Who uses CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/). Chrome 159 and Firefox 162 both have ICU 78 in their source code
7. "Subtag: cr Description: Cree", with "Scope: macrolanguage". `crj`, `crk`, `crl`, `crm`, `csw` and `cwd` have "Macrolanguage: cr" - IANA Language Subtag Registry [https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
8. The file has the names of the twelve months and the seven days - CLDR 49.1, common/main/csw.xml, Unicode [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/csw.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/csw.xml). The level of the language is "basic" [https://github.com/unicode-org/cldr/blob/release-49-1/common/properties/coverageLevels.txt](https://github.com/unicode-org/cldr/blob/release-49-1/common/properties/coverageLevels.txt)
9. `<language type="crk">Plains Cree</language>` - CLDR 49.1, common/main/en.xml, Unicode [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/en.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/en.xml). The folder has no file for `crk`, and none for `cr` [https://github.com/unicode-org/cldr/tree/release-49-1/common/main](https://github.com/unicode-org/cldr/tree/release-49-1/common/main)
10. The folder has no file for `sgw`, and the file for English does not have its name - CLDR 49.1, common/main, Unicode [https://github.com/unicode-org/cldr/tree/release-49-1/common/main](https://github.com/unicode-org/cldr/tree/release-49-1/common/main)
11. "The Survey Tool is usually open once a year to gather data for new structure, and make corrections in previously-released data" - Unicode CLDR Project [https://cldr.unicode.org/](https://cldr.unicode.org/)
12. "You don’t need an account to view data for a particular language. If you wish to propose changes or additions, you will need an account" - CLDR Survey Tool, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool](https://cldr.unicode.org/index/survey-tool)
13. "If you don’t belong to a Unicode member organization, and are a native speaker of a language other than American English, you can obtain a guest account" - Survey Tool Accounts, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/survey-tool-accounts](https://cldr.unicode.org/index/survey-tool/survey-tool-accounts)
14. "A new locale is only added if someone commits to supplying/maintaining the data" - Requesting Changes, Unicode CLDR Project [https://cldr.unicode.org/requesting_changes](https://cldr.unicode.org/requesting_changes)
15. "If the locale does not meet the Basic Coverage Level in the next Survey Tool cycle, the committee may remove the locale" - Core Data for New Locales, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales](https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales). For languages that are in CLDR already: "locales are slated for removal from CLDR in version 50 if they do not reach Basic level" - CLDR 49 Release Note [https://cldr.unicode.org/downloads/cldr-49](https://cldr.unicode.org/downloads/cldr-49)
16. "the vetters in a CLDR Organization get increased voting weight: 4 times the weight of a guest vetter" and "Other entities may apply to be recognized as a CLDR Organization". The examples include "Tribal governments", universities and "NGOs" - CLDR Organization, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/cldr-organization](https://cldr.unicode.org/index/survey-tool/cldr-organization). Guests count together: "they are treated as if they all belong to a single organization" - Survey Tool Accounts, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/survey-tool-accounts](https://cldr.unicode.org/index/survey-tool/survey-tool-accounts), and "each organization gets a vote based on the maximum (not cumulative) strength of the votes of its users who voted on that item" - CLDR Process, Unicode CLDR Project [https://cldr.unicode.org/index/process](https://cldr.unicode.org/index/process)
17. "The standards, data, and algorithms that make up CLDR provide the basis for international language support and cultural adaptation of software" - Unicode CLDR Project [https://cldr.unicode.org/](https://cldr.unicode.org/)
18. "This method is unambiguous" and "ISO 8601 is people unfriendly" - Date formats, W3C Internationalization [https://www.w3.org/International/questions/qa-date-format](https://www.w3.org/International/questions/qa-date-format)
19. Our test, 30 December 2026, with about 250 languages. With a list, Chrome 159 and Firefox 162 went on to the second language only when they had nothing for the first. For `["pa", "hi"]`, Chrome wrote "2026 M04 3, Fri" and "-2 h". With `fr-CA` alone, both wrote "vendredi 3 avril 2026" and "il y a 2 heures"
20. "People may file tickets with bug fixes or feature requests" - Unicode CLDR Project: How to Contribute? [https://cldr.unicode.org/](https://cldr.unicode.org/)
21. Our test, 30 December 2026: Firefox 162 wrote "Njenuarĩ", the name in CLDR 48 [https://github.com/unicode-org/cldr/blob/release-48/common/main/ki.xml](https://github.com/unicode-org/cldr/blob/release-48/common/main/ki.xml). CLDR 49.1 has "Mũgaa" [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ki.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ki.xml). Chrome 159 wrote the date in English
