---
term: Nukta
slug: nukta
aliases: []
level: advanced
depth: core
summary: >-
  A nukta is a dot-shaped mark added below a consonant in many Indic scripts to
  extend the script to sounds the base letters do not cover.
related:
  - matra
  - virama
  - diacritic
  - mark
  - combining-mark
  - devanagari
  - precomposed-character
  - normalization
child_of: diacritic
status: voice-passed
version_added: 0.1
updated: 2026-06-25T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Nuqta (Wikipedia)
    url: https://en.wikipedia.org/wiki/Nuqta
    type: authority
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Nukta

## Definition

A nukta is a dot-shaped mark added below a consonant in many Indic scripts to extend the script to sounds the base letters do not cover.

For example, in [Devanagari](devanagari.md) `क` (ka) plus a nukta becomes `क़` (qa), a sound that mainly came in through loanwords.

### Why it matters in design systems

A nukta (the word means "dot") is a small [combining mark](../../programming-terms/text-in-software/combining-mark.md) that sits beneath a consonant and changes the sound it represents, letting an [abugida](abugida.md) such as Devanagari write extra sounds, many borrowed from other [languages](../linguistics/language.md), without inventing entirely new shapes. It belongs to the same family of attached marks as the vowel mark ([matra](matra.md)) and the vowel-killer ([virama](virama.md)). For software, two practical points follow. A base letter plus a nukta can often also be stored as a single [precomposed character](../../programming-terms/text-in-software/precomposed-character.md),<sup>1</sup> so the same word can exist in two forms that need [normalization](../../programming-terms/text-in-software/normalization.md) to match.<sup>2</sup> And the nukta is one more combining [mark](mark.md) that the software laying out the text has to position correctly, since the standard encodes it immediately after its consonant.<sup>3</sup>

***

## References

**Parent:** [Diacritic](diacritic.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (4)</summary>

* [Diacritic](diacritic.md): a small mark that changes the sound or meaning of a symbol. A nukta does this too, because it changes the sound of a consonant
* [Mark](mark.md): a symbol that changes or goes with another symbol. A nukta is a dot-shaped mark that sits below a consonant
* [Matra](matra.md): a mark that writes a vowel. Like a nukta, a matra attaches to a consonant, but a nukta changes the consonant's own sound
* [Virama](virama.md): a mark that cancels the vowel built into a consonant. A nukta does not do that: `क़` is "qa", and still has its vowel

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (4)</summary>

* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel. A nukta lets an abugida such as Devanagari write extra sounds
* [Brahmic scripts](brahmic-scripts.md): a family of related scripts of South and Southeast Asia. Many of the scripts of India use a nukta, but not every script in the family does, so check each one
* [Devanagari script](devanagari.md): one of the scripts that use a nukta, as in `क़` (qa). Its font needs instructions for the nukta as well as shapes for the letters
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Many of the sounds written with a nukta were borrowed from other languages

</details>

<details>

<summary>To store and search text: how is it saved, and will it match? (3)</summary>

* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. A nukta can be stored this way, right after its consonant
* [Normalization](../../programming-terms/text-in-software/normalization.md): rewrites text into one form, so that a word stored with a separate nukta matches the same word stored with precomposed characters
* [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md): one character with the mark already built in. A consonant with a nukta can often be stored this way, or as two characters

</details>

<details>

<summary>Backlinks: 5 pages that link to Nukta</summary>

**Writing systems & script terms (2):** [Devanagari script](devanagari.md) · [Mark](mark.md)

**Text encoding & character terms (3):** [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md)

</details>

### Further learning

* Foundations: [Nuqta (Wikipedia)](https://en.wikipedia.org/wiki/Nuqta)

## Cited sources

1. "Many precomposed characters using a nukta diacritic in the Bangla/Bengali, Devanagari, Gurmukhi, or Odia/Oriya scripts, mostly consisting of additions to the core set of letters for those scripts." - Unicode Standard Annex #15: Unicode Normalization Forms [https://www.unicode.org/reports/tr15/](https://www.unicode.org/reports/tr15/)
2. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence." - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
3. "The nukta sign, which modifies a consonant form, is placed immediately after the consonant in the memory representation and is attached to that consonant in rendering." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
