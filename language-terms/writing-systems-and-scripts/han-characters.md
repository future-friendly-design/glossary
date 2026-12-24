---
term: Han characters script
slug: han-characters
aliases:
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

For example, the single character 人 ("person") is shared across the languages, read rén in Chinese, jin or nin in Japanese, and in (인) in Korean.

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
| [Marks](mark.md)                     | Rare: historic ideographic tone marks (U+302A to U+302D) mark unusual pronunciations in classical texts; no regular combining vowel or tone marks in modern use |
| Numerals                             | Han numerals (一, 二, 三, and so on) alongside common ASCII digits                                                                                                 |
| Script type                          | [Logographic](logographic.md) (Chinese is more precisely a [logosyllabary](logosyllabary.md))                                                                   |
| [Symbols](symbol.md)                 | Logographic characters, each standing for a word or morpheme (and mapping to a spoken syllable)                                                                 |

### Han characters rules and digital use considerations

If your design system supports languages that use Han characters, here are some considerations to keep in mind:

| Rule or feature                                                                               | How it works with Han characters                                                                                                                                                                                                                                                                                                                                                                                                                  | Design systems                                                                                                                                                                                                                                                                                                                                                                                                               |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Bidirectional text](bidirectional-text.md)                                                   | Han text runs left to right, or top to bottom when set vertically, but a line or column can still become bidirectional when right-to-left content, such as an Arabic or Hebrew name, is embedded in it                                                                                                                                                                                                                                            | The embedded right-to-left run then needs the Unicode bidirectional algorithm to reorder correctly<sup>4</sup>; isolate embedded content whose direction you do not control, so it cannot disturb the surrounding text                                                                                                                                                                                                       |
| Character set size                                                                            | The characters number in the tens of thousands<sup>5</sup>                                                                                                                                                                                                                                                                                                                                                                                        | Scale drives [font](../../programming-terms/fonts/font.md) file size and [subsetting](../../programming-terms/fonts/font-subsetting.md), [glyph](../../programming-terms/fonts/glyph.md) coverage, and input: text entry relies on an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md) that converts typed sounds into characters, rather than one key per symbol |
| [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) | Not required for horizontal text: each character maps to one glyph in a fixed, equal square cell, with no reordering or contextual shaping<sup>6</sup>; vertical setting is the exception (see OpenType and Text shaping below)                                                                                                                                                                                                                   | The design-critical work is not glyph shaping but choosing the right regional glyph by language (see Han unification below) and supporting vertical layout where you need it                                                                                                                                                                                                                                                 |
| [Font](../../programming-terms/fonts/font.md) (open source)                                   | Google's [Noto](../../programming-terms/fonts/noto-fonts.md) project ships a free, open-source family per region: Noto Sans [SC](https://fonts.google.com/noto/specimen/Noto+Sans+SC) and [TC](https://fonts.google.com/noto/specimen/Noto+Sans+TC) for Chinese, [JP](https://fonts.google.com/noto/specimen/Noto+Sans+JP) for Japanese, and [KR](https://fonts.google.com/noto/specimen/Noto+Sans+KR) for Korean (see OpenType and Text shaping) | Pick the regional variant that matches your content's language (see Han unification below), not just any font, or readers see the wrong regional forms; confirm it covers the languages you support (see [font coverage](../../programming-terms/fonts/font-coverage.md))                                                                                                                                                    |
| Han unification                                                                               | One code point covers a character shared across Chinese, Japanese, and Korean, but its printed form can differ by region, so the correct glyph depends on the language                                                                                                                                                                                                                                                                            | Unicode encodes a single set of unified Han characters shared across Chinese, Japanese, and Korean,<sup>7</sup> but the glyphs used can vary widely from country to country,<sup>8</sup> so set the text's language and pick a matching font (a Chinese font and a Japanese font draw the same [code point](../../programming-terms/text-in-software/code-point.md) differently), or a reader sees the wrong regional forms  |
| [OpenType](../../programming-terms/fonts/opentype.md)                                         | The font uses standard [OpenType features](../../programming-terms/fonts/opentype-features.md) for glyph substitution and, when text is set vertically, a vertical-forms feature that swaps in the upright or rotated vertical glyphs<sup>9</sup>; there are no joining or reordering features                                                                                                                                                    | Confirm the font actually ships the vertical glyph forms if you set text vertically, not just the horizontal glyphs. See the Text shaping row below                                                                                                                                                                                                                                                                          |
| [Text direction](text-direction.md)                                                           | Horizontal [left to right](left-to-right.md), and traditionally [vertical](../../terms/vertical-text.md): top to bottom in columns running right to left ([tategaki](tategaki.md))<sup>10</sup>                                                                                                                                                                                                                                                   | Text runs horizontally by default now, but the traditional vertical form is still used, so support vertical layout if your languages call for it (see Text shaping below for how the vertical forms are substituted)                                                                                                                                                                                                         |
| [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)               | Little to none for horizontal text: the [shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) places one glyph per character, with no joining, reordering, or mark positioning. Vertical setting is the exception: the engine reads the font's vertical-forms feature (see OpenType above) and substitutes the vertical glyph forms                                                                                 | A correct font is necessary but not sufficient for vertical text: a tool or pipeline that places glyphs without shaping renders vertical Han with the wrong forms even with a fully-featured font. Horizontal Han renders in any tool as long as the font is present, but test vertical layout in the actual design tools your team uses, not just the browser                                                               |
| [Unicode](../../programming-terms/text-in-software/unicode.md) block                          | CJK Unified Ideographs, [U+4E00 to U+9FFF](https://www.unicode.org/charts/PDF/U4E00.pdf) (plus many extension blocks)                                                                                                                                                                                                                                                                                                                             | A Han font carries thousands of glyphs, so plan subsetting and loading, and confirm [font coverage](../../programming-terms/fonts/font-coverage.md) spans the characters your languages need                                                                                                                                                                                                                                 |

### In practice

* **Budget for coverage and size before you commit a typeface:** a Han font carries thousands of glyphs, so plan [subsetting](../../programming-terms/fonts/font-subsetting.md) and loading, and confirm the [font coverage](../../programming-terms/fonts/font-coverage.md) spans the characters your languages need.
* **Set the language so the right regional glyph shows:** because Han unification puts one code point behind region-varying forms, tag the text's language and choose a matching font, or Chinese and Japanese readers may see each other's character shapes. Test with a character known to differ across regions.
* **Check the orthography, not just the script:** Simplified and Traditional Chinese, and the Japanese and Korean character sets, differ in which characters and forms they use, so do not treat "Chinese" or "CJK" as one target. Pull per-language conventions from [locale](../../programming-terms/internationalization-and-localization/locale.md) data that Unicode's [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) publishes.
* **If a rule above is not documented, you may be the source:** the conventions for a language or a use you support may not be in any library yet. Capture them with fluent readers, write them into your specs and tokens, and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new locales.

***

### Related terms and mentions

[Autonym](../linguistics/autonym.md) · [Baseline](../../design-terms/typography/baseline.md) · [Bidirectional text](bidirectional-text.md) · [CJK](cjk.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hangul script](hangul.md) · [Hiragana script](hiragana.md) · [Ideographic](ideographic.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Katakana script](katakana.md) · [Language](../linguistics/language.md) · [Left-to-right](left-to-right.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Logographic](logographic.md) · [Logosyllabary](logosyllabary.md) · [Mark](mark.md) · [Measure](../../design-terms/typography/measure.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Orthography](orthography.md) · [Pictographic](pictographic.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Script](script.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [Script rules](script-rules.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Symbol](symbol.md) · [Tategaki](tategaki.md) · [Text direction](text-direction.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](writing-system.md) · [Writing systems & scripts](./)

### Further reading

* Code & specs: [Requirements for Chinese Text Layout (W3C)](https://www.w3.org/TR/clreq/)
* Design tools: [Noto Sans Simplified Chinese (Google Fonts)](https://fonts.google.com/noto/specimen/Noto+Sans+SC)
* Foundations: [Unicode CJK Unified Ideographs code chart (U+4E00)](https://www.unicode.org/charts/PDF/U4E00.pdf)

### Sources

1. They are logographic (each character represents a word, not just a sound) characters that developed from pictographic and ideographic principles - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. Several standard romanizations of the term used to refer to East Asian ideographic characters are commonly used, including hànzì (Chinese), kanzi and colloquial kanji (Japanese), hanja (Korean), and Chữ hán (Vietnamese) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. Taken literally, the word "ideograph" applies only to some of the ancient original character forms, but the term "Han ideographs" remains in English usage as a conventional cover term for the script as a whole - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
4. This annex describes specifications for the positioning of characters in text containing characters flowing from right to left, such as Arabic or Hebrew - Unicode Standard Annex #9: Unicode Bidirectional Algorithm [https://www.unicode.org/reports/tr9/](https://www.unicode.org/reports/tr9/)
5. The Han ideographic characters constitute a very large set, numbering in the tens of thousands - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
6. In form, Han characters are monospaced. Every character takes the same vertical and horizontal space, regardless of how simple or complex its particular form is - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
7. The Unicode Standard contains a set of unified Han ideographic characters used in the written Chinese, Japanese, and Korean languages - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
8. There may be a wide variation in the glyphs used in different countries and for different applications - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
9. Transforms default glyphs into glyphs that are appropriate for upright presentation in vertical writing mode - Registered features, u-z (OpenType): 'vert' Vertical Alternates [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz)
10. Traditionally, the basic writing direction followed the conventions of Chinese handwriting, in top-down vertical lines arranged from right to left across the page; under the influence of Western printing technologies, a horizontal, left-to-right directionality has become common - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
