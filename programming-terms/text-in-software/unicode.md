---
term: Unicode
slug: unicode
aliases: []
level: foundational
depth: core
summary: >-
  Unicode is the standard that gives every character in the world's writing
  systems a unique number.
related:
  - code-point
  - character-encoding
  - utf-8
  - plane-bmp
status: voice-passed
version_added: 0.1
updated: 2026-08-04T00:00:00.000Z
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

Unicode is the standard that gives every [character](character.md) in the world's writing systems a unique number.<sup>1</sup>

### Why it matters in design systems

A computer can only store numbers, so somewhere there has to be a list saying which number means which character. Before Unicode, different [language](../../language-terms/linguistics/language.md) communities worked from different lists, and text moved between systems by luck: open a file with the wrong list loaded and the wrong characters come out. Unicode's contribution is a single agreement: one number per character, the same number everywhere, providing a uniform means for storing, searching, and interchanging text in any language.<sup>2</sup> That number is a [code point](code-point.md), and the full range runs from 0 to 10FFFF, about 1.1 million positions.<sup>3</sup>

What Unicode does not do is just as important, and skipping it causes most of the confusion in this area. Unicode assigns the numbers. Writing those numbers into a file is a separate step, the job of a [character encoding](character-encoding.md) such as [UTF-8](utf-8.md). Unicode defines three of these encodings,<sup>4</sup> so the word "Unicode" does not tell you which one a file uses. It does not draw anything either: the shapes on screen come from a [font](../fonts/font.md), and a font covers only the characters it was drawn for. So "we support Unicode" is a claim about your data model, not about whether a person's name will render. Text can be encoded perfectly and still show as empty boxes because the font has no [glyph](../fonts/glyph.md) for it.

For a [design system](../../design-terms/design-system.md), Unicode is the layer that makes the rest of the work possible rather than the layer that finishes it. Deciding to store text as Unicode is table stakes. The decisions that follow, which fonts cover which [scripts](../../language-terms/writing-systems-and-scripts/script.md), how text is counted and sorted, whether [shaping](../text-shaping-and-layout/text-shaping.md) is required, are the ones with visible consequences, and Unicode is what lets you reason about them at all.

Unicode is developed and maintained by the Unicode Consortium.<sup>5</sup> The published specification, its versions, and the annexes this glossary cites throughout are covered separately under [Unicode Standard](unicode-standard.md).

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [Case mapping](../internationalization-and-localization/case-mapping.md) · [Character](character.md) · [Character encoding](character-encoding.md) · [Characters, encoding & text model](../../terms/characters-encoding.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [CLDR](../internationalization-and-localization/cldr.md) · [Code point](code-point.md) · [Code unit](code-unit.md) · [Collation](../internationalization-and-localization/collation.md) · [Combining mark](combining-mark.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Enclosing mark](enclosing-mark.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Font](../fonts/font.md) · [Font coverage](../fonts/font-coverage.md) · [Full-width](full-width.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Glyph](../fonts/glyph.md) · [Grapheme](grapheme.md) · [Grapheme cluster](grapheme-cluster.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [ICU](../internationalization-and-localization/icu.md) · [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) · [Internationalization (i18n)](../internationalization-and-localization/internationalization.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Keyboard layout](../internationalization-and-localization/keyboard-layout.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Locale](../internationalization-and-localization/locale.md) · [Logosyllabary](../../language-terms/writing-systems-and-scripts/logosyllabary.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Matra](../../language-terms/writing-systems-and-scripts/matra.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Normalization](normalization.md) · [Noto fonts](../fonts/noto-fonts.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [OpenType](../fonts/opentype.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Pictographic](../../language-terms/writing-systems-and-scripts/pictographic.md) · [Plane / Basic Multilingual Plane](plane-bmp.md) · [Precomposed character](precomposed-character.md) · [Punctuation mark](../../language-terms/writing-systems-and-scripts/punctuation-mark.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Segmentation](segmentation.md) · [Sign language](../../language-terms/linguistics/sign-language.md) · [SIL fonts](../fonts/sil.md) · [SILICON](../../language-terms/linguistics/silicon.md) · [Spacing combining mark](spacing-combining-mark.md) · [Surrogate pair](surrogate-pair.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Text shaping](../text-shaping-and-layout/text-shaping.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tofu](../fonts/tofu.md) · [Truncation](../internationalization-and-localization/truncation.md) · [Unicode Standard](unicode-standard.md) · [UTF-16](utf-16.md) · [UTF-8](utf-8.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Text encoding & character terms](./)

### Further reading

* Foundations: [Unicode (Unicode Glossary)](https://www.unicode.org/glossary/#unicode)

### Sources

1. "The Unicode Standard provides a unique number for every character, no matter what platform, device, application or language" - What is Unicode?, Unicode Consortium [https://www.unicode.org/standard/WhatIsUnicode.html](https://www.unicode.org/standard/WhatIsUnicode.html)
2. "Unicode provides a uniform means for storing, searching, and interchanging text in any language" - Unicode Glossary: Unicode [https://www.unicode.org/glossary/#unicode](https://www.unicode.org/glossary/#unicode)
3. "the codespace consists of the integers from 0 to 10FFFF16, comprising 1,114,112 code points available for assigning the repertoire of abstract characters" - The Unicode Standard, Core Specification, Chapter 2 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
4. "The Unicode Standard provides three distinct encoding forms for Unicode characters, using 8-bit, 16-bit, and 32-bit units. These are named UTF-8, UTF-16, and UTF-32" - The Unicode Standard, Version 18.0, Core Specification, Chapter 2, section 2.5 [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-2/)
5. "Unicode is developed and maintained by the Unicode Consortium" - Unicode Glossary: Unicode [https://www.unicode.org/glossary/#unicode](https://www.unicode.org/glossary/#unicode)
