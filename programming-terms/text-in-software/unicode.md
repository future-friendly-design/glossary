---
term: Unicode
slug: unicode
aliases: []
level: foundational
depth: core
summary: >-
  Unicode is the standard that aims to give every character in the world's
  scripts a unique number.
related:
  - code-point
  - character-encoding
  - utf-8
  - plane-bmp
  - characters-encoding
child_of: characters-encoding
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Unicode (Unicode Glossary)
    url: https://www.unicode.org/glossary/#unicode
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Unicode

## Definition

Unicode is the standard that aims to give every [character](character.md) in the world's scripts a unique number.<sup>1</sup>

### Why it matters in design systems

A computer can only store numbers, so somewhere there has to be a list saying which number means which character. Before Unicode, different [language](../../language-terms/linguistics/language.md) communities worked from different lists, and text moved between systems by luck: open a file with the wrong list loaded and the wrong characters come out. Unicode's contribution is a single agreement: one number per character, the same number everywhere, providing a uniform means for storing, searching, and interchanging text in any language.<sup>2</sup> That number is a [code point](code-point.md), and the full range runs from 0 to 10FFFF, about 1.1 million positions.<sup>3</sup>

What Unicode does not do is just as important, and skipping it causes most of the confusion in this area. Unicode assigns the numbers. Writing those numbers into a file is a separate step, the job of a [character encoding](character-encoding.md) such as [UTF-8](utf-8.md). Unicode defines three of these encodings,<sup>4</sup> so the word "Unicode" does not tell you which one a file uses. It does not draw anything either: the shapes on screen come from a [font](../fonts/font.md), and a font covers only the characters it was drawn for. So "we support Unicode" is a claim about your data model, not about whether a person's name will render. Text can be encoded perfectly and still show as empty boxes because the font has no [glyph](../fonts/glyph.md) for it.

For a [design system](../../design-terms/design-system.md), Unicode is the layer that makes the rest of the work possible rather than the layer that finishes it. Deciding to store text as Unicode is table stakes. The decisions that follow, which fonts cover which [scripts](../../language-terms/writing-systems-and-scripts/script.md), how text is counted and sorted, whether [shaping](../text-shaping-and-layout/text-shaping.md) is required, are the ones with visible consequences, and Unicode is what lets you reason about them at all.

Unicode is developed and maintained by the Unicode Consortium.<sup>5</sup> The published specification, its versions, and the annexes this glossary cites throughout are covered separately under [Unicode Standard](unicode-standard.md).

***

## References

**Parent:** [Characters, encoding & text model](../../terms/characters-encoding.md)

### Related terms and mentions

<details>

<summary>To show a name: Unicode has the characters, so why is it not on the screen? (5)</summary>

* [Character](character.md): the basic unit of text that Unicode numbers. Software saves the character and not its shape, so a name can be saved correctly and still not appear
* [Font](../fonts/font.md): the file that holds the shapes software uses to show text. It covers only some of the characters in Unicode, so check it for each script you support
* [Glyph](../fonts/glyph.md): the shape a font holds for a character. Unicode gives each character a number and does not draw it, so the shape always comes from a font
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step that picks shapes from a font and places them. When it goes wrong, every Arabic letter can be there and still not connect to the next
* [Tofu](../fonts/tofu.md): the empty box that appears when no available font has a shape for a character. The name is usually still stored correctly, so add a font and do not type it again

</details>

<details>

<summary>To store a name: what do you still have to choose, so that it does not come back as odd characters? (3)</summary>

* [Character encoding](character-encoding.md): the way the numbers are written into a file. A tool that reads a UTF-8 file with an older encoding turns `é` into `Ã©`, so ask every tool which encoding it uses
* [Code point](code-point.md): the number itself, written like `U+00E9`. When a character is wrong, ask a developer for the numbers of the stored text, because the screen does not show them
* [UTF-8](utf-8.md): the encoding to ask for in files and on the web. "We use Unicode" does not say that a tool uses it, so name UTF-8 in your specification

</details>

<details>

<summary>To support a language: what does Unicode leave to you? (6)</summary>

* [CLDR](../internationalization-and-localization/cldr.md): a shared collection of data about languages. Unicode has the characters of a date, and CLDR says whether the day or the month comes first in each place
* [Collation](../internationalization-and-localization/collation.md): the rules for putting text in order. A list sorted by Unicode numbers puts `Zorn` before `anna`, so ask for the rules of a language
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Decide there which font shows which script, because storing text as Unicode does not settle it
* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. Its characters can all be in Unicode while people still have no keyboard to type them
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. One that was added a short time ago may still have no font on your readers' devices
* [Unicode Standard](unicode-standard.md): the published specification. Look up the version that added a script, and then check whether your platforms support that version

</details>

<details>

<summary>Backlinks: 72 pages that link to Unicode</summary>

**Text encoding & character terms (18):** [Character](character.md) · [Character encoding](character-encoding.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Combining mark](combining-mark.md) · [Enclosing mark](enclosing-mark.md) · [Full-width](full-width.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Normalization](normalization.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Segmentation](segmentation.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md)

**Writing systems & script terms (36):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Matra](../../language-terms/writing-systems-and-scripts/matra.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Pictographic](../../language-terms/writing-systems-and-scripts/pictographic.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (3):** [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Sign language](../../language-terms/linguistics/sign-language.md) · [SILICON](../../language-terms/linguistics/silicon.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (6):** [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Glyph](../fonts/glyph.md) · [Noto fonts](../fonts/noto-fonts.md) · [OpenType](../fonts/opentype.md) · [SIL fonts](../fonts/sil.md)

**Internationalization & localization terms (6):** [Case mapping](../internationalization-and-localization/case-mapping.md) · [CLDR](../internationalization-and-localization/cldr.md) · [ICU](../internationalization-and-localization/icu.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Truncation](../internationalization-and-localization/truncation.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Browse by topic (1):** [Characters, encoding & text model](../../terms/characters-encoding.md)

</details>

### Further learning

* Foundations: [Unicode (Unicode Glossary)](https://www.unicode.org/glossary/#unicode)

## Cited sources

1. "The Unicode Consortium provides a large, single character set that aims to include all the characters needed for any writing system in the world" - Character encodings: Essential concepts, W3C Internationalization [https://www.w3.org/International/articles/definitions-characters/](https://www.w3.org/International/articles/definitions-characters/); "The Unicode Standard provides a unique number for every character, no matter what platform, device, application or language" - What is Unicode?, Unicode Consortium [https://www.unicode.org/standard/WhatIsUnicode.html](https://www.unicode.org/standard/WhatIsUnicode.html)
2. "Unicode provides a uniform means for storing, searching, and interchanging text in any language" - Unicode Glossary: Unicode [https://www.unicode.org/glossary/#unicode](https://www.unicode.org/glossary/#unicode)
3. "the codespace consists of the integers from 0 to 10FFFF16, comprising 1,114,112 code points available for assigning the repertoire of abstract characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "The Unicode Standard provides three distinct encoding forms for Unicode characters, using 8-bit, 16-bit, and 32-bit units. These are named UTF-8, UTF-16, and UTF-32" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, section 2.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
5. "Unicode is developed and maintained by the Unicode Consortium" - Unicode Glossary: Unicode [https://www.unicode.org/glossary/#unicode](https://www.unicode.org/glossary/#unicode)
