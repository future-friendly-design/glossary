---
term: Hiragana script
slug: hiragana
aliases: []
level: intermediate
depth: core
summary: >-
  Hiragana is a script used to write Japanese, one of the language's two kana
  syllabaries.
related:
  - syllabary
  - katakana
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
  - title: Unicode Hiragana code chart (U+3040)
    url: https://www.unicode.org/charts/PDF/U3040.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Hiragana script

## Definition

Hiragana is a [script](script.md) used to write Japanese, one of the language's two kana [syllabaries](syllabary.md). Each rounded, cursive symbol stands for a syllable, and hiragana carries Japanese words written phonetically along with sentence particles and inflectional endings.<sup>1</sup> Its symbols are simplified, stylized versions of certain [Han characters](han-characters.md).<sup>2</sup>

For example, the script's own name, ひらがな ("hiragana"), is four symbols: hi, ra, ga, na (が is か "ka" with the voiced-sound mark).

{% hint style="info" %}
This glossary doesn't cover every hiragana property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Hiragana profile

These properties of hiragana apply to any [language](../linguistics/language.md) that uses it in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Hiragana                                                                                                                                                                        |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | ひらがな                                                                                                                                                                            |
| Languages                            | Japanese                                                                                                                                                                        |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                                               |
| [Marks](mark.md)                     | Voiced-sound mark (dakuten) and semi-voiced-sound mark (handakuten), which turn a base symbol into its voiced or semi-voiced counterpart; small kana modify the preceding sound |
| Numerals                             | Common ASCII digits (Japanese also uses kanji numerals)                                                                                                                         |
| Script type                          | [Syllabary](syllabary.md)                                                                                                                                                       |
| [Symbols](symbol.md)                 | Symbols each standing for a syllable (mora): a vowel alone, or a consonant plus a vowel                                                                                         |

### Hiragana rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use hiragana, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works in hiragana                                                                                                                                                                                                                                                                                                                    | Design systems                                                                                                                                                                                                                                                                         |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Japanese text runs left to right, or top to bottom when set vertically, but a line or column can still become bidirectional when [right-to-left](right-to-left.md) content, such as an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, is embedded in it                                                                                                                                 | The embedded right-to-left run then needs the Unicode bidirectional algorithm to reorder correctly<sup>3</sup>; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                 |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required: no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual analysis, and a voiced or semi-voiced syllable is usually its own precomposed symbol<sup>4</sup> (see OpenType and Text shaping below)                                                                                                                                                            | Hiragana needs no per-symbol shaping, so the design-critical work is layout, not [glyph](../../programming-terms/fonts/glyph.md) substitution: the mixed-script line, the vertical forms, and any ruby (see those rows below)                                                                                                    |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | [Noto Sans Japanese](https://fonts.google.com/noto/specimen/Noto+Sans+JP) is a free, open-source font from Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project, covering the script's [characters](../../programming-terms/text-in-software/character.md) and the OpenType features they need (see OpenType and Text shaping)                                                       | Treat the [typeface](../../programming-terms/fonts/typeface.md) as a foundational choice, and confirm it covers every language you support that uses the script (see [font coverage](../../programming-terms/fonts/font-coverage.md)), not just one                                                                                 |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md) for glyph substitution and, when text is set vertically, a vertical-forms feature that swaps in the vertical glyph forms<sup>5</sup>; there are no [joining](joining.md) or reordering features                                                            | Confirm the font actually ships the vertical kana forms if you set text vertically, not just the horizontal glyphs. See the Text shaping row below                                                                                                                                     |
| Ruby (furigana)                                                                               | Hiragana is set small above or beside [kanji](han-characters.md) to show their pronunciation<sup>6</sup>                                                                                                                                                                                                                                    | If you support ruby, confirm it renders and positions correctly; it is a layout feature, not decorative styling                                                                                                                                                                        |
| Script mixing                                                                                 | In ordinary Japanese, hiragana is interspersed with [katakana](katakana.md) and [kanji](han-characters.md), the Japanese [Han characters](han-characters.md)<sup>7</sup>                                                                                                                                                                    | You are never setting hiragana by itself, so the three scripts have to share one line, sit on compatible metrics, and read as one text; confirm the font covers all three with harmonized [weights](../../programming-terms/fonts/font-weight.md)                                                                                      |
| [Text direction](text-direction.md)                                                           | Horizontal [left to right](left-to-right.md), and traditionally [vertical](../../terms/vertical-text.md): top to bottom in columns running right to left ([tategaki](tategaki.md))<sup>8</sup>                                                                                                                                              | Support vertical layout if your text calls for it (see OpenType and Text shaping below for how the vertical forms are substituted)                                                                                                                                                     |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Little to none for horizontal text: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per symbol, with no joining or reordering. Vertical setting is the exception: the engine reads the font's vertical-forms feature (see OpenType above) and substitutes the vertical glyph forms | Horizontal kana renders in any tool as long as the font is present; vertical kana needs a pipeline that applies the vertical forms, so test vertical layout in the actual design tools your team uses, not just the browser                                                            |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | Hiragana, [U+3040 to U+309F](https://www.unicode.org/charts/PDF/U3040.pdf)                                                                                                                                                                                                                                                                  | No special handling beyond ensuring [font coverage](../../programming-terms/fonts/font-coverage.md) of the block, alongside the katakana and kanji hiragana shares a line with                                                                                                         |
| Voiced-sound marks                                                                            | A base symbol takes a voiced mark (dakuten) or semi-voiced mark (handakuten) to form its voiced or semi-voiced counterpart                                                                                                                                                                                                                  | A voiced or semi-voiced syllable is usually its own precomposed symbol, with a base-plus-[combining mark](../../programming-terms/text-in-software/combining-mark.md) form also possible,<sup>9</sup> so confirm the marks render, not just the base symbols |

### In practice

* **Cover all three scripts, not just the kana:** confirm the font sets hiragana, [katakana](katakana.md), and [kanji](han-characters.md) together with compatible weights and metrics, and renders the voiced-sound marks, not just the base symbols. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Test with a real sentence, not a kana grid:** set a real Japanese sentence that mixes all three scripts, and if you support vertical text ([tategaki](tategaki.md)) or ruby, confirm those render too. Tool support for [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) and vertical text varies, so test early.
* **Check the orthography, not just the script:** whether a word is written in hiragana, katakana, or kanji is an orthographic choice, not a free one, so do not swap scripts to fit a layout. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (9)</summary>

* [CJK](cjk.md): a name for the writing systems of China, Japan and Korea taken together. Hiragana is one of the scripts in it, used for Japanese
* [Han characters script](han-characters.md): a script in which each symbol stands for a word. The symbols of hiragana are simplified from certain Han characters, and Japanese text mixes the two scripts
* [Joining](joining.md): when symbols connect and change shape by their place in a word. Hiragana does not do this
* [Katakana script](katakana.md): a Japanese script with one symbol for each syllable. It covers the same syllables as hiragana, but katakana is for loanwords and emphasis
* [Mark](mark.md): a symbol that changes or goes with another symbol. In hiragana, a voiced-sound mark turns か (ka) into が (ga)
* [Script](script.md): a set of symbols, marks and rules for writing. Hiragana is one of the scripts used to write Japanese
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how hiragana can run across the page or down it
* [Syllabary](syllabary.md): the type of script hiragana is. Each symbol stands for a whole syllable, not for a single sound
* [Symbol](symbol.md): one visual element of a script. In hiragana, each one stands for a syllable, such as ら (ra)

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (6)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. For hiragana, it is ひらがな
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. If a rule for Japanese is missing there, people who use the language can propose it
* [Language](../linguistics/language.md): hiragana is used to write Japanese, together with katakana and Han characters
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Use the one for Japanese with text in hiragana
* [Orthography](orthography.md): the rules one language has for using a script. In Japanese, they guide which words are in hiragana, so do not change the script to fit a layout
* [Writing system](writing-system.md): the symbols and rules for writing one language. The Japanese one mixes hiragana with katakana, Han characters and Latin

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours has no shape for a character. Name one that covers hiragana, or readers whose device has none see empty boxes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Japanese puts hiragana, katakana and Han characters on one line, so choose a font that has all three
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Check that yours can show the sound marks of hiragana, not just the base symbols
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Hiragana, katakana and Han characters share a line, so their weights have to look even
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A hiragana symbol can need two, one for horizontal text and one for vertical text
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. Noto Sans Japanese is one that covers hiragana
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the vertical shapes for hiragana, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The one to look for swaps in the vertical shapes when hiragana is set in columns
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Judge it with a real Japanese sentence that mixes the scripts, not with hiragana alone

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A symbol with its voiced-sound mark, such as が, is usually saved as one character
* [Combining mark](../../programming-terms/text-in-software/combining-mark.md): a character that attaches to the one before it. The voiced-sound mark can be saved this way, so test が saved as か and a mark as well
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Hiragana does not need it, so the design work is in mixed scripts and vertical text
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. Horizontal hiragana appears in the order it is stored in
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Test vertical hiragana in the design tools your team uses, not only in a browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Vertical hiragana needs this step to get its vertical shapes, even when the font has them
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. Hiragana has its own block, so to check a font for Japanese, check katakana and Han characters too

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (8)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Japanese sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and other text that people type, so that they cannot change the order of the Japanese around them
* [Hebrew script](hebrew-script.md): runs right to left, as Arabic does. A team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction of horizontal Japanese text. Any tool with the right font can show hiragana this way, but vertical text needs testing
* [Right-to-left](right-to-left.md): the direction of Arabic and Hebrew. The columns of vertical Japanese text are ordered this way too, but each column is read from top to bottom
* [Tategaki](tategaki.md): the traditional Japanese form of vertical text. A Japanese product may need both tategaki and horizontal text, so ask readers which they expect
* [Text direction](text-direction.md): the script rule that says which way text runs. Hiragana can run left to right, or top to bottom in columns
* [Vertical text](../../terms/vertical-text.md): text set in columns that run from top to bottom. Supporting it for hiragana also changes scrolling, form controls and line breaks

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Record there which font covers hiragana, katakana and Han characters together
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. The token for body text can hold another typeface for Japanese, under the same name
* [Theme](../../design-terms/theme.md): styling decisions that switch together. A theme for Japanese can bring its own typeface and line height, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 40 pages that link to Hiragana script</summary>

**Writing systems & script terms (17):** [Bidirectional text](bidirectional-text.md) · [CJK](cjk.md) · [Han characters script](han-characters.md) · [Joining](joining.md) · [Katakana script](katakana.md) · [Left-to-right](left-to-right.md) · [Mark](mark.md) · [Orthography](orthography.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Tategaki](tategaki.md) · [Text direction](text-direction.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](writing-system.md)

**Language & linguistic terms (1):** [Language](../linguistics/language.md)

**Typography (2):** [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Measure](../../design-terms/typography/measure.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (8):** [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (3):** [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (3):** [Character](../../programming-terms/text-in-software/character.md) · [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

</details>

### Further learning

* Code & specs: [Requirements for Japanese Text Layout (W3C)](https://www.w3.org/TR/jlreq/)
* Design tools: [Noto Sans Japanese (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+JP)
* Foundations: [Unicode Hiragana code chart (U+3040)](https://www.unicode.org/charts/PDF/U3040.pdf)

## Cited sources

1. Hiragana is the cursive syllabary used to write Japanese words phonetically and to write sentence particles and inflectional endings - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. The Japanese developed two syllabaries, Hiragana and Katakana, whose shapes are simplified or stylized versions of certain ideographs - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
4. The Japanese scripts are not cursive, and when using precomposed kana (which is the norm) involve no context-based shaping or positioning - Japanese orthography notes (r12a) [https://r12a.github.io/scripts/jpan/ja.html](https://r12a.github.io/scripts/jpan/ja.html)
5. Transforms default glyphs into glyphs that are appropriate for upright presentation in vertical writing mode - Registered features, u-z (OpenType): 'vert' Vertical Alternates [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
6. A run of ruby text, usually attached to the right of the characters in vertical writing mode or immediately above them in horizontal writing mode, indicates the reading or the meaning of those characters ... Mainly Hiragana (cl-15) characters are often used for ruby to indicate how to read ideographic characters (cl-19) - Requirements for Japanese Text Layout (W3C) [https://www.w3.org/TR/jlreq/](https://www.w3.org/TR/jlreq/)
7. When used in writing Japanese or Korean, the Han characters are interspersed with other scripts unique to those languages (Hiragana and Katakana for Japanese; Hangul syllables for Korean) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
8. Traditionally, the basic writing direction followed the conventions of Chinese handwriting, in top-down vertical lines arranged from right to left across the page. Under the influence of Western printing technologies, a horizontal, left-to-right directionality has become common - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
9. Hiragana and the related script Katakana use U+3099 ◌゙ COMBINING KATAKANA-HIRAGANA VOICED SOUND MARK and U+309A ◌゚ COMBINING KATAKANA-HIRAGANA SEMI-VOICED SOUND MARK to generate voiced and semivoiced syllables from the base syllables, respectively. All common precomposed combinations of base syllable forms using these marks are already encoded as characters, and use of these precomposed forms is the predominant JIS usage - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
