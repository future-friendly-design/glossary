---
term: x-height
slug: x-height
aliases:
  - corpus size
keywords:
  - corpus size
level: foundational
depth: core
summary: In typography, the x-height is the distance from the baseline to the top of short, flat-topped lowercase letters, such as x.
related:
  - cap-height
  - baseline
  - ascender
  - descender
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-size-adjust (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/expertise/typography-terms-and-definitions
    type: authority
  - title: x-height (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/x_height
    type: resource
child_of: typography
contrasts_with:
  - cap-height
license: CC-BY-4.0
tags:
  - typography
---

# x-height

## Definition

In [typography](../../terms/typography.md), the x-height is the distance from the baseline to the top of short, flat-topped lowercase letters, such as x.<sup>1</sup> The [baseline](baseline.md) is the invisible line that [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) are lined up on.

The x-height is named after the lowercase x.<sup>2</sup> Round letters such as o usually reach slightly above the x-height, so a flat letter is easier to measure.<sup>3</sup> The part of a letter such as h that rises above the x-height is its [ascender](ascender.md). The [cap height](cap-height.md) is the matching measurement for capital letters.

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). One example is the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), which is used for English and French. Only a script with lowercase letters, such as Latin or [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md), has an x-height to measure.<sup>4</sup> Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) text has no lowercase letters.

The x-height can be saved as a number inside the [font](../../programming-terms/fonts/font.md), the file that holds a [typeface](../../programming-terms/fonts/typeface.md)'s shapes.<sup>5</sup> On the web, every font has a number for the x-height.<sup>6</sup> If the file does not hold one, the browser works it out or uses a set value.<sup>7</sup> So a font for a script without lowercase letters has a number too, but it may not match the height of any symbol in that script.

The [font size](font-size.md) is the height of an imaginary box that each [glyph](../../programming-terms/fonts/glyph.md), the shape of a [character](../../programming-terms/text-in-software/character.md) in a font, is designed in, and not of the glyph itself.<sup>8</sup> A typeface with a large x-height fills more of that box, so its text looks much bigger at the same size.<sup>9</sup> In small text, the size of the lowercase letters matters more for [legibility](legibility.md), how easily people can tell characters apart, than the size of the capitals.<sup>10</sup> But a very large x-height leaves less room for [accents](../../language-terms/writing-systems-and-scripts/diacritic.md).<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), the x-height is part of typography, and is related to the sizes in your [text styles](../design-systems/text-style.md), to legibility and to the languages you support. It matters because two typefaces can look like two different sizes, even when the font size is the same. One font size may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So when the typeface changes, or you add a language, your team has to decide the size of each text style again, and look hardest at the small ones. Then people can still tell the letters apart in a caption or a label.

Say your team changes its typeface from Open Sans to Georgia, which has a smaller x-height. A button label is still `1rem` (16px), but it looks smaller and can be harder to read. A [`rem`](font-size.md#definition) is a unit based on the reader's base text size, which is usually 16 pixels. So the team raises the size to `1.125rem` (18px), and the lowercase letters are about as tall as before. The [line height](line-height.md) is saved as 1.5 times the font size, so it grows from 24 to 27 pixels. If the button grows with its text, it is now 3 pixels taller. We measured this in Chrome in December 2026.

Compare the typefaces again when you add a language. In a language with many accents, a typeface with a very large x-height can be harder to read. Some scripts, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), have no lowercase letters,<sup>12</sup> so there is no x-height to compare. Put a few words in that script beside a few words in your main font, and see if they look the same size. If they do not, change the font size of one of them. When a whole language needs another size, that is a signal that your tokens may need a language theme. It can switch the size in the code and in Figma.

### Do and don't

| Do | Don't |
| --- | --- |
| When a typeface changes, compare the x-heights. Set the old and the new one side by side, and adjust the sizes until they look alike.<sup>13</sup> If no step on your [scale](../design-tokens/scale.md), the range of sizes you choose from, fits, ask your team whether you can add a step in between. | Keep every size because the number in the [design token](../design-token.md) did not change. |
| In a script with lowercase letters, ask a developer to use `font-size-adjust`. This property of [CSS](../../programming-terms/css.md), the code that styles web pages, is meant for text shown in a [fallback font](../../programming-terms/fonts/fallback-font.md), the one software uses when your main font is missing or has no shape for a character. It can change the size of that text until its x-height matches the one of your main font.<sup>14</sup> The value is the height of an x in your main font divided by the font size: about 54 ÷ 100 in Open Sans, so `font-size-adjust: 0.54`.<sup>15</sup> It works when an x in both fonts is equally tall, so check that in each browser. In our test in Chrome in December 2026, it did not resize a font in our list that was already on the device, such as Verdana, when that font filled in for missing characters. | Choose a fallback font by its name alone. At the same font size, its text can look like another size, and may be harder to read.<sup>16</sup> Compare it beside your main font first, at the sizes you use. |
| When a text mixes scripts, ask somebody who reads each one: "Does one of them look bigger?" If so, change the font size of that one until they say no. | Use the x-height to match the size of a script that has no lowercase letters. [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) letters are commonly a little taller than the Latin x-height.<sup>17</sup> |

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To change the typeface: will text of the same size look bigger or smaller? (5)</summary>

* [Design system](../design-system.md): saves its font sizes as numbers. When its typeface changes, check every size again, because the new x-height can make the text look bigger or smaller
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of a typeface. The x-height can be saved in it as a number
* [Legibility](legibility.md): how easily a reader can tell characters apart. At small sizes, the x-height matters more than the height of the capitals
* [Line height](line-height.md): how much space each line takes up. When it is saved as a multiple of the font size, a bigger size for a typeface with a small x-height makes each line taller too
* [Typeface](../../programming-terms/fonts/typeface.md): one with a large x-height looks bigger than others at the same font size

</details>

<details>

<summary>To set the sizes in the design file and in the code: what do you check? (7)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. Its property `font-size-adjust` can change the size of a fallback font until the x-heights match
* [Design token](../design-token.md): a named design decision that tools and code share. The font size in a token can stay the same while the text looks bigger or smaller, because a new typeface can have a different x-height
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font software uses when the main one cannot show the text. If its x-height is different, that text can look like another size
* [Font size](font-size.md): the number that sets how large text is. It measures the box that a glyph is designed in, so change it until the x-heights match
* [Scale](../design-tokens/scale.md): a range of values in order, such as font sizes from small to large. With a new typeface, there may be no step that looks like the old size, so ask your team whether you can add one in between
* [Text style](../design-systems/text-style.md): saves the font, the size and the line height together. The typeface can change there while the size stays the same, so set a new size when the x-height is different
* [Theme](../theme.md): the styling decisions for one context, such as a language. A theme can hold another font size for a script that looks smaller than your main one

</details>

<details>

<summary>To support another script or language: does the x-height still help you? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has no lowercase letters, so there is no x-height to compare. Put Arabic words beside words in your main font, and see if they look the same size
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean text has no lowercase letters, so there is no x-height to compare
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has lowercase letters, so you can compare typefaces by their x-height
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark such as an accent. A very large x-height leaves less room for accents above the lowercase letters
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): has no lowercase letters. Its letters are commonly a little taller than the Latin x-height, so put words in both scripts side by side, and see if they look the same size
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. In one with many accents, a typeface with a very large x-height can be harder to read
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has lowercase letters, and the measurement is named after its x
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Without lowercase letters there is no x-height to compare, although every font on the web has a number for it

</details>

<details>

<summary>To compare the heights of a typeface: which measurement is which? (8)</summary>

* [Ascender](ascender.md): the part of a glyph that rises above the x-height, such as the top of an h
* [Baseline](baseline.md): the invisible line that symbols are lined up on. The x-height is measured up from it
* [Cap height](cap-height.md): the matching measurement for capital letters, such as H
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. The x-height measures how tall the short lowercase ones are drawn in a font
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a p. The x-height does not include it
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A flat one, such as x, is easier to measure than a round one, such as o
* [Small caps](small-caps.md): shapes like capital letters, but shorter. They are usually a little taller than the x-height
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The x-height is the height of one kind of symbol, the short lowercase letters

</details>

<details>

<summary>Backlinks: 12 pages that link to x-height</summary>

**Typography (7):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Font size](font-size.md) · [Legibility](legibility.md) · [Small caps](small-caps.md)

**Design tokens (1):** [Scale](../design-tokens/scale.md)

**Font terms (3):** [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-size-adjust (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [x-height (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/x_height)

## Cited sources

1. "measured from the type’s baseline to the height of lowercase glyphs, not including any ascender or overshoot" - x-height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/x_height](https://fonts.google.com/knowledge/glossary/x_height)
2. "The x-height is so called because it is often equal to the height of the lowercase "x"" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
3. "Because many glyphs have overshoots or rounded tops, the top of flat glyphs such as x, y, and z are easier to measure" - x-height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/x_height](https://fonts.google.com/knowledge/glossary/x_height)
4. "for bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
5. "This metric specifies the distance between the baseline and the approximate height of non-ascending lowercase letters measured in font design units" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
6. "However, an ex is defined even for fonts that do not contain an "x"" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
7. "If reliable font metrics are not available, UAs may determine the x-height from the height of a lowercase glyph", and otherwise "a value of 0.5em must be assumed" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
8. "The point size of a typeface refers to the size of the body, the imaginary area that encompasses each character in a font" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
9. "A typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
10. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
11. "For text which uses diacritics, too large an x-height will actually decrease legibility as the diacritics become cramped" - CSS Fonts Module Level 4, W3C Working Draft, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop)
12. "There is no case distinction" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
13. "you need to let your eyes be the judge. Don’t just rely on the point size" - Point size, Butterick's Practical Typography [https://practicaltypography.com/point-size.html](https://practicaltypography.com/point-size.html)
14. "The font-size-adjust CSS property adjusts the size of a font to match a chosen font metric, such as the height of lowercase letters, to a specified proportion of the font-size. This property is intended for adjusting fallback fonts to have similar metrics as the first-choice font" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
15. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: the height of an x at 100px was 54px in Open Sans and 41.5px in EB Garamond. With `font-size-adjust` at 0.535, the value of `1ex` in Open Sans, and a main font that was missing, the x in EB Garamond, Verdana and Georgia was 54 to 55px tall. With `from-font`, which takes the number from the first font that is there, nothing changed in this case
16. "fallback fonts might not share the same ratios as the desired font family for key typographic metrics, and will thus appear to be a different size and possibly be less readable" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
17. "The Hebrew characters are commonly slightly taller than the Latin x-height" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
