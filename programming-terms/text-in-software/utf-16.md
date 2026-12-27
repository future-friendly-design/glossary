---
term: UTF-16
slug: utf-16
aliases: []
level: intermediate
depth: core
summary: >-
  UTF-16 stores Unicode text in 16-bit units, using one or two units for each
  character.
related:
  - utf-8
  - surrogate-pair
  - plane-bmp
  - character-encoding
child_of: character-encoding
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'String: length (MDN)'
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length
    type: code
  - title: UTF-16 Encoding Form (Unicode Glossary)
    url: https://www.unicode.org/glossary/#utf_16_encoding_form
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# UTF-16

## Definition

UTF-16 stores Unicode text in 16-bit units, using one or two units for each character.<sup>1</sup>

A 16-bit unit, called a [code unit](code-unit.md), is a fixed-size piece of storage that can hold a number up to 65,535. A [character](character.md) whose number fits in one unit gets one unit; a character numbered higher than that gets two units, read together as a single character.

### Why it matters in design systems

Which characters get one unit and which get two is not arbitrary. [Unicode](unicode.md)'s numbering is cut into slices called [planes](plane-bmp.md), and the first slice, the Basic Multilingual Plane (BMP), holds most of the characters in everyday use. Characters in that first slice, U+0000 to U+FFFF, take a single code unit; characters in the supplementary planes above U+FFFF take two, in the form of a [surrogate pair](surrogate-pair.md).<sup>2</sup> Since the BMP holds most of the common-use characters of all modern [scripts](../../language-terms/writing-systems-and-scripts/script.md),<sup>3</sup> UTF-16 behaves most of the time as though every character took exactly one unit,<sup>4</sup> which is exactly what makes it dangerous: code written on the assumption that one unit equals one character works fine until somebody types an emoji, or a word in a script such as Adlam.

That assumption is baked into a lot of software. JavaScript strings are UTF-16, and a string's length is a count of UTF-16 code units rather than characters,<sup>5</sup> so anything outside the BMP counts double. That is why most emoji count as two or more. The characters of many historic scripts count double as well, and so do those of some scripts that people use today, such as Adlam.<sup>6</sup>

For a [design system](../../design-terms/design-system.md), the takeaway is not to avoid UTF-16, which is rarely your choice to make. It is to stop trusting `length` as a character count in any rule that people see. Count in [grapheme clusters](grapheme-cluster.md) when a person will see the number. For a storage limit, count what the database counts, which can be bytes, characters,<sup>7</sup> or UTF-16 code units.<sup>8</sup>

***

## References

**Parent:** [Character encoding](character-encoding.md)

### Related terms and mentions

<details>

<summary>To count what people type: why is one emoji two? (6)</summary>

* [Character](character.md): the basic unit of text that software stores. One takes one unit or two, so a name can be "longer" in the code than its number of characters
* [Code unit](code-unit.md): the smallest piece of storage an encoding uses, 16 bits here. The `length` of a text in JavaScript counts these, so it is the wrong number to show to a person
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there that no counter or limit that people see uses `length`
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Show this count in a form, so that one emoji uses up one
* [Plane / Basic Multilingual Plane](plane-bmp.md): one part of the range of Unicode's numbers. Characters outside the first part, such as most emoji, are the ones that need two units
* [Surrogate pair](surrogate-pair.md): the two units that hold one of those characters. Code that cuts text between them can leave `�` on the screen

</details>

<details>

<summary>To test with real text: whose words need two units for each character? (2)</summary>

* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Fulani can be written in Adlam, so somebody who writes it that way can reach a limit twice as fast as an English writer
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Many historic ones and some in use today, such as Adlam, need two units for each character, so look up the ones you support

</details>

<details>

<summary>To talk to a developer: is it the file or the code? (2)</summary>

* [Unicode](unicode.md): the standard that gives every character a number. UTF-16 is only one way to store those numbers, so "Unicode text" does not tell you that it is used
* [UTF-8](utf-8.md): the encoding for files and the web. Ask for UTF-8 there, because UTF-16 mostly comes with a programming language and is not yours to choose

</details>

<details>

<summary>Backlinks: 7 pages that link to UTF-16</summary>

**Text encoding & character terms (6):** [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Grapheme cluster](grapheme-cluster.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Surrogate pair](surrogate-pair.md) · [UTF-8](utf-8.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String: length (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
* Foundations: [UTF-16 Encoding Form (Unicode Glossary)](https://www.unicode.org/glossary/#utf_16_encoding_form)

## Cited sources

1. "The Unicode encoding form that assigns each Unicode scalar value in the ranges U+0000..U+D7FF and U+E000..U+FFFF to a single unsigned 16-bit code unit" ... "and that assigns each Unicode scalar value in the range U+10000..U+10FFFF to a surrogate pair" - Unicode Glossary: UTF-16 Encoding Form [https://www.unicode.org/glossary/#utf\_16\_encoding\_form](https://www.unicode.org/glossary/#utf_16_encoding_form)
2. "In the UTF-16 encoding form, non-surrogate code points in the range U+0000..U+FFFF are represented as a single 16-bit code unit; code points in the supplementary planes, in the range U+10000..U+10FFFF, are represented as pairs of 16-bit code units" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "For that range, which contains the vast majority of common-use characters for all modern scripts of the world, each character requires only one 16-bit code unit" - The Unicode Standard, Core Specification, Chapter 2, on the range U+0000..U+FFFF [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "For the BMP, UTF-16 can effectively be treated as if it were a fixed-width encoding form" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
5. "The length data property of a String value contains the length of the string in UTF-16 code units" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
6. "This includes many historic scripts, a number of lesser-used contemporary scripts" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, on Plane 1 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
7. "up to n characters (not bytes)" - PostgreSQL documentation: Character Types [https://www.postgresql.org/docs/current/datatype-character.html](https://www.postgresql.org/docs/current/datatype-character.html)
8. "defines the string size in byte-pairs" - nchar and nvarchar, SQL Server documentation, Microsoft Learn [https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql](https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql)
