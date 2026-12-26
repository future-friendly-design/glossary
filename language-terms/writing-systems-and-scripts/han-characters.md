---
term: Han characters script
slug: han-characters
aliases:
  - hanzi
  - kanji
  - hanja
  - Chinese characters
keywords:
  - hanzi
  - kanji
  - hanja
  - Chinese characters
level: intermediate
depth: core
summary: >-
  Han characters are a script used to write Chinese and, in part, Japanese and
  Korean.
related:
  - logographic
  - logosyllabary
  - cjk
  - hiragana
  - katakana
  - hangul
child_of: logographic
status: voice-passed
version_added: 0.1
updated: 2026-07-06T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: Requirements for Chinese Text Layout (W3C)
    url: https://www.w3.org/TR/clreq/
    type: code
  - title: Noto Sans Simplified Chinese (Google Fonts)
    url: https://fonts.google.com/noto/specimen/Noto+Sans+SC
    type: design-tool
  - title: Unicode CJK Unified Ideographs code chart (U+4E00)
    url: https://www.unicode.org/charts/PDF/U4E00.pdf
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# Han characters script

## Definition

Han characters are a [script](script.md) used to write Chinese and, in part, Japanese and Korean. They are [logographic](logographic.md): each character represents a word, not just a sound, and they developed from [pictographic](pictographic.md) and [ideographic](ideographic.md) principles.<sup>1</sup> They are known as hànzì in Chinese, kanji in Japanese, and hanja in Korean,<sup>2</sup> and although Unicode's block name calls them ideographs, that is a conventional cover term, not a claim that each is a picture of an idea.<sup>3</sup>

For example, the single character 人 ("person") is shared across the [languages](../linguistics/language.md), read rén in Chinese, jin or nin in Japanese, and in (인) in Korean.

{% hint style="info" %}
This glossary doesn't cover every Han character property, feature, and rule; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### Han characters profile

These properties of Han characters apply to any language that uses them in its [writing system](writing-system.md). Beyond the [script rules](script-rules.md) below, each language also defines its own conventions for using the script, known as its [orthography](orthography.md).

| Property                             | Han characters                                                                                                                                                  |
| ------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Autonym](../linguistics/autonym.md) | 漢字                                                                                                                                                              |
| Languages                            | Chinese, Japanese, Korean (historically also Vietnamese)                                                                                                        |
| Letter case                          | None (no uppercase and lowercase)                                                                                                                               |
| [Marks](mark.md)                     | Rare: historic ideographic [tone marks](tone-mark.md) (U+302A to U+302D) mark unusual pronunciations in classical texts; no regular combining vowel or tone marks in modern use |
| Numerals                             | Han numerals (一, 二, 三, and so on) alongside common ASCII digits                                                                                                 |
| Script type                          | [Logographic](logographic.md) (Chinese is more precisely a [logosyllabary](logosyllabary.md))                                                                   |
| [Symbols](symbol.md)                 | Logographic characters, each standing for a word or morpheme (and mapping to a spoken syllable)                                                                 |

### Han characters rules and digital use considerations

If your [design system](../../design-terms/design-system.md) supports languages that use Han characters, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works with Han characters                                                                                                                                                                                                                                                                                                                                                                                                                  | Design systems                                                                                                                                                                                                                                                                                                                                                                                                               |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Han text runs left to right, or top to bottom when set vertically, but a line or column can still become bidirectional when [right-to-left](right-to-left.md) content, such as an [Arabic](arabic-script.md) or [Hebrew](hebrew-script.md) name, is embedded in it                                                                                                                                                                                                                                            | The embedded right-to-left run then needs the Unicode bidirectional algorithm to reorder correctly<sup>4</sup>; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                                                                                                                                                       |
| Character set size                                                                            | The characters number in the tens of thousands<sup>5</sup>                                                                                                                                                                                                                                                                                                                                                                                        | Scale drives [font](../../programming-terms/fonts/font.md) file size and [subsetting](../../programming-terms/fonts/font-subsetting.md), [glyph](../../programming-terms/fonts/glyph.md) coverage, and input: text entry relies on an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md) that converts typed sounds into characters, rather than one key per symbol |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required for horizontal text: each [character](../../programming-terms/text-in-software/character.md) maps to one glyph in a fixed, equal square cell<sup>6</sup>, with no [reordering](../../programming-terms/text-shaping-and-layout/reordering.md) or contextual shaping<sup>7</sup>; vertical setting is the exception (see OpenType and Text shaping below)                                                                                                                                                                                                                   | The design-critical work is not glyph shaping but choosing the right regional glyph by language (see Han unification below) and supporting vertical layout where you need it                                                                                                                                                                                                                                                 |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project ships a free, open-source family per region: Noto Sans [SC](https://fonts.google.com/noto/specimen/Noto+Sans+SC) and [TC](https://fonts.google.com/noto/specimen/Noto+Sans+TC) for Chinese, [JP](https://fonts.google.com/noto/specimen/Noto+Sans+JP) for Japanese, and [KR](https://fonts.google.com/noto/specimen/Noto+Sans+KR) for Korean (see OpenType and Text shaping) | Pick the regional variant that matches your content's language (see Han unification below), not just any font, or readers see the wrong regional forms; confirm it covers the languages you support (see [font coverage](../../programming-terms/fonts/font-coverage.md))                                                                                                                                                    |
| Han unification                                                                               | One code point covers a character shared across Chinese, Japanese, and Korean, but its printed form can differ by region, so the correct glyph depends on the language                                                                                                                                                                                                                                                                            | Unicode encodes a single set of unified Han characters shared across Chinese, Japanese, and Korean,<sup>8</sup> but the glyphs used can vary widely from country to country,<sup>9</sup> so set the text's language and pick a matching font (a Chinese font and a Japanese font draw the same [code point](../../programming-terms/text-in-software/code-point.md) differently), or a reader sees the wrong regional forms  |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md) for glyph substitution and, when text is set vertically, a vertical-forms feature that swaps in the upright or rotated vertical glyphs<sup>10</sup>; there are no [joining](joining.md) or reordering features                                                                                                                                                    | Confirm the font actually ships the vertical glyph forms if you set text vertically, not just the horizontal glyphs. See the Text shaping row below                                                                                                                                                                                                                                                                          |
| [Text direction](text-direction.md)                                                           | Horizontal [left to right](left-to-right.md), and traditionally [vertical](../../terms/vertical-text.md): top to bottom in columns running right to left ([tategaki](tategaki.md))<sup>11</sup>                                                                                                                                                                                                                                                   | Text runs horizontally by default now, but the traditional vertical form is still used, so support vertical layout if your languages call for it (see Text shaping below for how the vertical forms are substituted)                                                                                                                                                                                                         |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Little to none for horizontal text: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per character, with no joining, reordering, or mark positioning. Vertical setting is the exception: the engine reads the font's vertical-forms feature (see OpenType above) and substitutes the vertical glyph forms                                                                                 | A correct font is necessary but not sufficient for vertical text: a tool or pipeline that places glyphs without shaping renders vertical Han with the wrong forms even with a fully-featured font. Horizontal Han renders in any tool as long as the font is present, but test vertical layout in the actual design tools your team uses, not just the browser                                                               |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | CJK Unified Ideographs, [U+4E00 to U+9FFF](https://www.unicode.org/charts/PDF/U4E00.pdf) (plus many extension blocks)                                                                                                                                                                                                                                                                                                                             | A Han font carries thousands of glyphs, so plan subsetting and loading, and confirm [font coverage](../../programming-terms/fonts/font-coverage.md) spans the characters your languages need                                                                                                                                                                                                                                 |

### In practice

* **Budget for coverage and size before you commit a [typeface](../../programming-terms/fonts/typeface.md):** a Han font carries thousands of glyphs, so plan [subsetting](../../programming-terms/fonts/font-subsetting.md) and loading, and confirm the [font coverage](../../programming-terms/fonts/font-coverage.md) spans the characters your languages need.
* **Set the language so the right regional glyph shows:** because Han unification puts one code point behind region-varying forms, tag the text's language and choose a matching font, or Chinese and Japanese readers may see each other's character shapes. Test with a character known to differ across regions.
* **Check the orthography, not just the script:** Simplified and Traditional Chinese, and the Japanese and Korean character sets, differ in which characters and forms they use, so do not treat "Chinese" or "[CJK](cjk.md)" as one target. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a language or a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

## References

**Parent:** [Logographic](logographic.md)

**Also called:**

* Chinese characters: the usual English name. The [Unicode FAQ on Chinese and Japanese](https://www.unicode.org/faq/han_cjk.html) says so
* Hanja: the Korean name, in the [Unicode glossary](https://www.unicode.org/glossary/#hanja)
* Hanzi: the Chinese name, also written hànzì, as in the [Unicode FAQ on Chinese and Japanese](https://www.unicode.org/faq/han_cjk.html)
* Kanji: the Japanese name, in the [Unicode FAQ on Chinese and Japanese](https://www.unicode.org/faq/han_cjk.html)

### Related terms and mentions

<details>

<summary>To understand the script: what kind is it, and what is it made of? (14)</summary>

* [CJK](cjk.md): a name for the writing systems of China, Japan and Korea taken together. Han characters are what all three share
* [Hangul script](hangul.md): a script built from letters that are grouped into blocks. Korean is written in Hangul and, in part, in Han characters
* [Hiragana script](hiragana.md): a Japanese script with one symbol for each syllable. Its symbols are simplified from certain Han characters, and Japanese text mixes the two scripts
* [Ideographic](ideographic.md): describes a symbol that stands for an idea. Unicode calls Han characters ideographs, but each character stands for a word, so logographic is more accurate
* [Joining](joining.md): when symbols connect and change shape by their place in a word. Han characters do not do this, and each one keeps to its own square
* [Katakana script](katakana.md): a Japanese script with one symbol for each syllable. In Japanese text, katakana shares the line with Han characters, so the font needs both
* [Logographic](logographic.md): the type of script Han characters are. Each character stands for a word or a meaningful part of a word, not just a sound
* [Logosyllabary](logosyllabary.md): a more precise name for the way Chinese uses Han characters. Each one stands for a word or part of a word, and for a syllable
* [Mark](mark.md): a symbol that changes or goes with another symbol. Modern text in Han characters has no regular vowel marks or tone marks
* [Pictographic](pictographic.md): describes a symbol that is a picture of what it means. Han characters developed partly from this idea, but each one now stands for a word
* [Script](script.md): a set of symbols, marks and rules for writing. Han characters are one, shared by Chinese, Japanese and Korean
* [Script rules](script-rules.md): say how the symbols of a script behave, such as how Han characters can run across the page or down it
* [Symbol](symbol.md): one visual element of a script. In this script, each character is a symbol, such as 人 ("person")
* [Tone mark](tone-mark.md): shows the tone of a syllable. The ones for Han characters are historic, and show unusual pronunciations in classical texts

</details>

<details>

<summary>To support a language that uses the script: what is different for each language? (9)</summary>

* [Autonym](../linguistics/autonym.md): the name people use for their own language or script. For Han characters, it is written 漢字
* [CLDR](../../programming-terms/internationalization-and-localization/cldr.md): shared data on how each language writes things such as dates and numbers. If a rule for one of the languages that use Han characters is missing there, people can propose it
* [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md): software that turns what a person types into the characters they mean. Han characters need it, because there are too many for one key each
* [Language](../linguistics/language.md): Han characters are used to write Chinese and, in part, Japanese and Korean. Tell software which language the text is in, or readers can see the wrong regional shapes
* [Language family](../linguistics/language-family.md): languages that share an origin. Japanese and Mandarin Chinese both use Han characters, but are in different families, so a shared script does not mean related languages
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a code that says which language a text is in. Use it to choose the font list, so that Chinese, Japanese and Korean readers each get the shapes they expect
* [Locale](../../programming-terms/internationalization-and-localization/locale.md): a short code for a language and a place, so that software can look up what is usual there. Do not use one for all Chinese text, because Simplified and Traditional Chinese need different fonts
* [Orthography](orthography.md): the rules one language has for using a script. Simplified Chinese, Traditional Chinese, Japanese and Korean differ in which Han characters and forms they use
* [Writing system](writing-system.md): the symbols and rules for writing one language. The Japanese one mixes Han characters with hiragana, katakana and Latin

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (9)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the next font in the list, for characters yours does not have. Make a list for each language. In one shared list the first font wins, and Japanese can get Chinese shapes
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of characters. A font for Han characters holds thousands, so the file is large, and you need to plan how it loads
* [Font coverage](../../programming-terms/fonts/font-coverage.md): the characters a font has shapes for. Chinese, Japanese and Korean use different sets of Han characters, so check for every language you support
* [Font subsetting](../../programming-terms/fonts/font-subsetting.md): making a smaller copy of a font with only the characters you expect to use. A Han character left out of the copy is shown in another font, or as an empty box
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. The same Han character can have different shapes for Chinese and Japanese readers, so test one that you know differs
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. For Han characters, it has separate fonts for Simplified Chinese, Traditional Chinese, Japanese and Korean
* [OpenType](../../programming-terms/fonts/opentype.md): the most widely used format for font files. A font can be in this format and still leave out the vertical shapes for Han characters, so check
* [OpenType features](../../programming-terms/fonts/opentype-features.md): named groups of instructions inside a font. The one to look for swaps in the vertical shapes when Han characters are set in columns
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. For Han characters, pick the regional version that matches the language of your text, not just any version

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores and numbers. The word is used in a second way for the written symbols of this script
* [Code point](../../programming-terms/text-in-software/code-point.md): the number Unicode gives to a character. Chinese and Japanese can share one number for a Han character, so the number does not say which regional shape to show
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. Horizontal Han text does not need it, so the harder work is choosing the right regional shapes
* [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md): showing symbols in a different order from the stored one. In horizontal Han text, the characters appear in the order they are stored in
* [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md): the software that does text shaping. Test vertical Han text in the design tools your team uses, not only in a browser
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): the step that picks shapes from the font and places them. Without it, vertical Han text has the wrong shapes, even with the right font
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number, in groups called blocks. Han characters are in one main block and many extra ones, so check that your font has the ones you need

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (8)</summary>

* [Arabic script](arabic-script.md): runs right to left. An Arabic name keeps that direction inside a Chinese sentence, so one line holds two directions
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate text that people type (set it apart in the code), so that it cannot change the order of the Han text around it
* [Hebrew script](hebrew-script.md): runs right to left, as Arabic does. A team that plans only for Arabic names can miss Hebrew ones
* [Left-to-right](left-to-right.md): the direction Han characters run in by default now. Add vertical text only where your languages call for it
* [Right-to-left](right-to-left.md): the direction of Arabic and Hebrew. The columns of vertical Han text are ordered this way too, but each column is read from top to bottom
* [Tategaki](tategaki.md): the traditional Japanese form of vertical text. A Japanese product may need both tategaki and horizontal text, so ask readers which they expect
* [Text direction](text-direction.md): the script rule that says which way text runs. Han characters can run left to right, or top to bottom in columns
* [Vertical text](../../terms/vertical-text.md): text set in columns that run from top to bottom. Supporting it for Han characters also changes scrolling, form controls and line breaks

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Design system](../../design-terms/design-system.md): where teams share design decisions. Record there which font goes with each language that uses Han characters
* [Design token](../../design-terms/design-token.md): saves one design decision for design tools and code to share. Under one name, it can hold another typeface for Simplified Chinese, Traditional Chinese and Japanese
* [Theme](../../design-terms/theme.md): styling decisions that switch together. Simplified Chinese, Traditional Chinese and Japanese can each have a theme with the right typeface, so you do not need a second set of components

</details>

<details>

<summary>Backlinks: 43 pages that link to Han characters script</summary>

**Writing systems & script terms (9):** [CJK](cjk.md) · [Hiragana script](hiragana.md) · [Ideographic](ideographic.md) · [Katakana script](katakana.md) · [Logographic](logographic.md) · [Logosyllabary](logosyllabary.md) · [Syllabary](syllabary.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](writing-system.md)

**Language & linguistic terms (3):** [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md) · [Phoneme](../linguistics/phoneme.md)

**Typography (4):** [Baseline](../../design-terms/typography/baseline.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Measure](../../design-terms/typography/measure.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md)

**Design tokens (1):** [Design token](../../design-terms/design-token.md)

**Design systems (1):** [Design system](../../design-terms/design-system.md)

**Font terms (9):** [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (6):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (6):** [Character](../../programming-terms/text-in-software/character.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Plane / Basic Multilingual Plane](../../programming-terms/text-in-software/plane-bmp.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [UTF-8](../../programming-terms/text-in-software/utf-8.md)

</details>

### Further learning

* Code & specs: [Requirements for Chinese Text Layout (W3C)](https://www.w3.org/TR/clreq/)
* Design tools: [Noto Sans Simplified Chinese (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+SC)
* Foundations: [Unicode CJK Unified Ideographs code chart (U+4E00)](https://www.unicode.org/charts/PDF/U4E00.pdf)

## Cited sources

1. characters that originated among the Chinese to write the Chinese language. They are now used in China, Japan, and Korea. They are logographic (each character represents a word, not just a sound) characters that developed from pictographic and ideographic principles - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. Several standard romanizations of the term used to refer to East Asian ideographic characters are commonly used. They include hànzì (Chinese), kanzi (Japanese), kanji (colloquial Japanese), hanja (Korean), and Chữ hán (Vietnamese) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. Taken literally, the word “ideograph” applies only to some of the ancient original character forms ... but the term “Han ideographs” remains in English usage as a conventional cover term for the script as a whole - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
4. Without a clear specification, ambiguities can arise in determining the ordering of the displayed characters when the horizontal direction of the text is not uniform. This specification provides for unambiguous handling of bidirectional text - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. The Han ideographic characters constitute a very large set, numbering in the tens of thousands - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
6. In form, Han characters are monospaced. Every character takes the same vertical and horizontal space, regardless of how simple or complex its particular form is - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
7. Han characters have no contextual variation or placement of glyphs - Chinese (r12a script notes) [https://r12a.github.io/scripts/hani/zh.html](https://r12a.github.io/scripts/hani/zh.html)
8. The Unicode Standard contains a set of unified Han ideographic characters used in the written Chinese, Japanese, and Korean languages - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
9. There may be a wide variation in the glyphs used in different countries and for different applications - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
10. Transforms default glyphs into glyphs that are appropriate for upright presentation in vertical writing mode - Registered features, u-z (OpenType): 'vert' Vertical Alternates [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
11. Traditionally, the basic writing direction followed the conventions of Chinese handwriting, in top-down vertical lines arranged from right to left across the page. Under the influence of Western printing technologies, a horizontal, left-to-right directionality has become common - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
