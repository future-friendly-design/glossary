---
term: Katakana script
slug: katakana
aliases: []
level: intermediate
depth: core
summary: >-
  Katakana is a script used to write Japanese, one of the language's two kana
  syllabaries.
related:
  - syllabary
  - hiragana
  - han-characters
  - tategaki
  - cjk
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Requirements for Japanese Text Layout (W3C)
    url: https://www.w3.org/TR/jlreq/
    type: code
  - title: Noto Sans Japanese (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+JP
    type: design-tool
  - title: Unicode Katakana code chart (U+30A0)
    url: https://www.unicode.org/charts/PDF/U30A0.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Katakana script

## Definition

Katakana is a [script](script.md) used to write Japanese, one of the language's two kana syllabaries. It is a [syllabary](syllabary.md): each angular, noncursive symbol stands for a syllable, and katakana is used to write non-Japanese words phonetically,<sup>1</sup> and to write Japanese words with visual emphasis.<sup>2</sup>

For example, the loanword コーヒー ("kōhī", from English "coffee") is written in katakana, using the prolonged sound mark (ー) to lengthen its vowels.

{% hint style="info" %}
This glossary doesn't cover every katakana property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Katakana profile

These properties of katakana apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Katakana                                                                                                                                                   |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | カタカナ                                                                                                                                                       |
| Languages                            | Japanese; extended katakana also writes Ainu                                                                                                               |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                          |
| [Marks](mark.md)                     | Voiced-sound mark (dakuten) and semi-voiced-sound mark (handakuten); the prolonged sound mark (ー) lengthens a vowel; small kana modify the preceding sound |
| Numerals                             | Common ASCII digits (Japanese also uses kanji numerals)                                                                                                    |
| Script type                          | [Syllabary](syllabary.md)                                                                                                                                  |
| [Symbols](symbol.md)                 | Symbols each standing for a syllable (mora), matching the [hiragana](hiragana.md) set but angular in form                                                  |

### Katakana rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use katakana, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in katakana                                                                                                                                                                                                                                                                                                                    | Design systems                                                                                                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Japanese text runs left to right, or top to bottom when set vertically, but a line or column can still become bidirectional when [right-to-left](right-to-left.md) content, such as an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, is embedded in it                                                                                                                                 | The embedded right-to-left run then needs the Unicode bidirectional algorithm to reorder correctly<sup>3</sup>; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                                                                         |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required: no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual analysis, and voiced syllables are usually their own precomposed symbols<sup>4</sup> (see OpenType and Text shaping below)                                                                                                                                                                        | Katakana needs no per-symbol shaping, so the design-critical work is layout and data handling, not [glyph](../../programming-terms/fonts/glyph.md) substitution: the mixed-script line, the vertical forms, and normalization (see those rows below)                                                                                                                                     |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Japanese](https://fonts.google.com/noto/specimen/Noto+Sans+JP) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)                                                       | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                                                                         |
| Half-width katakana                                                                           | Legacy systems produce half-width katakana as separate compatibility characters, distinct from the [full-width](../../programming-terms/text-in-software/full-width.md) forms<sup>5</sup>                                                                                                                                                   | Apply compatibility [normalization](../../programming-terms/text-in-software/normalization.md) (NFKC), which converts them to the full-width forms, before you compare or search, or the same word will fail to match<sup>6</sup>                                                                                                                                                |
| Katakana versus hiragana                                                                      | Katakana covers the same syllables as [hiragana](hiragana.md)<sup>7</sup>                                                                                                                                                                                                                                                                   | Which script a word uses is a meaning choice, not a free swap: katakana marks a word as a loanword or as emphasized, roughly the way italics work in Latin text, so do not switch scripts to fit a layout                                                                                                                                      |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md) for glyph substitution and, when text is set vertically, a vertical-forms feature that swaps in the vertical glyph forms<sup>8</sup>; there are no [joining](joining.md) or reordering features                                                            | Confirm the font actually ships the vertical kana forms if you set text vertically, not just the horizontal glyphs. See the Text shaping row below                                                                                                                                                                                             |
| Script mixing                                                                                 | In ordinary Japanese, katakana is interspersed with [hiragana](hiragana.md) and [kanji](han-characters.md), the Japanese [Han characters](han-characters.md)<sup>9</sup>                                                                                                                                                                    | You are never setting katakana by itself: the three scripts share one line and have to read as one text, so confirm the font covers all three with harmonized [weights](../../programming-terms/fonts/font-weight.md) and metrics                                                                                                                                                              |
| Sound marks                                                                                   | Voiced (dakuten) and semi-voiced (handakuten) marks form voiced counterparts, and the prolonged sound mark lengthens a vowel<sup>10</sup>                                                                                                                                                                                                   | Voiced syllables are usually their own precomposed symbols, with the base-plus-[combining mark](../../programming-terms/text-in-software/combining-mark.md) form also used, for example with the Ainu phonetic extensions,<sup>11</sup> so confirm the marks and the prolonged sound mark render, not just the base symbols |
| [Text direction](text-direction.md)                                                           | Horizontal [left to right](left-to-right.md), and traditionally [vertical](../../terms/vertical-text.md): top to bottom in columns running right to left ([tategaki](tategaki.md))<sup>12</sup>                                                                                                                                             | Support vertical layout if your text calls for it (see OpenType and Text shaping below for how the vertical forms are substituted)                                                                                                                                                                                                             |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Little to none for horizontal text: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per symbol, with no joining or reordering. Vertical setting is the exception: the engine reads the font's vertical-forms feature (see OpenType above) and substitutes the vertical glyph forms | Horizontal kana renders in any tool as long as the font is present; vertical kana needs a pipeline that applies the vertical forms, so test vertical layout in the actual design tools your team uses, not just the browser                                                                                                                    |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Katakana, [U+30A0 to U+30FF](https://www.unicode.org/charts/PDF/U30A0.pdf) (plus half-width forms and Katakana Phonetic Extensions)                                                                                                                                                                                                         | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, alongside the hiragana and kanji katakana shares a line with                                                                                                                                                                 |

### In practice

* **Cover all three scripts, not just the kana:** confirm the font sets katakana, [hiragana](hiragana.md), and [kanji](han-characters.md) together with compatible weights and metrics, and renders the sound marks, not just the base symbols. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Normalize half-width katakana before you compare or search:** legacy data often carries half-width katakana as separate compatibility [code points](../../programming-terms/text-in-software/code-point.md), so apply compatibility [normalization](../../programming-terms/text-in-software/normalization.md) (NFKC), which converts them to the [full-width](../../programming-terms/text-in-software/full-width.md) forms, before matching, or the same word will fail to compare equal. Test vertical text ([tategaki](tategaki.md)) early if you support it.
* **Check the orthography, not just the script:** whether a word is written in katakana, hiragana, or kanji is an orthographic choice that carries meaning, so do not swap scripts to fit a layout. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [CJK](cjk.md): a name for the writing systems of China, Japan and Korea taken together. Katakana is one of the scripts in it, used for Japanese
* [Han characters script](han-characters.md): a script in which each symbol stands for a word. Japanese calls them kanji, and mixes them with katakana and hiragana in the same text
* [Hiragana script](hiragana.md): a Japanese script with one symbol for each syllable. It covers the same syllables as katakana, but hiragana is for Japanese words, particles and word endings
* [Joining](joining.md): when symbols connect and change shape by their place in a word. Katakana does not do this
* [Mark](mark.md): a symbol that changes or goes with another symbol. In katakana, some marks change the sound of a symbol, and the mark ー makes a vowel longer
* [Script](script.md): a set of symbols, marks and rules for writing. Katakana is one of the scripts used to write Japanese
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how katakana can run across the page or down it
* [Syllabary](syllabary.md): the type of script katakana is. Each symbol stands for a whole syllable, not for a single sound
* [Symbol](symbol.md): one visual element of a script. In katakana, each one stands for a syllable, and has an angular shape

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (6)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. For katakana, it is カタカナ
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. If a rule for Japanese is missing there, people who use the language can propose it
* [Language](../linguistics/language.md): katakana is used to write Japanese, and an extended set of its symbols writes Ainu
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Use the one for Japanese with Japanese text in katakana
* [Orthography](orthography.md): the rules one language has for using a script. In Japanese, katakana can show that a word is a loanword, so do not change the script to fit a layout
* [Writing system](writing-system.md): the symbols and rules for writing one language. The Japanese one mixes katakana with hiragana, Han characters and Latin

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers katakana, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Japanese puts katakana, hiragana and Han characters on one line, so choose a font that has all three
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check that yours can show the sound marks of katakana, not just the base symbols
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Katakana, hiragana and Han characters share a line, so their weights have to look even
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A katakana symbol can need two, one for horizontal text and one for vertical text
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Japanese is one that covers katakana
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the vertical shapes for katakana, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The one to look for swaps in the vertical shapes when katakana is set in columns
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Judge it with a real Japanese sentence that mixes the scripts, not with katakana alone

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (10)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A katakana symbol with its voiced-sound mark is usually saved as one character
* [Code point](../../programming-terms/text-in-software/code-point.md): the number Unicode gives to a character. Half-width katakana has its own numbers, so software treats it as different characters from the full-width ones
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. A sound mark can be saved this way, for example in katakana symbols that write Ainu
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Katakana does not need it, so the work is in mixed scripts, vertical text and stored data
* [Full-width](../../programming-terms/text-in-software/full-width.md): a character that fills a whole square. Katakana from older systems can be saved as narrower, half-width characters, so look for them in old data
* [Normalization](../../programming-terms/text-in-software/normalization.md): rewrites text into one form. For search, the kind called NFKC changes half-width katakana to full-width. Keep the original text as well, because NFKC can lose details
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Horizontal katakana appears in the order it is stored in
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Test vertical katakana in the design tools your team uses, not only in a browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Vertical katakana needs this step to get its vertical shapes, even when the font has them
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. Katakana has its own block, so to check a font for Japanese, check hiragana and Han characters too

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (8)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Japanese sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Japanese around them
* [Hebrew script](hebrew-script.md): runs right to left, as Arabic does. A team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction of horizontal Japanese text. Any tool with the right font can show katakana this way, but vertical text needs testing
* [Right-to-left](right-to-left.md): the direction of Arabic and Hebrew. The columns of vertical Japanese text are ordered this way too, but each column is read from top to bottom
* [Tategaki](tategaki.md): the traditional Japanese form of vertical text. A Japanese product may need both tategaki and horizontal text, so ask readers which they expect
* [Text direction](text-direction.md): the script rule that says which way text runs. Katakana can run left to right, or top to bottom in columns
* [Vertical text](../../terms/vertical-text.md): text set in columns that run from top to bottom. Supporting it for katakana also changes scrolling, form controls and line breaks

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Record there which font covers katakana, hiragana and Han characters together
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. The token for body text can hold another typeface for Japanese, under the same name
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for Japanese can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 42 pages that link to Katakana script</summary>

**Writing systems & script terms (17):** [Bidirectional text](bidirectional-text.md) · [CJK](cjk.md) · [Han characters script](han-characters.md) · [Hiragana script](hiragana.md) · [Joining](joining.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Tategaki](tategaki.md) · [Text direction](text-direction.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (2):** [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Measure](../../design-terms/typography/measure.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (8):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (2):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (6):** [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Normalization](../../programming-terms/text-in-software/normalization.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Requirements for Japanese Text Layout (W3C)](https://www.w3.org/TR/jlreq/)
* Design tools: [Noto Sans Japanese (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+JP)
* Foundations: [Unicode Katakana code chart (U+30A0)](https://www.unicode.org/charts/PDF/U30A0.pdf)

## Cited sources

1. Katakana is the noncursive syllabary used to write non-Japanese (usually Western) words phonetically in Japanese - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. It is also used to write Japanese words with visual emphasis - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. The Japanese scripts are not cursive, and when using precomposed kana (which is the norm) involve no context-based shaping or positioning - Japanese orthography notes (r12a) [https://r12a.github.io/scripts/jpan/ja.html](https://r12a.github.io/scripts/jpan/ja.html)
5. The Halfwidth and Fullwidth Forms block consists of the additional forms needed to support conversion for existing texts that employ both forms ... In addition, this block contains halfwidth forms of the Katakana and Hangul Compatibility Jamo characters - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
6. Normalization Form KC additionally folds the differences between compatibility-equivalent characters that are inappropriately distinguished in many circumstances. For example, the halfwidth and fullwidth katakana characters will normalize to the same strings - Unicode Standard Annex #15: Unicode Normalization Forms [https://www.unicode.org/reports/tr15/](https://www.unicode.org/reports/tr15/)
7. Katakana syllables are phonetically equivalent to corresponding Hiragana syllables - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
8. Transforms default glyphs into glyphs that are appropriate for upright presentation in vertical writing mode - Registered features, u-z (OpenType): 'vert' Vertical Alternates [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
9. When used in writing Japanese or Korean, the Han characters are interspersed with other scripts unique to those languages (Hiragana and Katakana for Japanese; Hangul syllables for Korean) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
10. Hiragana and the related script Katakana use U+3099 ◌゙ COMBINING KATAKANA-HIRAGANA VOICED SOUND MARK and U+309A ◌゚ COMBINING KATAKANA-HIRAGANA SEMI-VOICED SOUND MARK to generate voiced and semivoiced syllables from the base syllables, respectively ... U+30FC ー KATAKANA-HIRAGANA PROLONGED SOUND MARK is used predominantly with Katakana and occasionally with Hiragana to denote a lengthened vowel of the previously written syllable - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
11. All common precomposed combinations of base syllable forms using these marks are already encoded as characters, and use of these precomposed forms is the predominant JIS usage ... These extensions to the Katakana syllabary are all "small" variants. They are used in Japan for phonetic transcription of Ainu and other languages. They may be used in combination with U+3099 ◌゙ COMBINING KATAKANA-HIRAGANA VOICED SOUND MARK and U+309A ◌゚ COMBINING KATAKANA-HIRAGANA SEMI-VOICED SOUND MARK to indicate modification of the sounds represented - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
12. Traditionally, the basic writing direction followed the conventions of Chinese handwriting, in top-down vertical lines arranged from right to left across the page. Under the influence of Western printing technologies, a horizontal, left-to-right directionality has become common - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
