---
term: Full-width
slug: full-width
aliases:
  - fullwidth
  - zenkaku
keywords:
  - fullwidth
  - zenkaku
level: advanced
depth: deep
summary: >-
  A full-width character fills one full square cell, the same width as a typical
  Chinese, Japanese, or Korean character, while a half-width character takes
  about half of it.
related:
  - tategaki
  - font-coverage
  - character
child_of: character
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-variant-east-asian (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-east-asian
    type: code
  - title: Halfwidth and Fullwidth Forms, U+FF00-FFEF (Unicode chart)
    url: https://www.unicode.org/charts/PDF/UFF00.pdf
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Full-width

## Definition

A full-width character fills one full square cell, the same width as a typical Chinese, Japanese, or Korean character, while a half-width character takes about half of it.<sup>1</sup>

For example, the [digit](../../language-terms/writing-systems-and-scripts/digit.md) ０ is full-width, and 0 is the ordinary digit. They look like one digit in two widths. For software they are two different [characters](character.md), with two numbers: `U+FF10` and `U+0030`. The same is true of letters, such as Ａ and "A", and of [punctuation marks](../../language-terms/writing-systems-and-scripts/punctuation-mark.md), such as the Chinese comma ， and the ordinary comma (,).

Chinese<sup>2</sup> and Japanese<sup>3</sup> text is traditionally set on a grid. Each character sits in its own square, and a full-width character fills that square. The square is usually as wide as the size of the [font](../fonts/font.md).<sup>4</sup>

In horizontal Japanese text, [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) letters usually keep their ordinary widths,<sup>5</sup> so the characters after them may not line up with the grid.

[Unicode](unicode.md), the standard that aims to give every character a number, has a group for these forms, `U+FF00` to `U+FFEF`. It holds wide Latin letters, digits and punctuation. It also holds narrow forms of [Katakana](../../language-terms/writing-systems-and-scripts/katakana.md), one of the [scripts](../../language-terms/writing-systems-and-scripts/script.md) of Japanese, and of [Hangul](../../language-terms/writing-systems-and-scripts/hangul.md), the Korean script.<sup>6</sup> All these forms exist mainly so that older text could be moved into Unicode and back without losing anything.<sup>7</sup>

Full-width is about the width of a character, and not about counting. ０ and 0 each count as one [grapheme cluster](grapheme-cluster.md), roughly what a reader counts as one character.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), full-width is part of content, the text that people type in your product, and is related to the [component](../../design-terms/component.md) for a text field and to the [input method editor](../internationalization-and-localization/input-method-editor.md) (IME), the software that people use to type languages such as Chinese and Japanese. It matters because a person can type the right number, and a form can refuse it because the digits are wide. So your team has to decide which digits and signs each field accepts, and which ones it saves. Then people can type a number in the way their keyboard gives it.

Say your product opens in Japan, and somebody fills in an address. They type their postcode, 100-0001, with an IME that gives wide digits: １００－０００１. The field allows only the ordinary digits 0 to 9 and a hyphen. In our test, Chrome 159 and Firefox 162 both refused this postcode (December 2026).<sup>8</sup> The person sees the right number, and may not know which width they typed.<sup>9</sup>

So the designer writes this in the specification of the text field:

| Field | What people can type | What is saved |
| --- | --- | --- |
| Japanese postcode | Wide or ordinary digits, with or without a hyphen | Seven ordinary digits: 1000001 |
| Phone number | Wide or ordinary digits, spaces, brackets, hyphens and + | Ordinary digits, and the + when there is one, without a (0) after the country code, unless the 0 belongs to the number, as in Italy |
| Name, address or message | Any character | The text as the person typed it |

A developer then builds this into the component, and every form that uses it accepts both:

1. **Let the field take every digit.** A rule in the browser comes too early. With `pattern`, which says what a field accepts, a browser can refuse wide digits before the component has changed them. A number field (`type="number"`) can lose digits: in our test, ０９０ became 90 in Firefox, and ٠١٢ disappeared in Chrome. A `maxlength` of 7 cut off the last digit of １００－０００１.<sup>10</sup> The setting `inputmode="numeric"` refuses nothing. It asks a phone for a keyboard with the digits 0 to 9, and other keys can be missing.<sup>11</sup> So use it for a Japanese postcode, and not for a postcode with letters. For a phone number, `type="tel"` asks for the keys of a telephone, and refuses nothing either.<sup>10</sup>
2. **Turn wide digits and letters into ordinary ones,**<sup>12</sup> when the person sends the form. This works for postcodes and phone numbers of every country. Do not do it only when the person leaves the field: the Enter key sends the form while the person is still in it.<sup>10</sup> Leave names, addresses and messages as they are.
3. **Remove the signs between the digits,** in the way that the country needs. For a Japanese postcode, remove everything that is not a digit. For Canada, keep the letters.<sup>13</sup>
4. **Check the number, and only now.** A Japanese postcode has seven digits. If it does not, the form says so.
5. **Save it as text, and not as a number,** because a number loses a 0 at the start.

On screen, the wide hyphen － and ー look almost the same. The second is a Japanese symbol for a long vowel, and people can type it in place of a hyphen. The usual way to turn wide characters into ordinary ones is NFKC, one of the forms of [normalization](normalization.md). It changes the hyphen and not the long vowel,<sup>8</sup> so step 3 has to remove that sign too. For phone numbers, a developer can use libphonenumber, a free tool by Google that knows both signs.<sup>14</sup>

To test the field, copy each of these into it, and send the form once with the Enter key and once with a click on the send button, in Chrome and in Firefox:<sup>10</sup>

| Copy this | What has to happen |
| --- | --- |
| １００－０００１ | 1000001 is saved |
| ０６０ー０００１ | 0600001 is saved |
| 100-0001 | 1000001 is saved |
| １００－０００ | The form says that the postcode does not have seven digits |

This shows whether the steps work for a Japanese postcode, and not for another country. Then somebody types one with a real Japanese input method, on a computer and on a phone.

Wide digits are not the only other digits. Somebody in Egypt can type ٠١٢, somebody who writes Marathi, in the [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) script, ०१२, and somebody who writes [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) ๐๑๒.<sup>15</sup> NFKC does not change these digits, and code that removes everything except 0 to 9 deletes them all.<sup>16</sup> So for a product in these languages, the developer turns them into the digits 0 to 9 in step 2 too. The page on [digits](../../language-terms/writing-systems-and-scripts/digit.md#in-your-tools-and-code) has the code. For web pages, libphonenumber does this for the digits used with Arabic and Persian, and not for ०१२ or ๐๑๒.<sup>14</sup> To test it, a developer writes one phone number that starts with 0 in each kind of digit, for you to copy. The same number has to be saved each time.

### Common mistake

Typing full-width letters because they look wide. If a writer types ＳＡＬＥ in a heading, a search for SALE can miss it, because the stored characters are different. Type ordinary letters. If an English heading only has to be wider, use a wide style of your font, if it has one, or a little [letter spacing](../../design-terms/typography/letter-spacing.md).

### In practice

* **For letters that fill the squares of Chinese or Japanese text, use [CSS](../css.md),** the code that styles web pages. A developer writes `font-variant-east-asian: full-width`, and the text stays made of ordinary characters. The font has to have wide shapes, in the [OpenType feature](../fonts/opentype-features.md) called `fwid`.<sup>17</sup> In our test it worked with Hiragino Sans and [Noto Sans JP](../fonts/noto-fonts.md), two fonts for Japanese. With Inter nothing changed, and no error appeared, also when Noto Sans JP came second in the list of fonts, because Inter has these letters.<sup>18</sup> So put the Japanese or Chinese font first for this text, or keep the ordinary width. The copies that Google Fonts sends do not have this feature,<sup>19</sup> so load the whole font file. To test it, type ABC above 漢字漢 on the finished page: both have to be equally wide. Then copy the letters into a plain text: they have to be ordinary there.
* **Search with a copy of the text.** A developer copies the typed text and the stored text, turns both copies into NFKC, and compares them. Then a search for "A" finds Ａ, and a search for カナ finds the narrow ｶﾅ. A draft by W3C, the group that writes web standards, asks a search to ignore these differences.<sup>20</sup> Save the name or message itself as the person typed it, because NFKC also turns the Chinese comma ， into an ordinary comma (,). To test the search, a developer adds カナ and ｶﾅ to a test list. Each of the two has to find both.
* **Ask people who read the [language](../../language-terms/linguistics/language.md) which width they expect** for digits and punctuation in your own texts, and write the answer in your content guidelines. That can be the person who translates your product. Ask again for each language: an answer for Japanese is not an answer for Chinese or Korean.

***

## References

**Parent:** [Character](character.md)

**Also called:**

* Fullwidth: the spelling in the [Unicode glossary](https://www.unicode.org/glossary/#fullwidth)
* Zenkaku: the Japanese word, in the same [glossary](https://www.unicode.org/glossary/#fullwidth)

### Related terms and mentions

<details>

<summary>To accept a number that people type: why does a form refuse the right digits? (7)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used to write Arabic, Persian, Urdu and other languages. It has two sets of digits, one for Arabic and one for Persian and Urdu, so test a number field with both
* [Component](../../design-terms/component.md): a reusable piece of an interface. If the text field turns wide digits into ordinary ones before it checks them, each form that uses it does not have to solve this again
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there what each kind of field accepts and saves, so that a postcode is saved in one way in every product
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. It has digits of its own, and a common tool for phone numbers on web pages does not change them, so a developer has to add that step
* [Digit](../../language-terms/writing-systems-and-scripts/digit.md): a symbol for a whole number from zero to nine. Wide digits are only one of the sets that people can type, so look at the others too
* [Input method editor (IME)](../internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean. The digits it gives can be wide, so test phone and card number fields with one
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. It has digits of its own beside the ordinary ones, so a field that keeps only 0 to 9 can delete a whole number

</details>

<details>

<summary>To search or compare text: why does Ａ not match A? (5)</summary>

* [Code point](code-point.md): the number Unicode gives a character. Ａ is `U+FF21` and "A" is `U+0041`, so software sees two different characters
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. A wide letter and an ordinary one both count as one, so the width does not change a limit
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): one of the scripts of Japanese. Older systems can hold it in a narrow form, so a search for カナ misses ｶﾅ until both are normalized
* [Normalization](normalization.md): rewriting text into one consistent form. NFKC, one of the forms, turns wide letters into ordinary ones, so use it to compare text in a search, and keep what the person typed
* [Unicode](unicode.md): the standard that gives every character a number. It has these wide letters mainly so that older text can be converted, so do not type them only for their look

</details>

<details>

<summary>To make letters wide in a design: which part has to do it? (6)</summary>

* [CSS](../css.md): the code that styles web pages. Its setting `font-variant-east-asian: full-width` changes the look, and the text stays ordinary, so people can still search for it
* [Font](../fonts/font.md): a file with the shapes of text. The first font in the list that has a letter draws it, so a font with wide shapes in second place changes nothing
* [Letter spacing](../../design-terms/typography/letter-spacing.md): the space between the characters in a text. It makes an English heading wider and leaves the letters as they are, so it does not need a font with wide shapes
* [Noto fonts](../fonts/noto-fonts.md): a free collection of fonts for many scripts. Its Japanese font has wide shapes for Latin letters, and has to come first in the list to show them
* [OpenType](../fonts/opentype.md): a font file format. A font in this format can hold a wide and a narrow shape for one character. Without the wide one, the text keeps its normal width and no error appears
* [OpenType features](../fonts/opentype-features.md): named groups of instructions in a font. `fwid` asks for wide shapes and `hwid` for narrow ones, so give a developer these names

</details>

<details>

<summary>To set Chinese, Japanese or Korean text: what has to line up? (6)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Their characters usually fill a square, so decide once which width Latin letters and numbers have beside them
* [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md): the Korean script. Unicode has narrow forms of its letters for older text, so a letter from an old file can be a different character from the one that people type now
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Ask its readers where they expect wide or narrow digits, because the habits are not the same everywhere
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write English and many other languages. In Japanese text its letters usually keep their ordinary widths, so do not expect them to fill the squares
* [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md): a symbol such as a comma. The Chinese comma ， fills a whole square, so an ordinary comma (,) in its place breaks the line of squares
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Latin letters can be wide and Hangul letters can be narrow, so look at the width and not only at the script

</details>

<details>

<summary>Backlinks: 8 pages that link to Full-width</summary>

**Text encoding & character terms (2):** [Normalization](normalization.md) · [Segmentation](segmentation.md)

**Writing systems & script terms (4):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Digit](../../language-terms/writing-systems-and-scripts/digit.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md)

**Typography (1):** [Figure styles](../../design-terms/typography/figure-styles.md)

**Internationalization & localization terms (1):** [Input method editor (IME)](../internationalization-and-localization/input-method-editor.md)

</details>

### Further learning

* Code & specs: [font-variant-east-asian (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-east-asian)
* Foundations: [Halfwidth and Fullwidth Forms, U+FF00-FFEF (Unicode chart)](https://www.unicode.org/charts/PDF/UFF00.pdf)

## Cited sources

1. "Characters of East Asian character sets whose glyph image extends across the entire character display cell" ... "Characters of East Asian character sets whose glyph image occupies half of the character display cell" - Unicode Glossary: Fullwidth and Halfwidth [https://www.unicode.org/glossary/#fullwidth](https://www.unicode.org/glossary/#fullwidth)
2. "In principle, the characters, including Han characters (Hanzi) and punctuation, used in Chinese composition are squares with the ratio of 1:1, and are seamlessly arranged with one another" - Requirements for Chinese Text Layout, W3C [https://www.w3.org/TR/clreq/](https://www.w3.org/TR/clreq/)
3. "In principle, all character frames of ideographic (cl-19), hiragana (cl-15) and katakana (cl-16) characters used in Japanese composition are designed in a square box, and these characters are composed without intervening spacing" - Requirements for Japanese Text Layout, W3C [https://www.w3.org/TR/jlreq/](https://www.w3.org/TR/jlreq/)
4. "By convention, 1/2 Em wide characters of East Asian legacy encodings are called "halfwidth" (or hankaku characters in Japanese); the others are called correspondingly "fullwidth" (or zenkaku) characters" - Unicode Standard Annex #11: East Asian Width [https://www.unicode.org/reports/tr11/](https://www.unicode.org/reports/tr11/)
5. "In horizontal writing mode the basic approach is to use proportional Western fonts" - Requirements for Japanese Text Layout, W3C, section 3.2.2 [https://www.w3.org/TR/jlreq/](https://www.w3.org/TR/jlreq/)
6. "The characters in this block consist of fullwidth forms of the ASCII block (except SPACE), certain characters of the Latin-1 Supplement, and some currency symbols. In addition, this block contains halfwidth forms of the Katakana and Hangul Compatibility Jamo characters" - The Unicode Standard, Core Specification, Chapter 18, section 18.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
7. "To achieve round-trip conversion compatibility with such mixed-width encoding systems, it is necessary to encode both fullwidth and halfwidth forms of certain characters" - The Unicode Standard, Core Specification, Chapter 18, section 18.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
8. Our own test, December 2026, in Chrome 159 and Firefox 162. A field with `pattern="[0-9]{3}-?[0-9]{4}"` refuses １００－０００１ (with U+FF0D) and １００ー０００１ (with U+30FC). After `normalize("NFKC")` it accepts the first, and still refuses the second
9. "many input mechanisms, particularly in Asia, do not allow you to easily enter characters in the form used by IDNA2008. Even if they do allow the correct character form, the user might not know which form they are entering", about full-width and half-width characters in the names of websites - RFC 5895, Mapping Characters for Internationalized Domain Names in Applications (IDNA) 2008, IETF, section 2 [https://www.rfc-editor.org/rfc/rfc5895.txt](https://www.rfc-editor.org/rfc/rfc5895.txt)
10. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with a program that pressed the keys and clicked the button. With `pattern="[0-9]*"`, both browsers refused ０１２, ٠١٢ and ०१२ before the form was sent, also when the code changed the digits at that moment. In a number field, ０９０ gave 090 in Chrome and 90 in Firefox, and ٠١٢ gave an empty field in Chrome and 12 in Firefox. On 1 January 2027, the Enter key sent the form in both while the field was still the active one. With the five steps, all four rows of the table came out right in both. A field with `type="tel"` or `inputmode="numeric"` took ０１２, ٠١٢ and ०१२ in both. A `maxlength` of 7 let in １００－０００, without the last digit
11. "Numeric input keyboard, but only requires the digits 0–9. Devices may or may not show a minus key", and for telephone numbers "should typically use `<input type="tel">` instead" - inputmode, MDN [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global\_attributes/inputmode](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode)
12. "as an example, "０" (FULLWIDTH DIGIT ZERO, U+FF10) would be mapped to "0" (DIGIT ZERO U+0030)" - RFC 8264, PRECIS Framework: Preparation, Enforcement, and Comparison of Internationalized Strings in Application Protocols, IETF, section 5.2.1 [https://www.rfc-editor.org/rfc/rfc8264.txt](https://www.rfc-editor.org/rfc/rfc8264.txt)
13. The pattern for Canada starts with a letter: `[ABCEGHJKLMNPRSTVXY]\d` - the address data of libaddressinput, Google [https://chromium-i18n.appspot.com/ssl-address/data/CA](https://chromium-i18n.appspot.com/ssl-address/data/CA). The one for Japan is `\d{3}-?\d{4}` [https://chromium-i18n.appspot.com/ssl-address/data/JP](https://chromium-i18n.appspot.com/ssl-address/data/JP)
14. "Wide-ascii digits are converted to normal ASCII (European) digits". Its list of signs that can stand in a number, `VALID_PUNCTUATION`, has U+30FC and U+FF0D, and `PLUS_CHARS` has the wide plus, U+FF0B - PhoneNumberUtil, libphonenumber, Google [https://github.com/google/libphonenumber/blob/master/java/libphonenumber/src/com/google/i18n/phonenumbers/PhoneNumberUtil.java](https://github.com/google/libphonenumber/blob/master/java/libphonenumber/src/com/google/i18n/phonenumbers/PhoneNumberUtil.java). The version for web pages has a list of its own, `DIGIT_MAPPINGS`, with the wide digits, U+0660 to U+0669 and U+06F0 to U+06F9, and no Devanagari or Thai digits [https://github.com/google/libphonenumber/blob/master/javascript/i18n/phonenumbers/phonenumberutil.js](https://github.com/google/libphonenumber/blob/master/javascript/i18n/phonenumbers/phonenumberutil.js). On the 0 of a phone number: "In Italy, since 1998, the prefix was "fixed" to the phone numbers" - Falsehoods Programmers Believe About Phone Numbers, libphonenumber, Google [https://github.com/google/libphonenumber/blob/master/FALSEHOODS.md](https://github.com/google/libphonenumber/blob/master/FALSEHOODS.md)
15. The usual digits are "arab" for Arabic in Egypt [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ar\_EG.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/ar_EG.xml) and "deva" for Marathi [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/mr.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/mr.xml) - Unicode CLDR, release 49.1, `defaultNumberingSystem`. For Thai, the ordinary digits are usual, and "thai" is listed as `native`
16. Our own test, December 2026, in Chrome 159 and Firefox 162: `normalize("NFKC")` leaves ٠١٢, ०१२ and ๐๑๒ as they are, `replace(/\D/g, "")` gives an empty text for all three, and a field with `pattern="[0-9]*"` refuses them
17. "Replaces glyphs set on other widths with glyphs set on full (usually em) widths" - OpenType specification, registered features, `fwid`, Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_fj](https://learn.microsoft.com/en-us/typography/opentype/spec/features_fj)
18. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the text `A0,` at 100 pixels grew to 300 pixels with Hiragino Sans, Hiragino Mincho ProN and Noto Sans JP, and kept its width with Arial, Inter and Noto Sans. The letters ABC were 300 pixels wide with "Noto Sans JP" first in the list, as wide as 漢字漢, and 207.5 with "Inter" first
19. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: ABC at 40px was 120px wide with the whole file of Noto Sans JP, and 76px with the slices from Google Fonts and from Fontsource, which do not hold `fwid`
20. "Differences between full-width and half-width character forms SHOULD be ignored during searching unless the user specifies otherwise" - String Searching, W3C Group Note Draft, 20 November 2026 [https://www.w3.org/TR/string-search/](https://www.w3.org/TR/string-search/)
