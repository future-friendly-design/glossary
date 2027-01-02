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
  - font
  - component
  - hanging-baseline
  - script-rules
  - typography
status: voice-passed
updated: 2027-01-02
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

In [typography](../../terms/typography.md), the baseline refers to an invisible line that aligns [glyphs](../../programming-terms/fonts/glyph.md) that are placed together in a line of text. For example, in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), the bottoms of the letters "x," "n," and "m" rest on top of the alphabetic baseline, while the tail of "g" (known as the [descender](descender.md)) drops below it. The alphabetic baseline is the name of the line that Latin letters sit on.

However, not every [script](../../language-terms/writing-systems-and-scripts/script.md), the set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md), [marks](../../language-terms/writing-systems-and-scripts/mark.md) and [rules](../../language-terms/writing-systems-and-scripts/script-rules.md) used to write one or more [languages](../../language-terms/linguistics/language.md), sits its symbols on top of a baseline. The line a script aligns to depends on the script, and there are several baseline types. While this glossary doesn't cover every script, here are some you may want to explore. Select a linked term to open its glossary page:

| Script                                                                             | Example languages           | Baseline                                                                                 | How symbols sit                                                                                                                                                | Example          |
| ---------------------------------------------------------------------------------- | --------------------------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md)          | English, French, Vietnamese | Alphabetic baseline                                                                      | Symbols sit on the baseline, and descenders drop below it.<sup>1</sup>                                                                                         | page             |
| [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md)       | Hindi, Marathi, Nepali      | [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) | Most symbols hang from a line near the top, the [shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md).<sup>2</sup> Software still places them on the alphabetic baseline, until somebody changes that.<sup>3</sup>                                    | नमस्ते (namaste) |
| [Tamil](../../language-terms/writing-systems-and-scripts/tamil-script.md)          | Tamil                       | Alphabetic baseline                                                                      | Related to Devanagari (both are [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md)), but its symbols sit on the baseline instead of hanging.<sup>4</sup> | தமிழ் (tamizh)   |
| [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) ([Han](../../language-terms/writing-systems-and-scripts/han-characters.md), [Hangul](../../language-terms/writing-systems-and-scripts/hangul.md), Kana) | Chinese, Japanese, Korean   | [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) baseline: the bottom edge of the square that each symbol is designed in                                                                     | Each symbol is usually designed in a square of the same size. The bottom edge of that square is usually a little lower than the alphabetic baseline, the line that Latin letters sit on.<sup>5</sup>                                                                 | 你好 (nǐ hǎo)      |

### Why it matters in design systems

If we zoom out to look at the entire [design system](../design-system.md), the baseline is a part of the typography and text rendering parts of the system for horizontal text that runs [left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md) (LTR) or [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) (RTL).

The job of the baseline in the design system is to keep a line of text level, even when it mixes sizes or [fonts](../../programming-terms/fonts/font.md). An icon beside the text is often placed in another way: it is centred. So when the baseline moves up or down, the text moves with it, and the icon does not.

Take a button with an icon and the word Save. The icon is centred in the button. The word sits on the baseline, and the font decides how high that line is inside the [line height](line-height.md), the space that one line of text takes up.<sup>6</sup> So when a team changes the font, and keeps the [font size](font-size.md) and the line height, the word can move a little higher or lower. The icon has not moved, so it may no longer look centred beside the word.<sup>7</sup>

<figure><img src="../../.gitbook/assets/baseline-two-fonts.png" alt="The same button in two fonts, with an icon and the word Save. The icon is at the same height in both. The word is higher in Newsreader than in Open Sans."><figcaption><p>The same button in two fonts, Open Sans and Newsreader, with the same font size, line height and padding. Drawn in Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

So a new font can shift the text in every [component](../component.md) that uses it, such as buttons, menus and tabs. The same thing can happen when the product adds a language and the team chooses another font for it. Then first put the text back in the middle, as on [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md#why-it-matters-in-design-systems). After that, look at the places where text sits beside an icon, and move the icon only where it still does not look centred.

Thinking about a multi-language design system, it's important to remember that the alphabetic baseline is one way of aligning text, it is not universal. Calculating typography design decisions using the baseline of one script (most commonly Latin for English language support) will not scale across all languages. Line height, [vertical trim](vertical-trim.md) and any text alignment pinned to a bottom baseline may need to be rebuilt when adding support for new languages in your design system. That is a signal: some of these decisions may need to live in a language [theme](../theme.md#when-one-setting-does-not-suit-every-language), the decisions that change with the active language.

### What is measured from the baseline

The first four are shown here with Latin letters, and some other scripts use them too. The last two are for every script.

| Measurement | What it is | Measured from the baseline? |
| --- | --- | --- |
| [Cap height](cap-height.md) | The height of the capital letters, such as H | Yes, up to the top of the H<sup>8</sup> |
| [x-height](x-height.md) | The height of the short lowercase letters, such as x | Yes, up to the top of the x<sup>9</sup> |
| [Ascender](ascender.md) | Only the part of a letter above the x-height, such as the top of a b<sup>10</sup> | It starts at the x-height. How high it reaches is measured from the baseline |
| [Descender](descender.md) | Only the part of a letter below the baseline, such as the tail of a g | Yes, down to the end of the tail |
| [Line height](line-height.md) | How much space each line of text takes up, including the text | No. When every line has the same font, font size and line height, it is the distance from one baseline to the next<sup>11</sup> |
| [Font size](font-size.md) | The number you set, such as 16px. It is the size of an imaginary box that each glyph is designed in, and not the height of a letter<sup>12</sup> | No |

[Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) and [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) have no capital and lowercase letters, so there is no cap height or x-height to measure.<sup>13</sup>

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To add a script: where do its symbols sit? (7)</summary>

* [Abugida](../../language-terms/writing-systems-and-scripts/abugida.md): a type of script in which marks change the vowel of a consonant. The type does not tell you the baseline: Devanagari hangs from a top line, and Tamil sits on a bottom one
* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): usually rests on a baseline, and its ascenders and descenders tend to reach further from the baseline than Latin ones
* [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md): the family that Devanagari and Tamil both belong to. Related scripts do not all use the same baseline, so check the alignment for each script
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi and other languages. Most symbols hang from a top line, so line up by that line as well as by the bottom baseline
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): rests on a baseline like Latin. It has no letter case, so there is no cap height or x-height to measure from the baseline
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): the letters sit on the alphabetic baseline, and descenders drop below it. Other scripts can work differently
* [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md): the symbols sit on a bottom baseline, so a line that mixes Tamil and Latin shares one

</details>

<details>

<summary>To set Chinese, Japanese or Korean text: what do the symbols line up on? (4)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the symbols are usually designed in a square, and its bottom edge is usually a little lower than the alphabetic baseline
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used to write Chinese and, in part, Japanese and Korean. When a line mixes them with Latin letters, check that the two look level
* [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md): used to write Korean. Its symbols are usually designed in a square too, so check them beside Latin letters in the same line
* [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md): a symbol that stands for an idea. The ideographic baseline has the word in its name, but most Chinese characters do not stand for ideas directly

</details>

<details>

<summary>To line text up without a bottom baseline: what do you use instead? (3)</summary>

* [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md): a top line that the symbols of some scripts hang from, such as Devanagari, Bengali-Assamese, Gurmukhi and Tibetan. Beside Latin letters, their tops are often lower than the capitals, and higher than a small x. Text in these scripts may look wrong to a reader when it is trimmed at the bottom baseline
* [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md): the line along the top of a word in Devanagari and related scripts. Most symbols hang from it, so check that line as well as the bottom baseline
* [Tategaki](../../language-terms/writing-systems-and-scripts/tategaki.md): vertical Japanese text. The symbols line up along the middle of a column, not on a bottom baseline

</details>

<details>

<summary>To measure type: what is measured from the baseline? (8)</summary>

* [Ascender](ascender.md): the part of a glyph that reaches higher than short symbols, for example the top of a lowercase b beside an x. How far it reaches is measured from the baseline
* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two measurements in a font. They say how much room to leave above and below the baseline
* [Cap height](cap-height.md): the distance from the baseline to the top of flat capital letters, such as H
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a g
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. Its letters are measured from the baseline
* [Left-to-right](../../language-terms/writing-systems-and-scripts/left-to-right.md): the direction of English text. Turning the direction around does not move the baseline
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of Arabic and Hebrew text. Its letters are still measured from the baseline, and they can reach further from it than Latin ones
* [x-height](x-height.md): the distance from the baseline to the top of short lowercase letters, such as x

</details>

<details>

<summary>To set the space around lines of text: what depends on the baseline? (6)</summary>

* [Component](../component.md): a reusable piece of a user interface, such as a button. A new font can move the text in a component up or down while a centred icon stays where it is, so check every component that puts text beside an icon
* [Font size](font-size.md): the number that sets how large text is. When it changes, the ascenders and descenders reach further from the baseline, or less far
* [Leading](leading.md): an older word for line height. It can also mean only the extra space, as it does in CSS, so do not read a CSS leading value as the distance between baselines
* [Line height](line-height.md): usually measured from one baseline to the next. When symbols reach further from the baseline, the line height may have to go up
* [Theme](../theme.md): the styling decisions for one context, such as a language. When the symbols of a script reach further from the baseline, its theme can hold another line height
* [Vertical trim](vertical-trim.md): a setting that can cut the text box at the baseline. Descenders then hang below the box

</details>

<details>

<summary>To plan for several languages: what decides where symbols line up? (8)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text. In Japanese text, the distance between lines is usually measured from the centre of the characters, not from a baseline
* [Design system](../design-system.md): alignment worked out from the baseline of one script does not work for every language that the system supports
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. The baseline is the line that glyphs are placed along
* [Language](../../language-terms/linguistics/language.md): a new language can bring another script, so check everything that lines up with the bottom baseline
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. Marks can sit far above or below the baseline, so leave room for them
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The line that text aligns to depends on the script
* [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md): say whether the symbols of a script sit on a baseline or hang from a top line, so read them first
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Not every script sits its symbols on a baseline

</details>

<details>

<summary>Backlinks: 20 pages that link to Baseline</summary>

**Typography (8):** [Ascender](ascender.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Figure styles](figure-styles.md) · [Leading](leading.md) · [Line height](line-height.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Writing systems & script terms (9):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md)

**Font terms (2):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [CSS Inline Layout Module Level 3: baseline values (W3C)](https://www.w3.org/TR/css-inline-3/)
* Resource library: [Baseline (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/baseline)

## Cited sources

1. The alphabetic baseline is "Used in writing Latin, Cyrillic, Greek, and many other scripts" and "corresponds to the bottom of most, but not all, their characters", so their symbols sit on it and descenders fall below - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
2. "In Indic scripts that have a hanging baseline, the top alignment point is the hanging baseline"; the languages named include Hindi, which is written in Devanagari - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/); the letters "'hang' from a top bar (shiroreka) that runs across a word" - Hindi orthography notes, r12a [https://r12a.github.io/scripts/deva/hi.html](https://r12a.github.io/scripts/deva/hi.html)
3. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: न in Noto Sans Devanagari at 16px and at 48px in one line. Their lowest points were at the same height, and their top lines 20px apart
4. Tamil is listed among the "Scripts that don't have hanging baseline such as Kannada, Tamil, Telugu" - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/); the other Indic scripts are "historically connected with the Devanagari script as descendants of the ancient Brahmi script", and "The Tamil script is descended from the South Indian branch of Brahmi" - The Unicode Standard, Version 18.0, Chapter 12: South and Central Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-12/)
5. The ideographic-over and ideographic-under baselines are defined as "Corresponds to the line-over design edge of CJK (Han/Hangul/Kana) text" and "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/); in one font family the bottom edge is 120 units below the alphabetic baseline, which is at zero: "The values of the ideographic baseline tags for the Kozuka Mincho font family (designed on a 1000-unit em) are: HorizAxis.ideo = -120" - Baseline tags, OpenType specification, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/baselinetags](https://learn.microsoft.com/en-us/typography/opentype/spec/baselinetags)
6. "every font has font metrics that specify a characteristic height above the baseline", and the space that is left in the line height is shared: "Half-leading is applied equally to both sides of the text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
7. Our own test, in one browser: with 16px text and a 24px line height, the baseline in the button was 2px higher in Newsreader than in Open Sans, and the centred icon did not move. Whether the icon still looks centred is judged by eye - measured in Chrome 159 on a Mac, December 2026
8. "Cap height is the height of a typeface’s uppercase letters, measured from the baseline to the top of flat-topped glyphs" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
9. "measured from the type’s baseline to the height of lowercase glyphs, not including any ascender or overshoot" - x-height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/x_height](https://fonts.google.com/knowledge/glossary/x_height)
10. "An ascender is an upward part of a letterform (often a vertical stroke) that extends above the x-height and usually above the cap height, such as the stem of a lowercase b or d" - Ascenders & descenders, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/ascenders_descenders](https://fonts.google.com/knowledge/glossary/ascenders_descenders)
11. "Leading (or line height) is the vertical distance between lines of text. More precisely, the distance between their baselines (from one line's baseline to the following line's baseline)" - Kerning, tracking, leading and spacing in typography (TypeType) [https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/](https://typetype.org/blog/kerning-tracking-leading-and-spacing-in-typography/); the font matters too, because "Half the leading is added above A and the other half below D", where A and D are the font's own height above the baseline and depth below it - CSS 2.2, 10.8.1 Leading and half-leading, W3C [https://www.w3.org/TR/CSS22/visudet.html](https://www.w3.org/TR/CSS22/visudet.html)
12. "The point size of a typeface refers to the size of the body, the imaginary area that encompasses each character in a font" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
13. "Arabic has no case distinction" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html); for Hebrew, "There is no case distinction" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
