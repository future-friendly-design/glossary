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
| [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) (Han, Hangul, Kana) | Chinese, Japanese, Korean   | Ideographic baseline                                                                     | [Glyphs](../../programming-terms/fonts/glyph.md) are designed in a square and align to its top and bottom edges, not a letter baseline.<sup>4</sup>                                                                 | 你好 (nǐ hǎo)      |

### Why it matters in design systems

At the script level of the [design system](../design-system.md), the position of symbols along its baseline is defined by the [script rules](../../language-terms/writing-systems-and-scripts/script-rules.md). When we zoom into the typography part of the system, the baseline determines many sizing properties and glyph alignment defined within the font styling design decisions. The baseline matters most when a product adds a [language](../../language-terms/linguistics/language.md) in another script.

In horizontal text, whether [left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md) or [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md), the baseline is where a [font](../../programming-terms/fonts/font.md)'s heights are measured from. Which heights a script has depends on the script. Latin has uppercase and lowercase letters, so it has a [cap height](cap-height.md) and an [x-height](x-height.md). [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) and [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) rest on a baseline too, but they have no letter case, so they have neither.<sup>5</sup> Arabic's [ascenders](ascender.md) and descenders also reach much further from the baseline than Latin's.<sup>6</sup> A shared baseline does not mean shared heights.

That is why a new script changes more than the symbols. [Line height](line-height.md), which has the older name [leading](leading.md), is usually measured from one baseline to the next.<sup>7</sup> When symbols reach further from the baseline, the line height may have to go up, and the buttons and rows that hold the text may need to grow.

Some scripts line up on something else. Devanagari symbols hang from a top line, so a label that is centred or trimmed by its bottom baseline may not look right to a reader. Trimming means cutting off the empty space around the text, which is called [vertical trim](vertical-trim.md) in Figma and `text-box-trim` in CSS.<sup>8</sup> In vertical Japanese text, [tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md), symbols line up along the middle of a column.<sup>9</sup> In Japanese text, the step from line to line is usually measured between the centres of the [characters](../../programming-terms/text-in-software/character.md), not between baselines.<sup>10</sup>

Thinking about a multi-language design system, it's important to remember that the alphabetic baseline is one way of aligning text, it is not universal. Calculating typography design decisions using the baseline of one script (most commonly Latin for English language support) will not scale across all languages. Line height, vertical trim and any text alignment pinned to a bottom baseline may need to be rebuilt when adding support for new languages in your design system.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To add a script: where do its symbols sit? (7)</summary>

* [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md): a type of script in which marks change the vowel of a consonant. The type does not tell you the baseline: Devanagari hangs from a top line, and Tamil sits on a bottom one
* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): rests on a baseline, and its ascenders and descenders tend to reach further from the baseline than Latin ones
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the symbols are designed in a square and line up by its edges, not on the alphabetic baseline
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi and other languages. The symbols hang from a top line, so line up by that line as well as by the bottom baseline
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): rests on a baseline like Latin. It has no letter case, so there is no cap height or x-height to measure from the baseline
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the letters sit on the alphabetic baseline, and descenders drop below it. Other scripts can work differently
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): the symbols sit on a bottom baseline, so a line that mixes Tamil and Latin shares one

</details>

<details>

<summary>To line text up without a bottom baseline: what do you use instead? (3)</summary>

* [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md): a top line that the symbols of some scripts hang from. Text in these scripts may look wrong to a reader when it is centred or trimmed by the bottom baseline
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. Most symbols hang from it, so check that line as well as the bottom baseline
* [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md): vertical Japanese text. The symbols line up along the middle of a column, not on a bottom baseline

</details>

<details>

<summary>To measure type: which heights start at the baseline? (8)</summary>

* [Ascender](ascender.md): the part of a glyph that rises above the short lowercase letters. How far it reaches is measured from the baseline
* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two numbers in a font file. They say how much room to leave above and below the baseline
* [Cap height](cap-height.md): the distance from the baseline to the top of flat capital letters, such as H
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a g
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Its heights are measured from the baseline
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): the direction of English text. Turning the direction around does not move the line that heights are measured from
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of Arabic and Hebrew text. The heights are still measured from the baseline, and that does not mean that they are the same as in Latin
* [x-height](x-height.md): the distance from the baseline to the top of short lowercase letters, such as x

</details>

<details>

<summary>To set the space around lines of text: what depends on the baseline? (3)</summary>

* [Leading](leading.md): an older word for line height. In CSS it means something else, only the extra space, so do not read a CSS leading value as the step between baselines
* [Line height](line-height.md): usually measured from one baseline to the next. When symbols reach further from the baseline, the line height may have to go up
* [Vertical trim](vertical-trim.md): a setting that can cut the text box at the baseline. Descenders then hang below the box

</details>

<details>

<summary>To plan for several languages: what decides where symbols line up? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text. In Japanese text, the step between lines is usually measured from the centre of the characters, not from a baseline
* [Design system](../design-system.md): alignment worked out from the baseline of one script does not work for every language that the system supports
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. The baseline is the line that glyphs are placed along
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, so check everything that lines up with the bottom baseline
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. The line that text aligns to depends on the script
* [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md): say whether the symbols of a script sit on a baseline or hang from a top line, so read them first
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Not every script sits its symbols on a baseline

</details>

<details>

<summary>Backlinks: 21 pages that link to Baseline</summary>

**Typography (7):** [Ascender](ascender.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Leading](leading.md) · [Line height](line-height.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Writing systems & script terms (8):** [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md)

**Design systems (1):** [Design system](../design-system.md)

**Font terms (3):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [CSS Inline Layout Module Level 3: baseline values (W3C)](https://www.w3.org/TR/css-inline-3/)
* Resource library: [Baseline (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/baseline)

## Cited sources

1. The alphabetic baseline is "Used in writing Latin, Cyrillic, Greek, and many other scripts" and "corresponds to the bottom of most, but not all, their characters", so their symbols sit on it and descenders fall below - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
2. "In Indic scripts that have a hanging baseline, the top alignment point is the hanging baseline"; the languages named include Hindi, which is written in Devanagari - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/)
3. Tamil is listed among the "Scripts that don't have hanging baseline such as Kannada, Tamil, Telugu, Malayalam, Odia etc", so its symbols sit on a lower baseline even though it is an abugida like Devanagari - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/)
4. The ideographic-over and ideographic-under baselines are defined as "Corresponds to the line-over design edge of CJK (Han/Hangul/Kana) text" and "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. Hebrew "uses the so-called 'alphabetic' baseline, which is the same as for Latin", and has "no case distinction", so it carries no cap height or x-height - Hebrew Orthography Notes, r12a (W3C i18n) [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
6. The Arabic script is unicameral (it has no letter case, and so no cap height or x-height) and sits on a baseline along which letters join; "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
7. "Leading (or line height) is the vertical distance between lines of text. More precisely, the distance between their baselines (from one line's baseline to the following line's baseline)" - Kerning, tracking, leading and spacing in typography (TypeType) [https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/)
8. `text-box-trim` "specifies which of the over and under edges of text content to trim", and with `text-box-edge` you can trim "the under edge flush with the font's baseline" - text-box-trim (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
9. In vertical typographic mode "the central baseline is used as the dominant baseline when text-orientation is mixed or upright" - CSS Writing Modes Level 4, W3C Candidate Recommendation, 30 July 2019 [https://www.w3.org/TR/2019/CR-css-writing-modes-4-20190730/](https://www.w3.org/TR/2019/CR-css-writing-modes-4-20190730/)
10. "specify the character size, the line length (the number of characters per line), the number of lines per page, and the line gap", "Line feed is the distance between two adjacent lines measured from their reference points" and "in vertical writing mode the horizontal center of the character frame is usually used, and with horizontal writing mode, the vertical center of the character frame is used" - Requirements for Japanese Text Layout, W3C Working Group Note, 11 August 2020 [https://www.w3.org/TR/2020/NOTE-jlreq-20200811/](https://www.w3.org/TR/2020/NOTE-jlreq-20200811/)
