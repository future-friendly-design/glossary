---
term: Surrogate pair
slug: surrogate-pair
aliases:
  - surrogates
keywords:
  - surrogates
level: advanced
depth: core
summary: >-
  A surrogate pair is two UTF-16 code units used together to store one character
  that does not fit in a single unit.
related:
  - utf-16
  - plane-bmp
  - code-point
child_of: utf-16
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: 'String: length (MDN)'
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length
    type: code
  - title: Surrogate Pair (Unicode Glossary)
    url: https://www.unicode.org/glossary/#surrogate_pair
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Surrogate pair

## Definition

A surrogate pair is two UTF-16 code units used together to store one character that does not fit in a single unit.<sup>1</sup>

It is a mechanism of [UTF-16](utf-16.md), a way of storing text in pieces of one fixed size. Those pieces are called [code units](code-unit.md), and each one can hold a number up to 65,535.

### Why it matters in design systems

[Unicode](unicode.md)'s numbering runs far past 65,535, so a single unit cannot hold the number of every [character](character.md). Rather than make the unit bigger, UTF-16 uses two stretches of numbers that Unicode keeps free for this. They are not characters at all and only ever mean "this is one half of a pair". A character above U+FFFF is stored as a high surrogate, from U+D800 to U+DBFF,<sup>2</sup> followed by a low surrogate, from U+DC00 to U+DFFF.<sup>3</sup> For example, the Adlam letter `𞤲`, numbered U+1E932, is stored as U+D83A followed by U+DD32. Because those ranges exist for nothing else, a surrogate sitting on its own has no interpretation at all.<sup>4</sup> Split a pair down the middle and you have not produced half a character, you have produced invalid text.

Surrogate pairs are used only in UTF-16.<sup>5</sup> The same character stored as [UTF-8](utf-8.md) is simply four bytes long, with no surrogates involved.

Where this reaches a [design system](../../design-terms/design-system.md) is anywhere code cuts text after a fixed number of units. [Truncating](../internationalization-and-localization/truncation.md) a string at "20 characters", stepping a cursor, or slicing for a preview can land between the two halves of a pair, and the visible result can be a replacement character (�), which software puts in place of text it cannot read,<sup>6</sup> in the middle of someone's content. Code that cuts only between whole [code points](code-point.md) never splits a pair. Code that cuts only between [grapheme clusters](grapheme-cluster.md) usually keeps a symbol and its [marks](../../language-terms/writing-systems-and-scripts/mark.md) together as well, which is what a reader expects.

This is not an emoji edge case, though emoji are where teams usually meet it. The supplementary [planes](plane-bmp.md) also hold many historic [scripts](../../language-terms/writing-systems-and-scripts/script.md) and some that people use today.<sup>7</sup> So the communities affected when code cuts text this way include the ones whose scripts arrived in Unicode most recently. Every script added since 2012 is outside the first plane, which holds Unicode's first 65,536 numbers.<sup>8</sup> In a script such as Adlam, every letter is a pair, so a cut after a fixed number of units can break any word.

***

## References

**Parent:** [UTF-16](utf-16.md)

### Related terms and mentions

<details>

<summary>To find out why `�` appears: was the text cut? (5)</summary>

* [Code unit](code-unit.md): the smallest piece of storage an encoding uses, and one half of a pair. Code that cuts after a fixed number of these can stop between the two halves of an emoji
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Look for each component in it that shortens text by a count, because each of those can break an emoji
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. The box is a font problem and `�` is not, so another font does not repair a `�`
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. A cut "after 20 characters" in the code can fall inside a pair, so let the layout cut the text. If nothing cuts it, check the encoding
* [Unicode](unicode.md): the standard that gives every character a number. It keeps two ranges of numbers for the halves of a pair, so software can see that half a pair is a mistake and show `�` in its place

</details>

<details>

<summary>To cut or count safely: which unit keeps a pair whole? (4)</summary>

* [Character](character.md): the basic unit of text that software stores. A pair holds one, and half of a pair is not a character at all
* [Code point](code-point.md): the number Unicode gives a character. Code that goes through a text one number at a time never splits a pair
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Cut only between these, and both a pair and an accent stay whole
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. Keeping pairs whole does not protect it, because it can be stored as a character of its own, after the one it changes

</details>

<details>

<summary>To test it: which text has pairs, and where? (3)</summary>

* [Plane / Basic Multilingual Plane](plane-bmp.md): one part of the range of Unicode's numbers. Every character outside the first part needs a pair in UTF-16, and that includes most emoji
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. Some, such as Adlam, need a pair for each letter, so test with a word and not only with an emoji
* [UTF-8](utf-8.md): another encoding, with no pairs in it. A file in UTF-8 can be right, and the code that reads it can still split the text in UTF-16

</details>

<details>

<summary>Backlinks: 5 pages that link to Surrogate pair</summary>

**Text encoding & character terms (4):** [Character encoding](character-encoding.md) · [Code unit](code-unit.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [UTF-16](utf-16.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Code & specs: [String: length (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
* Foundations: [Surrogate Pair (Unicode Glossary)](https://www.unicode.org/glossary/#surrogate_pair)

## Cited sources

1. "A representation for a single abstract character that consists of a sequence of two 16-bit code units, where the first value of the pair is a high-surrogate code unit, and the second is a low-surrogate code unit" - Unicode Glossary: Surrogate Pair [https://www.unicode.org/glossary/#surrogate\_pair](https://www.unicode.org/glossary/#surrogate_pair)
2. "A Unicode code point in the range U+D800 to U+DBFF" - Unicode Glossary: High-Surrogate Code Point [https://www.unicode.org/glossary/#high\_surrogate\_code\_point](https://www.unicode.org/glossary/#high_surrogate_code_point)
3. "A Unicode code point in the range U+DC00 to U+DFFF" - Unicode Glossary: Low-Surrogate Code Point [https://www.unicode.org/glossary/#low\_surrogate\_code\_point](https://www.unicode.org/glossary/#low_surrogate_code_point)
4. "Isolated surrogate code units have no interpretation on their own" - The Unicode Standard, Core Specification, Chapter 3, definition D75 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
5. "Surrogate pairs are used only in UTF-16" - The Unicode Standard, Core Specification, Chapter 3, definition D75 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-3/)
6. "It can also be used as one means of indicating a conversion error, when encountering an ill-formed sequence in a conversion between Unicode encoding forms" - The Unicode Standard, Core Specification, Chapter 23, U+FFFD Replacement Character [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-23/)
7. "This includes many historic scripts, a number of lesser-used contemporary scripts" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, on Plane 1 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
8. Counted in two files of Unicode data, Version 18.0.0: 82 scripts were added from Version 6.1 to Version 18.0, and every character listed under one of them is above U+FFFF - Scripts [https://www.unicode.org/Public/18.0.0/ucd/Scripts.txt](https://www.unicode.org/Public/18.0.0/ucd/Scripts.txt) and DerivedAge [https://www.unicode.org/Public/18.0.0/ucd/DerivedAge.txt](https://www.unicode.org/Public/18.0.0/ucd/DerivedAge.txt). Version 6.1 was released on "2012 January 31" - Unicode 6.1.0 [https://www.unicode.org/versions/Unicode6.1.0/](https://www.unicode.org/versions/Unicode6.1.0/)
