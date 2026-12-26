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
status: voice-passed
version_added: 0.1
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

For example, the cedilla mark under the `c` in `façade` is a diacritic.

### Why it matters in design systems

A diacritic is a kind of [mark](mark.md), it attaches to a [symbol](symbol.md) within a [script](script.md) rather than standing on its own. Placed above, below, or through the symbol, it can signal stress, a different vowel sound, or [tone](tone-mark.md), and it can tell apart two words that would otherwise look the same.

Like all marks, when a diacritic is added to a symbol, the individual piece of text often takes up more space. When working with digital text, [fonts](../../programming-terms/fonts/font.md) supporting symbols with diacritic marks may require larger [line height](../../design-terms/typography/line-height.md) values to avoid clipping.

For software, there are known issues with the way accented text is stored. [Unicode](../../programming-terms/text-in-software/unicode.md), the standard that gives every [character](../../programming-terms/text-in-software/character.md) (their term for a symbol) a unique number, describes accented text as being stored as a [precomposed character](../../programming-terms/text-in-software/precomposed-character.md), or as the plain letter plus a separate [combining mark](../../programming-terms/text-in-software/combining-mark.md).

So `café` can be stored two different ways that look identical on screen. Getting accented text to match and count correctly comes back to [normalization](../../programming-terms/text-in-software/normalization.md), where the computer rewrites the text into one standard form.<sup>2</sup>

***

### Related terms and mentions

[Abjad](abjad.md) · [Alphabet](alphabet.md) · [Armenian script](armenian-script.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Character](../../programming-terms/text-in-software/character.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Cyrillic script](cyrillic.md) · [Descender](../../design-terms/typography/descender.md) · [Font](../../programming-terms/fonts/font.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Greek script](greek-script.md) · [Harakat](harakat.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Keyboard layout](../../programming-terms/internationalization-and-localization/keyboard-layout.md) · [Latin script](latin-script.md) · [Legibility](../../design-terms/typography/legibility.md) · [Line height](../../design-terms/typography/line-height.md) · [Mark](mark.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Nukta](nukta.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Punctuation mark](punctuation-mark.md) · [Script](script.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Symbol](symbol.md) · [Tone mark](tone-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md) · [Writing systems & scripts](./)

### Further reading

* Foundations: [Diacritic (Wikipedia)](https://en.wikipedia.org/wiki/Diacritic)

### Sources

1. "A mark applied or attached to a symbol to create a new symbol that represents a modified or new value." - Unicode Glossary: Diacritic [https://www.unicode.org/glossary/#diacritic](https://www.unicode.org/glossary/#diacritic)
2. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence." - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
