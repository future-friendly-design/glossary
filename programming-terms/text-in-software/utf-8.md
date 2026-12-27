---
term: UTF-8
slug: utf-8
aliases: []
level: foundational
depth: core
summary: >-
  UTF-8 is the most common way to store Unicode text, using one to four bytes
  per character.
related:
  - utf-16
  - character-encoding
  - unicode
  - code-point
child_of: character-encoding
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Encoding Standard (WHATWG)
    url: https://encoding.spec.whatwg.org/
    type: code
  - title: UTF-8 Encoding Form (Unicode Glossary)
    url: https://www.unicode.org/glossary/#utf_8_encoding_form
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# UTF-8

## Definition

UTF-8 is the most common way to store Unicode text, using one to four bytes per character.<sup>1</sup>

A byte is the small fixed-size unit computers count storage in, so that sentence is really about room: in UTF-8, some [characters](character.md) take one byte of room and others take as many as four.

### Why it matters in design systems

A [character encoding](character-encoding.md) is the agreed way of turning characters into numbers a computer can store. UTF-8 is one of those agreements, and the one to use. What makes it distinctive is that it is variable-width: a character takes as many bytes as it needs rather than a fixed amount each. The first 128 numbers [Unicode](unicode.md) assigns are the ones the old English-only ASCII list had already assigned, and in UTF-8 those take exactly one byte each and are indistinguishable from ASCII itself, which is why UTF-8 slotted into a world already full of ASCII-based systems without breaking them.<sup>2</sup> It is the encoding the WHATWG calls the mandatory encoding for all things,<sup>3</sup> and the practical guidance, use it everywhere, lives in the character encoding entry.

The part worth knowing as a designer is what that variable width costs, because the cost is not distributed evenly across the world's [writing systems](../../language-terms/writing-systems-and-scripts/writing-system.md). Unicode spells it out: many non-ideographic [scripts](../../language-terms/writing-systems-and-scripts/script.md) take two bytes per [code point](code-point.md), everything from U+0800 to U+FFFF takes three, and anything above U+FFFF takes four.<sup>4</sup> English text is close to one byte per character. A modern [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md) or Cyrillic character takes two bytes, and a Devanagari, [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), or common Han character takes three.

That has consequences that surface in unglamorous places. A database column defined as 20 _bytes_ holds 20 English characters and perhaps 6 Devanagari ones, so a field that comfortably fits your team's names can silently [truncate](../internationalization-and-localization/truncation.md) a user's. Payload sizes, search index sizes, and any limit expressed in bytes rather than characters all shift depending on the script. When you specify a limit, specify the unit, and check what your database is actually counting.

***

## References

**Parent:** [Character encoding](character-encoding.md)

### Related terms and mentions

<details>

<summary>To set a limit in a database: how much room does a name need? (7)</summary>

* [Character](character.md): the basic unit of text that software stores. One takes from one to four bytes, so a field of 20 bytes does not have room for 20 characters of every name
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. A vowel mark is a character too and takes three bytes, so a short name can need more room than it seems
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): used to write Greek. Each letter of modern Greek takes two bytes, so a field of 20 bytes holds about 10 letters
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. The same limit in bytes gives people more or less room, depending on theirs, so test it with names in several
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. Each character takes three bytes, marks included, so a field of 20 bytes holds six characters
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short. A database can cut a name that takes too many bytes and tell nobody, so ask what yours does
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the symbols and rules for writing one language. A translated page can take more storage than the original and still have the same number of characters

</details>

<details>

<summary>To ask a developer for it: which words are exact? (3)</summary>

* [Code point](code-point.md): the number Unicode gives a character. `é` is number `U+00E9`, and UTF-8 stores it in two bytes. When you see `Ã©`, software probably read each byte as a character of its own
* [Unicode](unicode.md): the standard that gives every character a number. It has other encodings too, so write "UTF-8" and not "Unicode" in a specification
* [UTF-16](utf-16.md): another way to store Unicode text. Code can use it inside while the files are in UTF-8, so a limit in the code and a limit in the database can count one name differently

</details>

<details>

<summary>Backlinks: 6 pages that link to UTF-8</summary>

**Text encoding & character terms (5):** [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Surrogate pair](surrogate-pair.md) · [Unicode](unicode.md) · [UTF-16](utf-16.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [Encoding Standard (WHATWG)](https://encoding.spec.whatwg.org/)
* Foundations: [UTF-8 Encoding Form (Unicode Glossary)](https://www.unicode.org/glossary/#utf_8_encoding_form)

## Cited sources

1. "A multibyte encoding for text that represents each Unicode character with 1 to 4 bytes, and which is backward-compatible with ASCII. UTF-8 is the predominant form of Unicode in web pages" - Unicode Glossary: UTF-8 [https://www.unicode.org/glossary/#UTF\_8](https://www.unicode.org/glossary/#UTF_8)
2. "The UTF-8 encoding form maintains transparency for all of the ASCII code points (0x00..0x7F). That means Unicode code points U+0000..U+007F are converted to single bytes 0x00..0x7F in UTF-8 and are thus indistinguishable from ASCII itself" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "The problems outlined here go away when exclusively using UTF-8, which is one of the many reasons that is now the mandatory encoding for all things" - Encoding Standard, WHATWG [https://encoding.spec.whatwg.org/](https://encoding.spec.whatwg.org/)
4. "Beyond the ASCII range of Unicode, many of the non-ideographic scripts are represented by two bytes per code point in UTF-8; all non-surrogate code points between U+0800 and U+FFFF are represented by three bytes; and supplementary code points above U+FFFF require four bytes" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
