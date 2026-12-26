---
term: Stacking script
slug: stacking-script
aliases:
  - vertical stacking
  - stacked consonants
keywords:
  - vertical stacking
  - stacked consonants
level: advanced
depth: core
summary: >-
  A stacking script follows a script rule that vertically arranges the symbols
  within a consonant cluster.
related:
  - conjunct
  - reordering
  - complex-text-layout
  - tsheg
  - script
child_of: script
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Tibetan Layout Requirements (W3C)
    url: https://www.w3.org/TR/tlreq/
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Stacking script

## Definition

A stacking script follows a script rule that vertically arranges the symbols within a consonant cluster. A cluster is two or more consonants that come together with no vowel between them. This stacking is independent of [text direction](text-direction.md), which can still run horizontally.

For example, the Tibetan script writes the word རྒྱུད (rgyud, "string") as an initial stack of three consonants read top to bottom: ra on top, the main consonant ga in the middle, and ya below, with the vowel u beneath the stack and a suffix consonant da to the right. The stack is vertical, yet the line runs left to right.<sup>1</sup>

Like all script rules, stacking is available to any [language](../linguistics/language.md) using the [script](script.md) in its [writing system](writing-system.md).

While this glossary doesn't cover every script, here are some to be aware of that have a stacking script rule. You can select a linked term to navigate to its glossary page.

| Script                       | Languages          | How stacking works here                                                                                                         | Example |
| ---------------------------- | ------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ------- |
| [Tibetan](tibetan-script.md) | Tibetan, Dzongkha  | Subjoined consonant forms pile below a root consonant, and a superscript consonant can sit above it.                            | རྒྱུད   |
| Khmer                        | Khmer, Pali        | A second consonant takes a subscript form, called coeng, written below the base consonant.                                      | ស្ន     |
| Myanmar                      | Burmese, Mon       | A second consonant is written below the first to mark a cluster with no vowel between them, mostly in words borrowed from Pali. | ဗុဒ္ဓ   |

### Why it matters in design systems

For a [design system](../../design-terms/design-system.md) to support stacking scripts, it has typographic and font design decisions to consider, as well as functional requirements on the development side.

Displaying a stacking script correctly requires both a [font](../../programming-terms/fonts/font.md) that includes the stacked forms of the consonant [glyphs](../../programming-terms/fonts/glyph.md) and a [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) that assembles those separate glyphs into one vertical shape.<sup>2</sup>

Because a stack piles several consonants into one shape, it is taller than a single consonant and needs more vertical room. Set your [line height](../../design-terms/typography/line-height.md) tall enough that the tallest stacks are not clipped.

Because the stack is assembled rather than placed in sequence, this is a [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) behaviour, in the same family as [joining](joining.md) and [reordering](../../programming-terms/text-shaping-and-layout/reordering.md). Stacking is just one of a script's [script rules](script-rules.md); each language that uses the script also has its own [orthography](orthography.md), the language-specific spelling and punctuation rules that apply on top of the script's behaviour.

***

## References

**Parent:** [Script](script.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (5)</summary>

* [Conjunct](conjunct.md): a shape made when consonants join with no vowel between them, in Indic scripts. Some are drawn as a stack and others side by side, so test real words
* [Joining](joining.md): a different script rule, where letters connect to the letters beside them. Joining limits letter spacing, and stacking affects line height
* [Script](script.md): a set of symbols, marks and rules for writing. Scripts stack in different ways, so what works for Tibetan has to be tested again for Khmer
* [Script rules](script-rules.md): say how the symbols of a script behave. Stacking is only one of them, so look up the others too, such as which way the script runs
* [Text direction](text-direction.md): the script rule that says which way text runs. A stack is vertical, but the line is not: Tibetan still runs left to right

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (5)</summary>

* [Language](../linguistics/language.md): the rule comes from the script, but words differ. In Burmese, stacks are mostly in words borrowed from Pali, so an ordinary sentence may not test them
* [Orthography](orthography.md): the rules one language has for using a script. Stacks that look right do not prove that the spelling and punctuation fit the language
* [Tibetan script](tibetan-script.md): can put one consonant above the main one and others below it. A single row of plain consonants will not show whether your line height is enough
* [Tsheg](tsheg.md): the dot between syllables in the Tibetan script. Break lines mainly at this dot, because a break in the middle of a stack splits the syllable
* [Writing system](writing-system.md): a script together with the orthography of one language. If its script stacks, the font, the software and the line height all have to support that

</details>

<details>

<summary>To show it on screen: what does it need to look right? (7)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. How well tools support it varies, so test stacks early in each one
* [Design system](../../design-terms/design-system.md): a line height chosen for Latin can be too small here. Decide a value for each script, using real words with tall stacks
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. It can hold every consonant and still lack the stacked forms, so look at a real stack before you choose
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Consonants shown side by side, not in a stack, can mean the shapes are there but were not put together
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. Measure with the tallest stacks, or they can be cut off or run into the next line
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. A mark on the wrong side of its consonant is a problem with this, not with stacking
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that builds the stack from the shapes in the font. A good font is not enough if the tool you use does not do this step

</details>

<details>

<summary>Backlinks: 17 pages that link to Stacking script</summary>

**Writing systems & script terms (8):** [Brahmic scripts](brahmic-scripts.md) · [Conjunct](conjunct.md) · [Devanagari script](devanagari.md) · [Reph](reph.md) · [Script rules](script-rules.md) · [Text direction](text-direction.md) · [Tibetan script](tibetan-script.md) · [Tsheg](tsheg.md)

**Typography (1):** [Line height](../../design-terms/typography/line-height.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (2):** [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md)

**Internationalization & localization terms (1):** [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

</details>

### Further learning

* Foundations: [Tibetan Layout Requirements (W3C)](https://www.w3.org/TR/tlreq/)

## Cited sources

1. "A syllable with an initial stack of three consonants plus a vowel sign. followed by a suffix consonant (to the right)." ... "Tibetan text runs left to right in horizontal lines." - Tibetan script notes (r12a.github.io) [https://r12a.github.io/scripts/tibt/bo.html](https://r12a.github.io/scripts/tibt/bo.html)
2. "Code point before a consonant or independent vowel, which causes the formation of the subscript form of that letter." ... "Apply feature 'blwf' to get below based ligatures or below base RegShift." ... "The Uniscribe Khmer shaping engine processes text in stages." - Developing OpenType Fonts for Khmer Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/khmer](https://learn.microsoft.com/en-us/typography/script-development/khmer)
