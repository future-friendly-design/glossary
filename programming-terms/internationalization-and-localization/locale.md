---
term: Locale
slug: locale
aliases: []
tags: [i18n-engineering]
level: intermediate
depth: deep
summary: A locale is a short code that names a language, and often a specific location, so that software can look up the conventions used there for writing things such as dates, numbers and sorted lists.
related: [language-tag, cldr, icu, internationalization, localization, collation, text-expansion]
child_of: internationalization
contrasts_with: [language-tag]
status: voice-passed
updated: 2027-01-02
contributors: [sam-gordashko]
further_reading:
  - title: "Intl.Locale (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale
    type: code
  - title: "What is a Locale? (Unicode Technical Standard #35)"
    url: https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale
    type: authority
license: CC-BY-4.0
---

# Locale

## Definition

A locale is a short code that names a language, and often a specific location, so that software can look up the conventions used there for writing things such as dates, numbers and sorted lists.<sup>1</sup>

For example, here are one date and one number in six locales. The first part of each code is the [language](../../language-terms/linguistics/language.md), and the last part is the place:

| Locale | What the code means | The date 3 April 2026 | The number 123456.789 |
| --- | --- | --- | --- |
| `en-CA` | English, Canada | 2026-04-03 | 123,456.789 |
| `en-IN` | English, India | 3/4/2026 | 1,23,456.789 |
| `en-US` | English, United States | 4/3/2026 | 123,456.789 |
| `fr-CA` | French, Canada | 2026-04-03 | 123 456,789 |
| `fr-FR` | French, France | 03/04/2026 | 123 456,789 |
| `ar-EG` | Arabic, Egypt | ٣ أبريل ٢٠٢٦ | ١٢٣٬٤٥٦٫٧٨٩ |

This is what Chrome 159 and Firefox 162 wrote.<sup>2</sup> Nobody named a form for the first five dates, so the browser chose one. A form that a developer names can look different: the short one for `en-US` is 4/3/26. The last date has the month as a word, because we asked for it. Its row has [digits](../../language-terms/writing-systems-and-scripts/digit.md) of the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md).

**A locale is easy to mix up with a [language tag](language-tag.md).** The code often looks the same, and it answers another question. A language tag says which language a text is in.<sup>3</sup> A locale says how the reader expects dates and numbers to be written.<sup>4</sup> Say a page in English, for readers in Canada, quotes a sentence in French. The quote has the language tag `fr`. The date below it follows the locale `en-CA`.

Not everything comes from the locale. Take the line "1 item in your cart: $1,234.50":

| Part of the line | Who or what decides it |
| --- | --- |
| The comma, the period, the spaces, the digits, and the side that the dollar sign ($) is on | The locale |
| The words | A translator. The page on [ICU](icu.md) shows how "1 item" and "2 items" work in other languages |
| The currency and the amount | Your team. In the code, the currency has no default, so a developer has to name it<sup>5</sup> |
| Whether tax is in the price | Your team, by the law of the place where you sell. In the EU, buyers have to be told the price with all taxes<sup>6</sup> |
| The day, and the hour when a line has one | A date without an hour, such as a birthday, is the same day everywhere. The code has to say so, or 3 April can become April 2 in Toronto. For a line with an hour, your team chooses the time zone, and the developer names it in the code.<sup>7</sup> A sale that ends in Toronto on April 3 at 11 p.m. ends in India on 4 April at 8:30 in the morning<sup>8</sup> |

So the same price, in Canadian dollars, is $1,234.50 for `en-CA`, 1 234,50 $ for `fr-CA` and 1 234,50 $CA for `fr-FR`.

Software looks the conventions up in [CLDR](cldr.md), a shared collection of data, often with ICU, ready-made code that reads it.<sup>9</sup> People also say "locale" for the conventions themselves.<sup>10</sup>

Locales are one of the tools of [internationalization (i18n)](internationalization.md), the design and development work that makes a product able to be adapted to other languages and places.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a locale is part of the code behind your [components](../../design-terms/component.md), and is related to the settings that a person can change and to [localization](localization.md), the work of adapting a product to one language and place. It matters because 3/4/2026 is 3 April for a reader in India and March 4 for a reader in the United States, and neither of them sees a mistake. So your team has to decide where the product learns whose habits to follow for dates, numbers, prices and [sorted lists](collation.md), and what a person can change. Then people read the right day and the right price.

Say your shop is in English and French for Canada, and it adds Arabic for Egypt. Some people in Egypt will read it in English. The product can learn the locale in five ways:

| Where from | What can go wrong |
| --- | --- |
| The person chose it in your product | People have to find the setting first |
| The settings of the phone | An iPhone has the language, the region and the format of dates as separate settings.<sup>12</sup> An app that reads only the language misses the rest |
| The language of the browser | Many people never change it, and it may not name a place<sup>13</sup> |
| The web address, such as `/fr-ca/` | It says which page was opened. A person can land on the wrong version<sup>14</sup> |
| The place where the person is, guessed from the internet connection | Google calls this difficult and generally not reliable.<sup>15</sup> And a place does not say which language somebody reads |

The team takes these steps:

1. **List your locales, each with its place.** The designer does this with the people who decide where you sell. Without a place, the software chooses one itself: `en` gave the date 4/3/2026, as in the United States, and `fr` gave the one for France.<sup>16</sup>
2. **Choose which of the five comes first, and write it in the specification,** the page that says how your product looks and behaves. For example: what the person chose, and only without that the phone or the browser. The product remembers the choice for the next visit.
3. **Draw two settings, one for the language and one for the region.** A person can read English and live in Egypt. The developer joins the two into one locale, here `en-EG`. Look at what comes out: `en-EG` gave 4/3/2026, and somebody in Egypt can read that as 4 March. So use the long form, with the month as a word: "April 3, 2026".<sup>17</sup> The language setting can also switch your language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language), the design decisions that change with the active language.
4. **Ask people who read Arabic which digits they expect.** `ar-EG` gave ١٢٣. Plain `ar`, and `ar-AE` for the United Arab Emirates, gave 123. If your readers in Egypt prefer 123, the developer writes `ar-EG-u-nu-latn`.<sup>18</sup> The [font](../fonts/font.md) needs the digits that you choose.
5. **Mark every date, number and price as a value.** The designer writes "date, long form" in the specification, and not "April 3, 2026". The component leaves room for the longest one, and software writes the value. In our test, "September 28, 2026" was 1.6 times as wide as "April 3, 2026".<sup>19</sup> For an hour, the designer also writes whose time it is. For example, an appointment in a shop has the time of the shop, and a call has the time of the reader. The name of the time zone stands beside it, as in "11:00 p.m. EDT". The developer sets the two in the code, with `timeZone` and `timeZoneName`.<sup>20</sup>
6. **Test it.** The developer sets the computer to the time of Auckland, in New Zealand, and saves the 28th day of each month of 2026 in the way that your product saves its own dates. Then the developer sets it to the time of Honolulu, in Hawaii, and saves the same dates again. Show both sets in the form that you chose, with the price of 1,234.50 Canadian dollars, in each locale. If your product shows hours, add an appointment in Toronto on April 28 at 11 p.m. The designer looks at these things:
   * Each English date says 28, in both sets, with the computer set to Auckland and then to Honolulu. Load the page again after the change. In the other locales, no date changes.
   * In a shop, the appointment is on April 28 at 11:00 p.m. EDT, in Auckland and in Honolulu. As a call, it is on April 29 at 3:00 p.m. in Auckland and on April 28 at 5:00 p.m. in Honolulu, each with the name of that time zone. One appointment does not show what happens when the clocks change.
   * The longest date fits into its place.
   * For `en-CA`, `fr-CA` and `fr-FR`, the price is the same as on this page.

   For every other locale, such as `ar-EG`, somebody who reads the language says whether the date and the price are right. A new version of the software can change a detail, so ask somebody who reads the language before you call it a mistake. The developer finds the cause of a difference. These are the usual ones:
   * A date is one day too early or too late: the code reads it in one time zone and writes it in another.
   * The price looks the same in `en-CA` and `fr-CA`: somebody typed the price as text, or the software did not get the locale.
   * `en-CA` shows CA$1,234.50: the place is missing.
   * The price has another currency: see the mistake below.
   * The price is right, and the month, or a time such as "2 hours ago", is in another language than the page: somebody typed the date as text, the software did not get the locale, or the browser has no data for the language. The page on [CLDR](cldr.md) says what to do then.

   Then change the region, close the product and open it again. Your choice has to be there.

### Common mistake

**Taking the currency from the locale.** The developer sets euros for everybody with `fr-FR`. A price of 1,234.50 Canadian dollars then becomes 1 234,50 €: the same number, and another price. No error appears. A locale only says how to write an amount. Whether the amount is right is a separate question,<sup>21</sup> so save each price together with its currency. The people who set your prices decide the amount in each currency.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

### Related terms and mentions

<details>

<summary>To choose the right code: is it about the reader or about the text? (3)</summary>

* [Case mapping](case-mapping.md): changing small letters to capitals, or back. It follows the language of the text and not the locale of the reader, so a Turkish name on an English page still needs Turkish capitals
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. One language can have many locales, as English has `en-US`, `en-GB` and `en-CA`, so let people choose the language and the region separately
* [Language tag](language-tag.md): a short code that says which language a text is in. `fr-CA` can be a language tag or a locale, so ask whether you are describing the text or the reader's habits

</details>

<details>

<summary>To show dates, numbers and lists: where do the formats come from? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages. The locale `ar-EG` shows numbers in digits of this script, and `ar-AE` does not, so ask your readers which ones they expect
* [CLDR](cldr.md): the shared data that holds the formats for many locales. When a date looks wrong, check the locale first and then this data, before you correct anything by hand
* [Collation](collation.md): the rules for putting text in order. A locale does not always settle it: German has one order for dictionaries and another for phone books
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Software takes the set of digits from the locale, and a developer can name another set in it
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. A locale can bring digits that your font does not have, and then they come from another font
* [ICU](icu.md): ready-made code that writes a date or a number for the locale it is given. With the wrong locale, the stored date is still right, but a reader can take 3 April for March 4

</details>

<details>

<summary>To design for more than one locale: what is left for people to do? (5)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. A date or a price can come out longer, shorter or in other digits, so leave room for that in each component that shows one
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there that dates, numbers and prices are values that software formats, so that nobody types them as fixed text
* [Figure styles](../../design-terms/typography/figure-styles.md): different designs for digits, such as digits of equal width. A locale can bring other digits, such as ٠ to ٩ for `ar-EG`, so test that those line up in a column too
* [Localization (l10n)](localization.md): adapting a product to one language and place. Software can look up the formats for a locale, and people still have to translate the words and check the pictures
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. When a person chooses another language, the typeface can change too, so look at each language with its own

</details>

<details>

<summary>Backlinks: 47 pages that link to Locale</summary>

**Internationalization & localization terms (8):** [Case mapping](case-mapping.md) · [CLDR](cldr.md) · [Collation](collation.md) · [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Language tag](language-tag.md) · [Localization (l10n)](localization.md) · [Text expansion](text-expansion.md)

**Writing systems & script terms (28):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (10):** [Creole](../../language-terms/linguistics/creole.md) · [Dialect](../../language-terms/linguistics/dialect.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md) · [Lexifier](../../language-terms/linguistics/lexifier.md) · [Macrolanguage](../../language-terms/linguistics/macrolanguage.md) · [Pidgin](../../language-terms/linguistics/pidgin.md) · [Sign language](../../language-terms/linguistics/sign-language.md)

**Typography (1):** [Figure styles](../../design-terms/typography/figure-styles.md)

</details>

### Further learning

* Code & specs: [Intl.Locale (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale)
* Foundations: [What is a Locale? (Unicode Technical Standard #35)](https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale)

## Cited sources

1. "a locale is an identifier (id) that refers to a set of user preferences that tend to be shared across significant swaths of the world" - Unicode Technical Standard #35, version 49: What is a Locale? [https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale](https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale)
2. Our test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with `Intl.DateTimeFormat` and `Intl.NumberFormat`. Both gave the same dates, numbers and prices for these locales. Both browsers contain ICU 78. CLDR 49.1 has the same digits for `ar-EG`, under the name `arab` [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ar_EG.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ar_EG.xml)
3. "Language tags are used to help identify languages, whether spoken, written, signed, or otherwise signaled, for the purpose of communication" - RFC 5646: Tags for Identifying Languages, section 2 [https://www.rfc-editor.org/rfc/rfc5646](https://www.rfc-editor.org/rfc/rfc5646)
4. "An identifier (such as a language tag) for a set of international preferences" - Internationalization Glossary, W3C Group Note: Locale [https://www.w3.org/TR/i18n-glossary/#dfn-locale](https://www.w3.org/TR/i18n-glossary/#dfn-locale)
5. "There is no default value; if the style is "currency", the currency property must be provided" - Intl.NumberFormat() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat)
6. "you have to be clearly informed about the total price, including all taxes and additional charges" - Pricing and payments, Your Europe, European Union [https://europa.eu/youreurope/citizens/consumers/shopping/pricing-payments/index_en.htm](https://europa.eu/youreurope/citizens/consumers/shopping/pricing-payments/index_en.htm)
7. "Depending on the application, it may want to also remember the user's time zone, preferred currency", beside the locale - Unicode Technical Standard #35, version 49: What is a Locale? [https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale](https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale). In code, the setting is `timeZone`, and "The default is the runtime's time zone" - Intl.DateTimeFormat() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat). "When the time zone offset is absent, date-only forms are interpreted as a UTC time" - Date, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date). Our test, January 2027, in Chrome 159 and Firefox 162: the saved date `2026-04-03` was April 2 on a computer set to Toronto, and April 3 on one set to Berlin. With `timeZone: "UTC"`, it was April 3 on both
8. Our test, December 2026, in Chrome 159 and Firefox 162: one moment, written for `en-CA` in the time zone of Toronto and for `en-IN` in the time zone of India
9. "Format numbers, dates, times and currency amounts according the conventions of a chosen locale" - ICU: International Components for Unicode, What is ICU? [https://icu.unicode.org/](https://icu.unicode.org/)
10. "That does not imply that a locale is a collection of data; it is simply shorthand for "the set of data associated with the locale id X"" - Unicode Technical Standard #35, version 49: What is a Locale? [https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale](https://www.unicode.org/reports/tr35/tr35-79/tr35.html#Locale)
11. "Enabling code to support local, regional, language, or culturally related preferences" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
12. "Tap General, tap Language & Region, then set the following: The region", with "The date format" and "The number format" in the same list - Change the language and region on iPhone, Apple Support, read 30 December 2026 [https://support.apple.com/en-ca/guide/iphone/iphce20717a3/ios](https://support.apple.com/en-ca/guide/iphone/iphce20717a3/ios)
13. "Many users never change the defaults for Accept-Language" and "A user agent may send a request that specifies only a language and not a region" - Accept-Language used for locale setting, W3C Internationalization [https://www.w3.org/International/questions/qa-accept-lang-locales](https://www.w3.org/International/questions/qa-accept-lang-locales). The same page says "be sure to allow them to change the language as needed and specify their cultural settings more exactly if necessary" and "Store the results in a database or a cookie for later visits"
14. "it's important to consider users who land on the "wrong" version of your site" - Managing multi-regional and multilingual sites, Google Search Central [https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
15. "Don't use IP analysis to adapt your content. IP location analysis is difficult and generally not reliable" - Managing multi-regional and multilingual sites, Google Search Central [https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
16. Our test, December 2026, in Chrome 159 and Firefox 162: `en` gave the same date and price as `en-US`, and `fr` the same as `fr-FR`
17. "it is usually best to use explicit month names and 4-digit years for Gregorian dates" - Date formats, W3C Internationalization [https://www.w3.org/International/questions/qa-date-format](https://www.w3.org/International/questions/qa-date-format). Our test, December 2026: `en-EG` gave 4/3/2026, and April 3, 2026 in the long form, in Chrome 159 and Firefox 162
18. Our test, December 2026, in Chrome 159 and Firefox 162. `ar-EG`, `ar-SA` and most other Arabic locales gave ١٢٣. `ar`, `ar-AE`, `ar-DZ`, `ar-LY`, `ar-MA` and `ar-TN` gave 123. With `ar-EG-u-nu-latn`, 1234.5 was written as 1,234.5
19. Our test, January 2027, in Chrome 159 and Firefox 162, in Arial at 16 pixels: 145 and 90 pixels. The longest month is another one in other languages: in Thai, of the 28th days of 2026, it was November, and in Hindi October
20. "The localized representation of the time zone name", for `timeZoneName` - Intl.DateTimeFormat() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat). Our test, January 2027, in Chrome 159 and Firefox 162: with `timeZoneName: "short"`, `en-CA` gave "11:00 p.m. EDT" for Toronto, "3:00 p.m. GMT+12" for Auckland and "5:00 p.m. HST" for Honolulu
21. "Displaying numeric values using the correct format for the currency is a separate issue from ensuring that the amount is appropriate or equivalent" - Format currency values, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/locale/currency-formatting](https://learn.microsoft.com/en-us/globalization/locale/currency-formatting)
