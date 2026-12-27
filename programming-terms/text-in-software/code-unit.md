---
term: Code unit
slug: code-unit
aliases:
  - code value
keywords:
  - code value
level: intermediate
depth: core
summary: >-
  A code unit is the smallest unit of storage an encoding uses to represent
  text.
related:
  - code-point
  - utf-8
  - utf-16
  - surrogate-pair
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
  - title: Code Unit (Unicode Glossary)
    url: https://www.unicode.org/glossary/#code_unit
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Code unit

## Definition

A code unit is the smallest unit of storage an encoding uses to represent text.<sup>1</sup>

Its size depends on the encoding: [UTF-8](../text-in-software/utf-8.md) uses 8-bit code units, [UTF-16](../text-in-software/utf-16.md) uses 16-bit ones.<sup>2</sup>

### Why it matters in design systems

A [code point](../text-in-software/code-point.md) and a code unit answer different questions. The code point is the [character](character.md)'s identity, the number [Unicode](unicode.md) assigned it. The code unit is a chunk of computer storage,<sup>3</sup> and how many of them a character needs depends entirely on which encoding is doing the storing. The same character is one code point always, but one, two, three, or four code units depending on the encoding.

This is worth a [design systems](../../design-terms/design-system.md) reader's attention for one reason: the number your code reports as a string's "length" is usually a count of code units, and it is not the number your reader sees. In JavaScript, the length property returns the length of the string in UTF-16 code units,<sup>4</sup> and MDN is direct that this may not match the number of characters in the string.<sup>5</sup>

MDN's own example makes the gap visible. The Adlam text `𞤲𞥋𞤣𞤫`, in a [script](../../language-terms/writing-systems-and-scripts/script.md) used to write Fulani,<sup>6</sup> reports a length of 8 while containing 4 code points.<sup>7</sup> A "maximum 8 characters" rule built on that number would accept four written units from a Fulani speaker and eight from an English one. The same rule, same code, wildly different experience depending on whose [language](../../language-terms/linguistics/language.md) it is.

So when you write a character limit into a spec, say which unit you mean. Code units are a storage detail that should almost never surface to a person. What a reader counts is closer to a [grapheme cluster](../text-in-software/grapheme-cluster.md), and that is the unit a user-facing limit should use.

***

## References

**Parent:** [Character encoding](character-encoding.md)

**Also called:**

* Code value: an older name, which the [Unicode glossary](https://www.unicode.org/glossary/#code_value) calls obsolete

### Related terms and mentions

<details>

<summary>To set a character limit: what does "length" count? (5)</summary>

* [Character](character.md): the basic unit of text that software stores. One can take from one to four code units, depending on the encoding, so a length of 20 does not always mean 20 characters
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there which unit a limit counts, because a designer and a developer can each read "8 characters" in their own way
* [Grapheme cluster](grapheme-cluster.md): what a reader counts as one character. Use it for a limit that people see, and keep code units for storage
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. In JavaScript, a limit of 8 gives somebody who writes Fulani in the Adlam script four letters, and an English writer eight
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. A limit can look right with Latin letters and be too short in another script, so test it in each one you support

</details>

<details>

<summary>To read a number from the code: which encoding is it about? (5)</summary>

* [Code point](code-point.md): the number Unicode gives a character. That number is the same in every encoding, and only the count of code units changes
* [Surrogate pair](surrogate-pair.md): two UTF-16 code units that hold one character. Code that cuts after a fixed number of units can split the two, and then the reader can see `�`
* [Unicode](unicode.md): the standard that gives every character a number. It has three encodings, so "it is Unicode" does not tell you how many code units a name takes
* [UTF-16](utf-16.md): an encoding with code units of 16 bits. The `length` of a text in JavaScript counts these, so most emoji count as two or more
* [UTF-8](utf-8.md): an encoding with code units of 8 bits. An English letter takes one and a Devanagari character takes three, so a limit in these is reached sooner in Hindi

</details>

<details>

<summary>Backlinks: 8 pages that link to Code unit</summary>

**Text encoding & character terms (5):** [Character encoding](character-encoding.md) · [Grapheme cluster](grapheme-cluster.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Surrogate pair](surrogate-pair.md) · [UTF-16](utf-16.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String: length (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
* Foundations: [Code Unit (Unicode Glossary)](https://www.unicode.org/glossary/#code_unit)

## Cited sources

1. "The minimal bit combination that can represent a unit of encoded text for processing or interchange" - Unicode Glossary: Code Unit [https://www.unicode.org/glossary/#code\_unit](https://www.unicode.org/glossary/#code_unit)
2. "The Unicode Standard uses 8-bit code units in the UTF-8 encoding form, 16-bit code units in the UTF-16 encoding form, and 32-bit code units in the UTF-32 encoding form" - Unicode Glossary: Code Unit [https://www.unicode.org/glossary/#code\_unit](https://www.unicode.org/glossary/#code_unit)
3. "Code units are particular units of computer storage" - The Unicode Standard, Core Specification, Chapter 3, definition D77 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
4. "The length data property of a String value contains the length of the string in UTF-16 code units" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
5. "JavaScript uses UTF-16 encoding, where each Unicode character may be encoded as one or two code units, so it's possible for the value returned by length to not match the actual number of Unicode characters in the string" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
6. "Adlam is an alphabetic script used to write Fulani and other African languages" - The Unicode Standard, Core Specification, Chapter 19 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
7. `const adlam = "𞤲𞥋𞤣𞤫";` `console.log(adlam.length); // 8` `console.log([...adlam].length); // 4` - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
