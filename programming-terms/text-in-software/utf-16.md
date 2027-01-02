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
updated: 2027-01-02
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

For example, "A", é and न, used to write Hindi, take one unit each, and 👍 takes two. A bit is a 0 or a 1, the smallest thing that a computer stores. Sixteen bits are one unit: two bytes, which hold one number. Such a unit is called a [code unit](code-unit.md).

[Unicode](unicode.md), the standard that aims to give every [character](character.md) a number, decides which characters get two. One unit can hold a number up to 65,535. Those numbers are the first [plane](plane-bmp.md) of Unicode, and most characters in everyday use are there.<sup>2</sup> A character with a higher number gets two units, called a [surrogate pair](surrogate-pair.md). Most emoji get a pair, and so do some [Chinese characters](../../language-terms/writing-systems-and-scripts/han-characters.md), and all letters of some [scripts](../../language-terms/writing-systems-and-scripts/script.md) that people use today, such as Adlam.<sup>3</sup>

UTF-16 is rarely your choice to make. It comes with the programming language: JavaScript, the language of web pages, uses it while a program runs, and so do Java and C#.<sup>4</sup> Files and web pages are usually in [UTF-8](utf-8.md), another way to store the same characters. So one name can be saved in UTF-8, and be counted in UTF-16 while the code works with it.

JavaScript gives the size of a text as its `length`, and that is a number of UTF-16 units:<sup>5</sup>

| Text | What a reader counts | `length` |
| --- | --- | --- |
| Anna | 4 | 4 |
| दीपिका (Deepika), a Hindi name | 3 | 6 |
| 👍 | 1 | 2 |
| 👨‍👩‍👧 | 1 | 8 |

For Anna, the two numbers are the same. That is why a wrong count is easy to miss.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), UTF-16 is part of the code behind your [components](../../design-terms/component.md), and is related to the text that people type and to [grapheme clusters](grapheme-cluster.md), roughly what a reader counts as one character. It matters because code asks for the `length` of a text in many places, and that number is right for some questions and wrong for others. So your team has to decide which rules of a component may use `length`. Then a counter does not jump by eight when somebody types one emoji.

Say your team writes the specification of a message field. The designer lists the rules, and goes through them with a developer:

| The rule | May the code use `length`? |
| --- | --- |
| "Send" is off while the field is empty | Yes. An empty text has a length of 0. Three spaces have a length of 3, so the designer also writes whether a message of only spaces counts as empty |
| The counter shows how much room is left | No. Count grapheme clusters |
| The preview shows the first 40 grapheme clusters of the message | No. A cut by `length` can fall inside an emoji |
| The name of the sender fits in its column | No. Measure the width, as the page on [spacing combining marks](spacing-combining-mark.md) shows, because a count does not say how wide a text is |
| The message fits in the database, where the product keeps its saved data | Only if the database counts UTF-16 units too, as one kind of text in SQL Server does.<sup>6</sup> Others count bytes or characters |

To see whether the counter counts clusters, the designer types 👨‍👩‍👧 into the field. The number on the counter has to change by one. For दीपिका, it has to change by three, because code can know emoji and still count each vowel mark. A name such as Anna does not show this, because clusters, characters and `length` all give 4. To see whether the preview cuts between clusters, the designer writes a message of 39 plain letters and spaces, then 👨‍👩‍👧, and then a few more words. The preview has to end with the whole emoji, or with the whole emoji and then three dots. Then the designer puts दीपिका in the place of the emoji: the preview has to end with दी, or with दी and then three dots, and not with द, which has lost its vowel mark. A 👍 can hide a mistake here, because it is only one character.

The server, the computer that receives the message, can count in another way. 👨‍👩‍👧 is 1 for the counter, 8 for a server that counts UTF-16 units, and 5 for one that counts characters, as Python does.<sup>7</sup> If both have the same limit, a message with such emoji can be too long for the server while the counter still shows room. Then the server can refuse it. So ask a developer to make the server count grapheme clusters too.

***

## References

**Parent:** [Character encoding](character-encoding.md)

### Related terms and mentions

<details>

<summary>To count what people type: why is one emoji two? (8)</summary>

* [Character](character.md): the basic unit of text that software stores. One takes one unit or two, so a name can be "longer" in the code than its number of characters
* [Code unit](code-unit.md): the smallest piece of storage an encoding uses, two bytes here. The `length` of a text in JavaScript counts these, so it is the wrong number to show to a person
* [Component](../../design-terms/component.md): a reusable piece of an interface. When its counter uses `length`, every form with that component shows the wrong number, so repair it there
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there which rules may use `length`, so that each team does not have to find out
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Show this count in a form, so that one emoji uses up one
* [Plane / Basic Multilingual Plane](plane-bmp.md): one part of the range of Unicode's numbers. Characters outside the first part, such as most emoji, are the ones that need two units
* [Spacing combining mark](spacing-combining-mark.md): a mark with a width of its own. Two names with the same `length` can need different amounts of room, so measure the text and do not count it
* [Surrogate pair](surrogate-pair.md): the two units that hold one of those characters. Code that cuts text between them breaks the character

</details>

<details>

<summary>To talk to a developer: is it the file or the code? (5)</summary>

* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): a script used to write Chinese and, in part, Japanese and Korean. Most of its everyday characters take one unit, and a few that are common in Cantonese take two, so a test with common Chinese words can miss the mistake
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Fulani can be written in Adlam, so somebody who writes it that way can reach a limit in the code twice as fast as an English writer
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Many historic ones and some in use today, such as Adlam, need two units for each character, so look up the ones you support
* [Unicode](unicode.md): the standard that gives every character a number. UTF-16 is only one way to store those numbers, so "Unicode text" does not tell you that it is used
* [UTF-8](utf-8.md): the encoding for files and the web. Ask for UTF-8 there, because UTF-16 mostly comes with a programming language and is not yours to choose

</details>

<details>

<summary>Backlinks: 8 pages that link to UTF-16</summary>

**Text encoding & character terms (6):** [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Grapheme cluster](grapheme-cluster.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Surrogate pair](surrogate-pair.md) · [UTF-8](utf-8.md)

**Text shaping & layout terms (1):** [Reordering](../text-shaping-and-layout/reordering.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String: length (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
* Foundations: [UTF-16 Encoding Form (Unicode Glossary)](https://www.unicode.org/glossary/#utf_16_encoding_form)

## Cited sources

1. "The Unicode encoding form that assigns each Unicode scalar value in the ranges U+0000..U+D7FF and U+E000..U+FFFF to a single unsigned 16-bit code unit" ... "and that assigns each Unicode scalar value in the range U+10000..U+10FFFF to a surrogate pair" - Unicode Glossary: UTF-16 Encoding Form [https://www.unicode.org/glossary/#utf\_16\_encoding\_form](https://www.unicode.org/glossary/#utf_16_encoding_form)
2. "For that range, which contains the vast majority of common-use characters for all modern scripts of the world, each character requires only one 16-bit code unit" - The Unicode Standard, Core Specification, Chapter 2, on the range U+0000..U+FFFF [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
3. "This includes many historic scripts, a number of lesser-used contemporary scripts" ... "While there are a small number of common-use CJK characters in the SIP (for example, for Cantonese usage), the vast majority of Plane 2 characters are extremely rare or of historical interest only" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, on Planes 1 and 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "strings in Java, C#, or ECMAScript are Unicode 16-bit strings". ECMAScript is the official name of JavaScript - The Unicode Standard, Core Specification, Chapter 2, section 2.7 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
5. "The length data property of a String value contains the length of the string in UTF-16 code units" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length). The numbers in the table are from our own test in Chrome 159 and Firefox 162, December 2026
6. "the n defines the string length in byte-pairs (0-4,000)" - nchar and nvarchar, SQL Server documentation, Microsoft Learn [https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql](https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql)
7. "Python 3 strings are sequences of Unicode code points" - The Unicode Standard, Core Specification, Chapter 2, section 2.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
