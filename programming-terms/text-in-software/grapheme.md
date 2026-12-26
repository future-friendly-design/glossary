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
status: voice-passed
version_added: 0.1
updated: 2026-08-04T00:00:00.000Z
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

### Related terms and mentions

[Character](character.md) · [Code point](code-point.md) · [Design system](../../design-terms/design-system.md) · [Glyph](../fonts/glyph.md) · [Grapheme cluster](grapheme-cluster.md) · [Language](../../language-terms/linguistics/language.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Phoneme](../../language-terms/linguistics/phoneme.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Truncation](../internationalization-and-localization/truncation.md) · [Unicode](unicode.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Text encoding & character terms](./)

### Further reading

* Foundations: [Grapheme (Unicode Glossary)](https://www.unicode.org/glossary/#grapheme)

### Sources

1. "A minimally distinctive unit of writing in the context of a particular writing system" - Unicode Glossary: Grapheme, sense 1 [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
2. "‹b› and ‹d› are distinct graphemes in English writing systems because there exist distinct words like big and dig. Conversely, a lowercase italiform letter a and a lowercase Roman letter a are not distinct graphemes because no word is distinguished on the basis of these two different forms" - Unicode Glossary: Grapheme [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
3. "What a user thinks of as a character" - Unicode Glossary: Grapheme, sense 2 [https://www.unicode.org/glossary/#grapheme](https://www.unicode.org/glossary/#grapheme)
4. "The term cluster is used to emphasize that the term grapheme is used differently in linguistics" - Unicode Standard Annex #29: Unicode Text Segmentation [https://www.unicode.org/reports/tr29/](https://www.unicode.org/reports/tr29/)
