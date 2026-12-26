---
term: Mark
slug: mark
aliases: []
level: intermediate
depth: deep
summary: >-
  A mark is a kind of symbol that modifies or accompanies another symbol,
  changing how it is pronounced, what it means, or how it functions.
related:
  - combining-mark
  - spacing-combining-mark
  - enclosing-mark
  - diacritic
  - nukta
  - harakat
  - punctuation-mark
status: voice-passed
version_added: 0.1
updated: 2026-06-22T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode Standard Annex #44: General Category Values'
    url: https://www.unicode.org/reports/tr44/#General_Category_Values
    type: code
  - title: Combining Character (Unicode Glossary)
    url: https://www.unicode.org/glossary/#combining_character
    type: authority
license: CC-BY-4.0
tags:
  - characters-encoding
---

# Mark

## Definition

A mark is a kind of symbol that modifies or accompanies another symbol, changing how it is pronounced, what it means, or how it functions.

Symbols (including marks) are the visual elements that make up a [script](script.md). The [script rules](script-rules.md) define how marks can be attached to symbols, how they stack, or where they can be placed within a word.

When a community sets rules on how a script can be used to write their specific [language](../linguistics/language.md), it becomes an [orthography](orthography.md). The combination of script and orthography is also known as the [writing system](writing-system.md) of a language.

While this glossary doesn't cover every mark for every script, here's the list of marks you may want to explore:

| Mark term                               | What it does                         |    Example   | Found in                                                                                            |
| --------------------------------------- | ------------------------------------ | :----------: | --------------------------------------------------------------------------------------------------- |
| [Diacritic](diacritic.md)               | changes a letter's sound or meaning  |   `e` → `é`  | [Latin script](latin-script.md)                                                                     |
| [Tone mark](tone-mark.md)               | marks the tone of a syllable         |   `a` → `á`  | Vietnamese, Mandarin pinyin                                                                         |
| Vowel mark                              | adds a vowel to a consonant          |  `क` → `कि`  | [Arabic](arabic-script.md) ([harakat](harakat.md)), [Devanagari](devanagari.md) ([matra](matra.md)) |
| [Nukta](nukta.md)                       | changes a consonant's value          |  `क` → `क़`  | Devanagari                                                                                          |
| [Virama](virama.md)                     | cancels a consonant's built-in vowel |  `क` → `क्`  | Devanagari                                                                                          |
| [Punctuation mark](punctuation-mark.md) | structures text, a separate sense    | stands alone | most scripts                                                                                        |

[Unicode](../../programming-terms/text-in-software/unicode.md), the standard that gives every [character](../../programming-terms/text-in-software/character.md) a unique number, groups marks a different way: not by what they do, but by how they sit on the base. A [combining mark](../../programming-terms/text-in-software/combining-mark.md) can be nonspacing, [spacing combining](../../programming-terms/text-in-software/spacing-combining-mark.md), or [enclosing](../../programming-terms/text-in-software/enclosing-mark.md).<sup>1</sup> An enclosing mark wraps all the way around, the way the keycap emoji `1️⃣` puts a box around the digit `1`.

### Why it matters in design systems

Like the [symbol](symbol.md) it attaches to, a mark is rarely where you make a decision; it matters because each discipline a [design system](../../design-terms/design-system.md) spans handles the same mark differently, and a mark the font can draw is still not a mark the system handles correctly.

To a linguist, a mark changes a symbol's meaning or sound.

To [typography](../../terms/typography.md), a mark is a [glyph](../../programming-terms/fonts/glyph.md) the [font](../../programming-terms/fonts/font.md) must both contain and position on its base, and how many marks stack on a letter is set by the language's [orthography](orthography.md), not the shared script: Vietnamese stacks two diacritics on one vowel where French uses one,<sup>2</sup> so the same Latin script needs more [line height](../../design-terms/typography/line-height.md) for Vietnamese than for French.

To a computer, a mark is a combining character: the same accented letter can be stored as a single [code point](../../programming-terms/text-in-software/code-point.md) or as a base letter plus a combining mark, which quietly changes how text is searched, counted, and compared.

So covering the marks in the font is necessary, not sufficient: the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) that positions them and the encoding that stores them have to line up too.

### Common mistake

This one is about software, not type. A computer can store the same accented letter in more than one way: `é` as a single character, or as the letter `e` plus a separate combining mark. On screen they look identical, but to the computer they are different, so two words a person reads as the same can fail to match: a search misses them, a "remove duplicates" step keeps both, a character count comes out wrong. The fix is [normalization](../../programming-terms/text-in-software/normalization.md): the computer rewrites the text into one standard form before it stores or compares it, so the two spellings become equal.<sup>3</sup> This is a storage decision, separate from whether the font draws the mark correctly.

### In practice

* **Check the font covers the marks, not just the base letters:** a [typeface](../../programming-terms/fonts/typeface.md) can include every letter a language needs and still be missing the marks or the logic to place them, which leaves accented text rendering broken. Set a string with real marks, not just A to Z, before you commit to a font. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Budget line height for stacked marks:** languages such as Vietnamese put a vowel mark and a tone mark on one letter, and that stack rises higher than a single accent. Give those scripts room in your line-height [tokens](../../design-terms/design-token.md) so marks are not clipped by the line above.
* **Normalize text before you store or compare it:** have the system rewrite incoming text into one standard form, so two spellings that look the same actually match and counts stay correct.

***

### Related terms and mentions

[Abugida](abugida.md) · [Alphabet](alphabet.md) · [Alphasyllabary](alphasyllabary.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Conjunct](conjunct.md) · [Cyrillic script](cyrillic.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Devanagari script](devanagari.md) · [Diacritic](diacritic.md) · [Enclosing mark](../../programming-terms/text-in-software/enclosing-mark.md) · [Endangered language](../linguistics/endangered-language.md) · [Ethiopic script](ethiopic-script.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Greek script](greek-script.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Harakat](harakat.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Language](../linguistics/language.md) · [Latin script](latin-script.md) · [Leading](../../design-terms/typography/leading.md) · [Legibility](../../design-terms/typography/legibility.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Line height](../../design-terms/typography/line-height.md) · [Matra](matra.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](mongolian-script.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Punctuation mark](punctuation-mark.md) · [Readability](../../design-terms/typography/readability.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Script](script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Shirorekha](shirorekha.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Tone mark](tone-mark.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Virama](virama.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Unicode Standard Annex #44: General Category Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
* Foundations: [Combining Character (Unicode Glossary)](https://www.unicode.org/glossary/#combining_character)

### Sources

1. Unicode's top-level General Category "Mark" (M) splits into nonspacing (Mn), spacing combining (Mc), and enclosing (Me) marks - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
2. "U+1EA8 Ẩ LATIN CAPITAL LETTER A WITH CIRCUMFLEX AND HOOK ABOVE. Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>. Some widely used implementations prefer storing the vowel letter and the tone mark separately." - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence." - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
