---
term: Normalization
slug: normalization
aliases:
  - Unicode normalization
  - NFC
  - NFD
keywords:
  - Unicode normalization
  - NFC
  - NFD
level: advanced
depth: deep
summary: >-
  Normalization rewrites text into one consistent form, so that the same text,
  stored in two different ways, matches when software compares it.
related:
  - precomposed-character
  - combining-mark
  - grapheme-cluster
  - unicode
child_of: unicode
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: String.prototype.normalize() (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/normalize
    type: code
  - title: 'UAX #15: Unicode Normalization Forms'
    url: https://unicode.org/reports/tr15/
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Normalization

## Definition

Normalization rewrites text into one consistent form, so that the same text, stored in two different ways, matches when software compares it.<sup>1</sup>

For example, the é in the name José can be stored in two ways that look the same: as one [character](character.md) with the [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) built in, or as the letter "e" followed by a separate accent character. Software that compares the stored characters one by one finds a difference. Normalization first rewrites both names in the same way, and then they match.

[Unicode](unicode.md), the standard that aims to give every character a number, defines four forms that text can be rewritten into:<sup>2</sup>

* **NFC** puts the pieces together where it can. The letter "e" and a separate accent become one [precomposed character](precomposed-character.md), é. This is the usual form for comparing names.<sup>3</sup>
* **NFD** takes the pieces apart. é becomes the letter "e" and a [combining mark](combining-mark.md), a character that attaches to a character before it.
* **NFKC** and **NFKD**, the compatibility forms, also replace some characters with plainer ones. A [full-width](full-width.md) Ａ becomes an ordinary "A", and ﬁ, two letters joined in one character (a [ligature](../fonts/ligature.md)), becomes "f" and "i". This can help a search, but the text no longer shows what the person typed,<sup>4</sup> so use these two only on a copy. For a number that people type, such as a postcode, the page on full-width characters says what to save.

All four also put [marks](../../language-terms/writing-systems-and-scripts/mark.md) in a fixed order. A letter can have one mark above it and one below it, and a person can type either one first. After normalization, both match.<sup>5</sup> This is not only about accents. The Korean syllable 한 can be stored as one character, or as its three letters,<sup>6</sup> and these two match as well.

Normalization does not make look-alikes match, such as the [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) "a" and the [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) а. It does not make a search for Zoe find Zoë, and it does not give text the right length for a character limit. The page on [code points](code-point.md) says what to do about look-alikes, and "[In practice](#in-practice)" about the other two.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), normalization is part of the code that compares text, and is related to accents and to the [components](../../design-terms/component.md) that look for names, such as a search, a filter or a sign-up form. It matters because two names can look the same to a person and be different for software, so somebody who is in a list is not found. So your team has to decide where names are compared, in the component or on a server, and to add normalization in that place. Then a person finds a name in whichever way it was stored.

Say your product shows a table of customers, with a filter above the table. Your team imports a list of customers from another company. In that list, the é of José is stored as two characters. Then somebody types José into the filter, with the é as one character. José is in the table, and the filter shows nothing.

If the filter component compares the names, a developer adds normalization to that component once, and every screen that uses the new version finds both kinds of José. Sometimes a server compares them, a computer that the component sends the typed text to. Then the developer adds normalization there, because a change to the component does not help. A designer can write in the specification of the filter: "Finds a name in both ways of storing its accents."

To test this, a developer adds three names to a test table: José, أحمد (Ahmad) and 김민지 (Kim Min-ji). Each one is there twice, once written in code as `"José".normalize("NFC")` and once as `"José".normalize("NFD")`. A designer then copies each name from this page into the filter, and has to see both of its rows. Then the developer puts the NFD form of each name into the filter from the code, and both rows have to appear again. In our test in Chrome 159 and Firefox 162 (January 2027), a plain comparison found one of the two each time. Code that normalized only the saved names found both the first time, and none the second time. Code that repaired only the é missed a row of أحمد and of 김민지. Code that normalized both texts always found both.

### Common mistake

Comparing or searching the text that people enter without normalizing first. A search can then miss a name that is there, or a sign-up form can accept the same username twice, and no error appears. The bug is invisible if you only test in unaccented English, and it can stay hidden until the same name arrives in both forms.

### In practice

* **For text that people write, compare normalized copies.** A developer makes the software rewrite a copy of each text into one form, such as NFC,<sup>7</sup> and compare the copies. The text that a customer wrote stays as it is,<sup>8</sup> because even NFC can change it: some variants of [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) are replaced by the usual ones.<sup>9</sup> The words of your own team, such as labels, are an exception: they can be saved in NFC, as the page on precomposed characters explains.
* **Compare names in the same way everywhere.** The screen, the server and the database, the place where a product keeps its saved data, all have to compare normalized copies. If one of them does not, it can say that two names are different when the others say that they match. So give this rule to everybody who builds one of these parts.
* **If a search misses a name, type the name with its accents.** If the search finds it now, the search does not ignore accents. If the search still misses a name that you can see in the list, the name may be stored in the other way, so ask a developer to look.
* **To let Zoe find Zoë, ask for a search that also ignores accents.** People sometimes leave accents out when they type.<sup>10</sup> The rules for this differ by [language](../../language-terms/linguistics/language.md), and come with its [collation](../internationalization-and-localization/collation.md), the rules for putting text in order. With English rules, Ostlund finds Östlund. With Swedish rules it does not, because ö is a letter of its own in Swedish. Start with the language that the person who searches has chosen in your product, and not the language of each name.<sup>11</sup> Do not remove every mark from the text: in Hindi, that also removes vowels, so हिन्दी ("Hindi") becomes हनद.<sup>12</sup> On the web, `Intl.Collator` can compare two whole names in this way, with the settings `usage: "search"` and `sensitivity: "base"`. To find a part of a name, a developer needs search software that knows these rules. To test the search, put Zoë and हिन्दी in the list. Zoe has to find Zoë, and हनद must not find हिन्दी.
* **Follow another rule for usernames and passwords.** A developer turns each one into NFC before it is saved or checked, as RFC 8265, the internet specification for them, asks.<sup>13</sup> In a product that people already use, the developer first tests this with old accounts, because an old password can stop working.<sup>14</sup>

You may think that normalized text also has the right length for a character limit. We tested this in Chrome 159 and Firefox 162 (December 2026) with कि, which is used to write Hindi.<sup>15</sup> A reader sees one unit. JavaScript counted two [code units](code-unit.md), small pieces of stored text, in both NFC and NFD:

```js
"कि".normalize("NFC").length // 2
"कि".normalize("NFD").length // 2
```

For a limit that people see, count [grapheme clusters](grapheme-cluster.md) instead, roughly what a reader counts as one character.

***

## References

**Parent:** [Unicode](unicode.md)

### Related terms and mentions

<details>

<summary>To find a name in a list: why do two that look the same not match? (7)</summary>

* [Character](character.md): the basic unit of text that software compares. é can be one or two of them, so software finds a difference that nobody can see
* [Combining mark](combining-mark.md): a character that attaches to a character before it, such as an accent. NFD, another of the four forms, keeps accents this way, so a list of names can hold both kinds, and software has to normalize them before it compares
* [Component](../../design-terms/component.md): a reusable piece of an interface. If it filters or searches a list, say in its specification that it compares normalized text, because a list that looks complete can hide a name
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there which components compare normalized text, so that a search and a filter find the same names
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Test a search with an accent stored in both ways, because typing a name twice on one keyboard does not show the problem
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. People can type a mark above and a mark below in either order. Both look the same, and normalization puts the marks in one order
* [Precomposed character](precomposed-character.md): one character that can also be stored as several, such as é. NFC, one of the four forms, usually chooses it, so ask that the sign-up page, the database and the search all compare names in NFC

</details>

<details>

<summary>To let a search ignore small differences: which ones can it leave out? (6)</summary>

* [Collation](../internationalization-and-localization/collation.md): the rules for putting text in order in a language. They also say which symbols a search may treat as the same, so start with the language of the person who searches
* [Full-width](full-width.md): the wide letters and digits used beside Chinese or Japanese text. NFKC, one of the four forms, turns Ａ into "A", so use it on a copy when you compare text, and keep what the person typed
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. All four forms replace some of its variant characters with the usual ones, so a search can find both, but a saved copy loses the form that the person chose
* [Language](../../language-terms/linguistics/language.md): what a community speaks, signs or writes. It decides whether a mark can be ignored: ö is a letter of its own in Swedish, and marks hold vowels in Hindi
* [Ligature](../fonts/ligature.md): one shape for two or more characters. Some are stored as one character, such as ﬁ. NFKC turns it into "fi", so that a search for "file" finds the word
* [Segmentation](segmentation.md): dividing text into words. It finds where a word ends, and normalization makes two ways of storing the word match, so a search can need both

</details>

<details>

<summary>To catch look-alikes: what does normalization not match? (3)</summary>

* [Code point](code-point.md): the number Unicode gives a character. Two look-alikes have two numbers, so name the right one by its number in your content guidelines
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): used to write Russian and many other languages. Its а looks like the Latin "a", and none of the four forms makes them match
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used to write English and many other languages. If one Cyrillic letter is in a name that is written in Latin letters, a search can miss the name, and normalization does not repair that

</details>

<details>

<summary>To set a character limit: does normalized text have the right length? (2)</summary>

* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. `length` in JavaScript counts these, so a limit that uses it can still count one visible character as two after NFC
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use normalization to compare two texts, and count these for a limit that people see

</details>

<details>

<summary>Backlinks: 18 pages that link to Normalization</summary>

**Text encoding & character terms (9):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Combining mark](combining-mark.md) · [Full-width](full-width.md) · [Grapheme cluster](grapheme-cluster.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Unicode Standard](unicode-standard.md)

**Writing systems & script terms (5):** [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Nukta](../../language-terms/writing-systems-and-scripts/nukta.md)

**Language & linguistic terms (1):** [Endangered language](../../language-terms/linguistics/endangered-language.md)

**Font terms (1):** [Ligature](../fonts/ligature.md)

**Internationalization & localization terms (1):** [Collation](../internationalization-and-localization/collation.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String.prototype.normalize() (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/normalize)
* Foundations: [UAX #15: Unicode Normalization Forms](https://unicode.org/reports/tr15/)

## Cited sources

1. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
2. "The four Unicode Normalization Forms are summarized in Table 1" - Unicode Standard Annex #15: Unicode Normalization Forms, section 1.2 [https://www.unicode.org/reports/tr15/#Norm\_Forms](https://www.unicode.org/reports/tr15/#Norm_Forms)
3. "All user-level comparison should behave as if it normalizes the input to NFC" - Unicode FAQ: Normalization [https://www.unicode.org/faq/normalization.html](https://www.unicode.org/faq/normalization.html)
4. "NFKC and NFKD, which remove compatibility distinctions. These two latter normalization forms, however, do lose information" - Unicode FAQ: Normalization [https://www.unicode.org/faq/normalization.html](https://www.unicode.org/faq/normalization.html)
5. "A key part of normalization is to provide a unique canonical order for visually nondistinct sequences of combining characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
6. "Hangul & conjoining jamo", in Figure 1, Examples of Canonical Equivalence - Unicode Standard Annex #15: Unicode Normalization Forms, section 1.1 [https://www.unicode.org/reports/tr15/#Canon\_Compat\_Equivalence](https://www.unicode.org/reports/tr15/#Canon_Compat_Equivalence)
7. "Most binary character matching that affects users should also behave as if it normalizes the input to NFC" - Unicode FAQ: Normalization [https://www.unicode.org/faq/normalization.html](https://www.unicode.org/faq/normalization.html)
8. "Implementations MUST NOT alter the normalization form of syntactic content (including user-supplied values) or localizable content being exchanged, read, parsed, or processed except when required to do so as a side-effect of text transformation such as transcoding the content to a Unicode character encoding, case folding, or other user-initiated change" - Character Model for the World Wide Web: String Matching, W3C First Public Working Draft, 16 July 2026 [https://www.w3.org/TR/charmod-norm/](https://www.w3.org/TR/charmod-norm/)
9. "CJK compatibility ideographs have canonical equivalence mappings to their corresponding CJK unified ideograph, which means that such distinctions are lost whenever Unicode normalization is applied" - The Unicode Standard, Version 18.0, Chapter 23, section 23.4 Variation Selectors [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/)
10. "Users will sometimes vary their input when dealing with letters that contain accents or diacritic marks when entering search terms" - String Searching, W3C Group Note Draft, 20 November 2026 [https://www.w3.org/TR/string-search/](https://www.w3.org/TR/string-search/)
11. "Swedish: z < ö", in Table 1, Example Differences - Unicode Technical Standard #10: Unicode Collation Algorithm, version 18.0.0 [https://www.unicode.org/reports/tr10/tr10-55.html](https://www.unicode.org/reports/tr10/tr10-55.html). Our own test, December 2026, in Chrome 159 and Firefox 162: `new Intl.Collator("en", {usage: "search", sensitivity: "base"}).compare("Ostlund", "Östlund")` gives 0, which means a match, and with `"sv"` it does not. Zoe and Zoë match with both. The same standard says whose rules to use when text is sorted: "Collation is not a property of strings"
12. Our own test, December 2026, in Chrome 159 and Firefox 162: `"हिन्दी".normalize("NFD").replace(/\p{M}/gu, "")` gives हनद
13. "Apply Unicode Normalization Form C (NFC) to all strings", and for passwords "Unicode Normalization Form C (NFC) MUST be applied to all strings" - RFC 8265, Internationalized Strings Representing Usernames and Passwords, IETF, sections 3.3.1 and 4.2.2 [https://www.rfc-editor.org/rfc/rfc8265.txt](https://www.rfc-editor.org/rfc/rfc8265.txt)
14. "some passwords that matched when SASLprep was used might no longer work when the rules in this specification are applied", about moving from an older rule - RFC 8265, IETF, section 6.2 [https://www.rfc-editor.org/rfc/rfc8265.txt](https://www.rfc-editor.org/rfc/rfc8265.txt)
15. "किसी को विच्छेद न करें", a Hindi text that starts with कि - Unicode CLDR, release 49.1, language data for Hindi [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/hi.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/hi.xml)
