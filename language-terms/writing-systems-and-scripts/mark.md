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
  - symbol
child_of: symbol
status: voice-passed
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
| [Diacritic](diacritic.md)               | changes a letter's sound or meaning  |   e → é  | [Latin script](latin-script.md)                                                                     |
| [Tone mark](tone-mark.md)               | marks the tone of a syllable         |   a → á  | Vietnamese, Mandarin pinyin                                                                         |
| Vowel mark                              | adds a vowel to a consonant          |  क → कि  | [Arabic](arabic-script.md) ([harakat](harakat.md)), [Devanagari](devanagari.md) ([matra](matra.md)) |
| [Nukta](nukta.md)                       | changes a consonant's value          |  क → क़  | Devanagari                                                                                          |
| [Virama](virama.md)                     | cancels a consonant's built-in vowel |  क → क्  | Devanagari                                                                                          |
| [Punctuation mark](punctuation-mark.md) | structures text, a separate sense    | stands alone | most scripts                                                                                        |

[Unicode](../../programming-terms/text-in-software/unicode.md), the standard that gives every [character](../../programming-terms/text-in-software/character.md) a unique number, groups marks a different way: not by what they do, but by how they sit on the base. A [combining mark](../../programming-terms/text-in-software/combining-mark.md) can be nonspacing, [spacing combining](../../programming-terms/text-in-software/spacing-combining-mark.md), or [enclosing](../../programming-terms/text-in-software/enclosing-mark.md).<sup>1</sup> An enclosing mark wraps all the way around, the way the keycap emoji 1️⃣ puts a box around the digit 1.

### Why it matters in design systems

Like the [symbol](symbol.md) it attaches to, a mark is rarely where you make a decision; it matters because each discipline a [design system](../../design-terms/design-system.md) spans handles the same mark differently, and a mark the font can draw is still not a mark the system handles correctly.

To a linguist, a mark changes a symbol's meaning or sound.

To [typography](../../terms/typography.md), a mark is a [glyph](../../programming-terms/fonts/glyph.md) the [font](../../programming-terms/fonts/font.md) must both contain and position on its base, and how many marks stack on a letter is set by the language's [orthography](orthography.md), not the shared script: Vietnamese stacks two diacritics on one vowel where French uses one,<sup>2</sup> so the same Latin script needs more [line height](../../design-terms/typography/line-height.md) for Vietnamese than for French.

To a computer, a mark is a combining character: the same accented letter can be stored as a single [code point](../../programming-terms/text-in-software/code-point.md) or as a base letter plus a combining mark, which quietly changes how text is searched, counted, and compared.

So covering the marks in the font is necessary, not sufficient: the [shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) that positions them and the encoding that stores them have to line up too.

### Common mistake

This one is about software, not type. A computer can store the same accented letter in more than one way: é as a single character, or as the letter "e" plus a separate combining mark. On screen they look identical, but to the computer they are different, so two words a person reads as the same can fail to match: a search misses them, a "remove duplicates" step keeps both, a character count comes out wrong. The fix is [normalization](../../programming-terms/text-in-software/normalization.md): the computer rewrites the text into one standard form before it stores or compares it, so the two spellings become equal.<sup>3</sup> This is a storage decision, separate from whether the font draws the mark correctly.

### In practice

* **Check the font covers the marks, not just the base letters:** a [typeface](../../programming-terms/fonts/typeface.md) can include every letter a language needs and still be missing the marks or the logic to place them, which leaves accented text rendering broken. Set a string with real marks, not just A to Z, before you commit to a font. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Budget line height for stacked marks:** languages such as Vietnamese put a vowel mark and a tone mark on one letter, and that stack rises higher than a single accent. Give those scripts room in your line-height [tokens](../../design-terms/design-token.md) so marks are not clipped by the line above.
* **Normalize text before you store or compare it:** have the system rewrite incoming text into one standard form, so two spellings that look the same actually match and counts stay correct.

***

## References

**Parent:** [Symbol](symbol.md)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (10)</summary>

* [Diacritic](diacritic.md): a small mark added to a symbol to change its sound or meaning, such as the accent in é
* [Harakat](harakat.md): the optional vowel marks of the Arabic script. They are written above and below the consonants to show short vowels
* [Matra](matra.md): a mark added to a consonant in a Brahmic script to write its vowel, such as the one in कि
* [Nukta](nukta.md): a dot-shaped mark below a consonant in many Indic scripts. This mark changes the sound, as in क and क़
* [Punctuation mark](punctuation-mark.md): a symbol that structures text, such as a comma. The name has the word "mark", but a punctuation mark stands alone
* [Script](script.md): a set of symbols, marks and rules for writing. Marks are some of the visual elements that make up a script
* [Script rules](script-rules.md): say how the symbols of a script behave, such as where a mark can be placed and how marks stack
* [Symbol](symbol.md): one visual element of a script. A mark is a kind of symbol that changes or goes with another symbol
* [Tone mark](tone-mark.md): a kind of diacritic. This mark shows the tone of a syllable, as in Vietnamese
* [Virama](virama.md): a mark that cancels the vowel built into a consonant in Brahmic scripts, as in क and क्

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (8)</summary>

* [Arabic script](arabic-script.md): a script where short vowel marks, called harakat, are optional. The same word can be stored with or without them, so search has to treat both as one word
* [Devanagari script](devanagari.md): a script with marks above, below and beside its consonants. A font can have the shapes and still miss the instructions that place them
* [Endangered language](../linguistics/endangered-language.md): a language at risk of falling out of use. Check that every letter and mark it needs can be written in Unicode. One symbol may need a letter followed by one or more marks
* [Language](../linguistics/language.md): a system of words and grammar that a community uses. Two languages can share a script and still need different marks
* [Latin script](latin-script.md): uses diacritics to extend its basic letters. French puts one mark on a vowel, and Vietnamese can put two
* [Orthography](orthography.md): the rules one language has for using a script. These rules set how many marks can stack on a letter
* [Thai script](thai-script.md): has vowel marks above and below the consonant, and a tone mark can stack on top of a vowel mark, so it needs more space between lines than Latin
* [Writing system](writing-system.md): a script together with the orthography of one language. Look at both to find out which marks a language needs

</details>

<details>

<summary>To show it on screen: what does it need to look right? (7)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols and marks. A font can have every letter a language needs and still miss its marks
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A font can have every mark and still lack the instructions for placing them, so test real words
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. If a font has no glyph for a marked letter, software may borrow one from another font or show an empty box
* [Line height](../../design-terms/typography/line-height.md): how much space each line of text takes up. Stacked marks reach higher than a single accent, so they need more
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. When a mark appears on the wrong side of its letter, the tool may not be doing this step
* [Typeface](../../programming-terms/fonts/typeface.md): the design that symbols and marks share. Check the marks in bold and italic too, because those font files can cover less than the regular one
* [Typography](../../terms/typography.md): the work of deciding how text looks. How many marks stack on a letter depends on the language, so choose sizes and spacing with real words from each one

</details>

<details>

<summary>To store and search text: how is it saved, and will it match? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores and counts. A mark can count as a character of its own, so test character limits with accented text
* [Code point](../../programming-terms/text-in-software/code-point.md): the number Unicode gives to a character. A letter with its accent can be stored as one code point or as two
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. Many marks are stored this way, so cutting text by counting characters can remove a mark and leave its letter
* [Enclosing mark](../../programming-terms/text-in-software/enclosing-mark.md): a combining mark that goes around the character before it, such as the box around the digit in 1️⃣
* [Normalization](../../programming-terms/text-in-software/normalization.md): rewrites text into one form, so that an é saved as one character matches an é saved with a separate mark
* [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md): a combining mark that takes up its own width on the line, such as some vowel marks in Indic scripts
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It groups combining marks by how they sit on the letter they belong to, not by what they do

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (2)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. A mark that the font can draw can still go wrong in line height or in search, so check all three
* [Design token](../../design-terms/design-token.md): saves one design decision. One line height token can hold a taller value for a language whose marks stack, so no second token is needed

</details>

<details>

<summary>Backlinks: 89 pages that link to Mark</summary>

**Writing systems & script terms (43):** [Abugida](abugida.md) · [Alphabet](alphabet.md) · [Alphasyllabary](alphasyllabary.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Conjunct](conjunct.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Diacritic](diacritic.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hanging baseline](hanging-baseline.md) · [Hangul script](hangul.md) · [Harakat](harakat.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Matra](matra.md) · [Mongolian script (traditional)](mongolian-script.md) · [Nukta](nukta.md) · [Ol Chiki script](ol-chiki.md) · [Punctuation mark](punctuation-mark.md) · [Reph](reph.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shirorekha](shirorekha.md) · [Syllabary](syllabary.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Tamil script](tamil-script.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Tone mark](tone-mark.md) · [Virama](virama.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md) · [Writing system](writing-system.md)

**Language & linguistic terms (5):** [Creole](../linguistics/creole.md) · [Endangered language](../linguistics/endangered-language.md) · [Glottolog](../linguistics/glottolog.md) · [L1 speakers (first language)](../linguistics/l1-speakers.md) · [Pidgin](../linguistics/pidgin.md)

**Typography (12):** [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font size](../../design-terms/typography/font-size.md) · [Legibility](../../design-terms/typography/legibility.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

**Font terms (12):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [GSUB](../../programming-terms/fonts/gsub.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (2):** [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (10):** [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Enclosing mark](../../programming-terms/text-in-software/enclosing-mark.md) · [Grapheme cluster](../../programming-terms/text-in-software/grapheme-cluster.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Spacing combining mark](../../programming-terms/text-in-software/spacing-combining-mark.md) · [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Unicode Standard Annex #44: General Category Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
* Foundations: [Combining Character (Unicode Glossary)](https://www.unicode.org/glossary/#combining_character)

## Cited sources

1. Unicode's top-level General Category "Mark" (M) splits into nonspacing (Mn), spacing combining (Mc), and enclosing (Me) marks - Unicode Standard Annex #44: General Category Values [https://www.unicode.org/reports/tr44/#General\_Category\_Values](https://www.unicode.org/reports/tr44/#General_Category_Values)
2. "U+1EA8 Ẩ LATIN CAPITAL LETTER A WITH CIRCUMFLEX AND HOOK ABOVE. Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>. Some widely used implementations prefer storing the vowel letter and the tone mark separately." - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
3. "A process of removing alternate representations of equivalent sequences from textual data, to convert the data into a form that can be binary-compared for equivalence." - Unicode Glossary: Normalization [https://www.unicode.org/glossary/#normalization](https://www.unicode.org/glossary/#normalization)
