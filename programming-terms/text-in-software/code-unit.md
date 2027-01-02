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
updated: 2027-01-02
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

For example, न, used to write Hindi, is one [character](character.md). A file in [UTF-8](utf-8.md) holds it as three code units. JavaScript, the programming language of web pages, holds it as one.

An encoding is the rule that turns characters into numbers that a computer can store. It saves the text in pieces of one size, and each piece is a code unit:

* In UTF-8, the encoding of most web pages, a code unit is one byte, a number from 0 to 255.<sup>2</sup>
* In [UTF-16](utf-16.md), which JavaScript uses while a program runs, a code unit is two bytes, a number from 0 to 65,535.<sup>2</sup>

So one text can have a different count in each encoding, and the count is often not what a reader counts:

| Text | [Grapheme clusters](grapheme-cluster.md), roughly what a reader counts | Characters | Code units in UTF-8 | Code units in UTF-16 |
| --- | --- | --- | --- | --- |
| A | 1 | 1 | 1 | 1 |
| न | 1 | 1 | 3 | 1 |
| 👍 | 1 | 1 | 4 | 2 |
| दीपिका (Deepika), a Hindi name | 3 | 6 | 18 | 6 |
| The word 𞤆𞤵𞤤𞤢𞤪 (Pular), a name of the Fulani language, in the Adlam [script](../../language-terms/writing-systems-and-scripts/script.md)<sup>3</sup> | 5 | 5 | 20 | 10 |

If you see boxes in the last row, your device has no [font](../fonts/font.md) for Adlam ([tofu](../fonts/tofu.md)). The numbers stay the same.

Three terms are easy to mix up. In short, a [code point](code-point.md) says which character it is, and code units are the room that the character takes.

* **Code point:** the number that [Unicode](unicode.md), the standard for text in software, gives a character. It is the same in every encoding.
* **Code unit:** a piece of storage. How many a character needs depends on the character and on the encoding.
* **[Surrogate pair](surrogate-pair.md):** two code units that belong together. UTF-16 uses one to hold a character such as 👍. Half of a pair is a code unit, and not a character.

Two numbers that developers often use are counts of code units in UTF-16. One is `length`, the size that JavaScript gives for a text.<sup>4</sup> The other is `maxlength`, the limit that a web page can set for a text field.<sup>5</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a code unit is part of the limits in your specifications, and is related to the [components](../../design-terms/component.md) that people type in, such as a text field, and to the script that they write in. It matters because one limit, counted in code units, gives some people less room than others. So your team has to decide which unit stands beside each limit: grapheme clusters when people see the limit, and code units or bytes only when the software alone uses it. Then people get the same room for their words, whichever script they write in.

Say the specification of a text field says "at most 8 characters". A developer builds that with a `maxlength` of 8. Somebody who writes English can type eight letters. Somebody who writes Fulani in Adlam types 𞤆𞤵𞤤𞤢𞤪 (Pular), a name of their language. It has only five letters, and the last one does not fit, because each letter takes two code units. In our test, Chrome 159 and Firefox 162 both stopped after four letters (December 2026).<sup>6</sup>

So the designer changes the specification to "at most 8 grapheme clusters, and a message when a text is too long". The developer makes the component count those, as the page on [grapheme clusters](grapheme-cluster.md) explains, and takes the `maxlength` away. A larger `maxlength` is no answer: in our test, one of 80 still had no room for eight of the emoji 🧑🏽‍🤝‍🧑🏻, and no message came.<sup>6</sup> The database, the place where a product keeps its saved data, gets a limit of its own. Ten bytes for each cluster is a place to start, and the page on [UTF-8](utf-8.md) shows how to test it.

These texts show whether the counter counts clusters, and whether one of them is cut without a message. A designer pastes each one into the field, saves it and opens it again. If your counter shows the room that is left, subtract these numbers from your limit, here 8. For another limit, paste the emoji as many times as the limit, and then once more:

| Paste this | What has to happen |
| --- | --- |
| The word 𞤆𞤵𞤤𞤢𞤪 (Pular) | The counter shows 5, and the whole word is saved |
| दीपिका शर्मा (Deepika Sharma), a Hindi name | The counter shows 6, and the whole name is saved |
| 🧑🏽‍🤝‍🧑🏻 eight times | The counter shows 8. All eight are saved, or the form says that the text is too long |
| 🧑🏽‍🤝‍🧑🏻 nine times | The form says that the text is too long |

When somebody gives you a limit as a number alone, such as 255, ask: 255 of what? A developer can look in the code or in the database. Write the answer beside the number. If people see the limit, change it to grapheme clusters.

***

## References

**Parent:** [Character encoding](character-encoding.md)

**Also called:**

* Code value: an older name, which the [Unicode glossary](https://www.unicode.org/glossary/#code_value) calls obsolete

### Related terms and mentions

<details>

<summary>To set a limit: which unit do you write beside the number? (6)</summary>

* [Character](character.md): the basic unit of text that software stores. One can take from one to four code units, so a limit of 20 code units does not always leave room for 20 characters
* [Component](../../design-terms/component.md): a reusable piece of an interface. If the text field counts grapheme clusters, each form that uses it gives people the same room
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there which unit a limit counts, because a designer and a developer can each read "8 characters" in their own way
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Use it for a limit that people see, and keep code units for storage
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. In JavaScript, a limit of 8 has room for four letters of Fulani in the Adlam script, and for eight of English
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. A limit can look right with Latin letters and be too short in another script, so test it in each one you support

</details>

<details>

<summary>To read a number from the code: which encoding is it about? (7)</summary>

* [Code point](code-point.md): the number Unicode gives a character. That number is the same in every encoding, and only the count of code units changes
* [Font](../fonts/font.md): the file that holds the shapes. A box here means that the device has no font for the script, and the count of code units is still right
* [Surrogate pair](surrogate-pair.md): two UTF-16 code units that hold one character. Code that cuts after a fixed number of units can split the two, and then the character is broken
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. A box does not change the count, because code units belong to the stored text and not to the font
* [Unicode](unicode.md): the standard that gives every character a number. It has three encodings, so "it is Unicode" does not tell you how many code units a name takes
* [UTF-16](utf-16.md): an encoding with code units of two bytes. The `length` of a text in JavaScript counts these, so most emoji count as two or more
* [UTF-8](utf-8.md): an encoding with code units of one byte. An English letter takes one and a Hindi character takes three, so a limit in these is reached sooner in Hindi

</details>

<details>

<summary>Backlinks: 9 pages that link to Code unit</summary>

**Text encoding & character terms (7):** [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Surrogate pair](surrogate-pair.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Internationalization & localization terms (1):** [Truncation](../internationalization-and-localization/truncation.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String: length (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
* Foundations: [Code Unit (Unicode Glossary)](https://www.unicode.org/glossary/#code_unit)

## Cited sources

1. "The minimal bit combination that can represent a unit of encoded text for processing or interchange" - Unicode Glossary: Code Unit [https://www.unicode.org/glossary/#code\_unit](https://www.unicode.org/glossary/#code_unit)
2. "The Unicode Standard uses 8-bit code units in the UTF-8 encoding form, 16-bit code units in the UTF-16 encoding form, and 32-bit code units in the UTF-32 encoding form" - Unicode Glossary: Code Unit [https://www.unicode.org/glossary/#code\_unit](https://www.unicode.org/glossary/#code_unit). Eight bits are one byte
3. "Adlam is an alphabetic script used to write Fulani and other African languages" - The Unicode Standard, Core Specification, Chapter 19 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/); "𞤆𞤵𞤤𞤢𞤪", the name that CLDR 49.1, a public collection of data about languages, has for the language `ff` - Fulani data in Adlam, CLDR [https://raw.githubusercontent.com/unicode-org/cldr/release-49-1/common/main/ff\_Adlm.xml](https://raw.githubusercontent.com/unicode-org/cldr/release-49-1/common/main/ff_Adlm.xml)
4. "The length data property of a String value contains the length of the string in UTF-16 code units" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
5. "The length is measured in UTF-16 code units, which is often but not always equal to the number of characters" - maxlength HTML attribute, MDN [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)
6. Our own test, December 2026, in Chrome 159 and Firefox 162, on a Mac: a text field with a `maxlength` of 8 kept eight English letters, and only the first four letters of 𞤆𞤵𞤤𞤢𞤪. With a `maxlength` of 80, only six of eight 🧑🏽‍🤝‍🧑🏻 were whole, because each one takes 12 code units. The counts in the table are from the same two browsers, which gave the same numbers
