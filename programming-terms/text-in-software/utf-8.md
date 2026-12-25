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
status: voice-passed
version_added: 0.1
updated: 2026-08-04T00:00:00.000Z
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

### Related terms and mentions

[Character](character.md) · [Character encoding](character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Surrogate pair](surrogate-pair.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Truncation](../internationalization-and-localization/truncation.md) · [Unicode](unicode.md) · [UTF-16](utf-16.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Text encoding & character terms](./)

### Further reading

* Code & specs: [Encoding Standard (WHATWG)](https://encoding.spec.whatwg.org/)
* Foundations: [UTF-8 Encoding Form (Unicode Glossary)](https://www.unicode.org/glossary/#utf_8_encoding_form)

### Sources

1. "A multibyte encoding for text that represents each Unicode character with 1 to 4 bytes, and which is backward-compatible with ASCII. UTF-8 is the predominant form of Unicode in web pages" - Unicode Glossary: UTF-8 [https://www.unicode.org/glossary/#UTF\_8](https://www.unicode.org/glossary/#UTF_8)
2. "The UTF-8 encoding form maintains transparency for all of the ASCII code points (0x00..0x7F). That means Unicode code points U+0000..U+007F are converted to single bytes 0x00..0x7F in UTF-8 and are thus indistinguishable from ASCII itself" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "The problems outlined here go away when exclusively using UTF-8, which is one of the many reasons that is now the mandatory encoding for all things" - Encoding Standard, WHATWG [https://encoding.spec.whatwg.org/](https://encoding.spec.whatwg.org/)
4. "Beyond the ASCII range of Unicode, many of the non-ideographic scripts are represented by two bytes per code point in UTF-8; all non-surrogate code points between U+0800 and U+FFFF are represented by three bytes; and supplementary code points above U+FFFF require four bytes" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
