---
term: Precomposed character
slug: precomposed-character
aliases:
  - composite character
  - canonical composite
keywords:
  - composite character
  - canonical composite
level: intermediate
depth: core
summary: A precomposed character is a single character that can also be stored as several characters.
related:
  - combining-mark
  - normalization
  - diacritic
  - code-point
  - character
child_of: character
status: voice-passed
updated: 2026-12-29
contributors:
  - sam-gordashko
further_reading:
  - title: Decomposable Character (Unicode Glossary)
    url: https://www.unicode.org/glossary/#decomposable_character
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Precomposed character

## Definition

A precomposed character is a single [character](character.md) that can also be stored as several characters.<sup>1</sup>

For example, `é` is one precomposed character. The same letter can also be stored as two characters: a plain `e`, and then a character that only adds the [accent](../../language-terms/writing-systems-and-scripts/diacritic.md).<sup>2</sup> A character that is added in this way is called a [combining mark](combining-mark.md).

Both ways look the same on the screen, and neither is wrong. But the stored numbers are different. In [Unicode](unicode.md), the standard that aims to give every character a number, the number ([code point](code-point.md)) of the precomposed `é` is U+00E9. The two characters are U+0065 and U+0301. So software that compares the stored characters one by one does not see the same letter.

[Normalization](normalization.md) rewrites text so that every `é` is stored in the same way.<sup>3</sup> A form called NFC usually gives precomposed characters.<sup>4</sup> Another form, NFD, takes them apart:<sup>5</sup> `é` into a letter and a [mark](../../language-terms/writing-systems-and-scripts/mark.md), and the Korean syllable `한` into its three letters.

A letter with a mark is not always one character, even in NFC. The Yoruba letter ẹ́ has no precomposed character.<sup>6</sup> The Hindi letter क़ does have one, U+0958. But it is on a list of exceptions that NFC always stores in parts: the consonant, and then the dot below it.<sup>7</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a precomposed character is part of content, the words that your team writes, and is related to normalization and to the [components](../../design-terms/component.md) that search those words. It matters because the same word can be in your content in two ways that look the same, and a search for one can miss the other. So your team has to decide in which of the two ways its own content is saved, such as labels and help pages. The usual choice is NFC, so that `é` is saved as one character.<sup>8</sup> Then a search is more likely to find the page that a person needs.

Say a writer has a photo with the name Québec on a Mac, and copies that name into the title of a help page. Finder, the app that shows the files on a Mac, can take the `é` in a file name apart.<sup>9</sup> So the title can now hold the `é` as two characters. It looks right, and the writer does not notice. Then somebody types Québec into the search of your help pages, with the `é` as one character. If the search compares the stored characters one by one, it does not find the page.

So a developer adds a step to the tool where your team writes its content: when a text is saved, the tool turns it into NFC. No writer has to look for the right `é`. To test the step, the developer saves the title as `"Québec".normalize("NFD")`, which has 7 characters, and checks that the saved title has 6.

This step is for the words of your own team. The name of a customer stays as that person typed it, and the search compares normalized copies, because people can type both ways. NFC also does not fit the text of every [language](../../language-terms/linguistics/language.md).<sup>10</sup> For example, it replaces some variants of [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md) with the usual ones.<sup>11</sup> So before you turn the step on for Chinese, Japanese or Korean,<sup>12</sup> ask somebody who writes the language whether a name in your content has such a variant.

***

## References

**Parent:** [Character](character.md)

**Also called:**

* Composite character: a name in the [Unicode glossary](https://www.unicode.org/glossary/#composite_character), which sends you to "decomposable character"

### Related terms and mentions

<details>

<summary>To find a name that is stored in two ways: how do you make both match? (3)</summary>

* [Code point](code-point.md): the number Unicode gives a character. It shows a developer what you cannot see: `é` is `U+00E9` in one piece, and `U+0065` with `U+0301` in two
* [Combining mark](combining-mark.md): the other way to store an accent, as a character after its letter. Both look the same on the screen, so a list can hold one name twice
* [Normalization](normalization.md): rewriting text into one consistent form. Do it before software compares two names, because a plain comparison does not match the two kinds of `é`

</details>

<details>

<summary>To save the words your team writes: which of the two ways? (4)</summary>

* [Component](../../design-terms/component.md): a reusable piece of an interface. A search component compares what a person types with your content, so its specification has to say that it finds both ways
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there that labels and help pages are saved in NFC, and let the tool do it, because a writer cannot see the difference
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. NFC replaces some variants of its characters, so ask a reader before a tool rewrites Chinese, Japanese or Korean text
* [Language](../../language-terms/linguistics/language.md): what a community speaks, signs or writes. NFC does not fit every text in every language, so ask somebody who writes it whether NFC would change a name in your content

</details>

<details>

<summary>To test a form with real names: what changes when the accent is separate? (4)</summary>

* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. Test a name with the accent stored in each way, because both can reach your product
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. `é` is one in both cases, so a counter that uses clusters gives both names the same length
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. The form NFD stores marks separately, so the number of characters goes up and the word looks the same
* [Unicode](unicode.md): the standard that gives every character a number. It allows both ways, so choose one form, such as NFC, for comparing text. Some accented letters still stay two characters in NFC, so do not refuse those

</details>

<details>

<summary>Backlinks: 8 pages that link to Precomposed character</summary>

**Text encoding & character terms (3):** [Character](character.md) · [Combining mark](combining-mark.md) · [Normalization](normalization.md)

**Writing systems & script terms (4):** [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Harakat](../../language-terms/writing-systems-and-scripts/harakat.md) · [Nukta](../../language-terms/writing-systems-and-scripts/nukta.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Decomposable Character (Unicode Glossary)](https://www.unicode.org/glossary/#decomposable_character)

## Cited sources

1. "A character that is equivalent to a sequence of one or more other characters, according to the decomposition mappings found in the Unicode Character Database" ... "It may also be known as a precomposed character or a composite character" - Unicode Glossary: Decomposable Character [https://www.unicode.org/glossary/#decomposable\_character](https://www.unicode.org/glossary/#decomposable_character)
2. "mapping ä to a + combining umlaut" - Unicode Glossary: Canonical Decomposition [https://www.unicode.org/glossary/#canonical\_decomposition](https://www.unicode.org/glossary/#canonical_decomposition)
3. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence" - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
4. "A normalization form that erases any canonical differences, and generally produces a composed result" - Unicode Glossary: Normalization Form C [https://www.unicode.org/glossary/#normalization\_form\_c](https://www.unicode.org/glossary/#normalization_form_c)
5. "A normalization form that erases any canonical differences, and produces a decomposed result" - Unicode Glossary: Normalization Form D [https://www.unicode.org/glossary/#normalization\_form\_d](https://www.unicode.org/glossary/#normalization_form_d)
6. "{ẹ́}", in the list of characters commonly used to write Yoruba (`exemplarCharacters`), where the braces hold a letter that is stored as more than one character - Unicode CLDR, release 49.1, language data for Yoruba [https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml](https://github.com/unicode-org/cldr/blob/release-49-1/common/main/yo.xml)
7. "is an example of a script-specific composition exclusion", about U+0958 क़ - Unicode Standard Annex #15: Unicode Normalization Forms, section 5 [https://www.unicode.org/reports/tr15/](https://www.unicode.org/reports/tr15/)
8. "Content authors SHOULD use Unicode Normalization Form C (NFC) wherever possible for content" - Character Model for the World Wide Web: String Matching, W3C First Public Working Draft, 16 July 2026 [https://www.w3.org/TR/charmod-norm/](https://www.w3.org/TR/charmod-norm/)
9. "the macOS Finder still decomposes file names" - Unicode FAQ: Normalization [https://www.unicode.org/faq/normalization.html](https://www.unicode.org/faq/normalization.html)
10. "Note that NFC is not always appropriate to the content or even available to content authors in some languages" - Character Model for the World Wide Web: String Matching, W3C First Public Working Draft, 16 July 2026 [https://www.w3.org/TR/charmod-norm/](https://www.w3.org/TR/charmod-norm/)
11. "CJK compatibility ideographs have canonical equivalence mappings to their corresponding CJK unified ideograph, which means that such distinctions are lost whenever Unicode normalization is applied" - The Unicode Standard, Version 18.0, Chapter 23, section 23.4 Variation Selectors [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/)
12. "268 duplicate encodings of identical ideograph forms to denote alternative pronunciations", about a Korean standard - The Unicode Standard, Version 18.0, Core Specification, Chapter 18 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
