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
updated: 2026-12-27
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

A precomposed character is a single [character](character.md) that can also be stored as several characters.<sup>1</sup> For example, `é` is one character, and it can also be stored as a plain letter followed by a separate accent character.

### Why it matters in design systems

There are two ways to store `é`. The first is as one character of its own, with its own number in [Unicode](unicode.md)'s list (the [code point](code-point.md) U+00E9), meaning "e with an acute accent". The second is as the plain letter `e` followed by a second character, a [combining mark](combining-mark.md), whose only job is to add an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) to the character it is attached to.<sup>2</sup> A precomposed character is the first way.

Both come out looking the same on screen, and neither is wrong. The trouble is that software comparing two pieces of text normally compares them piece by piece, so the one-character `é` (U+00E9) and the two-character `é` (U+0065 U+0301) do not match, even though a reader would say they are the same letter. When a product holds both, a search can miss a name, and a sign-up form can accept the same name twice, with no error.

[Normalization](normalization.md) is what resolves it: rewrite both into the same chosen form before comparing anything.<sup>3</sup> Of Unicode's named forms, NFC (Normalization Form C) tends to prefer precomposed characters,<sup>4</sup> with some exceptions, such as the Hindi letter `क़`, which it stores as two characters.<sup>5</sup> NFD (Normalization Form D) takes them apart: `é` into a base letter and a separate [mark](../../language-terms/writing-systems-and-scripts/mark.md), and the Korean syllable `한` into its three letters.<sup>6</sup> If the search turns what a person types into NFC, and the list of names is in NFD, an `é` in one still does not match an `é` in the other, so the people who build the search, the sign-up form and the database have to compare names in the same form.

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
5. "is an example of a script-specific composition exclusion", about U+0958 `क़` - Unicode Standard Annex #15: Unicode Normalization Forms, section 5 [https://www.unicode.org/reports/tr15/](https://www.unicode.org/reports/tr15/)
6. "A normalization form that erases any canonical differences, and produces a decomposed result" - Unicode Glossary: Normalization Form D [https://www.unicode.org/glossary/#normalization\_form\_d](https://www.unicode.org/glossary/#normalization_form_d)
