---
term: Conjunct
slug: conjunct
aliases:
  - conjunct consonant
  - ligature consonant
keywords:
  - conjunct consonant
  - ligature consonant
level: advanced
depth: core
summary: >-
  A conjunct is a combined consonant cluster glyph in Indic scripts, formed when
  consonants join without a vowel between them.
related:
  - matra
  - reph
  - shirorekha
  - stacking-script
  - complex-text-layout
  - virama
  - ligature
child_of: ligature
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

# Conjunct

## Definition

A conjunct is a combined consonant cluster [glyph](../../programming-terms/fonts/glyph.md) in Indic scripts, formed when consonants join without a vowel between them.

For example, in [Devanagari](devanagari.md), क (ka) plus a [virama](virama.md) plus ष (sha) forms the single conjunct क्ष (kṣa).

### Why it matters in design systems

In [scripts](script.md) like Devanagari, when two or more consonants meet with no vowel between them (the absence is marked by a [virama](virama.md), the [mark](mark.md) that cancels a consonant's built-in vowel), they typically merge into a single conjunct form instead of standing as separate letters.<sup>1</sup>

To a [font](../../programming-terms/fonts/font.md), that merge is often drawn by rendering the first consonant in a reduced half-form and attaching the next, sometimes stacking them vertically. A [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) selects which conjuncts form through [OpenType](../../programming-terms/fonts/opentype.md) rules,<sup>2</sup> and which clusters join depends on the [language](../linguistics/language.md) and the font.<sup>3</sup>

So for a [design system](../../design-terms/design-system.md), a font that contains the consonants is necessary but not sufficient. Producing the right conjunct needs the cluster forms and the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) logic to pick them, which is why conjuncts are a core piece of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) and not something an app can fake by placing glyphs in typed order.

***

## References

**Parent:** [Ligature](../../programming-terms/fonts/ligature.md)

**Also called:**

* Conjunct consonant: a longer name, used by [Omniglot](https://www.omniglot.com/writing/devanagari.htm) and other pages about Indic scripts

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (7)</summary>

* [Devanagari script](devanagari.md): one of the scripts that use conjuncts. In the word हिन्दी ("Hindi"), two consonants join into the conjunct न्द
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Which consonants join into a conjunct can depend on the language, as well as the font
* [Mark](mark.md): a symbol that changes or goes with another symbol. One mark, the virama, shows that there is no vowel between the consonants of a conjunct
* [Reph](reph.md): a form the consonant ra can take when it comes first in a group of consonants. In `कर्म`, ra becomes a small hook above म, not a full letter beside it
* [Script](script.md): a set of symbols, marks and rules for writing. Indic scripts do not all use conjuncts in the same way: Tamil has very few, so check each script
* [Stacking script](stacking-script.md): a script that arranges the consonants of a cluster from top to bottom. Some conjuncts are drawn as a stack too
* [Virama](virama.md): a mark that cancels the vowel built into a consonant. In Devanagari, `क`, a virama and `ष` make the conjunct `क्ष`

</details>

<details>

<summary>To show it on screen: what does it need to look right? (10)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Forming conjuncts is a main part of that work
* [Design system](../../design-terms/design-system.md): where teams share design decisions, such as which font to use. For conjuncts, the font and the shaping software both have to be right
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. A font can have all the consonants and still not have the conjuncts
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A font can cover every Devanagari letter and still not form the conjuncts, so test real words
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A conjunct can be one merged shape, or a half-form of the first consonant beside the next one, so check real words in your font
* [Matra](matra.md): a mark that changes the vowel of a consonant. To test a font and a tool, type a Devanagari word that has both a conjunct and a left-side matra, such as हिन्दी
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. Its rules tell software which conjuncts to make
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Different tools can use different engines, so check that conjuncts form in every tool your team uses
* [Shirorekha](shirorekha.md): the line along the top of a word in Devanagari and related scripts. It has to stay joined across a conjunct
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, the consonants do not join into a conjunct

</details>

<details>

<summary>Backlinks: 26 pages that link to Conjunct</summary>

**Writing systems & script terms (13):** [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Devanagari script](devanagari.md) · [Matra](matra.md) · [Ol Chiki script](ol-chiki.md) · [Reph](reph.md) · [Script rules](script-rules.md) · [Shirorekha](shirorekha.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Virama](virama.md) · [Warang Citi script](warang-citi.md)

**Typography (1):** [Letter spacing](../../design-terms/typography/letter-spacing.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (7):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md)

**Text shaping & layout terms (3):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md)

</details>

### Further learning

* Foundations: [Developing OpenType Fonts for Devanagari Script (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/devanagari)

## Cited sources

1. "Consonant conjuncts (aka 'conjuncts') - Ligatures of two or more consonants." ... "Halant (Virama) - The character used after a consonant to “strip” it of it's inherent vowel." - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
2. "Apply OpenType GSUB font features to get the correct glyph shape" ... "Apply feature 'cjct' to substitute conjunct forms." - Developing OpenType Fonts for Devanagari Script (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/devanagari](https://learn.microsoft.com/en-us/typography/script-development/devanagari)
3. "Under normal circumstances, a consonant cluster is depicted with a conjunct glyph if such a glyph is available in the current font." ... "Not every writing system that employs this script uses all of these forms" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
