---
term: Virama
slug: virama
aliases:
  - halant
  - halanta
  - hasanta
  - pulli
keywords:
  - halant
  - halanta
  - hasanta
  - pulli
level: advanced
depth: core
summary: >-
  A virama is a mark in Brahmic scripts that cancels the vowel sound built into
  a consonant.
related:
  - mark
  - conjunct
  - reph
  - matra
  - complex-text-layout
  - abugida
  - brahmic-scripts
  - devanagari
  - font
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

# Virama

## Definition

A virama is a mark in [Brahmic scripts](brahmic-scripts.md) that cancels the vowel sound built into a consonant.

For example, in [Devanagari](devanagari.md) `क` (ka) plus a virama gives `क्` (a bare k); `क्` plus `त` (ta) then forms the conjunct `क्त` (kta).

### Why it matters in design systems

A virama is a kind of [mark](mark.md). In an [abugida](abugida.md), each consonant carries a built-in vowel, and the virama (called halant in Hindi) strips that vowel to leave a bare consonant. In scripts such as Devanagari it also does double duty: placed between two consonants, it asks the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) software to join them into a [conjunct](conjunct.md) form.<sup>1</sup> Depending on the [font](../../programming-terms/fonts/font.md) and context, the virama may show as a small visible stroke or be absorbed into the combined conjunct shape. That makes it the small but pivotal control behind much Devanagari conjunct formation and [reordering](../../programming-terms/text-shaping-and-layout/reordering.md).

***

## References

**Parent:** [Mark](mark.md)

**Also called:**

* Halant: the name often used in Hindi. It can mean the consonant that has lost its vowel as well as the mark. See the [Unicode Standard](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
* Halanta: the name Unicode gives to this mark in some scripts, such as [Dives Akuru](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-15/)
* Hasanta: the name used for this mark in the Syloti Nagri script, as on [Omniglot](https://www.omniglot.com/writing/syloti.htm)
* Pulli: the name used in Tamil, given in the [Unicode glossary](https://www.unicode.org/glossary/#virama)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (5)</summary>

* [Abugida](abugida.md): a type of script where each consonant comes with a built-in vowel. A virama removes that vowel and leaves only the consonant
* [Brahmic scripts](brahmic-scripts.md): a family of related scripts, and many of them use a virama. In Tamil it usually stays visible as a dot, and in Devanagari it often joins two consonants
* [Devanagari script](devanagari.md): a script where a virama can join consonants. `क` with a virama is `क्`, and adding `त` makes `क्त`
* [Mark](mark.md): a symbol that changes or goes with another symbol. A virama is the kind of mark that cancels a built-in vowel
* [Matra](matra.md): a mark that changes the vowel built into a consonant to a different one. A virama removes that vowel and does not add another

</details>

<details>

<summary>To show it on screen: what does it need to look right? (6)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Tools differ in how well they do it, so test a word with a virama early
* [Conjunct](conjunct.md): a joined form of two or more consonants. In scripts such as Devanagari, a virama between two consonants asks software to make one
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Depending on the font, a virama may be a small visible stroke or disappear into a conjunct
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In Devanagari, a virama after the consonant ra can lead to this, as in `कर्म`
* [Reph](reph.md): a small hook that the consonant ra can become in some Indic scripts. In Devanagari `कर्म`, a virama is stored after the ra, but the reader sees only the hook
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. The font can have a conjunct, but software has to act on the virama to show it

</details>

<details>

<summary>Backlinks: 16 pages that link to Virama</summary>

**Writing systems & script terms (9):** [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [Mark](mark.md) · [Nukta](nukta.md) · [Reph](reph.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md)

**Font terms (3):** [Font](../../programming-terms/fonts/font.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md)

**Internationalization & localization terms (1):** [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

## Cited sources

1. "Halant (Virama) - The character used after a consonant to "strip" it of it's inherent vowel." ... "A syllable containing halant characters may be shaped with no visible halant signs by using different consonant forms or conjuncts instead." - Microsoft: Developing OpenType Fonts for Devanagari Script [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
