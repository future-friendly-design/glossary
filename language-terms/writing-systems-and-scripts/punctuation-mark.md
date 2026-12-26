---
term: Punctuation mark
slug: punctuation-mark
aliases: []
level: foundational
depth: core
summary: >-
  A punctuation mark is a symbol such as a comma, period, or question mark that
  structures written text rather than representing a sound.
related:
  - mark
  - symbol
  - diacritic
  - combining-mark
  - glyph
  - orthography
  - script
  - character
  - unicode
child_of: symbol
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Standard Annex #44: General Category Values'
    url: https://www.unicode.org/reports/tr44/#General_Category_Values
    type: code
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Punctuation mark

## Definition

A punctuation mark is a [symbol](symbol.md) such as a comma, period, or question mark that structures written text rather than representing a sound.

For example, Spanish opens a question with an inverted `¿` and closes it with `?`.

### Why it matters in design systems

Punctuation shares the word "[mark](mark.md)" but not the sense: unlike a [combining mark](../../programming-terms/text-in-software/combining-mark.md) or a [diacritic](diacritic.md), a punctuation mark does not modify another symbol, it stands alone. The reason it matters: punctuation is genuinely [language](../linguistics/language.md) and [script](script.md) specific, which is easy to forget when English defaults are baked into a product. Which symbols are used, how quotation marks look, whether a question mark is reversed or a sentence-ender is a different [character](../../programming-terms/text-in-software/character.md): these are part of a language's [orthography](orthography.md), not universal constants. Greek even marks a question with a different symbol, and many scripts have their own quotation conventions, so punctuation is not one fixed set. [Unicode](../../programming-terms/text-in-software/unicode.md), the standard that gives every [character](../../programming-terms/text-in-software/character.md) a number, sorts punctuation into its own group, kept separate from letters and from the marks that attach to other symbols.<sup>1</sup>

***

## References

**Parent:** [Symbol](symbol.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (3)</summary>

* [Diacritic](diacritic.md): a small mark added to another symbol, such as the accent in `é`. A punctuation mark is not added to a symbol
* [Mark](mark.md): a symbol that changes or goes with another symbol. A punctuation mark shares the word "mark", but it stands alone
* [Symbol](symbol.md): one visual element of a script. A punctuation mark is a symbol that structures text and does not stand for a sound

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (5)</summary>

* [Bidirectional text](bidirectional-text.md): text with both directions in one line. A punctuation mark there can land on the wrong side, so test an Arabic phrase that ends in an exclamation mark inside an English sentence
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Each one can have its own punctuation, such as the `¿` that opens a question in Spanish
* [Orthography](orthography.md): the rules one language has for using a script. Punctuation is part of these rules, such as how quotation marks look
* [Script](script.md): a set of symbols, marks and rules for writing. Many scripts have their own quotation marks, so punctuation is not one fixed set
* [Tsheg](tsheg.md): the punctuation symbol that separates syllables in Tibetan. Lines mainly break at it, so it does a job that a space does in English

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (4)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. The Arabic question mark and the Ethiopic full stop are characters of their own, so the translated text has to use them
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. A punctuation mark does not attach to another character
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Another font can change how a question mark looks, but it cannot turn it into the Arabic one
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It puts punctuation in a group of its own, apart from letters and combining marks

</details>

<details>

<summary>Backlinks: 11 pages that link to Punctuation mark</summary>

**Writing systems & script terms (3):** [Armenian script](armenian-script.md) · [Mark](mark.md) · [Tsheg](tsheg.md)

**Typography (1):** [Measure](../../design-terms/typography/measure.md)

**Font terms (2):** [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md)

**Text encoding & character terms (5):** [Character](../../programming-terms/text-in-software/character.md) · [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Unicode Standard Annex #44: General Category Values](https://www.unicode.org/reports/tr44/#General_Category_Values)

## Cited sources

1. Unicode sorts punctuation into its own General Category group (P), separate from letters (L) and marks (M) - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
