---
term: Grapheme
slug: grapheme
aliases: []
level: intermediate
depth: core
summary: >-
  A grapheme is the smallest unit of writing that a particular writing system
  treats as different from any other.
related:
  - grapheme-cluster
  - glyph
  - character
  - code-point
  - phoneme
  - writing-system
child_of: writing-system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Grapheme (Unicode Glossary)
    url: https://www.unicode.org/glossary/#grapheme
    type: authority
contrasts_with:
  - phoneme
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Grapheme

## Definition

A grapheme is the smallest unit of writing that a particular [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) treats as different from any other.<sup>1</sup>

[Unicode](unicode.md)'s own example: `b` and `d` are distinct graphemes in English writing because there are distinct words like "big" and "dig", while a slanted `a` and an upright `a` are not, because no word is distinguished by that difference.<sup>2</sup>

### Why it matters in design systems

Every community that writes has settled, over time, on which shapes count as genuinely different from one another and which differences it simply ignores. A grapheme is one item on that list. It is the written counterpart of what a [phoneme](../../language-terms/linguistics/phoneme.md) is in speech, a sound that turns one word into a different word. And it belongs to the writing system, not to software: a community decides what counts as a distinct unit of its writing long before any of it reaches a computer.

That is the whole reason this term is worth keeping separate from the encoding vocabulary. Software's unit is the [character](character.md), and characters were assigned by Unicode to serve storage and interchange, not to match how a writing system counts itself. The two do not line up one to one. The same visible unit may be one character or two, depending on how it was typed or stored, and Unicode acknowledges the mismatch directly by giving "what a user thinks of as a character" as a second sense of grapheme.<sup>3</sup>

For a [design system](../../design-terms/design-system.md), the practical form of this is that "how many characters is this?" has more than one correct answer, and the one your readers use is the writing system's, not your database's. When a person from a [language](../../language-terms/linguistics/language.md) community tells you their name is five letters long, they are counting graphemes. When your validation says it is seven, it is counting characters. Neither is wrong, and the gap between them is where names get [truncated](../internationalization-and-localization/truncation.md), rejected, or mangled. The unit that gets closest to the reader's count in software is the [grapheme cluster](grapheme-cluster.md), which is what to reach for when a limit or a cursor has to behave the way a person expects. The two are not the same: a grapheme is a unit of a writing system, and Unicode uses the word "cluster" to show that a grapheme cluster is something different.<sup>4</sup>

Keep grapheme, [glyph](../fonts/glyph.md), and [code point](code-point.md) distinct and most of the confusion dissolves: the grapheme is the unit of writing, the glyph is a drawn shape, and the code point is a stored number.

***

## References

**Parent:** [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md)

### Related terms and mentions

<details>

<summary>To count text as a reader does: which unit do you use? (5)</summary>

* [Character](character.md): the basic unit of text that software stores. A form can count seven of them in a name whose owner counts five units, and then refuse the name
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Say there that a limit follows what the reader counts, and that the database needs room for more characters than that
* [Grapheme cluster](grapheme-cluster.md): what a reader counts as one character, worked out by software. It is the closest that software comes to a grapheme, so use it for limits
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Ask the people who write it what counts as one unit, because the answer is theirs and not the software's
* [Truncation](../internationalization-and-localization/truncation.md): cutting text short to fit. A cut that counts characters can stop in the middle of a grapheme, and then a name looks misspelled

</details>

<details>

<summary>To choose the right word: is it writing, sound, shape or number? (4)</summary>

* [Code point](code-point.md): the number Unicode gives a character. One grapheme can have one number or several, so do not use the two words for the same thing
* [Glyph](../fonts/glyph.md): the shape a font holds. An upright `a` and a slanted `a` are two glyphs and one grapheme in English
* [Phoneme](../../language-terms/linguistics/phoneme.md): the smallest unit of sound that can change one word into another. Sounds and graphemes do not always match: "read" is spelled in one way and said in two
* [Unicode](unicode.md): the standard that gives every character a number. Its glossary gives "grapheme" two meanings, so write "grapheme cluster" when you mean what a reader sees as one character

</details>

<details>

<summary>Backlinks: 6 pages that link to Grapheme</summary>

**Text encoding & character terms (1):** [Grapheme cluster](grapheme-cluster.md)

**Writing systems & script terms (2):** [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md)

**Language & linguistic terms (1):** [Phoneme](../../language-terms/linguistics/phoneme.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (1):** [Glyph](../fonts/glyph.md)

</details>

### Further learning

* Foundations: [Grapheme (Unicode Glossary)](https://www.unicode.org/glossary/#grapheme)

## Cited sources

1. "A minimally distinctive unit of writing in the context of a particular writing system" - Unicode Glossary: Grapheme, sense 1 [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
2. "‹b› and ‹d› are distinct graphemes in English writing systems because there exist distinct words like big and dig. Conversely, a lowercase italiform letter a and a lowercase Roman letter a are not distinct graphemes because no word is distinguished on the basis of these two different forms" - Unicode Glossary: Grapheme [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
3. "What a user thinks of as a character" - Unicode Glossary: Grapheme, sense 2 [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
4. "The term cluster is used to emphasize that the term grapheme is used differently in linguistics" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
