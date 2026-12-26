---
term: Tsheg
slug: tsheg
aliases:
  - tsek
  - syllable dot
keywords:
  - tsek
  - syllable dot
level: intermediate
depth: core
summary: >-
  The tsheg is a punctuation symbol used in Tibetan script to separate
  syllables.
related:
  - complex-text-layout
  - stacking-script
  - punctuation-mark
child_of: punctuation-mark
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Tibetan Script Resources (W3C)
    url: https://www.w3.org/TR/tibt-lreq/
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Tsheg

## Definition

The tsheg is a punctuation symbol used in Tibetan script to separate syllables.

For example, the dot between the syllables in [Tibetan](tibetan-script.md) `བོད་ཡིག` is a tsheg.

### Why it matters in design systems

Tibetan does not put spaces between words. Instead a tsheg marks the boundary between syllables, and the unit of text between two tshegs is called a tsheg-bar.<sup>1</sup> Because many Tibetan words are a single syllable, the tsheg often behaves much like a space.

So for a [design system](../../design-terms/design-system.md), the tsheg is what line breaking has to key on instead of a space; it marks syllables, so it does not show where words end. A non-breaking variant also exists, so the layout engine has to treat the two differently when deciding where a line may break. That makes Tibetan another case where [segmentation](../../programming-terms/text-in-software/segmentation.md) cannot follow Latin assumptions, part of [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md).

***

## References

**Parent:** [Punctuation mark](punctuation-mark.md)

**Also called:**

* Tsek: another way to write the Tibetan name in Latin letters. [Unicode](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-13/) uses it, and gives "tsheg" beside it

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (3)</summary>

* [Punctuation mark](punctuation-mark.md): a symbol that structures text and stands alone. The tsheg is one, but it often behaves like a space, because many Tibetan words are one syllable
* [Stacking script](stacking-script.md): a script that puts some consonants in a vertical stack, such as Tibetan. The dot separates syllables, so a stack stays whole when lines break there
* [Tibetan script](tibetan-script.md): puts this dot between syllables, as in བོད་ཡིག, and no spaces between words. Software that looks for spaces will not find where to wrap

</details>

<details>

<summary>To wrap, search and shorten text: where can it be split? (3)</summary>

* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Tibetan needs it to build its stacks, so test the stacks as well as the line breaks at the tsheg
* [Design system](../../design-terms/design-system.md): write down that Tibetan lines break mainly at the tsheg. There is a second kind of tsheg that does not allow a break, so developers need to know about both
* [Segmentation](../../programming-terms/text-in-software/segmentation.md): dividing text into units such as words. The tsheg shows where a syllable ends but not where a word ends, so do not use it to count words

</details>

<details>

<summary>Backlinks: 8 pages that link to Tsheg</summary>

**Writing systems & script terms (5):** [Brahmic scripts](brahmic-scripts.md) · [Punctuation mark](punctuation-mark.md) · [Script rules](script-rules.md) · [Stacking script](stacking-script.md) · [Tibetan script](tibetan-script.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Text encoding & character terms (1):** [Segmentation](../../programming-terms/text-in-software/segmentation.md)

</details>

### Further learning

* Foundations: [Tibetan Script Resources (W3C)](https://www.w3.org/TR/tibt-lreq/)

## Cited sources

1. "Words boundaries are not indicated. However, Tibetan words are made up of one or more units called tsheg-bar which are basically equivalent to phonological syllables. The tsheg-bar units are separated using ་ U+0F0B TIBETAN MARK INTERSYLLABIC TSHEG." - Tibetan Script Resources (W3C) [https://www.w3.org/TR/tibt-lreq/](https://www.w3.org/TR/tibt-lreq/)
