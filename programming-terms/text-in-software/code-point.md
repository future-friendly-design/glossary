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
status: voice-passed
version_added: 0.1
updated: 2026-08-04T00:00:00.000Z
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

For example, the code point for the [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) `á` is 225 in decimal, or E1 in hexadecimal,<sup>1</sup> which is written `U+00E1`.

### Why it matters in design systems

Code points are written as `U+` followed by hexadecimal digits, and they live in a fixed range. Unicode's codespace runs from 0 to 10FFFF, which is 1,114,112 possible code points, or roughly 1.1 million.<sup>2</sup> That range is the whole budget for every [script](../../language-terms/writing-systems-and-scripts/script.md) Unicode has encoded and every one it has yet to encode.

The code point is what makes text portable: the same number identifies the same character in every system that follows the [Unicode Standard](unicode-standard.md).

Storing a code point requires a [character encoding](character-encoding.md) to turn it into bytes, the data actually written to a file or a database. Visualizing the character in software requires a [font](../fonts/font.md) that contains the correct [glyph](../fonts/glyph.md) to represent it.

Two things surprise people. Not every code point is assigned to a character,<sup>3</sup> so a valid-looking number may be reserved, which means Unicode is keeping it for a character it has not added yet.<sup>4</sup> And one code point is not reliably one character on screen: an accented symbol may be built from two, and an emoji from several, which is the difference between a code point and a [grapheme cluster](grapheme-cluster.md). If you are counting text for a limit, a [truncation](../internationalization-and-localization/truncation.md), or a cursor step, the code point is almost never the unit your reader is using.

***

### Related terms and mentions

[Character](character.md) · [Character encoding](character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Code unit](code-unit.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Font](../fonts/font.md) · [Full-width](full-width.md) · [Glyph](../fonts/glyph.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Surrogate pair](surrogate-pair.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Truncation](../internationalization-and-localization/truncation.md) · [Unicode](unicode.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md) · [Text encoding & character terms](./)

### Further reading

* Foundations: [Code Point (Unicode Glossary)](https://www.unicode.org/glossary/#code_point)

### Sources

1. "For example, the code point for the letter á in the Unicode coded character set is 225 in decimal, or 0xE1 in hexadecimal notation" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/)
2. "the codespace consists of the integers from 0 to 10FFFF16, comprising 1,114,112 code points available for assigning the repertoire of abstract characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "Not all code points are assigned to encoded characters" - Unicode Glossary: Code Point [https://www.unicode.org/glossary/#code\_point](https://www.unicode.org/glossary/#code_point)
4. "Any code point of the Unicode Standard that is reserved for future assignment" - Unicode Glossary: Reserved Code Point [https://www.unicode.org/glossary/#reserved\_code\_point](https://www.unicode.org/glossary/#reserved_code_point)
