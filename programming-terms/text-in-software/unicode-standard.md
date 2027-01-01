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
updated: 2027-01-01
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

Unicode gives [characters](character.md) their numbers, and the standard is where those numbers and their rules are written down. For example, it says that é has the number `U+00E9`, shows an example of how the letter looks, and says that "e" followed by a separate [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) is another way to store it. The Consortium is a nonprofit organization, and [the current version](https://www.unicode.org/versions/latest/) is free to read on its website.

It has four parts,<sup>1</sup> and each one answers another kind of question:

| Part | What it holds | When you need it |
| --- | --- | --- |
| Core specification | General rules, and chapters about the [scripts](../../language-terms/writing-systems-and-scripts/script.md) | To read how a script works |
| Code charts | One example shape for each character, with its number | To look up a character that you see |
| Annexes | Extra documents. Each one has a number, and most have the rules for one job. Annex #29 is about dividing text, and Annex #9 about lines that mix two directions | To name a rule in a specification, so that a developer can find it |
| Unicode Character Database | Facts about each character, in files for software | Developers use it. You do not have to open it |

New versions add characters. Version 18.0, of September 2026,<sup>2</sup> added 13,007, for a total of 172,808.<sup>3</sup> A new version can change a rule too. Since version 15.1, of 2023, the Hindi क्ष counts as one [grapheme cluster](grapheme-cluster.md), roughly what a reader counts as one character. Before that, it counted as two.<sup>4</sup>

When a script is in the standard, people still cannot always write or read it on a screen. That also takes [fonts](../fonts/font.md), keyboards, and support in the devices that people have.<sup>5</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), the Unicode Standard is part of the rules behind your code and your fonts, and is related to the scripts that you support and to the devices that people use. It matters because a phone or a browser can be older than the characters that somebody types, or not have a font for them. So your team has to decide, for each script you support, whether to choose a font that people's devices already have, or to send one with your product. Then people see their own words, and not boxes. To decide, look up the version that added the script, on the page of [supported scripts](https://www.unicode.org/standard/supported.html). The newer the version, the less you can rely on a device to have a font for the script.

Say your product supports Mundari, a [language](../../language-terms/linguistics/language.md) of India. It is written in several scripts,<sup>6</sup> and one of them, Nag Mundari, came into Unicode with version 15.0, in September 2022.<sup>7</sup> So the team tests the devices. In December 2026, a designer opens a page with real words on a Mac. The Mac has a font for it, and Chrome shows the letters. Firefox shows boxes, on the same computer, also when the code names that font.<sup>8</sup> One box on one device that you support is enough to decide.

So the team sends a font with the product. The designer chooses one, such as Noto Sans Nag Mundari from the [Noto fonts](../fonts/noto-fonts.md). A developer makes the page load the font file, and does not only write its name in the code. In our test, Firefox then showed the letters too.<sup>8</sup> The developer checks the finished page on the oldest phone and computer that you support, and in each browser. No box may be left. Choose devices that do not have a font for the script, because a font that is only named can look right on the others, as in Chrome. This shows whether letters are missing, and not whether their shapes are right. So somebody who reads Mundari looks at the words too.

A font is not the only thing to test. All the characters of a script this new are outside the first [plane](plane-bmp.md), and code can cut them in two ([surrogate pair](surrogate-pair.md)). So save a word and open it again: it has to be the same. The page on surrogate pairs has texts for the parts of your product that take a text apart.

For a newer script, there may be nothing to choose from yet. Garay, a script of West Africa, came with version 16.0, in September 2024.<sup>9</sup> In our test, both browsers showed boxes, and Google Fonts had no Noto font for it.<sup>8</sup> Then ask the people who write it which font they use.

The version belongs in a specification when a rule has changed. Write, for example, "extended grapheme clusters, Annex #29, version 15.1 or later". Then a developer knows which rules to look for. The changes of each version are at the end of the annex, under "Modifications".

***

## References

**Parent:** [Unicode](unicode.md)

### Related terms and mentions

<details>

<summary>To settle a question about text: which document has the answer? (8)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): left-to-right and right-to-left text in one line. When a price or a name lands in the wrong place in an Arabic sentence, look at the rules for the order, in Annex #9
* [Character](character.md): the basic unit of text that software stores. The Unicode Character Database lists facts about each one, for software to read
* [Collation](../internationalization-and-localization/collation.md): the rules for putting text in order. They are not in this standard. Look for Unicode Technical Standard #10, a separate document
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. The standard says which letters with an accent are the same text in two ways of storing them, so a search can treat them as one
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. The code charts show one example shape for each character, and your font may draw it in another way
* [Grapheme cluster](grapheme-cluster.md): roughly what a reader counts as one character. Annex #29 says where one ends, so a team can name its "extended grapheme clusters" as the unit for a limit
* [Normalization](normalization.md): rewriting text into one consistent form. Annex #15 defines four forms, so say which one you mean, such as NFC
* [Segmentation](segmentation.md): dividing text into characters, words or sentences. Annex #29 has rules for this too, and says that finding words in Thai needs a dictionary or something like it

</details>

<details>

<summary>To support a script that was added a short time ago: what is still missing? (8)</summary>

* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Write there, for each script, whether the product sends a font, or uses one that you chose from the fonts on people's devices
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. A new version of the standard adds no shapes to the fonts you already have
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. It can have more than one script, as Mundari does, so ask people which one they read before you look for a font
* [Noto fonts](../fonts/noto-fonts.md): a collection of free fonts that aims to cover every script in Unicode. Look here for a font, and check that the script is in it, because the newest ones may not be
* [Plane / Basic Multilingual Plane](plane-bmp.md): one part of the range of Unicode's numbers. Every script added since 2012 is outside the first part, so an old database setting may not save it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. It can be in the standard for years before people have the fonts and keyboards to use it
* [SIL fonts](../fonts/sil.md): a collection of free fonts for languages that most fonts do not support well. Look here too when your own font has no shapes for a script
* [Surrogate pair](surrogate-pair.md): two code units that hold one character. Every character of a script this new is stored as one in JavaScript, so a cut by a count can break any word

</details>

<details>

<summary>Backlinks: 9 pages that link to Unicode Standard</summary>

**Text encoding & character terms (3):** [Code point](code-point.md) · [Grapheme cluster](grapheme-cluster.md) · [Unicode](unicode.md)

**Writing systems & script terms (3):** [Featural script](../../language-terms/writing-systems-and-scripts/featural-alphabet.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Logographic](../../language-terms/writing-systems-and-scripts/logographic.md)

**Font terms (1):** [Tofu](../fonts/tofu.md)

**Internationalization & localization terms (1):** [Collation](../internationalization-and-localization/collation.md)

**Browse by topic (1):** [Reference sources](../../terms/reference-sources.md)

</details>

### Further learning

* Foundations: [The Unicode Standard, current version (unicode.org)](https://www.unicode.org/versions/latest/)

## Cited sources

1. "The core specification gives the general principles, requirements for conformance, and guidelines for implementers. The code charts show representative glyphs for all the Unicode characters. The Unicode Standard Annexes supply detailed normative information about particular aspects of the standard. The Unicode Character Database supplies normative and informative data for implementers to allow them to implement the Unicode Standard" - Unicode 18.0.0, Technical Overview [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
2. "2026 September 16" - Unicode 18.0.0 [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
3. "Unicode 18.0 adds 13,007 characters, for a total of 172,808 characters" - Unicode 18.0.0 [https://www.unicode.org/versions/Unicode18.0.0/](https://www.unicode.org/versions/Unicode18.0.0/)
4. "Reissued for Unicode 15.1.0", dated 2023-08-16, is the first version with rule GB9c: "Do not break within certain combinations with Indic\_Conjunct\_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 43 [https://www.unicode.org/reports/tr29/tr29-43.html](https://www.unicode.org/reports/tr29/tr29-43.html)
5. "The reason you don't see the characters as expected is most likely because you need to install a font that covers the set of Unicode characters you are trying to see" ... "older operating systems do not provide expected support for some new characters" ... "this usually loads a keyboard and installs any required fonts" - Unicode FAQ: Basic Questions [https://www.unicode.org/faq/basic\_q.html](https://www.unicode.org/faq/basic_q.html)
6. "Mundari may be written in Devanagari, Bengali, and Oriya scripts, as well as Nag Mundari (also known as Mundari Bani)" - Mundari orthography notes, by Richard Ishida [https://r12a.github.io/scripts/nagm/unr](https://r12a.github.io/scripts/nagm/unr)
7. "Nag Mundari, a modern script used to write Mundari, a language spoken in India" - Unicode 15.0.0, dated "2022 September 13" [https://www.unicode.org/versions/Unicode15.0.0/](https://www.unicode.org/versions/Unicode15.0.0/)
8. Our own test, December 2026, in Chrome 159 and Firefox 162, on a Mac, with the first three letters of each script. The Mac comes with Noto Sans Nag Mundari. Firefox showed boxes when the CSS only named the font, and the letters when the page loaded the same file with `@font-face`. Google Fonts was asked for Noto Sans Garay and Noto Serif Garay, and had neither
9. "Garay is a modern-use script from West Africa" - Unicode 16.0.0, dated "2024 September 10" [https://www.unicode.org/versions/Unicode16.0.0/](https://www.unicode.org/versions/Unicode16.0.0/)
