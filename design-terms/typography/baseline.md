---
term: Baseline
slug: baseline
aliases: []
level: foundational
depth: core
summary: In typography, the baseline refers to an invisible line that aligns glyphs that are placed together in a line of text.
related:
  - cap-height
  - x-height
  - ascender
  - descender
  - leading
  - line-height
  - vertical-trim
  - hanging-baseline
  - script-rules
  - typography
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: 'CSS Inline Layout Module Level 3: baseline values (W3C)'
    url: https://www.w3.org/TR/css-inline-3/
    type: code
  - title: Baseline (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/baseline
    type: resource
child_of: typography
license: CC-BY-4.0
tags:
  - typography
  - writing-systems-scripts
  - shaping-layout
---

# Baseline

## Definition

In [typography](../../terms/typography.md), the baseline refers to an invisible line that aligns glyphs that are placed together in a line of text. For example, in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), the bottoms of the letters "x," "n," and "m" rest on top of the alphabetic baseline, while the tail of "g" (known as the [descender](descender.md)) drops below it.

However, not every [script](../../language-terms/writing-systems-and-scripts/script.md) sits its [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) on top of a baseline. The line a script aligns to depends on the script, and there are several baseline types. While this glossary doesn't cover every script, here are some you may want to explore. Select a linked term to open its glossary page:

| Script                                                                             | Example languages           | Baseline                                                                                 | How symbols sit                                                                                                                                                | Example          |
| ---------------------------------------------------------------------------------- | --------------------------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md)          | English, French, Vietnamese | Alphabetic baseline                                                                      | Symbols sit on the baseline, and descenders drop below it.<sup>1</sup>                                                                                         | page             |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md)       | Hindi, Marathi, Nepali      | [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) | Symbols hang from a top line, the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md).<sup>2</sup>                                    | नमस्ते (namaste) |
| [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md)          | Tamil                       | Alphabetic baseline                                                                      | An [abugida](../../language-terms/writing-systems-and-scripts/abugida.md) like Devanagari, but its symbols sit on the baseline instead of hanging.<sup>3</sup> | தமிழ் (tamizh)   |
| [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) (Han, Hangul, Kana) | Chinese, Japanese, Korean   | Ideographic baseline                                                                     | [Glyphs](../../programming-terms/fonts/glyph.md) fill a square and align to its top and bottom edges, not a letter baseline.<sup>4</sup>                                                                 | 你好 (nǐ hǎo)      |

### Why it matters in design systems

At the script level of the [design system](../design-system.md), the position of symbols along its baseline is defined by the [script rules](../../language-terms/writing-systems-and-scripts/script-rules.md). When we zoom into the typography part of the system, the baseline determines many sizing properties and glyph alignment defined within the font styling design decisions.

Recall that in the Latin script, the symbols are aligned horizontally. Most of the symbols sit on top of the baseline, with descenders dropping below the baseline. This allows words like `script` to appear horizontally aligned along the baseline, even though the tail of the `p` drops below it. In longform text, the next row of text is placed below.

In scripts that run horizontally, whether [left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md) or [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md), the baseline is the reference a [font](../../programming-terms/fonts/font.md)'s vertical metrics are measured from. In many of them, symbols rest on it. Which metrics those are depends on the script. Latin is bicameral, so it has a [cap-height](cap-height.md) and an [x-height](x-height.md) alongside the reach of [ascender](ascender.md)s and descenders. [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) and [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) run horizontally and rest on a baseline too, but both are unicameral, a single case, so they have no cap height or x-height;<sup>5</sup> they carry their own heights, and Arabic's ascenders and descenders reach much further above and below the baseline than Latin's.<sup>6</sup> A shared direction and a shared baseline do not mean shared metrics. [Line height](line-height.md), which has the older name [leading](leading.md), is usually measured from the baseline of one line of text to the baseline of the line below it.<sup>7</sup>

Beyond the space the letters themselves take up, a font often reserves extra space above and below them, to leave room for the few glyphs and marks that reach further.<sup>8</sup> So a line of text rarely sits flush against the edges of its bounding box. Both design tools and code offer a way to trim that reserved space back to the cap height and baseline (known as [vertical-trim](vertical-trim.md) in design and `text-box-trim` in CSS).<sup>9</sup>

All of that describes horizontal text, in scripts that run vertically, the symbols no longer sit on a bottom baseline. For example, in CJK scripts such as Japanese [tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md), symbols are aligned to the center axis running down the middle of a column, and these vertical lines of text are positioned side by side.<sup>10</sup>

The line spacing in [vertical text](../../terms/vertical-text.md) is not measured from baseline to baseline. In Japanese for example, each symbol ([character](../../programming-terms/text-in-software/character.md)) sits in an invisible box called a character frame. Japanese layout can set the line gap, which is the empty space between one line and the next. When it sets the whole step from line to line instead, that step is usually measured from the centre of one frame to the centre of the next, in vertical and horizontal text alike.<sup>11</sup>

Thinking about a multi-language design system, it's important to remember that the alphabetic baseline is one way of aligning text, it is not universal. Calculating typography design decisions using the baseline of one script (most commonly Latin for English language support) will not scale across all languages. Line-height, vertical-trim, text-box-trim and any text alignment pinned to a bottom baseline may need to be rebuilt when adding support for new [languages](../../language-terms/linguistics/language.md) in your design system.

***

### Related terms and mentions

[Abugida](../../language-terms/writing-systems-and-scripts/abugida.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Ascender](ascender.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Descender](descender.md) · [Design system](../design-system.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md) · [Line height](line-height.md) · [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [CSS Inline Layout Module Level 3: baseline values (W3C)](https://www.w3.org/TR/css-inline-3/)
* Resource library: [Baseline (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/baseline)

### Sources

1. The alphabetic baseline is "Used in writing Latin, Cyrillic, Greek, and many other scripts" and "corresponds to the bottom of most, but not all, their characters", so their symbols sit on it and descenders fall below - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
2. "In Indic scripts that have a hanging baseline, the top alignment point is the hanging baseline"; the languages named include Hindi, which is written in Devanagari - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/)
3. Tamil is listed among the "Scripts that don't have hanging baseline such as Kannada, Tamil, Telugu, Malayalam, Odia etc", so its symbols sit on a lower baseline even though it is an abugida like Devanagari - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/)
4. The ideographic-over and ideographic-under baselines are defined as "Corresponds to the line-over design edge of CJK (Han/Hangul/Kana) text" and "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. Hebrew "uses the so-called 'alphabetic' baseline, which is the same as for Latin", and has "no case distinction", so it carries no cap height or x-height - Hebrew Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
6. The Arabic script is unicameral (it has no letter case, and so no cap height or x-height) and sits on a baseline along which letters join; "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
7. "Leading (or line height) is the vertical distance between lines of text. More precisely, the distance between their baselines (from one line's baseline to the following line's baseline)" - Kerning, tracking, leading and spacing in typography (TypeType) [https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/)
8. "the ascent and descent font metrics themselves often include extra space above and below the most typical glyph shapes in order to accommodate occasional characters and diacritics that ascend or descend beyond the typical bounds" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. `text-box-trim` "specifies which of the over and under edges of text content to trim", and with `text-box-edge` you can trim "the under edge flush with the font's baseline" - text-box-trim (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
10. In vertical typographic mode "the central baseline is used as the dominant baseline when text-orientation is mixed or upright" - CSS Writing Modes Level 4, W3C Candidate Recommendation, 30 July 2019 [https://www.w3.org/TR/2019/CR-css-writing-modes-4-20190730/](https://www.w3.org/TR/2019/CR-css-writing-modes-4-20190730/)
11. "specify the character size, the line length (the number of characters per line), the number of lines per page, and the line gap", "Line feed is the distance between two adjacent lines measured from their reference points" and "in vertical writing mode the horizontal center of the character frame is usually used, and with horizontal writing mode, the vertical center of the character frame is used" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
