---
term: Vertical text
slug: vertical-text
aliases:
  - vertical writing
  - top to bottom
keywords:
  - vertical writing
  - top to bottom
level: foundational
depth: core
summary: >-
  Vertical text refers to the text direction script rule that defines reading
  and writing the script in columns running from top to bottom.
related:
  - text-direction
  - tategaki
  - left-to-right
  - right-to-left
child_of: text-direction
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: writing-mode (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode
    type: code
  - title: Vertical text (W3C Internationalization)
    url: https://www.w3.org/International/articles/vertical-text/
    type: authority
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Vertical text

## Definition

Vertical text refers to the text direction script rule that defines reading and writing the script in columns running from top to bottom.

For example, Japanese can be set vertically (tategaki), and traditional Mongolian is written vertically.

### Why it matters in design systems

Several East Asian [scripts](../language-terms/writing-systems-and-scripts/script.md) can be set vertically, including Chinese, Japanese, and Korean, the traditional Japanese mode being [tategaki](../language-terms/writing-systems-and-scripts/tategaki.md), as well as traditional [Mongolian](../language-terms/writing-systems-and-scripts/mongolian-script.md). On the web you set vertical text with the CSS `writing-mode` property: `vertical-rl` stacks lines top to bottom with columns advancing right to left, as in [CJK](../language-terms/writing-systems-and-scripts/cjk.md), and `vertical-lr` advances them left to right, as in Mongolian.<sup>1</sup>

So for a [design system](../design-terms/design-system.md), vertical text is more than turning a horizontal block on its side. The [font](../programming-terms/fonts/font.md) has to provide vertical forms and spacing for its [symbols](../language-terms/writing-systems-and-scripts/symbol.md), not only the horizontal ones,<sup>2</sup> and the rest of the [component](../design-terms/component.md) shifts with the text: scroll direction, form controls, and line breaking. Like the other directions, setting it is necessary but not sufficient on its own. It is one way a script's [text direction](../language-terms/writing-systems-and-scripts/text-direction.md) can run, alongside [left to right](../language-terms/writing-systems-and-scripts/left-to-right.md) and [right to left](../language-terms/writing-systems-and-scripts/right-to-left.md).

***

## References

**Parent:** [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md)

**Also called:**

* Vertical writing: used by [W3C](https://www.w3.org/International/articles/vertical-text/), in the same article that calls it vertical text

### Related terms and mentions

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (6)</summary>

* [CJK](../language-terms/writing-systems-and-scripts/cjk.md): a name for Chinese, Japanese and Korean writing together. Columns are the tradition and horizontal lines are now common, so ask your readers which they expect
* [Left-to-right](../language-terms/writing-systems-and-scripts/left-to-right.md): runs in horizontal lines, and is the default on the web. Even traditional Mongolian text appears in horizontal lines on a web page until a developer sets `writing-mode`. An English heading that stands on its side in a table takes `sideways-lr` or `sideways-rl`, and not a `vertical` value
* [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md): its first column is on the left. In Chinese, Japanese and Korean it is on the right, so the CSS value for those, `vertical-rl`, puts Mongolian columns in the wrong order. Use `vertical-lr`
* [Right-to-left](../language-terms/writing-systems-and-scripts/right-to-left.md): runs in horizontal lines, as in Arabic. Japanese columns are ordered from right to left too, but do not set `dir="rtl"` for them, because a line that is shorter than the column then moves to the bottom
* [Script](../language-terms/writing-systems-and-scripts/script.md): the directions that are possible come from the script, not from the language. Mongolian runs in columns in its traditional script and in horizontal lines in Cyrillic, so find out which script your readers use
* [Tategaki](../language-terms/writing-systems-and-scripts/tategaki.md): the traditional Japanese form of vertical text. Digits and short Latin words follow their own rules inside a column, such as a short number set upright across it, so test with both

</details>

<details>

<summary>To show it on screen: what does it need to look right? (4)</summary>

* [Font](../programming-terms/fonts/font.md): the file that holds the shapes of symbols. One that looks right in horizontal Japanese text can still lack the forms and spacing that columns need, so test it in a real column before you choose it
* [Joining](../language-terms/writing-systems-and-scripts/joining.md): a script rule that makes symbols connect. Traditional Mongolian has it, so a tool that can set columns also has to join the letters. Test a real word in a column
* [Symbol](../language-terms/writing-systems-and-scripts/symbol.md): one visual element of a script. Most Chinese, Japanese and Korean symbols stay upright in a column, but some, such as brackets, need a different shape, so put brackets in your test
* [Text shaping](../programming-terms/text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. A font can hold the vertical forms while a tool still shows the horizontal ones, so test in every tool your team uses

</details>

<details>

<summary>To space and align the text: will the choices made for horizontal lines still work? (5)</summary>

* [Baseline](../design-terms/typography/baseline.md): the line that symbols are lined up on. In vertical Japanese text they line up along the middle of the column, so check any alignment or trimming that was set by a bottom baseline
* [Kerning](../design-terms/typography/kerning.md): changes the space between specific glyphs. For upright symbols, such as Japanese ones, a font keeps any kerning for columns in a separate feature, so good spacing in a horizontal line does not tell you how a column will look
* [Leading](../design-terms/typography/leading.md): an older word for line height. Some people mean the whole step from one column to the next, and some mean only the empty space between them, so ask which one a number stands for
* [Line height](../design-terms/typography/line-height.md): how much space each line takes up. In vertical text each line is a column, so a larger value moves the columns further apart and does not make them taller. Check a value chosen for horizontal lines again
* [Line length](../design-terms/typography/line-length.md): how far a line runs, which in vertical text is the height of a column. For Japanese, W3C gives a limit of about 52 characters in vertical text and about 40 in horizontal text, so a column can be longer. A maximum of `35rem`, about 35 characters, stays under both

</details>

<details>

<summary>To build it: what changes besides the text? (3)</summary>

* [Component](../design-terms/component.md): a reusable piece of a user interface. Its scroll direction, form controls and line breaks change with vertical text, so test a whole form and not only a paragraph
* [Design system](../design-terms/design-system.md): a set of related systems, such as components and code. Vertical text affects which fonts you choose, the components and the code, so plan for all three from the start
* [Truncation](../programming-terms/internationalization-and-localization/truncation.md): cutting text short to fit its space. In a column the end of the line is at the bottom, so for a single line, the height of the box decides how much people can read, and not its width

</details>

<details>

<summary>Backlinks: 20 pages that link to Vertical text</summary>

**Writing systems & script terms (10):** [CJK](../language-terms/writing-systems-and-scripts/cjk.md) · [Han characters script](../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../language-terms/writing-systems-and-scripts/hangul.md) · [Hiragana script](../language-terms/writing-systems-and-scripts/hiragana.md) · [Joining](../language-terms/writing-systems-and-scripts/joining.md) · [Katakana script](../language-terms/writing-systems-and-scripts/katakana.md) · [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Tategaki](../language-terms/writing-systems-and-scripts/tategaki.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md)

**Typography (4):** [Kerning](../design-terms/typography/kerning.md) · [Leading](../design-terms/typography/leading.md) · [Line height](../design-terms/typography/line-height.md) · [Line length](../design-terms/typography/line-length.md)

**Font terms (4):** [Ascent and descent](../programming-terms/fonts/ascent-and-descent.md) · [Font subsetting](../programming-terms/fonts/font-subsetting.md) · [Glyph](../programming-terms/fonts/glyph.md) · [OpenType features](../programming-terms/fonts/opentype-features.md)

**Internationalization & localization terms (2):** [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Truncation](../programming-terms/internationalization-and-localization/truncation.md)

</details>

### Further learning

* Code & specs: [writing-mode (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/writing-mode)
* Foundations: [Vertical text (W3C Internationalization)](https://www.w3.org/International/articles/vertical-text/)

## Cited sources

1. "The primary mechanism for vertical layout is the CSS writing-mode property: use vertical-rl for Chinese/Japanese/Korean (lines top-to-bottom; columns progress right-to-left) and vertical-lr for Mongolian (columns progress left-to-right)." - Vertical text (W3C Internationalization) [https://www.w3.org/International/articles/vertical-text/](https://www.w3.org/International/articles/vertical-text/)
2. "While the glyphs for most characters in East Asian writing systems remain upright when set in vertical writing mode, some must be transformed" ... "In vertical writing mode, the opening parenthesis (U+FF08) is replaced by the rotated form (U+FE35)." - Registered features, u-z (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/features\_uz](https://learn.microsoft.com/en-us/typography/opentype/spec/features_uz); "The vertical metrics table allows you to specify the vertical spacing for each glyph in a vertical font" - vmtx, Vertical metrics table (OpenType 1.9.1), Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/vmtx](https://learn.microsoft.com/en-us/typography/opentype/spec/vmtx)
