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
depth: core
summary: CLDR is a shared public collection of data that records how different languages and places write things such as dates, numbers and sorted lists, so that software can look those conventions up instead of every product working them out.
related: [icu, locale, collation, internationalization]
child_of: internationalization
status: voice-passed
updated: 2026-12-29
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

CLDR is one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.<sup>2</sup>

The letters stand for Common Locale Data Repository in the project's specification,<sup>3</sup> and for Common Locale Data & Rules on the project's own site.<sup>4</sup> A [locale](locale.md) is a short code, such as `en-US` for English as used in the United States, that names a language, and often a specific location.

CLDR sits beside [Unicode](../text-in-software/unicode.md), the standard that gives every [character](../text-in-software/character.md) a number. Unicode covers the characters themselves, and CLDR covers the languages that use them and how each language differs from one place to another.<sup>5</sup>

For many languages, CLDR also lists the characters that the language uses: the main ones, others that are used less often, digits and punctuation. The lists are at the top of the page for each language. In [the charts of CLDR](https://www.unicode.org/cldr/charts/49/summary/root.html), choose the language first, because the link opens "Root", which is not a language. The lists are not complete.<sup>6</sup> A team can use them when it makes a smaller copy of a font file, which is called [font subsetting](../fonts/font-subsetting.md). That page has the steps. CLDR also has the headings for a sorted list, such as the letters beside a list of contacts. For Slovak, they include CH, after H.<sup>7</sup>

### Why it matters in design systems

Look at a list of files on a phone. Each file has a date beside it, a size, and a place in the sorted order.<sup>8</sup> Change the phone's language and all three can change. The people who built the file list probably worked out none of it themselves, because all three are usually supplied by CLDR.<sup>9</sup>

There are far too many of these conventions for one product team to collect, and they are easy to get wrong for a language nobody on the team reads. So the collecting is done once, in public, and every product shares the result.

Counting shows how much there is to get wrong. English has two forms for a counted thing, "1 day" and "2 days", and a team that only knows English tends to build exactly that into a product. CLDR records how many forms each language needs:

| Language | Forms recorded for counting things |
| -------- | ---------------------------------- |
| Japanese | One form, used for every number<sup>10</sup> |
| English  | Two forms: one for 1, and one for everything else<sup>11</sup> |
| Arabic   | Six forms, which CLDR labels zero, one, two, few, many and other<sup>12</sup> |

A label such as "3 items" is therefore not a number with a fixed word after it. In Arabic that label can need six versions, one for each of the six forms in the table, and software that only knows about two will often show the wrong one.

Plural forms are one kind of entry among many. CLDR also holds the way many languages write dates, numbers, money and units of measurement,<sup>13</sup> and the order in which they sort a list.<sup>14</sup> This glossary covers sorting under [collation](collation.md).

CLDR is data, and data does nothing by itself. Software has to read it and apply it. One widely used piece of software that does so is [ICU](icu.md), a collection of ready-made code that developers build into their products. The pair is easy to confuse. CLDR is the record of the conventions, and ICU is software that uses the record. The usual path is a chain. An app asks the operating system to format a date, the operating system calls ICU, and ICU reads CLDR.<sup>15</sup> That is why most developers use CLDR without ever opening it.<sup>16</sup>

The data is written by people. Speakers of each language enter and check it<sup>17</sup> through a website called the Survey Tool.<sup>18</sup> The tool is usually open once a year.<sup>19</sup> Members of the public are invited to take part, and that includes proposing data for a language that is not in CLDR yet.<sup>20</sup> Anyone can look at the data for a language without an account, and an account is needed only to propose a change.<sup>21</sup> If you are a native speaker of a language other than American English, you can get a guest account, even if you do not belong to an organization that is a member of Unicode.<sup>22</sup>

For a language community, adding data to CLDR can be a route into everyday software.<sup>23</sup> CLDR adds a language only when somebody promises to supply its data,<sup>24</sup> and it can take the language out again if the data does not reach a basic level.<sup>25</sup> A community can do more as an organization that CLDR recognizes than as separate guests: an organization's vote counts four times as much as the vote of all the guests together.<sup>26</sup> A convention entered once in CLDR can reach every product that reads it. When a language is not there yet, each product has to supply the formats itself or go without.

A language can have a code in [ISO 639](../../language-terms/linguistics/iso-639.md), the standard for language codes, and still have no name or date formats in CLDR. Version 49.1 had neither for Sebat Bet Gurage, a language of Ethiopia with the code `sgw`.<sup>27</sup> When we asked Chrome 159 and Firefox 162 for its name, both showed the code, `sgw`. They also wrote the date in English, the language of our browsers. A browser can hold less than CLDR, too. CLDR has the names of the months in Hawaiian,<sup>28</sup> and Firefox used them, but Chrome wrote the date in English (December 2026). So test the name and a date in each browser you support.

For design work, two habits follow. When a date, a number or a plural looks wrong in one language, the fault may not be in your product at all. Check which locale the software was given, then check the data, because an error in CLDR can be reported and fixed for everyone.<sup>29</sup> And do not treat a formatted date or number as fixed text in a design or a test. The data is revised on a regular schedule, with two rounds a year,<sup>30</sup> so the exact output can change underneath a product that has not changed at all.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* Common Locale Data Repository: the full name in the [specification](https://www.unicode.org/reports/tr35/tr35-78/tr35.html)
* Common Locale Data & Rules: the full name on the [project's own site](https://cldr.unicode.org/)

### Related terms and mentions

<details>

<summary>To find out why a date or a list looks wrong: where do you look first? (4)</summary>

* [Collation](collation.md): the rules for putting text in order. CLDR can hold more than one set for a language, as it does for Spanish, so check which set your product asks for
* [Grapheme](../text-in-software/grapheme.md): the smallest unit of writing that a writing system treats as different from any other. In Slovak, `ch` can be one, so the headings in CLDR have CH, and a list that takes the first character of each name shows C
* [ICU](icu.md): ready-made code that reads CLDR. A wrong month name is a question about the data in CLDR. A product that ignores the reader's language is a question about the code
* [Locale](locale.md): a code for a language, and often a place, such as `en-US`. Check which one the product asked for, because the right format for the wrong place looks like a mistake in the data

</details>

<details>

<summary>To see if a language is ready: does CLDR have it? (4)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. CLDR has it for many languages, so look there before you type one into a language picker
* [Font subsetting](../fonts/font-subsetting.md): making a smaller copy of a font file. The lists of characters in CLDR help to choose what to keep, and that page has the steps
* [ISO 639](../../language-terms/linguistics/iso-639.md): the standard for language codes. A language with a code can have no name in CLDR, and then software may show the code where its name should be
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. When one is not in CLDR, each product has to supply its formats itself. People who speak it can propose the data

</details>

<details>

<summary>To tell it apart from Unicode: what does each one hold? (2)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. Unicode lists the characters, and CLDR says how a language uses them to write a date or a number
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. Software can store text in a language because of Unicode, and still have no date format for it because CLDR does not have the language

</details>

<details>

<summary>Backlinks: 46 pages that link to CLDR</summary>

**Internationalization & localization terms (7):** [Collation](collation.md) · [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Keyboard layout](keyboard-layout.md) · [Language tag](language-tag.md) · [Locale](locale.md) · [Localization (l10n)](localization.md)

**Writing systems & script terms (25):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (10):** [Autonym](../../language-terms/linguistics/autonym.md) · [Creole](../../language-terms/linguistics/creole.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Exonym](../../language-terms/linguistics/exonym.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Font terms (2):** [Font coverage](../fonts/font-coverage.md) · [Font subsetting](../fonts/font-subsetting.md)

**Text encoding & character terms (2):** [Grapheme](../text-in-software/grapheme.md) · [Unicode](../text-in-software/unicode.md)

</details>

### Further learning

* Foundations: [Unicode CLDR Project](https://cldr.unicode.org/)

## Cited sources

1. "Formatting dates, numbers, currencies, and units of measurement is far more complicated across different languages and regions than most people recognize. Part of the goal of CLDR is to provide the foundation for APIs that handle that complexity without developers needing to know about 100+ languages" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
2. "The standards, data, and algorithms that make up CLDR provide the basis for international language support and cultural adaptation of software" - Unicode CLDR Project [https://cldr.unicode.org/](https://cldr.unicode.org/)
3. "This format is used in the Unicode Common Locale Data Repository" - Unicode Technical Standard #35, version 48.2: Summary [https://www.unicode.org/reports/tr35/tr35-78/tr35.html](https://www.unicode.org/reports/tr35/tr35-78/tr35.html)
4. "CLDR (Common Locale Data & Rules)" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
5. "Just as Unicode has standards for handling characters, writing systems, and their properties, CLDR is focused on languages and their regional variations (collectively referred to as locales)" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
6. "It is not a complete set of letters used for a language, nor should it be considered to apply to multiple languages in a particular country" and "The main and auxiliary sets should only contain lower case characters (except for the special case of Turkish and similar languages, where the dotted capital I should be included); the upper case letters are to be mechanically added when the set is used" - Unicode Locale Data Markup Language, Part 2: General, Unicode Technical Standard #35, Exemplars [https://www.unicode.org/reports/tr35/tr35-general.html](https://www.unicode.org/reports/tr35/tr35-general.html). The same page describes the auxiliary list as "Additional characters for common foreign words, technical usage", and lists "numbers" and "punctuation" as types of their own. Our own check, December 2026: on the CLDR 49 pages for 22 languages, we found no € on the lists for main and auxiliary characters, numbers and punctuation
7. "The index characters are a set of characters for use as a UI "index", that is, a list of clickable characters (or character sequences) that allow the user to see a segment of a larger "target" list" - Unicode Technical Standard #35, Part 2: General [https://www.unicode.org/reports/tr35/tr35-general.html](https://www.unicode.org/reports/tr35/tr35-general.html). The list for Slovak has "G H {CH} I J" - CLDR, release 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/sk.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/sk.xml)
8. "You’ll see the format of the dates (like the creation date), numbers, units (like the size of the file), and the alphabetical order of the files" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
9. "all of these are usually supplied by CLDR" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
10. The Japanese row lists a single cardinal category, "other", and no others - Language Plural Rules, CLDR 48 charts [https://www.unicode.org/cldr/charts/48/supplemental/language_plural_rules.html](https://www.unicode.org/cldr/charts/48/supplemental/language_plural_rules.html)
11. The English row lists two cardinal categories: `one`, with the rule `i = 1 and v = 0` (the whole number 1), and `other` - Language Plural Rules, CLDR 48 charts [https://www.unicode.org/cldr/charts/48/supplemental/language_plural_rules.html](https://www.unicode.org/cldr/charts/48/supplemental/language_plural_rules.html)
12. The Arabic row lists six cardinal categories: "zero", "one", "two", "few", "many" and "other" - Language Plural Rules, CLDR 48 charts [https://www.unicode.org/cldr/charts/48/supplemental/language_plural_rules.html](https://www.unicode.org/cldr/charts/48/supplemental/language_plural_rules.html)
13. "the data associated with this id provides support for formatting and parsing of dates, times, numbers, and currencies; for measurement units" - Unicode Technical Standard #35, version 48.2: What is a Locale? [https://www.unicode.org/reports/tr35/tr35-78/tr35.html#Locale](https://www.unicode.org/reports/tr35/tr35-78/tr35.html#Locale)
14. "it also describes how plurals work in various languages and variations in how lists are alphabetized" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
15. "an application uses an operating system service (eg, to format a date), which calls an ICU library (Unicode’s production code for C, C++, Java, and Rust), which then uses CLDR" - Unicode CLDR Project: Who uses CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
16. "Most developers will use CLDR indirectly, via a set of software libraries" - Unicode CLDR Project: How to Use? [https://cldr.unicode.org/](https://cldr.unicode.org/)
17. "CLDR data and standards are vetted by native speakers and linguistic experts" - Unicode CLDR Project: What is CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
18. "gathered and processed via what is called the Survey Tool, an online tool that can be used to view data for different languages and propose additions or changes" - CLDR Survey Tool, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool](https://cldr.unicode.org/index/survey-tool)
19. "The Survey Tool is usually open once a year to gather data for new structure, and make corrections in previously-released data" - Unicode CLDR Project: How to Contribute? [https://cldr.unicode.org/](https://cldr.unicode.org/)
20. "contributors from Unicode Consortium members, other organizations and the public at large are invited to review the data for their languages and countries, and propose new translations of terms or modifications, including language translations entirely new to the repository" - CLDR Survey Tool, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool](https://cldr.unicode.org/index/survey-tool)
21. "You don’t need an account to view data for a particular language. If you wish to propose changes or additions, you will need an account" - CLDR Survey Tool, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool](https://cldr.unicode.org/index/survey-tool)
22. "If you don’t belong to a Unicode member organization, and are a native speaker of a language other than American English, you can obtain a guest account" - Survey Tool Accounts, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/survey-tool-accounts](https://cldr.unicode.org/index/survey-tool/survey-tool-accounts)
23. "CLDR is incorporated into all modern operating systems and browsers" - Unicode CLDR Project: Who uses CLDR? [https://cldr.unicode.org/](https://cldr.unicode.org/)
24. "A new locale is only added if someone commits to supplying/maintaining the data" - Requesting Changes, Unicode CLDR Project [https://cldr.unicode.org/requesting_changes](https://cldr.unicode.org/requesting_changes)
25. "You must commit to supplying the data required for the new locale to reach Basic level" and "If the locale does not meet the Basic Coverage Level in the next Survey Tool cycle, the committee may remove the locale" - Core Data for New Locales, Unicode CLDR Project [https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales](https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales). For languages that are in CLDR already: "locales are slated for removal from CLDR in version 50 if they do not reach Basic level" - CLDR 49 Release Note [https://cldr.unicode.org/downloads/cldr-49](https://cldr.unicode.org/downloads/cldr-49)
26. "The most effective way to contribute to CLDR locale data is by means of an authorized CLDR Survey Tool Organization" and "the vetters in a CLDR Organization get increased voting weight: 4 times the weight of a guest vetter". An organization does not have to be a member of Unicode: "Other entities may apply to be recognized as a CLDR Organization" - CLDR Organization, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/cldr-organization](https://cldr.unicode.org/index/survey-tool/cldr-organization). Guests count together: "they are treated as if they all belong to a single organization" - Survey Tool Accounts, Unicode CLDR Project [https://cldr.unicode.org/index/survey-tool/survey-tool-accounts](https://cldr.unicode.org/index/survey-tool/survey-tool-accounts), and "each organization gets a vote based on the maximum (not cumulative) strength of the votes of its users who voted on that item" - CLDR Process, Unicode CLDR Project [https://cldr.unicode.org/index/process](https://cldr.unicode.org/index/process)
27. The folder has a file for each language with a name or date formats, and none for `sgw` - CLDR 49.1, common/main, Unicode [https://github.com/unicode-org/cldr/tree/release-49-1/common/main](https://github.com/unicode-org/cldr/tree/release-49-1/common/main)
28. The file lists "Kekemapa" as the name of month 12 - CLDR 49.1, common/main/haw.xml, Unicode [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/haw.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/haw.xml)
29. "People may file tickets with bug fixes or feature requests" - Unicode CLDR Project: How to Contribute? [https://cldr.unicode.org/](https://cldr.unicode.org/)
30. "CLDR has a regular schedule, with two cycles per year" - Unicode CLDR Project: What is the Schedule? [https://cldr.unicode.org/](https://cldr.unicode.org/)
