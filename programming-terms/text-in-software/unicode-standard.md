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

It is one document set in four parts: the core specification, the code charts, the Unicode Standard Annexes, and the Unicode Character Database.<sup>1</sup> The Unicode Consortium was founded in 1988 and incorporated in 1991.<sup>2</sup>

### Why it matters in design systems

Those four parts do different jobs, and knowing which one answers your question saves a lot of searching. The core specification gives the general principles, and the rules that software has to follow before anybody can say that it conforms to the standard. The code charts show an example [glyph](../fonts/glyph.md) for each Unicode [character](character.md). The Character Database holds data about each character, for software to read.<sup>3</sup> Each annex is a separate numbered document with the detailed rules for one aspect of text. Software does not have to follow all of them: the rules for dividing text, for example, are defaults that it can change.<sup>4</sup>

When an entry here explains how text is segmented, normalized, or laid out in two directions at once, it usually cites an annex. For a question of that kind, look there first.

The standard is versioned, and the version matters more than it looks. The current release is Unicode 18.0.0, published 2026 September 16,<sup>5</sup> which added 13,007 characters for a total of 172,808.<sup>6</sup> Being in the standard is only the first step. A newly added [script](../../language-terms/writing-systems-and-scripts/script.md) usually still needs [fonts](../fonts/font.md), keyboards, and support in operating systems before most people can use it.<sup>7</sup> So when you support a script that was added a short time ago, check that your platforms and your fonts support it too.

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
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Annex #29 says where one ends, so a team can name its "extended grapheme clusters" as the unit for a limit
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

<summary>Backlinks: 8 pages that link to Unicode Standard</summary>

**Text encoding & character terms (3):** [Code point](code-point.md) · [Grapheme cluster](grapheme-cluster.md) · [Unicode](unicode.md)

**Writing systems & script terms (3):** [Featural script](../../language-terms/writing-systems-and-scripts/featural-alphabet.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md)

**Internationalization & localization terms (1):** [Collation](../internationalization-and-localization/collation.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [The Unicode Standard, current version (unicode.org)](https://www.unicode.org/versions/latest/)

## Cited sources

1. "Version 18.0 of the Unicode Standard consists of" ... "The core specification" ... "The code charts for this version" ... "The Unicode Standard Annexes" ... "The Unicode Character Database (UCD)" - Unicode 18.0.0, Technical Overview [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
2. "Founded in 1988, incorporated in 1991" - About Unicode, Unicode Consortium [https://home.unicode.org/about/](https://home.unicode.org/about/)
3. "The core specification gives the general principles, requirements for conformance, and guidelines for implementers. The code charts show representative glyphs for all the Unicode characters. The Unicode Standard Annexes supply detailed normative information about particular aspects of the standard. The Unicode Character Database supplies normative and informative data for implementers to allow them to implement the Unicode Standard" - Unicode 18.0.0, Technical Overview [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
4. "the Unicode Standard does not restrict the ways in which implementations can produce these divisions. However, it does provide conformance clauses to enable implementations to clearly describe their behavior in relation to the default behavior" - Unicode Standard Annex #29: Unicode Text Segmentation, section 2 [https://www.unicode.org/reports/tr29/#Conformance](https://www.unicode.org/reports/tr29/#Conformance)
5. "2026 September 16" - Unicode 18.0.0 [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
6. "Unicode 18.0 adds 13,007 characters, for a total of 172,808 characters" - Unicode 18.0.0 [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
7. "The reason you don't see the characters as expected is most likely because you need to install a font that covers the set of Unicode characters you are trying to see" ... "older operating systems do not provide expected support for some new characters" ... "this usually loads a keyboard and installs any required fonts" - Unicode FAQ: Basic Questions [https://www.unicode.org/faq/basic\_q.html](https://www.unicode.org/faq/basic_q.html)
