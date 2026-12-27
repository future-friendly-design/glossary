---
term: Code point
slug: code-point
aliases:
  - codepoint
keywords:
  - codepoint
level: foundational
depth: core
summary: A code point is the unique number Unicode assigns to a character of text.
related:
  - character
  - unicode
  - character-encoding
  - plane-bmp
child_of: unicode
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Code Point (Unicode Glossary)
    url: https://www.unicode.org/glossary/#code_point
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Code point

## Definition

A code point is the unique number [Unicode](unicode.md) assigns to a [character](character.md) of text. The code point is how the character (unit of text) is identified in computer programming.

For example, the code point for the character `á` is 225 in decimal, or E1 in hexadecimal,<sup>1</sup> a way of counting with sixteen digits, 0 to 9 and A to F, that developers use. The code point is written `U+00E1`.

### Why it matters in design systems

Code points are written as `U+` followed by hexadecimal digits, and they live in a fixed range. Unicode's codespace runs from 0 to 10FFFF, which is 1,114,112 possible code points, or roughly 1.1 million.<sup>2</sup> Every [script](../../language-terms/writing-systems-and-scripts/script.md) that Unicode has encoded, or will encode, has to fit in that range.

The code point is what makes text portable: the same number identifies the same character in every system that follows the [Unicode Standard](unicode-standard.md).

Storing a code point requires a [character encoding](character-encoding.md) to turn it into bytes, the data actually written to a file or a database. Visualizing the character in software requires a [font](../fonts/font.md) that contains the correct [glyph](../fonts/glyph.md) to represent it.

Two things surprise people. Not every code point is assigned to a character,<sup>3</sup> so a valid-looking number may be reserved, which means Unicode is keeping it for a character it has not added yet.<sup>4</sup> And one code point is not reliably one character on screen: an accented letter may be built from two, and an emoji from several, which is the difference between a code point and a [grapheme cluster](grapheme-cluster.md). If you are counting text for a limit, a [truncation](../internationalization-and-localization/truncation.md), or a cursor step, do not rely on the code point. It can match what your reader counts in one name, and be wrong in the next, because of an accent, a vowel mark, or an emoji.

***

## References

**Parent:** [Unicode](unicode.md)

### Related terms and mentions

<details>

<summary>To report a character that looks wrong: what does the number tell you? (4)</summary>

* [Character](character.md): the unit of text that the number stands for. Give a developer the numbers of the stored text as well as a picture, because two characters can look the same
* [Character encoding](character-encoding.md): the way the number is written into a file. If software reads the file with another encoding, it gets other numbers, and a reader sees odd characters
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. The number can be right and a box can still appear, because the font has no shape for the character
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. The number does not say how the character looks, so the same number can look different in two fonts

</details>

<details>

<summary>To limit, cut or count text: does one number stand for what a reader counts as one? (3)</summary>

* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. An emoji can have several numbers, so count these instead when people see the limit
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. An accented letter such as `á` can have one number, or be built from two, so counting numbers does not count what a reader sees
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. A cut between two numbers can take the accent off its letter, or break an emoji into parts

</details>

<details>

<summary>To support a new script: does it have numbers yet? (2)</summary>

* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Not every script has numbers in Unicode, and without them other people's software cannot read the text
* [Unicode Standard](unicode-standard.md): the published specification with all the numbers. Look up which version added a character, because an older phone or font may not know it yet

</details>

<details>

<summary>Backlinks: 21 pages that link to Code point</summary>

**Text encoding & character terms (11):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Surrogate pair](surrogate-pair.md) · [Unicode](unicode.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (7):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md)

**Font terms (1):** [Glyph](../fonts/glyph.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Code Point (Unicode Glossary)](https://www.unicode.org/glossary/#code_point)

## Cited sources

1. "For example, the code point for the letter á in the Unicode coded character set is 225 in decimal, or 0xE1 in hexadecimal notation" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
2. "the codespace consists of the integers from 0 to 10FFFF16, comprising 1,114,112 code points available for assigning the repertoire of abstract characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "Not all code points are assigned to encoded characters" - Unicode Glossary: Code Point [https://www.unicode.org/glossary/#code\_point](https://www.unicode.org/glossary/#code_point)
4. "Any code point of the Unicode Standard that is reserved for future assignment" - Unicode Glossary: Reserved Code Point [https://www.unicode.org/glossary/#reserved\_code\_point](https://www.unicode.org/glossary/#reserved_code_point)
