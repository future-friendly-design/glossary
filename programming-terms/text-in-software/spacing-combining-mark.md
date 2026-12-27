---
term: Spacing combining mark
slug: spacing-combining-mark
aliases:
  - spacing mark
keywords:
  - spacing mark
level: advanced
depth: core
summary: A spacing combining mark is a character that attaches to a character before it and takes up its own width on the line, rather than sitting only above or below that character.
related:
  - combining-mark
  - mark
  - character
  - enclosing-mark
  - matra
  - grapheme-cluster
  - brahmic-scripts
  - devanagari
  - unicode
child_of: combining-mark
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Spacing Mark (Unicode Glossary)
    url: https://www.unicode.org/glossary/#spacing_mark
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Spacing combining mark

## Definition

A spacing combining mark is a [character](character.md) that attaches to a character before it and takes up its own width on the line, rather than sitting only above or below that character.

For example, in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) the consonant `क` (ka) plus the aa-mark `ा` becomes `का` (kaa); this [mark](../../language-terms/writing-systems-and-scripts/mark.md) sits to the right and takes its own width. Others sit to the left: in `कि` (ki), the mark `ि` is shown before the consonant and stored after it.<sup>1</sup>

### Why it matters in design systems

Not every attaching mark sits above or below the symbol it belongs to. In many scripts of South and Southeast Asia, some vowel marks are written beside the consonant, sitting on the line. In Devanagari and many others, such a mark is still one part of a single written unit, and the computer stores it as a separate character attached to the one before it. But it takes up room of its own, which an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) usually does not.

That is the spacing combining mark. A [combining mark](combining-mark.md) is any character that attaches to one before it. [Unicode](unicode.md) sorts combining marks into three kinds, and this is the kind with a width of its own. Its short name there is `Mc`.<sup>2</sup> These are common in [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md), where many vowel marks ([matra](../../language-terms/writing-systems-and-scripts/matra.md)s) sit beside the consonant and occupy real horizontal space. Code that counts every combining mark as having no width leaves too little room for them, so the end of a label can be cut off. The consonant and its mark still usually count as one [grapheme cluster](grapheme-cluster.md), one unit as far as a reader is concerned, not two.<sup>3</sup>

***

## References

**Parent:** [Combining mark](combining-mark.md)

**Also called:**

* Spacing mark: the name in the [Unicode glossary](https://www.unicode.org/glossary/#spacing_mark)

### Related terms and mentions

<details>

<summary>To make room for it: how much wider does the text get? (5)</summary>

* [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md): a family of scripts used across South and Southeast Asia. These marks are common in them, so test the width of a label with real words in each one you support
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. `का` takes more room than `क`, although both are one unit for a reader
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. An accent usually adds no width and this kind of mark does, so a test with `é` does not show the difference
* [Matra](../../language-terms/writing-systems-and-scripts/matra.md): the mark for a vowel in a Brahmic script. Many sit beside the consonant and need room there, and others sit above or below it
* [Unicode](unicode.md): the standard that gives every character a number. It puts these marks in a class of their own, `Mc`, so ask a developer to measure text that has them, or a label can be too narrow

</details>

<details>

<summary>To count, cut or select text: what belongs together? (3)</summary>

* [Character](character.md): the basic unit of text that software stores. The mark is one of its own, so `का` counts as two in the code
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. It usually holds the consonant and its mark, so a cursor has to pass both in one step
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. When a cut leaves out a vowel mark, the reader sees another syllable

</details>

<details>

<summary>Backlinks: 4 pages that link to Spacing combining mark</summary>

**Text encoding & character terms (3):** [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Grapheme cluster](grapheme-cluster.md)

**Writing systems & script terms (1):** [Mark](../../language-terms/writing-systems-and-scripts/mark.md)

</details>

### Further learning

* Foundations: [Spacing Mark (Unicode Glossary)](https://www.unicode.org/glossary/#spacing_mark)

## Cited sources

1. "Some Indic vowel signs are rendered to the left of a consonant letter or consonant cluster, even though their logical order in the Unicode encoding follows the consonant letter" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
2. Unicode's Mark category (M) is "Mn | Mc | Me": Mn is "a nonspacing combining mark (zero advance width)", Mc "a spacing combining mark (positive advance width)" and Me "an enclosing combining mark" - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
3. The rule "Do not break before SpacingMarks" applies to extended grapheme clusters, the default kind, and the definition of SpacingMark names some spacing marks that "are specifically excluded", such as U+102B MYANMAR VOWEL SIGN TALL AA - Unicode Standard Annex #29: Grapheme Cluster Boundary Rules [https://www.unicode.org/reports/tr29/#Grapheme\_Cluster\_Boundary\_Rules](https://www.unicode.org/reports/tr29/#Grapheme_Cluster_Boundary_Rules)
