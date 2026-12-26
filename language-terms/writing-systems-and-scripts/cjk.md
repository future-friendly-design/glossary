---
term: CJK
slug: cjk
aliases:
  - CJK characters
  - CJKV
keywords:
  - CJK characters
  - CJKV
level: intermediate
depth: core
summary: CJK is a collective term for the writing systems of China, Japan, and Korea.
related:
  - han-characters
  - hiragana
  - katakana
  - hangul
  - logographic
status: voice-passed
version_added: 0.1
updated: 2026-07-07T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: 'Unicode FAQ: Chinese and Japanese'
    url: https://www.unicode.org/faq/han_cjk.html
    type: authority
  - title: Noto (Google Fonts)
    url: https://fonts.google.com/noto
    type: design-tool
license: CC-BY-4.0
tags:
  - writing-systems-scripts
---

# CJK

## Definition

CJK is a collective term for the writing systems of China, Japan, and Korea.<sup>1</sup> The three traditions share a large stock of [Han characters](han-characters.md), which [Unicode](../../programming-terms/text-in-software/unicode.md) encodes once as a unified set used across the written Chinese, Japanese, and Korean [languages](../linguistics/language.md).<sup>2</sup> The grouping is sometimes written CJKV, which is more accurate in a historical sense because earlier Vietnamese writing also used Han characters.<sup>3</sup>

CJK is a convenience grouping, not a single [script](script.md): what the members have in common is a set of shared engineering concerns, not a common ancestor, so you design for each script, not for "CJK" as a whole. Unicode's own guidance is that font choice is language-dependent, advising that a CJK font intended for one language be used to present that language's text.<sup>4</sup>

{% hint style="info" %}
This glossary doesn't cover every CJK script or every shared concern; select a linked term to navigate to its glossary page to learn more. As new glossary entries are [contributed](../../CONTRIBUTING.md), they will be linked.
{% endhint %}

### What unites the members

These are the traits the group holds in common. The members are different scripts, so treat this as the shared starting point, not a specification for any one of them.

| Shared feature                      | Across the CJK group                                                                                                                                                                                                                     | Design systems                                                                                                                                                                                                                          |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Grouping                            | The [writing systems](writing-system.md) of China, Japan, and Korea (CJK; CJKV includes Vietnam historically)                                                                                                                                                 | Because the members share the engineering concerns below, build that infrastructure once and it serves all three traditions; then scope which scripts you actually ship                                                                 |
| [Han characters](han-characters.md) | All three traditions use Han characters (hanzi, kanji, hanja), encoded once as CJK Unified Ideographs                                                                                                                                    | Set the text's language so the shared [code points](../../programming-terms/text-in-software/code-point.md) render with the right regional [glyphs](../../programming-terms/fonts/glyph.md)                                                                                       |
| Square layout                       | Characters are written within uniformly sized squares ([full-width](../../programming-terms/text-in-software/full-width.md)), so text sets on a fixed grid<sup>5</sup>                                                                   | Design to a fixed character grid rather than proportional spacing                                                                                                                                                                       |
| [Text direction](text-direction.md) | Traditionally [vertical](../../terms/vertical-text.md) (top to bottom, columns right to left); horizontal left to right is now common<sup>6</sup>                                                                                        | Vertical layout is a real requirement, not an edge case, if you support traditional setting                                                                                                                                             |
| Script mixing                       | Han characters are interspersed with the region's other scripts (kana in Japanese, hangul in Korean)<sup>7</sup>                                                                                                                         | Two or three scripts share one line, so the font has to harmonize them at compatible [weights](../../programming-terms/fonts/font-weight.md) and metrics                                                                                                                                |
| Rendering                           | It needs no [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) [reordering](../../programming-terms/text-shaping-and-layout/reordering.md), but the correct glyph is language-dependent (Han unification)<sup>8</sup> and the fonts are very large<sup>9</sup> | Budget for very large fonts ([subsetting](../../programming-terms/fonts/font-subsetting.md), loading) and an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md) for text entry |

### Members

The CJK group gathers several scripts and this glossary doesn't cover every one; here are the main members, with a page linked where one exists. The Example column shows each linked script's own name, and the last column notes what makes each member its own thing. Select a linked term to navigate to its glossary page.

| Script                              | Languages                 | Example | Distinctive in the group                                                                                        |
| ----------------------------------- | ------------------------- | ------- | --------------------------------------------------------------------------------------------------------------- |
| [Han characters](han-characters.md) | Chinese, Japanese, Korean | 漢字      | [Logographic](logographic.md); tens of thousands of characters; the shared core, with language-dependent glyphs |
| [Hiragana](hiragana.md)             | Japanese                  | ひらがな    | Cursive kana [syllabary](syllabary.md); native words, particles, and inflections                                |
| [Katakana](katakana.md)             | Japanese (also Ainu)      | カタカナ    | Angular kana syllabary; loanwords and emphasis                                                                  |
| [Hangul](hangul.md)                 | Korean                    | 한글      | [Featural](featural-alphabet.md); letters (jamo) composed into square syllable blocks                           |
| Bopomofo (Zhuyin)                   | Mandarin Chinese          |         | Phonetic [symbols](symbol.md) used to teach and annotate pronunciation, mainly in Taiwan                                     |

### In practice

* **Cover the specific member, and set the language:** confirm the [font](../../programming-terms/fonts/font.md) covers the script you need, and tag the text's language so Han characters render with the right regional glyphs. The [Noto](../../programming-terms/fonts/noto-fonts.md) project ships free, open-licensed CJK families (separate Simplified Chinese, Traditional Chinese, Japanese, and Korean), and reaches scripts where commercial fonts are scarce. See [font coverage](../../programming-terms/fonts/font-coverage.md).
* **Budget for scale and input:** CJK fonts carry tens of thousands of glyphs, so plan [subsetting](../../programming-terms/fonts/font-subsetting.md) and loading, and rely on an [input method editor](../../programming-terms/internationalization-and-localization/input-method-editor.md) for text entry rather than a one-key-per-character keyboard.
* **Verify per script, not by group:** the shared square grid and big-font concerns are a starting point, not a guarantee; a syllabary, a logography, and a featural block behave differently, so confirm each member on its own page and with a fluent reader.
* **If a rule is not documented, you may be the source:** for a language or use you support the conventions may not be in any library yet. Capture them with fluent readers, write them into your specs and [tokens](../../design-terms/design-token.md), and add them here (see [how to contribute](../../CONTRIBUTING.md)) or upstream, where Unicode's [CLDR Survey Tool](https://cldr.unicode.org/index/survey-tool) accepts community submissions and new [locales](../../programming-terms/internationalization-and-localization/locale.md).

***

### Related terms and mentions

[Baseline](../../design-terms/typography/baseline.md) · [CLDR](../../programming-terms/internationalization-and-localization/cldr.md) · [Code point](../../programming-terms/text-in-software/code-point.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Descender](../../design-terms/typography/descender.md) · [Design system](../../design-terms/design-system.md) · [Design token](../../design-terms/design-token.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Featural script](featural-alphabet.md) · [Figure styles](../../design-terms/typography/figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [Font subsetting](../../programming-terms/fonts/font-subsetting.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Full-width](../../programming-terms/text-in-software/full-width.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hiragana script](hiragana.md) · [Input method editor (IME)](../../programming-terms/internationalization-and-localization/input-method-editor.md) · [Katakana script](katakana.md) · [Language](../linguistics/language.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Locale](../../programming-terms/internationalization-and-localization/locale.md) · [Logographic](logographic.md) · [Measure](../../design-terms/typography/measure.md) · [Mongolian script (traditional)](mongolian-script.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [Orthography](orthography.md) · [Readability](../../design-terms/typography/readability.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Script](script.md) · [Segmentation](../../programming-terms/text-in-software/segmentation.md) · [Syllabary](syllabary.md) · [Symbol](symbol.md) · [Tategaki](tategaki.md) · [Text direction](text-direction.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Unicode](../../programming-terms/text-in-software/unicode.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md) · [Writing system](writing-system.md) · [x-height](../../design-terms/typography/x-height.md) · [Writing systems & scripts](./)

### Further reading

* Design tools: [Noto (Google Fonts)](https://fonts.google.com/noto)
* Foundations: [Unicode FAQ: Chinese and Japanese](https://www.unicode.org/faq/han_cjk.html)

### Sources

1. Although the term “CJK” ... Chinese, Japanese, and Korean ... is used throughout this text to describe the languages that currently use Han ideographic characters - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
2. The Unicode Standard contains a set of unified Han ideographic characters used in the written Chinese, Japanese, and Korean languages - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
3. it should be noted that earlier Vietnamese writing systems were based on Han ideographs. Consequently, the term “CJKV” would be more accurate in a historical sense - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
4. It is therefore advisable that a CJK font intended for Japanese be used for presenting Japanese text to Japanese users - Unicode FAQ: Chinese and Japanese [https://www.unicode.org/faq/han\_cjk.html](https://www.unicode.org/faq/han_cjk.html)
5. In all these East Asian scripts, the characters (Chinese ideographs, Japanese kana, Korean Hangul syllables, and Yi syllables) are written within uniformly sized rectangles, usually squares - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
6. Traditionally, the basic writing direction followed the conventions of Chinese handwriting, in top-down vertical lines arranged from right to left across the page. Under the influence of Western printing technologies, a horizontal, left-to-right directionality has become common - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
7. When used in writing Japanese or Korean, the Han characters are interspersed with other scripts unique to those languages (Hiragana and Katakana for Japanese; Hangul syllables for Korean) - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
8. There may be a wide variation in the glyphs used in different countries and for different applications - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
9. The Han ideographic characters constitute a very large set, numbering in the tens of thousands - The Unicode Standard, Version 18.0, Chapter 18: East Asia [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-18/)
