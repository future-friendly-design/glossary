---
term: Diacritic
slug: diacritic
aliases:
  - diacritical mark
  - accent
keywords:
  - diacritical mark
  - accent
level: foundational
depth: core
summary: >-
  A diacritic is a small mark added to a symbol to change its pronunciation or
  meaning.
related:
  - mark
  - tone-mark
  - combining-mark
  - character
  - precomposed-character
  - normalization
  - font
child_of: mark
status: voice-passed
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Diacritic (Wikipedia)
    url: https://en.wikipedia.org/wiki/Diacritic
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Diacritic

## Definition

A diacritic is a small mark added to a symbol to change its pronunciation or meaning.<sup>1</sup>

For example, the cedilla mark under the "c" in "façade" is a diacritic.

### Why it matters in design systems

A diacritic is a kind of [mark](mark.md), it attaches to a [symbol](symbol.md) within a [script](script.md) rather than standing on its own. Placed above, below, or through the symbol, it can signal stress, a different vowel sound, or [tone](tone-mark.md), and it can tell apart two words that would otherwise look the same.

Like all marks, when a diacritic is added to a symbol, the individual piece of text often takes up more space. When working with digital text, [fonts](../../programming-terms/fonts/font.md) supporting symbols with diacritic marks may require larger [line height](../../design-terms/typography/line-height.md) values to avoid clipping.

For software, there are known issues with the way accented text is stored. [Unicode](../../programming-terms/text-in-software/unicode.md), the standard that gives every [character](../../programming-terms/text-in-software/character.md) (their term for a symbol) a unique number, describes accented text as being stored as a [precomposed character](../../programming-terms/text-in-software/precomposed-character.md), or as the plain letter plus a separate [combining mark](../../programming-terms/text-in-software/combining-mark.md).

So "café" can be stored two different ways that look identical on screen. Getting accented text to match comes back to [normalization](../../programming-terms/text-in-software/normalization.md), where the computer rewrites the text into one standard form.<sup>2</sup>

***

## References

**Parent:** [Mark](mark.md)

**Also called:**

* Accent: an everyday word, for marks such as the one in é. The [Unicode glossary](https://www.unicode.org/glossary/#accent_mark) has it as "accent mark"
* Diacritical mark: the longer name, also given in the [Unicode glossary](https://www.unicode.org/glossary/#diacritic)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (4)</summary>

* [Mark](mark.md): a symbol that changes or goes with another symbol. A diacritic is one kind of mark
* [Script](script.md): a set of symbols, marks and rules for writing. Languages that share a script can need different diacritics: Vietnamese can put two on the same vowel, where French puts one
* [Symbol](symbol.md): one visual element of a script. A diacritic is added to one, such as the "c" in "façade"
* [Tone mark](tone-mark.md): a diacritic that shows the tone of a syllable. In some languages, a different tone makes a different word

</details>

<details>

<summary>To show it on screen: what does it need to look right? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of letters and marks. It needs the diacritics your languages use, and the instructions for placing them, so test real words
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. With too little, a diacritic can be cut off

</details>

<details>

<summary>To store and search text: how is it saved, and will it match? (5)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software counts. The é in "café" can count as one or as two, which matters when a field has a length limit
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. In é, the accent can be saved as a character of its own, after a plain "e"
* [Normalization](../../programming-terms/text-in-software/normalization.md): rewrites text into one form. Without it, a search for "café" can miss a "café" that was saved in a different way
* [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md): one character with the accent already built in, so é counts as one. It looks the same on screen as an "e" with a separate accent
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It allows more than one way to save the same accented letter, so two that look alike may not match

</details>

<details>

<summary>Backlinks: 37 pages that link to Diacritic</summary>

**Writing systems & script terms (12):** [Alphabet](alphabet.md) · [Armenian script](armenian-script.md) · [Cyrillic script](cyrillic.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Harakat](harakat.md) · [Latin script](latin-script.md) · [Mark](mark.md) · [Nukta](nukta.md) · [Punctuation mark](punctuation-mark.md) · [Symbol](symbol.md) · [Tone mark](tone-mark.md)

**Language & linguistic terms (1):** [Pidgin](../linguistics/pidgin.md)

**Typography (5):** [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Legibility](../../design-terms/typography/legibility.md) · [Line height](../../design-terms/typography/line-height.md) · [x-height](../../design-terms/typography/x-height.md)

**Font terms (4):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [SIL fonts](../../programming-terms/fonts/sil.md)

**Internationalization & localization terms (4):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Text encoding & character terms (9):** [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Enclosing mark](../../programming-terms/text-in-software/enclosing-mark.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Unicode Standard](../../programming-terms/text-in-software/unicode-standard.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Diacritic (Wikipedia)](https://en.wikipedia.org/wiki/Diacritic)

## Cited sources

1. "A mark applied or attached to a symbol to create a new symbol that represents a modified or new value." - Unicode Glossary: Diacritic [https://www.unicode.org/glossary/#diacritic](https://www.unicode.org/glossary/#diacritic)
2. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence." - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
