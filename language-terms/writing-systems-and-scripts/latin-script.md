---
term: Latin script
slug: latin-script
aliases:
  - Roman script
  - Roman alphabet
keywords:
  - Roman script
  - Roman alphabet
level: foundational
depth: core
summary: >-
  The Latin script is used to write a wide variety of languages all over the
  world.
related:
  - alphabet
  - cyrillic
  - greek-script
  - diacritic
  - orthography
  - complex-text-layout
child_of: alphabet
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Developing OpenType Fonts for Standard Scripts (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/script-development/standard
    type: code
  - title: Noto Sans (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans
    type: design-tool
  - title: Unicode Basic Latin code chart (U+0000)
    url: https://www.unicode.org/charts/PDF/U0000.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Latin script

## Definition

The Latin [script](script.md) is used to write a wide variety of languages all over the world.<sup>1</sup> It is an [alphabet](alphabet.md), with separate symbols for consonants and vowels,<sup>2</sup> and its letters come in uppercase and lowercase pairs.<sup>3</sup>

For example, the Vietnamese phrase Tiếng Việt ("Vietnamese") extends the basic letters with stacked accent marks, one of countless ways [languages](../linguistics/language.md) adapt the script to their own sounds.

The Latin alphabet descends from the one the Etruscans adopted from a Western variant of the classical [Greek](greek-script.md) alphabet.<sup>4</sup>

{% hint style="info" %}
This glossary doesn't cover every Latin script property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Latin script profile

These properties of the Latin script apply to any language that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Latin script                                                                                                                         |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| [Autonym](../linguistics/autonym.md) | Latin                                                                                                                                |
| Languages                            | English, Spanish, French, Vietnamese, Turkish, Yoruba, and hundreds of others                                                        |
| Letter case                          | Bicameral: uppercase and lowercase pairs ([case conversion](../../programming-terms/internationalization-and-localization/case-mapping.md) is locale-sensitive, for example Turkish dotted and dotless i)             |
| [Marks](mark.md)                     | [Diacritics](diacritic.md) (acute, grave, circumflex, tilde, cedilla, and others), available both precomposed and as [combining marks](../../programming-terms/text-in-software/combining-mark.md) |
| Numerals                             | European [digits](digit.md) 0 to 9 (shared "common" digits, not unique to the Latin script)                                                      |
| Script type                          | [Alphabet](alphabet.md)                                                                                                              |
| [Symbols](symbol.md)                 | Letters for consonants and vowels (the basic 26), extended per language with accented and additional letters                         |

### Latin script rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use the Latin script, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in the Latin script                                                                                                                                                                                                                                          | Design systems                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                             | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>5</sup>                                                                                                                                                         |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                              | A standard, non-complex script that needs no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual analysis to shape, so almost every font and tool handles it<sup>6</sup>. See the OpenType and Text shaping rows below                                                                                                                                                                                    |
| [Diacritics](diacritic.md)                                                                    | Accents and other marks extend the basic letters; they exist both as precomposed letters and as combining marks positioned on a base                                                                                                                                      | Only a small fraction of Latin-written languages use just the basic 26 letters,<sup>7</sup> so ship the accented and additional letters your languages need; the font's [OpenType](../../programming-terms/fonts/opentype.md) rules and the platform's [text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) position combining marks at render time |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping) | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                                                         |
| Letter case                                                                                   | Letters come in uppercase and lowercase pairs, and case conversion follows rules that depend on the language, not just the letter                                                                                                                                         | Case conversion is locale-sensitive (for example Turkish dotted and dotless i), so use locale-aware case mapping, not a naive per-character upper or lower                                                                                                                                                                                                                     |
| [Ligature](../../programming-terms/fonts/ligature.md)                                         | Optional typographic ligatures such as fi and fl are an aesthetic choice, not a requirement of the script; the [OpenType](../../programming-terms/fonts/opentype.md) standard ligatures (`liga`) feature supplies them<sup>8</sup>                                        | A free styling choice: enable them for polish, but nothing breaks without them                                                                                                                                                                                                                                                                                                 |
| [Line height](../../design-terms/typography/line-height.md) | Marks add height above and below a letter. In Vietnamese, one vowel can carry two marks at once,<sup>9</sup> and capital letters with marks are short of room<sup>10</sup> | Set the line height from real text in each language you support, not from a value chosen for English. Include capitals with marks, such as É in French or Ẩ in Vietnamese. With too little room, marks can touch the line above or be cut off. If you use [vertical trim](../../design-terms/typography/vertical-trim.md), check that no marks end up outside the text box |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution, [kerning](../../design-terms/typography/kerning.md), and optional ligatures or localized forms; no mandatory shaping features                         | Confirm the font includes any features your languages rely on (accent composition, localized forms), but no special shaping is required. See the Text shaping row below                                                                                                                                                                                                        |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>11</sup>                                                                                                                                                                                                                             | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                                               |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places glyphs directly; there are no positional forms or reordering, and mark positioning matters only for combining marks                                                                    | Any tool renders precomposed text correctly as long as the font has the symbols                                                                                                                                                                                                                                                                                                           |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Basic Latin, [U+0000 to U+007F](https://www.unicode.org/charts/PDF/U0000.pdf) (plus Latin-1 Supplement, Latin Extended-A and B, and more)                                                                                                                                 | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) across the blocks your languages need, not just Basic Latin                                                                                                                                                                                                                |

### In practice

* **Cover the languages, not just the alphabet:** confirm the font ships the accented and additional letters and combining [diacritics](diacritic.md) your languages need, not only the basic 26. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real word, not "The quick brown fox":** type a word that stacks diacritics, such as Tiếng Việt, and a word that tests casing, such as Istanbul in Turkish, and confirm the marks position and the case converts correctly. Tool support varies, so test early.
* **Check the orthography, not just the script, before reusing symbols across languages:** two languages can share the Latin script and still differ in which letters they use and how they case them. Do not hardcode one language's choices; pull them from [locale](../../programming-terms/internationalization-and-localization/locale.md) data. Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes per-language conventions, including casing rules, as machine-readable data.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Parent:** [Alphabet](alphabet.md)

**Also called:**

* Roman alphabet: another name for the Latin alphabet. [Omniglot](https://www.omniglot.com/writing/latin.htm) calls it "The Latin, or Roman, alphabet"
* Roman script: another name for the same script, given in [Writing Systems Technical Resources](https://writingsystems.info/scrlang/scripts/latn/), a site by SIL

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [Alphabet](alphabet.md): the type of script Latin is. Consonants and vowels each have their own letters
* [Cyrillic script](cyrillic.md): another alphabet. Serbian can be written in Cyrillic or Latin, and some letters of the two scripts look the same
* [Diacritic](diacritic.md): a small mark added to a symbol to change its sound or meaning, such as the one on É. Many languages add them to Latin letters
* [Greek script](greek-script.md): the script that the Latin alphabet comes from, by way of the Etruscans. Greek Α and Latin A can look the same, but software stores them as different characters
* [Ligature](../../programming-terms/fonts/ligature.md): one shape that stands for two or more characters. In Latin text, the "fi" ligature is a style choice, and nothing breaks without it
* [Mark](mark.md): a symbol that goes with another symbol. In Latin, a letter can carry one, and in Vietnamese a vowel can carry two
* [Script](script.md): a set of symbols, marks and rules for writing. Latin is one, and hundreds of languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as which way Latin runs. Each language then adds its own rules, such as spelling
* [Symbol](symbol.md): one visual element of a script. In Latin, the letters and their marks are symbols, and many languages need more than the basic 26 letters

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (10)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. In a language picker, use names such as "Deutsch" and "français", not "German" and "French"
* [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md): changing text to capitals or small letters. The rules depend on the language, so the capital of "i" is İ in Turkish and "I" in English
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up each language you support that uses the Latin script
* [Digit](digit.md): a symbol for a whole number from zero to nine. The digits 0 to 9 are used with many other scripts too, so your Latin font may draw the numbers in Hindi or Russian text
* [Language](../linguistics/language.md): the Latin script is used to write hundreds, such as English, Spanish, French, Vietnamese, Turkish and Yoruba
* [Language family](../linguistics/language-family.md): languages that share an origin. English and Spanish may be able to share a Latin font, but Russian and Hindi, in the same family, each need a font for another script
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, such as `en-US` for English in the United States, so that software can look up what is usual there
* [Macrolanguage](../linguistics/macrolanguage.md): a group of close languages that also counts as one. Its languages can differ in script: Inuinnaqtun uses Latin, and Inuktitut can also use Canadian Aboriginal Syllabics
* [Orthography](orthography.md): the rules one language has for using a script. French and German share the Latin script, but German starts every noun with a capital
* [Writing system](writing-system.md): a script together with the orthography of one language. French and Vietnamese share a script but not a writing system, so supporting one does not cover the other

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. If yours has no ế, one letter of a Vietnamese word can appear in another font
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. One that works for English may not have the letters and marks Vietnamese needs
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A label such as "supports Latin" is not enough, so check each language, and the names that people type
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. When a font has none for é, software may borrow it from another font, and one letter looks different from the rest
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. One of them, Noto Sans, covers Latin, but a script such as Devanagari has a Noto font of its own
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. An OpenType font can hold instructions for Latin text, such as kerning and where to place marks
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. In Latin text, standard ligatures are normally on to begin with, and small caps are off until you choose them
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has nothing to offer Thai or Arabic text

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (8)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A Latin letter with an accent can be saved as one character, or as a letter and a separate mark
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. In Latin text, "n" followed by a combining tilde appears as ñ
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Latin is not one of them, but its accents still have to be placed
* [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean, such as Chinese ones. Latin text can be unfinished for a moment too. On some keyboards, people press ^ and then "e" to write ê, so a field should wait for the finished letter before it shows an error
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Latin vowels are letters of their own, so they appear in the order they are stored
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. It is built into each browser and design tool, so test a word such as Tiếng Việt in every one your team uses
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. In Latin text, it can join "fi" into one shape or put an accent on its letter
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The basic Latin letters are in one block, but Vietnamese needs characters from several

</details>

<details>

<summary>To space the text well: will one value work for every language? (3)</summary>

* [Kerning](../../design-terms/typography/kerning.md): moves certain pairs of shapes so that the space between them looks even. In Latin text, the "o" in "To" often sits a little under the "T"
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. Vietnamese can need more than English or French, because one letter can carry two marks
* [Vertical trim](../../design-terms/typography/vertical-trim.md): removes the extra space above and below text. Marks on capitals, such as the ones on Ẩ, then stand outside the text box, so leave room for them in the padding

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Latin sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate text that people type (set it apart in the code), so that it cannot change the order of the Latin text around it
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Latin runs in. It is the default on the web, so it is easy to build a layout that works in no other direction
* [Right-to-left](right-to-left.md): the opposite direction to Latin. A product that adds a language with this direction has to mirror most of its layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. Adding a language that runs the same way as Latin is less work than adding one that does not

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. List the languages you support, not only "Latin", because they can need different letters and line heights
* [Design token](../../design-terms/design-token.md): saves one design decision, such as the line height, for design tools and code to share. A theme can then give Vietnamese a taller one
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for Vietnamese can bring a taller line height than the one for English, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 65 pages that link to Latin script</summary>

**Writing systems & script terms (17):** [Abjad](abjad.md) · [Alphabet](alphabet.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Greek script](greek-script.md) · [Hanging baseline](hanging-baseline.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Script](script.md) · [Script rules](script-rules.md) · [Shirorekha](shirorekha.md) · [Syloti Nagri script](syloti-nagri.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Writing system](writing-system.md)

**Language & linguistic terms (7):** [Agglutinative language](../linguistics/agglutinative-language.md) · [Creole](../linguistics/creole.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Macrolanguage](../linguistics/macrolanguage.md) · [Pidgin](../linguistics/pidgin.md) · [SILICON](../linguistics/silicon.md)

**Typography (16):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Kerning](../../design-terms/typography/kerning.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line height](../../design-terms/typography/line-height.md) · [Line length](../../design-terms/typography/line-length.md) · [Readability](../../design-terms/typography/readability.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [x-height](../../design-terms/typography/x-height.md)

**Design tokens (1):** [Casing](../../design-terms/design-tokens/casing.md)

**Font terms (12):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (5):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Text encoding & character terms (5):** [Character encoding](../../programming-terms/text-in-software/character-encoding.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Developing OpenType Fonts for Standard Scripts (Microsoft)](https://learn.microsoft.com/en-us/typography/script-development/standard)
* Design tools: [Noto Sans (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans)
* Foundations: [Unicode Basic Latin code chart (U+0000)](https://www.unicode.org/charts/PDF/U0000.pdf)

## Cited sources

1. The Latin script was derived from the Greek script. Today it is used to write a wide variety of languages all over the world - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
2. A writing system that consists of letters for the writing of both consonants and vowels is called an alphabet ... The Latin alphabet is the most widespread and well-known example of an alphabet - The Unicode Standard, Version 18.0, Chapter 6: Writing Systems and Punctuation [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-6/)
3. Latin letters come in uppercase and lowercase pairs - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
4. The Latin alphabet is derived from the alphabet used by the Etruscans, who had adopted a Western variant of the classical Greek alphabet - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
5. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
6. This document presents information that will help font developers create or support OpenType fonts for all "standard" scripts covered by the Unicode Standard, for example: Latin, Cyrillic, Greek and Armenian ... In this document, "standard" refers to any non-complex script, that is, any script that does not require re-ordering or contextual analysis - Developing OpenType Fonts for Standard Scripts (Microsoft) [https://learn.microsoft.com/en-us/typography/script-development/standard](https://learn.microsoft.com/en-us/typography/script-development/standard)
7. Only a small fraction of the languages written with the Latin script can be written entirely with the basic set of 26 uppercase and 26 lowercase Latin letters - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
8. Replaces a sequence of glyphs with a single glyph which is preferred for typographic purposes ... The glyph for ffl replaces the sequence of glyphs f f l - Registered features, k-o: Standard Ligatures (OpenType), Microsoft [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_ko#liga](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ko#liga)
9. For the Vietnamese letter Ẩ, "Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>", which is one base letter followed by two marks - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
10. "Accented capitals pose a challenge for leading because of the limit of space" - Design Challenges, Vietnamese Typography [https://vietnamesetypography.com/design-challenges/](https://vietnamesetypography.com/design-challenges/)
11. The Latin script is written in linear sequence from left to right - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
