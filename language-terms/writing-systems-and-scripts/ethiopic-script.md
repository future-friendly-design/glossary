---
term: Ethiopic script
slug: ethiopic-script
aliases:
  - ethiopic
  - ethiopic script
  - geez
  - fidel
keywords:
  - ethiopic
  - ethiopic script
  - geez
  - fidel
level: intermediate
depth: core
summary: >-
  Ethiopic is a script used to write Amharic, Tigrinya, Tigre, and other
  languages of Ethiopia and Eritrea, including the classical language Ge'ez.
related:
  - abugida
  - syllabary
  - font-coverage
  - complex-text-layout
  - segmentation
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Ethiopic Layout Requirements (W3C)
    url: https://www.w3.org/TR/elreq/
    type: code
  - title: Noto Sans Ethiopic (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+Ethiopic
    type: design-tool
  - title: Unicode Ethiopic code chart (U+1200)
    url: https://www.unicode.org/charts/PDF/U1200.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Ethiopic script

## Definition

Ethiopic is a [script](script.md) used to write Amharic, Tigrinya, Tigre, and other languages of Ethiopia and Eritrea, including the classical language Ge'ez.<sup>1</sup> It is an [abugida](abugida.md) in which each consonant-and-vowel syllable is a single character whose shape is modified to show the vowel, so one consonant has a series of related forms, one per vowel.<sup>2</sup>

For example, ሰላም ("selam", "peace", a common greeting) is written with three of those syllable characters.

{% hint style="info" %}
This glossary doesn't cover every Ethiopic property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Ethiopic profile

These properties of Ethiopic apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Ethiopic                                                                                                     |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| [Autonym](../linguistics/autonym.md) | ግዕዝ                                                                                                          |
| Languages                            | Amharic, Tigrinya, Tigre, Oromo (formerly), Ge'ez, and others                                                           |
| Letter case                          | None (no uppercase and lowercase)                                                                            |
| [Marks](mark.md)                     | No separate vowel or [tone marks](tone-mark.md); the vowel is built into the letterform rather than added as a separate mark |
| Numerals                             | Ethiopic numerals ፩, ፪, ፫ … (a traditional system; European digits also common)                              |
| Script type                          | [Abugida](abugida.md)                                                                                        |
| [Symbols](symbol.md)                 | Consonant-and-vowel syllables, each a single character; one consonant has a form for each vowel              |

### Ethiopic rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Ethiopic, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in Ethiopic                                                                                                                                                                                                                                                                                                                                              | Design systems                                                                                                                                                                                                                                                                                                                                   |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Bidirectional text](bidirectional-text.md)                                                   | The script runs left to right, but a line can still become bidirectional when [right-to-left](right-to-left.md) content (an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, for example) is embedded in it                                                                                                                                                                                                         | Then the embedded right-to-left run needs the Unicode bidirectional algorithm to reorder correctly; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text<sup>3</sup>                                                                                                                           |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required                                                                                                                                                                                                                                                                                                                                                          | The structure to plan for is the syllable set: covering Ethiopic means supporting a large [character](../../programming-terms/text-in-software/character.md) set, hundreds of characters rather than a few dozen letters plus marks, and typing it means composing or selecting whole syllables; without the full set the text is simply missing characters. See the OpenType and Text shaping rows below |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Ethiopic](https://fonts.google.com/noto/specimen/Noto+Sans+Ethiopic) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's characters and the OpenType features they need (see OpenType and Text shaping)                                                                           | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                           |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md): [glyph](../../programming-terms/fonts/glyph.md) substitution and [kerning](../../design-terms/typography/kerning.md); because each consonant-and-vowel syllable is a single [precomposed character](../../programming-terms/text-in-software/precomposed-character.md), there are no mandatory shaping features | The work is coverage, not shaping: confirm the font carries the full syllable set (see the Unicode block row), but no special shaping is required. See the Text shaping row below                                                                                                                                                                |
| Syllable characters                                                                           | Each consonant-and-vowel is one character; the vowel is shown by modifying the consonant's shape, so one consonant has a series of forms<sup>4</sup>                                                                                                                                                                                                                  | Plan input and search around syllables, not letters; do not assume letter-by-letter input or vowels that detach from the consonant                                                                                                                                                                                                               |
| [Text direction](text-direction.md)                                                           | [Left to right](left-to-right.md)<sup>5</sup>                                                                                                                                                                                                                                                                                                                         | Left-aligned text as the default                                                                                                                                                                                                                                                                                                                 |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Not required: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per syllable character directly; there are no positional forms, [reordering](../../programming-terms/text-shaping-and-layout/reordering.md), or mandatory mark positioning                                                                                                                                      | Any tool renders the script correctly as long as the font is present                                                                                                                                                                                                                                                                             |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Ethiopic, [U+1200 to U+137F](https://www.unicode.org/charts/PDF/U1200.pdf) (plus Ethiopic Supplement and the Ethiopic Extended blocks)                                                                                                                                                                                                                                | Ensure [font coverage](../../programming-terms/fonts/font-coverage.md) of the block and its extensions; the large syllable set means a partial subset drops real syllables                                                                                                                                                                       |
| [Word separation](../../programming-terms/text-in-software/segmentation.md)                   | Traditionally a wordspace mark separated words;<sup>6</sup> modern Amharic generally uses spaces, so segmentation depends on the text's conventions<sup>7</sup>                                                                                                                                                                                                       | Let [segmentation](../../programming-terms/text-in-software/segmentation.md) follow the text's convention rather than one fixed rule, and pull it from [locale](../../programming-terms/internationalization-and-localization/locale.md) data; search and line breaking depend on it                                                             |

### In practice

* **Cover the whole syllable set, not a subset:** because each consonant-and-vowel is its own character, Ethiopic runs to hundreds of characters, and a font that stops at a partial set drops real syllables. Confirm coverage for the languages you support. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Plan input and search around syllables, not letters:** text is composed of syllable characters, and word boundaries may use a wordspace mark or spaces, so do not assume letter-by-letter input or space-delimited words. Let [segmentation](../../programming-terms/text-in-software/segmentation.md) follow the text's convention, and pull it from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **Decide numerals per locale:** Ethiopic has its own numeral system as well as European digits, so choose which to show based on the language and context rather than defaulting to one.
* **If a rule above is not documented, you may be the source:** for an under-resourced language the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Also called:**

* Fidel: the name for the script in some of the languages that use it, spelled fidäl by [Writing Systems Technical Resources](https://writingsystems.info/scrlang/scripts/ethi/). The word is used for a single symbol too
* Ge'ez script: a second name, given in [the notes on Amharic by r12a](https://r12a.github.io/scripts/ethi/am.html). Ge'ez is also the name of a language, now used only in religious services

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (7)</summary>

* [Abugida](abugida.md): the type of script Ethiopic is. Each symbol is a consonant with a vowel, and the shape of the consonant changes to show which vowel
* [Mark](mark.md): a symbol that is added to another symbol. Ethiopic has no separate vowel marks, because the vowel is part of the shape of each symbol
* [Script](script.md): a set of symbols, marks and rules for writing. Ethiopic is one, and several languages use it
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Ethiopic shows vowels and which way Ethiopic runs
* [Syllabary](syllabary.md): a type of script where each symbol is a whole syllable, and symbols for similar syllables do not have to look alike. In Ethiopic, the symbols for one consonant do, so it is an abugida
* [Symbol](symbol.md): one visual element of a script. In Ethiopic, each symbol stands for a syllable, and ሰላም is written with three symbols
* [Tone mark](tone-mark.md): a mark that shows the tone of a syllable. Ethiopic has none

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers Ethiopic, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. For Ethiopic, it needs a shape for each syllable, which means hundreds of them
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. A font with only part of the Ethiopic set leaves out real syllables, so check it for every language you support that uses the script
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. In Ethiopic, one missing shape removes a whole syllable from the word, not only a vowel
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. It is split by script, so a product adds Noto Sans Ethiopic for Ethiopic text
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. The format does not tell you which scripts a font has shapes for, so look for Ethiopic in the font itself
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. Ethiopic can be shown correctly without any special ones
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One that is drawn only for Latin has nothing to offer Ethiopic text

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. In Ethiopic, a consonant and its vowel are one character, so plan typing and search around syllables, not letters
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Ethiopic is not one of them, so spend the time on finding a font with all its characters
* [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md): one character with its parts already built in. Each Ethiopic syllable is saved this way, so there is no separate vowel mark to store or place
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In Ethiopic, the vowel is part of the shape of the consonant, so there is no separate vowel to move
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. If Ethiopic text shows as empty boxes, look at the font first, because this software cannot add a missing shape
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Ethiopic needs no special shaping, because its symbols do not join or move
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. The Ethiopic ones are in several blocks, so a font that covers only the main block can miss syllables

</details>

<details>

<summary>To space the text well: will one value work for every language? (1)</summary>

* [Kerning](../../design-terms/typography/kerning.md): small changes to the space between certain shapes, so that they look even. A font for Ethiopic can include them

</details>

<details>

<summary>To wrap, search and shorten text: where can it be split? (1)</summary>

* [Segmentation](../../programming-terms/text-in-software/segmentation.md): dividing text into units such as words. Ethiopic text can have spaces or a special symbol between words, so software that splits only at spaces can miss words

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (6)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. When a menu names the Ethiopic script, show its own name too: ግዕዝ
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. Look up each language you support that uses the Ethiopic script
* [Language](../linguistics/language.md): the Ethiopic script is used to write several, such as Amharic, Tigrinya, Tigre and Ge'ez
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place. Use it to decide details such as whether to show Ethiopic or European digits
* [Orthography](orthography.md): the rules one language has for using a script, so two languages that share the Ethiopic script can have different rules
* [Writing system](writing-system.md): a script together with the orthography of one language. A font can pass a check for the Ethiopic script and still fail for one language, so check each one

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside Ethiopic text, so one line can hold two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Ethiopic text around them
* [Hebrew script](hebrew-script.md): another script that runs right to left, so a team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Ethiopic runs in, so Ethiopic text is aligned to the left by default
* [Right-to-left](right-to-left.md): the opposite direction to Ethiopic. A product that adds a language with this direction has to mirror its layout, not only the text
* [Text direction](text-direction.md): the script rule that says which way text runs. For Ethiopic, it is left to right

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. It can set a font with the full set of Ethiopic syllables, so that no team picks one with only a part
* [Design token](../../design-terms/design-token.md): saves one design decision. Name it for its role, such as body text, so that it can stand for one typeface in Latin text and another in Ethiopic text
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for a language written in Ethiopic can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 38 pages that link to Ethiopic script</summary>

**Writing systems & script terms (13):** [Abugida](abugida.md) · [Bidirectional text](bidirectional-text.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Text direction](text-direction.md) · [Tone mark](tone-mark.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (1):** [Kerning](../../design-terms/typography/kerning.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (11):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Tofu](../../programming-terms/fonts/tofu.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (2):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (4):** [Character](../../programming-terms/text-in-software/character.md) · [Precomposed character](../../programming-terms/text-in-software/precomposed-character.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Ethiopic Layout Requirements (W3C)](https://www.w3.org/TR/elreq/)
* Design tools: [Noto Sans Ethiopic (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+Ethiopic)
* Foundations: [Unicode Ethiopic code chart (U+1200)](https://www.unicode.org/charts/PDF/U1200.pdf)

## Cited sources

1. The Ethiopic, or Geʽez, script ... is widely used for writing the Ethiopian and Eritrean Semitic languages such as Tigré, Amharic and Tigrinya. It is also used for Gurage, Me'en, and most other languages of Ethiopia ... The Ethiopic (Geʽez) script was developed as the writing system of the Geʽez language - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
2. The script became an abugida when small changes were added to those shapes to indicate the following vowel sound. Each complete syllable is now represented by a single syllabic character in the Unicode repertoire - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. Each consonant can be followed by one of 7 vowel sounds. The original consonant shape is known as the 'first order', and the other shapes constitute incremental orders - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
5. Ethiopic text runs left to right in horizontal lines - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
6. The traditional word separator is U+1361 ፡ ETHIOPIC WORDSPACE - The Unicode Standard, Version 18.0, Chapter 19: Africa [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-19/)
7. Modern Amharic generally uses spaces to separate words, but sometimes still uses the Ethiopic wordspace character, instead - Ethiopic (r12a script notes) [https://r12a.github.io/scripts/ethi/am.html](https://r12a.github.io/scripts/ethi/am.html)
