---
term: Unicode Standard
slug: unicode-standard
aliases:
  - The Unicode Standard
keywords:
  - The Unicode Standard
level: foundational
depth: core
summary: >-
  The Unicode Standard is the published specification that defines Unicode,
  maintained by the Unicode Consortium.
related:
  - unicode
  - code-point
  - noto-fonts
child_of: unicode
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: The Unicode Standard, current version (unicode.org)
    url: https://www.unicode.org/versions/latest/
    type: authority
license: CC-BY-4.0
tags:
  - reference-sources
---

# Unicode Standard

## Definition

The Unicode Standard is the published specification that defines [Unicode](unicode.md), maintained by the Unicode Consortium.

It is one document set in four parts: the core specification, the code charts, the Unicode Standard Annexes, and the Unicode Character Database.<sup>1</sup>

### Why it matters in design systems

Those four parts do different jobs, and knowing which one answers your question saves a lot of searching. The core specification gives the general principles, requirements for conformance, and guidelines for implementers. The code charts show representative [glyphs](../fonts/glyph.md) for all the Unicode [characters](character.md). The annexes, each a separate numbered document covering one aspect of text in detail, supply the information that anyone building conforming software is required to follow. The Character Database supplies the normative and informative data implementers need.<sup>2</sup>

When an entry here explains how text is segmented, normalized, or laid out in two directions at once, it is citing an annex, and those annexes are the closest thing the field has to a shared rulebook. If you ever need to settle an argument about how text should behave, this is where the answer lives.

The standard is versioned, and the version matters more than it looks. The current release is Unicode 18.0.0, published 2026 September 16,<sup>3</sup> which added 13,007 characters for a total of 172,808.<sup>4</sup> A character existing in the standard is the starting line, not the finish: newly encoded [scripts](../../language-terms/writing-systems-and-scripts/script.md) still need [fonts](../fonts/font.md) drawn, keyboards built, and operating system support shipped before anyone can actually use them, which is why an encoding date and a usable date can be years apart. When you are supporting a recently encoded script, check what your platforms and fonts actually implement rather than assuming the standard's coverage is available to you.

The Unicode Consortium was founded in 1988 and incorporated in 1991.<sup>5</sup>

***

## References

**Parent:** [Unicode](unicode.md)

### Related terms and mentions

<details>

<summary>To settle a question about text: which document has the answer? (7)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): left-to-right and right-to-left text in one line. When a price or a name lands in the wrong place in an Arabic sentence, look at the rules for the order, in Annex #9
* [Character](character.md): the basic unit of text that software stores. The Unicode Character Database lists facts about each one, for software to read
* [Collation](../internationalization-and-localization/collation.md): the rules for putting text in order. They are not in this standard. Look for Unicode Technical Standard #10, a separate document
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. The code charts show one example shape for each character, and your font may draw it in another way
* [Grapheme cluster](grapheme-cluster.md): what a reader counts as one character. Annex #29 says where one ends, so a team can name its "extended grapheme clusters" as the unit for a limit
* [Normalization](normalization.md): rewriting text into one consistent form. Annex #15 defines four forms, so say which one you mean, such as NFC
* [Segmentation](segmentation.md): dividing text into characters, words or sentences. Annex #29 has rules for this too, and says that finding words in Thai needs a dictionary or something like it

</details>

<details>

<summary>To use a script that was just added: what is still missing? (4)</summary>

* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. A new version of the standard adds no shapes to the fonts you already have
* [Noto fonts](../fonts/noto-fonts.md): a collection of free fonts that aims to cover every script in Unicode. Look here for a font, and check that the script is in it, because the newest ones may not be
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. It can be in the standard for years before people have the fonts and keyboards to use it
* [SIL fonts](../fonts/sil.md): a collection of free fonts for languages that most fonts do not support well. Look here too when your own font has no shapes for a script

</details>

<details>

<summary>Backlinks: 12 pages that link to Unicode Standard</summary>

**Text encoding & character terms (3):** [Code point](code-point.md) · [Grapheme cluster](grapheme-cluster.md) · [Unicode](unicode.md)

**Writing systems & script terms (3):** [Featural script](../../language-terms/writing-systems-and-scripts/featural-alphabet.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md)

**Font terms (4):** [Font](../fonts/font.md) · [Glyph](../fonts/glyph.md) · [Noto fonts](../fonts/noto-fonts.md) · [SIL fonts](../fonts/sil.md)

**Internationalization & localization terms (1):** [Collation](../internationalization-and-localization/collation.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [The Unicode Standard, current version (unicode.org)](https://www.unicode.org/versions/latest/)

## Cited sources

1. "Version 18.0 of the Unicode Standard consists of: The core specification / The code charts for this version / The Unicode Standard Annexes / The Unicode Character Database (UCD)" - Unicode 18.0.0, Technical Overview [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
2. "The core specification gives the general principles, requirements for conformance, and guidelines for implementers. The code charts show representative glyphs for all the Unicode characters. The Unicode Standard Annexes supply detailed normative information about particular aspects of the standard. The Unicode Character Database supplies normative and informative data for implementers to allow them to implement the Unicode Standard" - Unicode 18.0.0, Technical Overview [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
3. "Unicode® 18.0.0 / 2026 September 16" - Unicode 18.0.0 [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
4. "Unicode 18.0 adds 13,007 characters, for a total of 172,808 characters" - Unicode 18.0.0 [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
5. "Founded in 1988, incorporated in 1991" - About Unicode, Unicode Consortium [https://home.unicode.org/about/](https://home.unicode.org/about/)
