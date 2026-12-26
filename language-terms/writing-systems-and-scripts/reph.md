---
term: Reph
slug: reph
aliases: []
level: advanced
depth: core
summary: >-
  In some South Asian (Indic) Brahmic scripts, a reph is the above-base form the
  consonant ra takes when it is the initial symbol in a consonant cluster.
related:
  - conjunct
  - matra
  - reordering
  - shirorekha
  - virama
  - mark
  - script-rules
child_of: mark
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Devanagari Script (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/devanagari
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Reph

## Definition

In some South Asian (Indic) Brahmic scripts, a reph is the above-base form the consonant ra takes when it is the initial symbol in a consonant cluster.<sup>1</sup> A cluster is two or more consonants that come together with no vowel between them. It's a common example of a [script](script.md)'s [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) rule in action.

For example, in [Devanagari](devanagari.md) `कर्म` (karma), the ra that begins the cluster र्म is not drawn as a full consonant but as a small hook-like shape, the reph, sitting above the next consonant, ma.<sup>2</sup>

### Why it matters in design systems

On a multi-language website, a Devanagari word is stored in the order its [characters](../../programming-terms/text-in-software/character.md) are typed (क, र, [virama](virama.md), म), but it is not shown in that order: the reph moves up to sit above म. So a [design system](../../design-terms/design-system.md) supporting Devanagari can't treat the stored order of text as the displayed order of text.

Displaying a reph correctly on a website requires both a [font](../../programming-terms/fonts/font.md) that includes the reph form of the ra symbol and a [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) that performs the [glyph](../../programming-terms/fonts/glyph.md) substitution and reorders the cluster of [symbols](symbol.md) to position the reph.

It's important to remember that supporting another [language](../linguistics/language.md) in a design system isn't limited to translation. Some [writing systems](writing-system.md) have [script rules](script-rules.md), such as reordering (reph is one example), [joining](joining.md), and [stacking](stacking-script.md), that require the system to handle [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md), not just translated strings. Even among languages that share the same script, each adds its own language-specific rules, defined in its [orthography](orthography.md), that can place further requirements on the design system.

***

## References

**Parent:** [Mark](mark.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (8)</summary>

* [Conjunct](conjunct.md): a joined form of two or more consonants with no vowel between them. A reph comes from a group of consonants like this, when ra is first
* [Devanagari script](devanagari.md): one of the scripts that have a reph. In `कर्म` (karma), the reph is the small hook above म
* [Joining](joining.md): a script rule where symbols connect and change shape, as in Arabic. Like a reph, joining needs a tool that does text shaping
* [Script](script.md): a set of symbols, marks and rules for writing. A reph is found in some Indic scripts, such as Devanagari
* [Script rules](script-rules.md): say how the symbols of a script behave. A reph is an example of a rule about the order symbols appear in
* [Stacking script](stacking-script.md): a script that arranges the consonants of a cluster from top to bottom, as Tibetan does. A reph comes from a different rule, called reordering
* [Symbol](symbol.md): one visual element of a script. A reph is another form of one symbol, the consonant ra
* [Virama](virama.md): a mark that cancels the vowel built into a consonant. In `कर्म`, a virama is stored between the ra and the म

</details>

<details>

<summary>To show it on screen: what does it need to look right? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. Characters are usually stored in the order they are typed, so in `कर्म` the ra is stored before म
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Placing a reph is part of that work
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Choose one that includes the reph form of ra
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. For a reph, software replaces the usual shape of ra with a small hook
* [Matra](matra.md): a vowel mark added to a consonant. Some matras also appear in a different place from where they are stored, so test one word with a left-side matra and one with a reph
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. If a reph appears in the wrong place, do not retype the text, because the stored order is probably correct
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It swaps the shape of ra for the reph and moves it into place

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (5)</summary>

* [Brahmic scripts](brahmic-scripts.md): a family of related scripts of South and Southeast Asia. Only some of them have a reph, so do not expect one in every script
* [Design system](../../design-terms/design-system.md): where teams share design decisions. One that supports Devanagari cannot expect text to appear in the order it is stored
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. To support a language written in Devanagari, translate the words and check that a reph appears correctly
* [Orthography](orthography.md): the rules one language has for using a script. Check them as well as the script rules, such as the one for a reph
* [Writing system](writing-system.md): a script together with the orthography of one language. Some have script rules, such as the one for a reph, that software has to follow

</details>

<details>

<summary>Backlinks: 11 pages that link to Reph</summary>

**Writing systems & script terms (4):** [Conjunct](conjunct.md) · [Matra](matra.md) · [Script rules](script-rules.md) · [Virama](virama.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

</details>

### Further learning

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

## Cited sources

1. "A nonspacing combining mark glyph form of U+0930 र DEVANAGARI LETTER RA positioned above or attached to the upper part of a base glyph form. This form is also known as repha." ... "Similar, special rendering behavior of cluster-initial RA is noted in other scripts of India." - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
2. "Reph - The above-base form of the letter "Ra" that is used in Devanagari when "Ra" is the first consonant in the syllable and is not the base consonant." - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
