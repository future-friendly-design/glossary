---
term: Matra
slug: matra
aliases:
  - dependent vowel
keywords:
  - dependent vowel
level: advanced
depth: core
summary: >-
  A matra is a mark added to a consonant in a Brahmic script to write the vowel
  that goes with it.
related:
  - mark
  - reordering
  - conjunct
  - reph
  - complex-text-layout
  - abugida
  - brahmic-scripts
  - devanagari
  - unicode
child_of: mark
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Matra

## Definition

A matra is a mark added to a consonant in a [Brahmic script](brahmic-scripts.md) to write the vowel that goes with it.

For example, the i-matra in [Devanagari](devanagari.md) `कि` (ki) is typed after `क` but displays to its left.

### Why it matters in design systems

A matra is a kind of [mark](mark.md): it attaches to a consonant rather than standing on its own. In an [abugida](abugida.md) such as Devanagari, each consonant already carries a built-in vowel, and a matra changes it to a different one. A matra can sit to the left, right, above, or below the consonant.

"Matra" is the word from the Devanagari tradition. [Unicode](../../programming-terms/text-in-software/unicode.md) calls the same thing a dependent vowel.<sup>1</sup> Other Brahmic scripts have their own names for it.

For software, the key point is order. A matra is typed after its consonant but may display before it, so the program laying out the text has to move it into the right visual spot. That [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) is a hallmark of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): typed order cannot be assumed to equal display order.<sup>2</sup>

***

## References

**Parent:** [Mark](mark.md)

**Also called:**

* Dependent vowel: the name in the [Unicode glossary](https://www.unicode.org/glossary/#matra). Unicode uses this name for vowel marks in [other scripts](https://www.unicode.org/glossary/#dependent_vowel) too, such as Arabic and Hebrew

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (4)</summary>

* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel. A matra changes that vowel to a different one
* [Brahmic scripts](brahmic-scripts.md): the family of scripts that use matras. Where a matra goes can differ from script to script, so test each script and do not copy from Devanagari
* [Devanagari script](devanagari.md): one of the Brahmic scripts, used for Hindi and other languages. The word "matra" comes from the Devanagari tradition
* [Mark](mark.md): a symbol that changes or goes with another symbol. A matra is a kind of mark, and it attaches to a consonant

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (5)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. If a left-side matra appears on the right, a tool skipped this work, and a new font will not help
* [Conjunct](conjunct.md): a joined form of two or more consonants. To test a font and a tool, type a Devanagari word that has both a conjunct and a left-side matra, such as हिन्दी
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Some matras are typed after the consonant but appear before it, as in `कि`
* [Reph](reph.md): a small hook that the consonant ra can become in some Indic scripts. A reph moves too, so test one word with a left-side matra and one with a reph
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. In Unicode, a matra is called a dependent vowel

</details>

<details>

<summary>Backlinks: 22 pages that link to Matra</summary>

**Writing systems & script terms (14):** [Abugida](abugida.md) · [Alphasyllabary](alphasyllabary.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [Mark](mark.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [Reph](reph.md) · [Shirorekha](shirorekha.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Virama](virama.md)

**Font terms (2):** [GSUB](../../programming-terms/fonts/gsub.md) · [OpenType](../../programming-terms/fonts/opentype.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md)

**Text encoding & character terms (3):** [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

## Cited sources

1. "A dependent vowel in an Indic script." - Unicode Glossary: Matra [https://www.unicode.org/glossary/#matra](https://www.unicode.org/glossary/#matra)
2. "a CV syllable with a dependent vowel is always encoded as a consonant letter C followed by a vowel sign V in the memory representation" ... "When the dependent vowel Ivs is used to override the inherent vowel of a syllable, it is always written to the extreme left of the orthographic syllable." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
