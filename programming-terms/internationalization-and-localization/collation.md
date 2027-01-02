---
term: Collation
slug: collation
aliases: [sort order, Unicode Collation Algorithm, UCA]
keywords:
  - sort order
  - Unicode Collation Algorithm
  - UCA
tags: [i18n-engineering]
level: intermediate
depth: deep
summary: Collation is the set of rules that software follows to put text in order, for example when it sorts a list of names.
related: [locale, icu, cldr, localization, internationalization]
child_of: internationalization
status: voice-passed
updated: 2027-01-02
contributors: [sam-gordashko]
further_reading:
  - title: "Intl.Collator (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator
    type: code
  - title: "UTS #10: Unicode Collation Algorithm"
    url: https://www.unicode.org/reports/tr10/
    type: authority
license: CC-BY-4.0
---

# Collation

## Definition

Collation is the set of rules that software follows to put text in order, for example when it sorts a list of names.<sup>1</sup>

For example, here are six names, in the order of three languages:

| Language | The order |
| --- | --- |
| Swedish | Anna, Olle, Zlatan, Åsa, Ärla, Örjan |
| Danish | Anna, Olle, Zlatan, Ärla, Örjan, Åsa |
| German | Anna, Ärla, Åsa, Olle, Örjan, Zlatan |

In Swedish, å, ä and ö are letters of their own, and they come after "z".<sup>2</sup> In German, ä is usually sorted with "a".<sup>3</sup> English gives the same order here.<sup>4</sup> Each list is right for the people who read that [language](../../language-terms/linguistics/language.md).

Other things change the order too:

| What changes it | Example |
| --- | --- |
| What the list is for | In a German phone book, Öl ("oil") comes before Ofen ("oven"). In a dictionary, it comes after<sup>5</sup> |
| Which set of rules somebody chooses | Spanish has an optional set, called traditional, that puts words with "ch" after all the others with "c"<sup>6</sup> |
| Sound or shape | [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) can be sorted by how they are said, or by how they are drawn<sup>7</sup> |
| Which part of a name counts | People in Thailand and Iceland expect a list by given name, and not by family name<sup>8</sup> |

An index down the side of a long list lets people jump to a part of it. It depends on the language too:

<figure><img src="../../.gitbook/assets/collation-two-lists.png" alt="Two lists of contacts. In the Swedish one, the headings are A, O, Z, Å, Ä and Ö, and the letters down the side go from A to Z, followed by Å, Ä and Ö. A last group, marked with three dots, has the name Иван. In the Japanese one, the headings are あ, さ, た and や, and the side has ten symbols. Each Japanese name has small symbols beside it. A last group, No reading yet, has one name without them."><figcaption><p>A drawing of two lists of contacts. The small symbols beside a Japanese name are its reading: they write down how the name is said. Two groups at the end are for names that fit nowhere else.</p></figcaption></figure>

| Language | What stands down the side |
| --- | --- |
| English, German | A to Z |
| Swedish | A to Z, then Å, Ä, Ö |
| Danish | A to Z, then Æ, Ø, Å |
| Turkish | A to Z, with Ç, İ, Ö, Ş and Ü between them |
| Arabic | 28 letters: ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي |
| Japanese | Ten symbols: あ か さ た な は ま や ら わ. Each one stands for a group of sounds, so しょうじ (Shōji) is under さ |
| Chinese | A to Z, when the list is sorted by sound. The number of strokes, when it is sorted by shape<sup>9</sup> |

The order and the index of each language are in [CLDR](cldr.md), a shared collection of data about languages.<sup>10</sup>

Collation is one of the things [internationalization (i18n)](internationalization.md) has to plan for.<sup>11</sup> That is the design and development work that makes a product able to be adapted to other languages and places.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), collation is part of the [components](../../design-terms/component.md) that show a list, such as a table or a list of contacts, and is related to the [locale](locale.md), the code that says whose habits the product follows. It matters because people look for a name where their language puts it. When it is not there, they think that it is missing.<sup>12</sup> So your team has to decide whose order each sorted list follows, and where names in another [script](../../language-terms/writing-systems-and-scripts/script.md) go. A script is a set of symbols used to write one or more languages. Then people find a name where they look for it.

Say your product has a list of contacts in English, with a button "A to Z". It adds Swedish and Japanese. The team takes these steps:

1. **Follow the person who reads the list,** and not the names, and not always the language of the product. The page about locale helps you choose where the product learns their language, such as from their choice in your product, and without one, from the phone or browser. Say your product is only in German, and a customer has a browser in Danish. Then the list is in Danish order, with Åse at the end.<sup>13</sup> German with the region Denmark still puts Åse under A. For such readers, offer the order as a setting, as a Mac does for Japanese.<sup>14</sup> The designer writes this in the specification of the list, the page that says how it looks and behaves. The developer gives the whole locale to the code that sorts and to the index. The region can matter: French in Canada has another order for accents than French in France.
2. **Add a field for the reading of a Japanese name,** which is how the name is said, written in [hiragana](../../language-terms/writing-systems-and-scripts/hiragana.md) or [katakana](../../language-terms/writing-systems-and-scripts/katakana.md), two scripts of Japanese. The usual characters (kanji) do not show it: the family name 東海林 can be Tōkairin or Shōji. W3C, the group that writes web standards, says that a form needs this field for sorting.<sup>15</sup> The list uses the reading in every language, and not only in Japanese. If your form has two fields for a name, each one gets a reading. In a sign-up form, people type their own. Somebody who adds another person may not know it, so the field can stay empty. Japanese names without a reading, also the ones that you already have, stand in a group "No reading yet" at the end. Whoever knows the person can fill it in later. Do not let software guess ([phoneme](../../language-terms/linguistics/phoneme.md)).
3. **Draw the index for each language,** from the table above. In Arabic, it stands on the other side, because the layout is mirrored ([text direction](../../language-terms/writing-systems-and-scripts/text-direction.md)). The developer can build it with [ICU](icu.md), ready-made code. Without ICU, a simple rule works for the languages in the table, but not for Chinese: a name goes under the last heading that does not come after it in the order of the language.<sup>16</sup> Names in another script are not part of this rule: see the next step. Some headings in CLDR do not fit the order. Slovak has one for Ď, and names with Ď stand among the names with D.<sup>17</sup> The page on [graphemes](../text-in-software/grapheme.md) shows which ones to leave out, and how to check the headings with a reader.
4. **Decide where names in another script go.** The rules have an order for them: in Swedish, the Russian name Иван (Ivan) comes after Ö, and in Arabic, Anna comes after the Arabic names.<sup>18</sup> They have no place in the index. If many of your contacts have names in one other script, add the index of that script. Otherwise, one group with the heading "…" is enough.
5. **Change the button.** In Swedish, the last letter is Ö, and many scripts have no "A". "A to Z" fits only some languages in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). Write what the list is sorted by, such as "Name".
6. **Test it.** The developer adds these names, with the reading for the Japanese ones: Zlatan, 東海林 (しょうじ), Örjan, 佐藤 (さとう), de Vries, Åsa, Иван, Anna, 青木 (あおき), Ärla. The browser stays in English. The designer chooses each language in the product, and compares the index with the table above, and the names with this one:

   | Language | The order<sup>18</sup> |
   | --- | --- |
   | Swedish | Anna, de Vries, Zlatan, Åsa, Ärla, Örjan, Иван, 青木, 佐藤, 東海林 |
   | Japanese | Anna, Ärla, Åsa, de Vries, Örjan, Zlatan, 青木, 佐藤, 東海林, Иван |

   Then test three more things:

   * **The person who reads.** Nobody has chosen a language in your product. In Chrome, open Settings, Languages, add Danish and move it to the top. Then open your product in a new private window, without signing in, because it may remember an earlier choice. Åsa is now the last of the names in Latin letters, in whatever language the page is.
   * **The region,** if you have French. Add côté, coté, côte and cote. For Canada (`fr-CA`), the order is cote, côte, coté, côté. For France (`fr-FR`), it is cote, coté, côte, côté.
   * **A missing reading.** Add 林 with no reading. In Japanese, it stands at the end, under "No reading yet".

   The developer finds the cause of a difference, usually one of these:

   * Åsa is near Anna in the Swedish list: the code that sorts did not get the language.
   * De Vries is after Zlatan: the list is sorted by the numbers that the computer stores for each [character](../text-in-software/character.md), and no language does that.<sup>19</sup>
   * 佐藤 is before 青木: the list is sorted by the usual characters, and not by the reading.

   Turkish sorts these ten names as English does, so add Ceren and Çağla: in Turkish, Ceren comes first. Then somebody who reads the language looks for ten names from your real list.

### Common mistake

**Sorting without naming the language.** Then the browser uses its own language, also when the person chose another one in your product. In our test, a page marked as Swedish still had Åsa beside Anna, because the browser was in English.<sup>20</sup> In a Swedish browser, the same list looks right, so your Swedish tester may not see the mistake. The developer names the locale each time. The browser also uses its own language, with no error, when it has no rules for the one you name, as Chrome 159 has none for Icelandic. So the developer asks it with `Intl.Collator.supportedLocalesOf`, and sorts with ICU when the answer is empty.<sup>21</sup> For some languages, such as Plains Cree, CLDR has no order either. Then somebody who reads the language says whether the general order is right.

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* Sort order: the name on [MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator), a reference site for web developers

### Related terms and mentions

<details>

<summary>To choose the order of a list: whose rules does it follow? (6)</summary>

* [Alphabet](../../language-terms/writing-systems-and-scripts/alphabet.md): a type of script with separate letters for consonants and vowels. Alphabetical order is only one way to sort, and two languages with the same alphabet can order it differently
* [CLDR](cldr.md): a shared collection of data about languages. It has the sorting rules for many of them. Read those before you trust what you remember: the standard rules for Spanish do not give "ch" a place of its own
* [ICU](icu.md): ready-made code that sorts by the rules in CLDR, and can make the letters down the side. A browser sorts with such rules too, but Chrome 159 and Firefox 162 did not offer these letters
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Swedish puts ä after "z" and German can put it with "a", so the same names can come in another order
* [Locale](locale.md): a code for a language, and often a place. The software uses it to choose the rules, so check that it gets the reader's locale and not the developer's. Give the region too: `fr-CA` sorts accents in another order than `fr`
* [Unicode Standard](../text-in-software/unicode-standard.md): the published specification of Unicode. The shared rules for sorting are not in it. A developer finds them in a separate one, Unicode Technical Standard #10

</details>

<details>

<summary>To sort names in several scripts: where does each one go? (7)</summary>

* [Autonym](../../language-terms/linguistics/autonym.md): the name people use for their own language. A language picker puts these names in many scripts into one list, and there is no simple rule for their order
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. To sort names by sound, software needs to know how each one is said, and a form can need a second field for that
* [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md): one of the scripts of Japanese. People can type the sound of a name with it, and the list is sorted by that
* [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md): another script of Japanese. A reading can be typed in it too, and in our test アオキ and あおき came next to each other in the list
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): a script used to write languages all over the world. A button that says "A to Z" does not tell people where names in other scripts are
* [Phoneme](../../language-terms/linguistics/phoneme.md): the smallest unit of sound that tells words apart. The same Japanese name can be said in two ways, so a name form needs a field for the sound
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Many have no A to Z, so decide where the names written in them go

</details>

<details>

<summary>To build the list: what happens when nobody chooses the rules? (6)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores, as a number. Code that sorts by those numbers puts "de Vries" after "Zlatan", which is not the order of any language
* [Component](../../design-terms/component.md): a reusable piece of an interface. In the specification of each one that sorts, such as a table, say whose order it follows, and if it sorts like a dictionary or like a phone book
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write the rule for sorted lists there, because somebody who does not see a name in its usual place may think that it is missing
* [Grapheme](../text-in-software/grapheme.md): the smallest unit of writing that a writing system treats as different from any other. The headings of a list go by it: Slovak has a heading CH after H, and code that takes the first character gives C
* [Normalization](../text-in-software/normalization.md): turning text that is stored in two ways into one form. A search that ignores accents is a separate step, and the rules of the language say whether "Asa" may find "Åsa"
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the way a script runs. When the page runs from right to left, the index moves to the other side, so place it by start and end

</details>

<details>

<summary>Backlinks: 12 pages that link to Collation</summary>

**Internationalization & localization terms (5):** [CLDR](cldr.md) · [ICU](icu.md) · [Internationalization (i18n)](internationalization.md) · [Locale](locale.md) · [Localization (l10n)](localization.md)

**Language & linguistic terms (3):** [Autonym](../../language-terms/linguistics/autonym.md) · [Language](../../language-terms/linguistics/language.md) · [Phoneme](../../language-terms/linguistics/phoneme.md)

**Text encoding & character terms (4):** [Grapheme](../text-in-software/grapheme.md) · [Normalization](../text-in-software/normalization.md) · [Unicode](../text-in-software/unicode.md) · [Unicode Standard](../text-in-software/unicode-standard.md)

</details>

### Further learning

* Code & specs: [Intl.Collator (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator)
* Foundations: [UTS #10: Unicode Collation Algorithm](https://www.unicode.org/reports/tr10/)

## Cited sources

1. "Collation is the general term for the process and function of determining the sorting order of strings of characters" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
2. The `standard` collation for Swedish puts å, ä and ö after z, in this order - CLDR 49.1, common/collation/sv.xml [https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/sv.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/sv.xml). "Swedish treats ä as an individual letter, sorting it after z in the alphabet" - Unicode Technical Standard #10, version 18.0.0, section 1 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
3. "German, however, sorts it either like ae or like other accented forms of a" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
4. Our test, December 2026, in Chrome 159 and Firefox 162 on a Mac, with `Intl.Collator` for `sv`, `da`, `de` and `en`. Both gave the same orders
5. "even within the same language, dictionaries may sort differently than phonebooks or book indices" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html). Our test, December 2026: `de` gave Ofen, Öl, and `de-u-co-phonebk` gave Öl, Ofen, in Chrome 159 and Firefox 162
6. The `traditional` collation for Spanish has the rule `&C<ch<<<Ch<<<CH`, and the `standard` one does not - CLDR 49.1, common/collation/es.xml [https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/es.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/es.xml)
7. "For non-alphabetic scripts such as East Asian ideographs, collation can be either phonetic or based on the appearance of the character" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
8. "Thai and Icelandic people expect lists to be sorted by given name instead" - Personal names around the world, W3C Internationalization [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
9. The "index" characters in the files `en.xml`, `de.xml`, `sv.xml`, `da.xml`, `tr.xml`, `ar.xml` and `ja.xml` - CLDR 49.1, common/main [https://github.com/unicode-org/cldr/tree/release-49-1/common/main](https://github.com/unicode-org/cldr/tree/release-49-1/common/main). For Chinese: "For pinyin the second character is A-Z" and "for stroke order, the label string is the stroke count" - Unicode Technical Standard #35, version 49, Part 5: Collation, CJK Index Markers [https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html)
10. "All CLDR collations are based on the [UCA] default order, with common modifications applied in the CLDR root collation, and further tailored for language and style as needed" - Unicode Technical Standard #35, version 49, Part 5: Collation [https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html)
11. "Examples include date and time formats, local calendars, number formats and numeral systems, sorting and presentation of lists" - Localization vs. Internationalization, W3C Internationalization [https://www.w3.org/International/questions/qa-i18n](https://www.w3.org/International/questions/qa-i18n)
12. "A user will look for "Søren" between "Sorem" and "Soret", not see it in the selection, and assume the string is missing" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
13. "the customer names need to show up in the order that meets this employee's expectations—that is, in a Swedish order—even though there will be many different accented characters that do not normally appear in Swedish text" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1 Introduction [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html). "the sort order SHOULD be tailored according to the most appropriate locale for the specific user in that application; thus the presentation order may differ from user to user" - Internationalization Best Practices for Spec Developers, W3C [https://www.w3.org/TR/international-specs/](https://www.w3.org/TR/international-specs/). Our test, December 2026, in Chrome 159 and Firefox 162: `da` put Åse after Zoran, Ærø and Øystein. `de` and `de-DK` put Åse beside Anna. `fr` gave cote, coté, côte, côté, and `fr-CA` gave cote, côte, coté, côté
14. "Click the "List sort order" pop-up menu, then choose a sort order" - Choose a sort order for lists in Japanese on Mac, Apple Support, read 30 December 2026 [https://support.apple.com/guide/japanese-input-method/choose-a-sort-order-for-lists-in-japanese-jpim60d0de04/mac](https://support.apple.com/guide/japanese-input-method/choose-a-sort-order-for-lists-in-japanese-jpim60d0de04/mac)
15. "for sorting Japanese names you will need an additional field for them to type how their name is pronounced, since you can't always tell how to pronounce it from the ideographic characters" and "Japanese people will commonly provide a phonetic version of their name" - Personal names around the world, W3C Internationalization [https://www.w3.org/International/questions/qa-personal-names](https://www.w3.org/International/questions/qa-personal-names)
16. "AlphabeticIndex supports the creation of a UI index appropriate for a given language" - Class AlphabeticIndex, ICU4J 79 [https://unicode-org.github.io/icu-docs/apidoc/released/icu4j/com/ibm/icu/text/AlphabeticIndex.html](https://unicode-org.github.io/icu-docs/apidoc/released/icu4j/com/ibm/icu/text/AlphabeticIndex.html). In our test, December 2026, Chrome 159 and Firefox 162 had no such part for websites. The simple rule, tested in January 2027 in both browsers with `Intl.Collator` and `sensitivity: "base"`, put 46 names in Swedish, Danish, English, German, Turkish, Arabic and Japanese under the right heading, the Japanese ones by their reading. Names in another script have to be taken out first. The ICU page says about a second alphabet: "it is a good idea to call addLabels(ULocale.English)", when many names have Latin letters
17. The "index" characters for Slovak have Ď, Ľ and Ť - CLDR 49.1, common/main/sk.xml [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/sk.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/sk.xml). The `standard` collation for Slovak has no rule for them - CLDR 49.1, common/collation/sk.xml [https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/sk.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/sk.xml). Our test, January 2027, in Chrome 159 and Firefox 162, with `Intl.Collator` for `sk`: Dudáš, Ďuriš, Dvorák; Ľubomír, Lukáč; Ťažký, Tibor, Tomáš
18. Our tests, December 2026 and January 2027, in Chrome 159 and Firefox 162, with `Intl.Collator` for `sv`, `ja`, `tr`, `en` and `ar`. The Japanese names were sorted by their reading. `tr` put Ceren before Çağla, and `en` put Çağla first. In a browser set to Danish, `Intl.Collator(navigator.language)` put Åsa after Örjan. `Intl.Collator()`, with no language named, kept the English order. For `ar`, names in Arabic came before Anna, as the rules say: "reorder Arab" - CLDR 49.1, common/collation/ar.xml [https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/ar.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/collation/ar.xml). For the groups at the side: "There are special buckets for before the first character, between buckets of different scripts, and after the last bucket" - Unicode Technical Standard #35, version 49, Part 5: Collation, Index Characters [https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html](https://www.unicode.org/reports/tr35/tr35-79/tr35-collation.html)
19. "it is not even possible to arrange the encoding for characters so that simple binary string comparison produces the desired collation order for any particular language" - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0, section 1.1.1 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html)
20. "The runtime's default locale is used when undefined is passed" - Intl.Collator() constructor, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator/Collator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator/Collator). Our test, December 2026, in Chrome 159 and Firefox 162, both set to English: a page with `lang="sv"`, sorted with `localeCompare` and no language
21. "returns an array containing those of the provided locales that are supported in collation without having to fall back to the runtime's default locale" - Intl.Collator.supportedLocalesOf(), MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator/supportedLocalesOf](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator/supportedLocalesOf). Our test, December 2026: the answer was empty in Chrome 159 for Icelandic, Azerbaijani, Welsh and Georgian, among others, and Chrome sorted Icelandic names as in English. Firefox 162 had rules for these four
