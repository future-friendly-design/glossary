---
term: Digit
slug: digit
aliases:
  - numeral
  - decimal digit
  - native digits
  - european digits
  - arabic-indic digits
  - arabic digits
keywords:
  - numeral
  - decimal digit
  - native digits
  - european digits
  - arabic-indic digits
  - arabic digits
level: foundational
depth: core
summary: A digit is a symbol that stands for one of the whole numbers from zero to nine.
related:
  - symbol
  - script
  - character
  - locale
  - figure-styles
  - full-width
  - bidirectional-text
  - font-coverage
child_of: symbol
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: 'Intl.Locale: numberingSystem (MDN)'
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/numberingSystem
    type: code
  - title: 'Terminology for Digits (Unicode)'
    url: https://www.unicode.org/terminology/digits.html
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Digit

## Definition

A digit is a symbol that stands for one of the whole numbers from zero to nine.

It is a kind of [symbol](symbol.md), one of the visual elements of a [script](script.md). A script is a set of symbols used to write one or more [languages](../linguistics/language.md). For example, 2026 has four digits: 2, 0, 2 and 6. What a digit is worth depends on where it stands.<sup>1</sup> The first 2 means two thousand, and the second means twenty.

The digits 0 to 9 are used with many scripts, and many scripts also have a set of their own.<sup>2</sup> Here are five sets to copy:

| Set | All ten digits | The year 2026 | Languages that can use it |
| --- | --- | --- | --- |
| European or Western digits<sup>3</sup> | 0123456789 | 2026 | English and many others, also Hindi, Thai and Arabic |
| [Devanagari](devanagari.md) digits | ०१२३४५६७८९ | २०२६ | Hindi, Marathi and others |
| [Thai](thai-script.md) digits | ๐๑๒๓๔๕๖๗๘๙ | ๒๐๒๖ | Thai |
| [Arabic](arabic-script.md)-Indic digits | ٠١٢٣٤٥٦٧٨٩ | ٢٠٢٦ | Arabic, in most Arabic-speaking countries<sup>4</sup> |
| Extended Arabic-Indic digits | ۰۱۲۳۴۵۶۷۸۹ | ۲۰۲۶ | Persian, Urdu and others<sup>5</sup> |

**The table does not say which set your readers expect.** One language can use two. Arabic is usually written with 0 to 9 in Morocco and with ٠ to ٩ in Egypt.<sup>6</sup>

**Two sets can look almost the same.** Arabic has ٤ for four, and Persian has ۴ for four. They are two different [characters](../../programming-terms/text-in-software/character.md).<sup>7</sup>

The name "Arabic digits" can mean 0 to 9 or ٠ to ٩, so always show the set that you mean.<sup>8</sup>

**Three other words are easy to mix up with digit:**

* **Number:** the amount, such as ten. In code, a number is a value to calculate with, and it loses a 0 at the start, so a phone number is saved as text.
* **Numeral:** any written number, such as 10, the Roman IV, or 十, ten in Chinese.<sup>9</sup> Some documents use it for a digit.<sup>10</sup>
* **Figure:** the word of typographers for a digit, as in [figure styles](../../design-terms/typography/figure-styles.md). On a web page, often a picture with a caption.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a digit is part of content, the words and numbers that people read and type in your product, and is related to the [locale](../../programming-terms/internationalization-and-localization/locale.md), a short code for a language and often a place, and to [font coverage](../../programming-terms/fonts/font-coverage.md), the characters that a [font](../../programming-terms/fonts/font.md) has shapes for. It matters because software takes the digits of prices and dates from the locale, also when nobody in your team has chosen them. So your team has to decide which digits each language shows, and check that the font has them. Then people can read a price in the digits they expect, in the font you chose.

Say your shop adds Marathi and Hindi, two languages in the Devanagari script. Your designs show the price ₹1,234.50, in the font Inter.

* **In Marathi,** the finished page shows ₹१,२३४.५०. These digits are the first choice for Marathi in [CLDR](../../programming-terms/internationalization-and-localization/cldr.md), the data behind locales.<sup>12</sup> Inter has no ० to ९, so a browser takes them from another font.<sup>13</sup> Now the price can look out of place.
* **In Hindi,** the page shows ₹1,234.50, with 0 to 9, the first choice for Hindi in CLDR.<sup>12</sup> The design has 0 to 9 too, so nobody in the team sees a problem. But readers who expect ० to ९ see every price in the wrong digits.

So the team does this, for each language:

1. **Ask which digits readers expect.** The designer shows two lines, such as these for Hindi, to the person who translates the product and to two customers who read it. Which one do they expect in your shop? For another language, a developer makes the lines on a web page with the code [below](#in-your-tools-and-code), in your currency: once with `-u-nu-latn`, and once with the digits of its own script, if it has them. In the Arabic script, the phone number goes in `bdo`, as in step 5.
   * ₹1,234.50, 3 अप्रैल 2026, 012-345
   * ₹१,२३४.५०, ३ अप्रैल २०२६, ०१२-३४५

   Ask about the phone number separately. If people disagree, use the set that most of them expect.
2. **Write the answer in the specification,** with the locale: "Hindi, prices and dates: ० to ९, `hi-IN-u-nu-deva`". Always name the set. Without a name, `ar-EG`, Arabic for Egypt, gives ٠ to ٩, and plain `ar` gives 0 to 9.<sup>14</sup>
3. **Find the digits that somebody typed.** A developer shows a test version of the whole product, in every language, with `hi-IN-u-nu-deva` as the locale for prices, dates and counts. Do this also when you chose 0 to 9: a typed 2026 stands out there. On each screen, the designer looks for a price, date or count with 0 to 9. It was typed into the code or your texts, or its code has no locale, so the developer repairs it. Leave out phone numbers, because a locale does not change them.
4. **Check the font on a web page.** A developer sets one price to 1234567890, in the set that you chose. In Chrome, look under Rendered Fonts, as the page on [fallback fonts](../../programming-terms/fonts/fallback-font.md) shows. If a font is there that your team did not choose, the developer adds one with these digits to the list of fonts. Do not check this in Figma. It replaces a missing character with one from a [Noto font](../../programming-terms/fonts/noto-fonts.md).<sup>15</sup> For a column of prices, also test [figure styles](../../design-terms/typography/figure-styles.md#examples).
5. **Look at a phone number in the Arabic script.** Its words run from [right to left](right-to-left.md), and digits from [left to right](left-to-right.md).<sup>16</sup> So 012-345 can appear as 345-012.<sup>17</sup> A developer puts this number in your product, in the set that you chose for phone numbers, after رقم الهاتف, Arabic for "phone number".<sup>18</sup> It is right when 012 stands on the left.<sup>19</sup> If not, the developer puts the number in `bdo`, as below.
6. **Paste digits into your phone field and your search.** Do this in each browser that you support, with each set of digits that your readers can type. For Hindi, paste a number that the form accepts, such as ०१२३४५, into the phone field. A developer checks that it is saved in 0 to 9, such as 012345. Then save two products, Test 2026 and Test २०२६. Each search, for 2026 and for २०२६, has to find both, with the names as you typed them. The repair is [below](#in-your-tools-and-code).

   This tests digits, and not the signs in an amount: 1,234 is more than a thousand in English, and a little more than one in German.<sup>20</sup> So before a form saves an amount, it shows the amount that it read, written as your product writes prices. Then people can correct it.

### In your tools and code

A developer gives the locale to every line of JavaScript that writes a number or a date. Chrome 159 and Firefox 162 gave the results on the right:<sup>14</sup>

```js
const locale = "hi-IN-u-nu-deva";
new Intl.NumberFormat(locale, { style: "currency", currency: "INR" }).format(1234.5);  // ₹१,२३४.५०
new Intl.DateTimeFormat(locale, { dateStyle: "long" }).format(new Date(2026, 3, 3));  // ३ अप्रैल २०२६
"012-345".replace(/[0-9]/g, d => new Intl.NumberFormat(locale).format(d));  // ०१२-३४५
```

The last line is for a phone number, which is text, so a locale alone does not change it. Use it only if readers expect these digits there.

| Digits | At the end of the locale<sup>21</sup> |
| --- | --- |
| 0 to 9 | `-u-nu-latn` |
| ० to ९ | `-u-nu-deva` |
| ๐ to ๙ | `-u-nu-thai` |
| Arabic-Indic, ٠ to ٩ | `-u-nu-arab` |
| Extended Arabic-Indic, ۰ to ۹ | `-u-nu-arabext` |

CLDR has a name for each other set too, such as `beng` for Bengali and `hanidec`, 〇 to 九, for Chinese.

**Check each language in each browser that you support.** A developer pastes this line, with your locale and without `-u-nu-`, into the browser's console, a place to run code:<sup>22</sup>

```js
Intl.NumberFormat.supportedLocalesOf("hi-IN").map(l => new Intl.NumberFormat(l).format(2026))  // ["2,026"]
```

It shows the set that this browser uses first. An empty list, `[]`, means that this browser has no data for the language. Then it writes numbers and dates as in the browser's own language, also when the locale names a set. That was so for Nepali in Chrome, and for Wancho, a language of India, in both browsers. For numbers, add the set to a language that the browser has: `hi-IN-u-nu-deva` for Nepali, and `en-u-nu-wcho` for Wancho. Look at the currency too: the price in Chrome had NPR, where Firefox wrote नेरू. For dates, follow the steps on the page about [CLDR](../../programming-terms/internationalization-and-localization/cldr.md).

**To keep the parts of a phone number in place** in Arabic text, put only the number in `bdo`:

```html
<p lang="ar" dir="rtl">رقم الهاتف: <bdo dir="ltr">012-345</bdo></p>
```

That worked for every set in our test. `<bdi>`, which is the usual choice for names, failed for ٠ to ٩ in both browsers.<sup>17</sup>

**To read the digits that people type,** turn them into 0 to 9 when the person sends the form:<sup>23</sup>

```js
// In Unicode, the digits of a set follow each other, from zero to nine. So n, the count of digits before this one, gives its value.
const plainDigits = text => text.replace(/\p{Nd}/gu, d => {
  let n = 0;
  while (/\p{Nd}/u.test(String.fromCodePoint(d.codePointAt(0) - n - 1))) n++;
  return n % 10;
});
plainDigits("०१२३४५");  // 012345
plainDigits("Test २०२६").includes(plainDigits("2026"));  // true, so the search finds it
```

This works for every set in the table above, and for other sets of ten digits. It leaves Chinese numerals, such as 十, as they are.

* **In a search,** compare copies of both texts, and keep the names as people typed them.
* **In a field,** use `type="text"`, or `type="tel"` for a phone number, because Chrome kept nothing of १२३४ with `type="number"`. Check the number after `plainDigits`, and not before, as the steps on the page about [full-width](../../programming-terms/text-in-software/full-width.md) show.

***

## References

**Parent:** [Symbol](symbol.md)

**Also called:**

* Numeral: the word in [Arabic & Persian Layout Requirements](https://www.w3.org/TR/alreq/#h_families_of_numerals) by W3C, which writes standards for the web. It can also mean any written number
* Figure: the word that typographers use, as in [Butterick's Practical Typography](https://practicaltypography.com/alternate-figures.html). It can also mean a picture with a caption

### Related terms and mentions

<details>

<summary>To choose the digits for a language: which set do readers expect? (7)</summary>

* [Arabic script](arabic-script.md): used to write Arabic, Persian, Urdu and other languages. It has two sets of digits, so find out which set your language uses, and if its readers prefer 0 to 9
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data about languages. It has the digits that software usually uses first for each one, so look there, and then ask readers
* [Devanagari script](devanagari.md): used to write Hindi, Marathi and other languages. CLDR has 0 to 9 first for Hindi and ० to ९ first for Marathi, so decide for each language
* [Ethiopic script](ethiopic-script.md): used to write Amharic and other languages. Its own numerals have a symbol for ten and none for zero, so you cannot swap them in one by one
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Two languages in one script can use different digits
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language, and often a place. Software uses it to choose the digits, and a developer can name the set in it
* [Thai script](thai-script.md): used to write Thai and other languages. It has its own digits beside 0 to 9, so ask which ones your readers expect

</details>

<details>

<summary>To choose a font: does it have the digits, and the right shapes? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font software uses when yours has no shape for a character. The page shows how to see which font a browser really used for your digits
* [Figure styles](../../design-terms/typography/figure-styles.md): the designs a font can hold for its digits, such as digits of equal width. A font can have them for 0 to 9 and not for the digits of another script
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. The font for English may have only 0 to 9, and then your other set comes from another font
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Some checkers leave out digits, so type all ten yourself
* [Kerning](../../design-terms/typography/kerning.md): a change to the space between two shapes, such as 1 and 1. Turn it off in a column of numbers, because in some fonts it moves the digits out of line
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Some fonts need it to show the Urdu shapes of 4, 6 and 7
* [Legibility](../../design-terms/typography/legibility.md): how easily people tell characters apart. Test 0 beside O, and 1 beside l and I, at your smallest size
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. In some of them, the language tag `ur` brings the Urdu shapes of 4, 6 and 7
* [Script](script.md): a set of symbols used to write one or more languages. Many scripts have digits of their own, so add them to the list of what your font needs

</details>

<details>

<summary>To accept, find and place numbers: what does software do with the digits? (5)</summary>

* [Bidirectional text](bidirectional-text.md): text with both directions in one line. In an Arabic sentence the parts of a phone number can change places. Isolating the number is enough for 0 to 9, and not for ٠ to ٩
* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The digits 1 and १ are two characters, so software does not treat them as the same
* [Full-width](../../programming-terms/text-in-software/full-width.md): a wide form, such as ０, that people can type in Japanese. The page has the steps for a field that accepts every digit
* [Left-to-right](left-to-right.md): the direction of digits in most scripts, also inside Arabic and Hebrew text
* [Right-to-left](right-to-left.md): the direction of Arabic and Hebrew words. Do not turn the digits of a number around when you mirror a layout for them

</details>

<details>

<summary>To write it down for your team: where does the choice go? (1)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there which digits each language shows, so that each product does the same

</details>

<details>

<summary>Backlinks: 48 pages that link to Digit</summary>

**Writing systems & script terms (28):** [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Orthography](orthography.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Tategaki](tategaki.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (8):** [Ascender](../../design-terms/typography/ascender.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Small caps](../../design-terms/typography/small-caps.md)

**Font terms (7):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md)

**Internationalization & localization terms (2):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text encoding & character terms (1):** [Full-width](../../programming-terms/text-in-software/full-width.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Intl.Locale: numberingSystem (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/numberingSystem)
* Authority: [Terminology for Digits (Unicode)](https://www.unicode.org/terminology/digits.html)

## Cited sources

1. "A decimal digit is a digit that is used in decimal (radix 10) place value notation" - The Unicode Standard, Version 18.0, Core Specification, 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
2. "The European digits are used with a large variety of writing systems" and "Many scripts also have their own decimal digits, which are separately encoded" - The Unicode Standard, Version 18.0, Core Specification, 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
3. "Western digits, Latin digits, European digits" are the synonyms given for ASCII digits - Terminology for Digits, Unicode [https://www.unicode.org/terminology/digits.html](https://www.unicode.org/terminology/digits.html)
4. "Commonly used with the Arabic language in most but not all Arabic-speaking countries" - Terminology for Digits, Unicode [https://www.unicode.org/terminology/digits.html](https://www.unicode.org/terminology/digits.html)
5. "Used with Persian, Urdu, Sindhi (Iran, Pakistan, Afghanistan, India)" - Terminology for Digits, Unicode [https://www.unicode.org/terminology/digits.html](https://www.unicode.org/terminology/digits.html). CLDR 49.1 has other digits first for Sindhi, ٠ to ٩, and 0 to 9 first for Urdu
6. The table of numerals gives "Western Arabic-speaking countries; e.g. Algeria or Morocco" for 0 to 9, and "Eastern Arabic-speaking countries; e.g. Egypt, Saudi Arabia, Iraq" for the Arabic-Indic digits - Arabic & Persian Layout Requirements, W3C, 6.1.2 Families of Numerals [https://www.w3.org/TR/alreq/](https://www.w3.org/TR/alreq/). For 0 to 9 in other scripts: "Used in alternation with native digits in scripts that have them". The digits of a script are not always the preferred ones: "The existence of script-specific digits in a writing system does not suffice to indicate that those are the preferred digits for modern use" - Terminology for Digits, Unicode [https://www.unicode.org/terminology/digits.html](https://www.unicode.org/terminology/digits.html)
7. "there are two sets of decimal digits encoded which have somewhat different glyphs and different directional properties", about the Arabic script - The Unicode Standard, Version 18.0, Core Specification, 22.3 Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/)
8. "Arabic digits may refer to ASCII digits (because Europe got them from Arabic speakers) or to the digits of the Arabic script" - Terminology for Digits, Unicode [https://www.unicode.org/terminology/digits.html](https://www.unicode.org/terminology/digits.html)
9. "The traditional Chinese system for writing numerals is not a decimal radix system" - The Unicode Standard, Version 18.0, Core Specification, 22.3.8 CJK Numerals [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-22/). The value of 十 is in Table 4-5 of chapter 4
10. "Digit, Numeral digit, and Numeral are used as synonyms" - Arabic & Persian Layout Requirements, W3C, 6.1 Data formats & numbers [https://www.w3.org/TR/alreq/](https://www.w3.org/TR/alreq/)
11. "represents self-contained content, potentially with an optional caption" - The Figure with Optional Figure Caption element, MDN [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/figure](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/figure)
12. In CLDR 49.1, the element `defaultNumberingSystem` is `deva` for Marathi [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/mr.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/mr.xml). For Hindi it takes the general value, `latn`, and the native digits are `deva` [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/hi.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/hi.xml). Chrome 159 and Firefox 162 wrote both prices as here, with `mr-IN` and `hi-IN`, January 2027
13. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Inter from Google Fonts: each digit from ० to ९ changed when we changed the second font in the list, and the digits 0 to 9 did not. Chrome's developer tools named Devanagari MT for the ten digits in text marked as Hindi or Marathi, and Kohinoor Devanagari in other text. Both come with a Mac. Another device can have another one
14. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: `hi-IN`, `ar-EG` and `ar`, with and without the name of a set, for a price, a date and a phone number. Both browsers gave the same
15. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
16. "Arabic script is written from right to left. Numbers, even Arabic numbers, are written from left to right" - Arabic & Persian Layout Requirements, W3C [https://www.w3.org/TR/alreq/](https://www.w3.org/TR/alreq/)
17. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: a number between two Arabic words, in a paragraph that runs from right to left, with 0 to 9, with ٠ to ٩ and with ۰ to ۹. The parts changed places when a hyphen or a space stood between them, and not when a period or a no-break space did. With `<bdi>`, also with `dir="ltr"`, they still did for ٠ to ٩. With `<bdo dir="ltr">` every number kept its order, also with + and brackets. The line with "phone number" in Arabic gave the same in each set. "Part numbers may also require directional overrides" - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/). W3C says that `bdo` is not for the normal management of text in two directions: "it’s only for special cases, mostly educational" - Inline markup and bidirectional text in HTML [https://www.w3.org/International/articles/inline-bidi-markup/](https://www.w3.org/International/articles/inline-bidi-markup/)
18. "Phone number" is رقم الهاتف in the Arabic translation of the Settings app, in the line `mobile_network_phone_number_title` - Android Open Source Project [https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/main/res/values-ar/strings.xml](https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/main/res/values-ar/strings.xml)
19. "Don’t reverse the order of numerals in a specific number", with a phone number as one of the examples - Right to left, Human Interface Guidelines, Apple [https://developer.apple.com/design/human-interface-guidelines/right-to-left](https://developer.apple.com/design/human-interface-guidelines/right-to-left)
20. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: both wrote the number 1234 in English as 1,234, and the number 1.234 in German as 1,234 too
21. The sets and their digits are in the file numberingSystems.xml of CLDR 49.1 [https://github.com/unicode-org/cldr/blob/release-49-1/common/supplemental/numberingSystems.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/supplemental/numberingSystems.xml). "These subtags provide additional data about the locale and are added to locale identifiers using the -u extension key" - Intl.Locale: numberingSystem, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/Locale/numberingSystem](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale/numberingSystem)
22. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with the codes of more than 20 languages. The line gave `[]` for Wancho (`nnp`) in both browsers, where `nnp-u-nu-wcho` gave 2,026 in a browser set to English, and `en-u-nu-wcho` gave the digits of Wancho. Chrome set to Arabic for Egypt wrote ٢٬٠٢٦ for `nnp-u-nu-wcho`. The line gave `[]` for Nepali in Chrome, and २,०२६ in Firefox, which wrote the price and the date for `ne-u-nu-deva` in Nepali. The method "returns an array containing those of the provided locales that are supported in number formatting without having to fall back to the runtime's default locale" - Intl.NumberFormat.supportedLocalesOf(), MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/Intl/NumberFormat/supportedLocalesOf](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/supportedLocalesOf). In CLDR 49.1, Nepali has `deva` [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ne.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ne.xml)
23. "a full set of digits has been encoded in a contiguous range, with ascending order of Numeric\_Value, and with the digit zero as the first code point in the range" - The Unicode Standard, Version 18.0, Core Specification, chapter 4 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-4/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-4/). Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: the code was right for 77 of the 78 sets of digits in CLDR 49.1. The other one is the Chinese 〇 to 九, which it leaves as they are. In a field with `type="number"`, Chrome kept nothing of १२३४, and Firefox kept 1234. With `type="text"`, both kept it
