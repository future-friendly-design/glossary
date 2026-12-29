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
updated: 2026-12-27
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

Normalization rewrites text into one consistent form, so that the same text, stored in two different ways, matches when software compares it.<sup>1</sup> It works for the ways of storing a text that [Unicode](unicode.md) treats as equal. It does not make look-alikes match, such as the Latin `a` and the Cyrillic `а`.

### Why it matters in design systems

In a [design system](../../design-terms/design-system.md), normalization matters for [components](../../design-terms/component.md) that depend on comparing text, such as a search, a filter or a sign-up form. It affects how they work, not how they look. It can decide whether the name that somebody types is found. Say a customer is in the table, and the filter above it does not find them. The name is José, and its `é` can be stored in two ways that look the same: as a single [character](character.md) with the [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) already built in, or as the plain letter `e` followed by a separate accent character. When a team imports a list of customers, some names can arrive stored in another way than the one people type, so the filter can miss them.

The repair belongs in the place that compares the names. That can be the filter component itself, or a server, the computer that the component sends the typed text to. A developer adds normalization there. When the component does the comparing, every screen that uses it then finds names stored in either way, once it has the new version. A designer can write in the component's specification that the filter and the search have to find both, and ask for a test with José stored in both ways.

Every component that compares text piece by piece has this problem. Normalization rewrites both texts into one form, and only then are they compared. Unicode defines four such forms in one of its annexes, UAX #15.<sup>2</sup> The usual one for comparing names is NFC,<sup>3</sup> and "In practice" says when to use another. NFC puts the pieces together: it usually composes sequences into [precomposed characters](precomposed-character.md), such as one `é`. NFD takes them apart, usually into a base plus [combining marks](combining-mark.md).

NFKC and NFKD, called the compatibility forms, do the same and are stronger. They also turn into ordinary characters some variants that NFC and NFD keep: a [full-width](full-width.md) letter into an ordinary one, or a [ligature](../fonts/ligature.md) that is stored as one character, `ﬁ`, into its separate letters. All four put combining marks into a fixed order when their order makes no visible difference, such as one [mark](../../language-terms/writing-systems-and-scripts/mark.md) above the base and one below, so the text matches whichever mark was typed first.<sup>4</sup>

### Example

This is not only about accents. The Korean syllable `한` can be stored as one character, or as its three letters.<sup>5</sup> In a plain comparison, a name stored in one way and the same name stored in the other match only after both are rewritten into the same form (NFC or NFD).

### Common mistake

Comparing or searching the text that people enter without normalizing first. A search can then miss a name that is there, or a sign-up form can accept the same username twice, and no error appears. The bug is invisible if you only test in unaccented English, and it can stay hidden until the same name arrives in both forms.

### In practice

* **For text that people write, compare normalized copies:** when software compares or searches, it rewrites both sides into one form, such as NFC,<sup>6</sup> and the text itself stays as the person wrote it. A W3C draft asks the same of software that reads documents and passes them on: do not change their form.<sup>7</sup> Even NFC can change what a person wrote: some variant forms of [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) are replaced by the ordinary form.<sup>8</sup> In JavaScript, the rewriting is done with `String.prototype.normalize()`. See [String.prototype.normalize() (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/normalize).
* **For usernames and passwords, use NFC itself:** RFC 8265, the internet specification for them, has software rewrite each one into NFC.<sup>9</sup> For usernames it asks for more, such as turning full-width characters into ordinary ones.<sup>10</sup>
* **For content your own team writes, save it in NFC wherever you can,** which the same W3C draft recommends.<sup>11</sup>
* **Compatibility forms (NFKC/NFKD) are stronger and lossy, which means that they lose information:** they can help a search find more, but they erase differences that can matter, so never save the result in place of the text.<sup>12</sup> They suit a search better than a check for whether two names are the same, because they treat `①` and `1` as equal.
* **Consistency across the stack, all the software that a product is built from:** the front end, back end, and database all have to compare two names as if both were normalized. If one of them does not, it can say that two names are different when the others say that they match.

You may think that normalized text also has the right length for a character limit. We tested this in Chrome 159 (December 2026) with `कि`, which is used to write Hindi<sup>13</sup> and which a reader sees as one unit, the letter क with a vowel mark, and JavaScript counted more than one [code unit](code-unit.md), a small piece of stored text, in both NFC and NFD. To try it, run one line at a time in a browser's console, where you can type code:

```js
"कि".normalize("NFC").length // 2
"कि".normalize("NFD").length // 2
```

For a limit that people see, count [grapheme clusters](grapheme-cluster.md) instead.

***

## References

**Parent:** [Unicode](unicode.md)

### Related terms and mentions

<details>

<summary>To find a name in a list: why do two that look the same not match? (7)</summary>

* [Character](character.md): the basic unit of text that software compares. `é` can be one or two of them, so software finds a difference that nobody can see
* [Combining mark](combining-mark.md): a character that attaches to a character before it, such as an accent. NFD, another of the four forms, keeps accents this way, so a list of names can hold both kinds, and software has to normalize them before it compares
* [Component](../../design-terms/component.md): a reusable piece of an interface. If it filters or searches a list, say in its specification that it compares normalized text, because a list that looks complete can hide a name
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there which components compare normalized text, so that a search and a filter find the same names
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Test a search with an accent stored in both ways, because typing a name twice on one keyboard does not show the problem
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. People can type a mark above and a mark below in either order. Both look the same, and normalization puts the marks in one order
* [Precomposed character](precomposed-character.md): one character that can also be stored as several, such as `é`. NFC, one of the four forms, usually chooses it, so ask that the sign-up page, the database and the search all compare names in NFC

</details>

<details>

<summary>To let a search ignore small differences: which ones can it leave out? (3)</summary>

* [Full-width](full-width.md): the wide letters and digits used beside Chinese or Japanese text. NFKC, a stronger form, turns `Ａ` into `A`, so use it to compare text, and keep what the person typed
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. All four forms turn some of its variant characters into the ordinary ones, so a search can find both, but a saved copy loses the form that the person chose
* [Ligature](../fonts/ligature.md): one shape for two or more characters. Some are stored as one character, such as `ﬁ`. NFKC turns it into `fi`, so that a search for "file" finds the word

</details>

<details>

<summary>To set a character limit: does normalized text have the right length? (2)</summary>

* [Code unit](code-unit.md): the smallest piece of storage an encoding uses. `length` in JavaScript counts these, so a limit that uses it can still count one visible character as two after NFC
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use normalization to compare two texts, and count these for a limit that people see

</details>

<details>

<summary>Backlinks: 15 pages that link to Normalization</summary>

**Text encoding & character terms (8):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Combining mark](combining-mark.md) · [Full-width](full-width.md) · [Grapheme cluster](grapheme-cluster.md) · [Precomposed character](precomposed-character.md) · [Unicode Standard](unicode-standard.md)

**Writing systems & script terms (5):** [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Nukta](../../language-terms/writing-systems-and-scripts/nukta.md)

**Language & linguistic terms (1):** [Endangered language](../../language-terms/linguistics/endangered-language.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String.prototype.normalize() (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/normalize)
* Foundations: [UAX #15: Unicode Normalization Forms](https://unicode.org/reports/tr15/)

## Cited sources

1. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
2. "The four Unicode Normalization Forms are summarized in Table 1" - Unicode Standard Annex #15: Unicode Normalization Forms, section 1.2 [https://www.unicode.org/reports/tr15/#Norm\_Forms](https://www.unicode.org/reports/tr15/#Norm_Forms)
3. "All user-level comparison should behave as if it normalizes the input to NFC" - Unicode FAQ: Normalization [https://www.unicode.org/faq/normalization.html](https://www.unicode.org/faq/normalization.html)
4. "A key part of normalization is to provide a unique canonical order for visually nondistinct sequences of combining characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
5. "Hangul & conjoining jamo", in Figure 1, Examples of Canonical Equivalence - Unicode Standard Annex #15: Unicode Normalization Forms, section 1.1 [https://www.unicode.org/reports/tr15/#Canon\_Compat\_Equivalence](https://www.unicode.org/reports/tr15/#Canon_Compat_Equivalence)
6. "Most binary character matching that affects users should also behave as if it normalizes the input to NFC" - Unicode FAQ: Normalization [https://www.unicode.org/faq/normalization.html](https://www.unicode.org/faq/normalization.html)
7. "Implementations MUST NOT alter the normalization form of syntactic content (including user-supplied values) or localizable content being exchanged, read, parsed, or processed except when required to do so as a side-effect of text transformation such as transcoding the content to a Unicode character encoding, case folding, or other user-initiated change" - Character Model for the World Wide Web: String Matching, W3C First Public Working Draft, 16 July 2026 [https://www.w3.org/TR/charmod-norm/](https://www.w3.org/TR/charmod-norm/)
8. "CJK compatibility ideographs have canonical equivalence mappings to their corresponding CJK unified ideograph, which means that such distinctions are lost whenever Unicode normalization is applied" - The Unicode Standard, Version 18.0, Chapter 23, section 23.4 Variation Selectors [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/)
9. "Apply Unicode Normalization Form C (NFC) to all strings", and for passwords "Unicode Normalization Form C (NFC) MUST be applied to all strings" - RFC 8265, Internationalized Strings Representing Usernames and Passwords, IETF, sections 3.3.1 and 4.2.2 [https://www.rfc-editor.org/rfc/rfc8265.txt](https://www.rfc-editor.org/rfc/rfc8265.txt)
10. "Map fullwidth and halfwidth code points to their decomposition mappings" - RFC 8265, IETF, section 3.3.1 [https://www.rfc-editor.org/rfc/rfc8265.txt](https://www.rfc-editor.org/rfc/rfc8265.txt)
11. "Content authors SHOULD use Unicode Normalization Form C (NFC) wherever possible for content. Note that NFC is not always appropriate to the content or even available to content authors in some languages" - Character Model for the World Wide Web: String Matching, W3C [https://www.w3.org/TR/charmod-norm/](https://www.w3.org/TR/charmod-norm/)
12. "Normalization Forms KC and KD must not be blindly applied to arbitrary text. Because they erase many formatting distinctions, they will prevent round-trip conversion to and from many legacy character sets" - Unicode Standard Annex #15: Unicode Normalization Forms [https://www.unicode.org/reports/tr15/](https://www.unicode.org/reports/tr15/)
13. "किसी को विच्छेद न करें", a Hindi text that starts with `कि` - Unicode CLDR, release 49.1, language data for Hindi [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/hi.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/hi.xml)
