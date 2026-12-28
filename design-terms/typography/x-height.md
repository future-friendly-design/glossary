---
term: x-height
slug: x-height
aliases:
  - corpus size
keywords:
  - corpus size
level: foundational
depth: deep
summary: In typography, the x-height is the distance from the baseline to the top of short, flat-topped lowercase letters, such as x.
related:
  - cap-height
  - baseline
  - ascender
  - descender
  - typography
status: voice-passed
updated: 2026-12-28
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

In [typography](../../terms/typography.md), the x-height is the distance from the baseline to the top of short, flat-topped lowercase letters, such as x.<sup>1</sup> The [baseline](baseline.md) is the invisible line that symbols are lined up on.

It is named after the lowercase x.<sup>2</sup> A [font](../../programming-terms/fonts/font.md), the file that holds a [typeface](../../programming-terms/fonts/typeface.md)'s shapes, can store it as a number.<sup>3</sup> Round letters such as o reach slightly above the x-height, so a flat letter is easier to measure.<sup>4</sup>

A [glyph](../../programming-terms/fonts/glyph.md) is the shape a font holds for a character. An [ascender](ascender.md) is the part of a glyph, such as the top of an h, that rises above the x-height. A [descender](descender.md) is the part of a glyph, such as the tail of a p, that drops below the baseline. The [cap height](cap-height.md) is the matching measurement for capital letters.

### Why it matters in design systems

A [design system](../design-system.md) saves the text sizes in its typography as numbers, such as 16 pixels for body text. In a language that is written with lowercase letters, such as English, the x-height changes how big the text looks at each of those sizes, and how easily people can read a small label. Look at it when the typeface changes, and when you choose a typeface for captions, labels and other small text.

Say a design system changes its typeface from Open Sans to Georgia, which has a smaller x-height. A button label is still 16 pixels, but its lowercase letters are shorter, so it looks smaller and can be harder to read.<sup>5</sup> The team compares the two, and decides to raise the font size to 18 pixels in the [text style](../design-systems/text-style.md), which saves the font, the size and the line height of a text together. Now the lowercase letters are about as tall as they were in Open Sans.

The bigger font size makes the text take up more space. The [line height](line-height.md), how much space each line takes up, is saved here as 1.5 times the font size, so it goes up from 24 to 27 pixels. If the button grows with its text, and the padding stays the same, the button gets 3 pixels taller. So a person sees lowercase letters about as big as before, in a taller button. We measured this in Chrome in December 2026. In a paragraph that keeps its width, fewer characters fit on each line than at 16 pixels. The team can also keep 16 pixels, if the text is still easy to read.

A typeface with a larger x-height works the other way: the text looks bigger, so the team can choose a smaller size, and then the lines and the button get shorter.

Set the same sentence in two typefaces at 16 pixels, and one will often look bigger than the other. A font size measures the imaginary box that each glyph is designed in, not the glyph you see.<sup>6</sup> That box is called the em square, and parts of a glyph can reach outside it.<sup>7</sup> A typeface with a large x-height fills more of that box, so it looks much bigger at the same size.<sup>8</sup>

The x-height also changes [legibility](legibility.md), how easily a reader can tell one character from another. At small sizes, the size of the lowercase letters matters more than the size of the capitals.<sup>9</sup> Taller is not always better. In text with [accents](../../language-terms/writing-systems-and-scripts/diacritic.md), a very large x-height leaves less room for them above the letters.<sup>10</sup> A typeface that is easy to read in English can be harder to read in a language with many accents.

All of this holds for [scripts](../../language-terms/writing-systems-and-scripts/script.md) with uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md).<sup>11</sup> A script without letter case has no lowercase x to measure. For Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) text, CSS, the code that styles web pages, can match the sizes of two fonts by the width or the height set aside for the [character](../../programming-terms/text-in-software/character.md) 水 ("water") instead.<sup>12</sup> When a product adds such a script, a team compares its font with the main one by eye, because one font size does not promise that they look the same size.

### Do and don't

| Do | Don't |
| --- | --- |
| When a typeface changes, compare the x-heights. Set the old and the new one side by side, and adjust the sizes until they look alike.<sup>13</sup> | Keep every size because the number in the [design token](../design-token.md) did not change. A token is a named design decision that tools and code share. |
| In a script with lowercase letters, ask a developer to set `font-size-adjust` on the text to match your main font. This CSS property changes the size of a [fallback font](../../programming-terms/fonts/fallback-font.md) until its x-height matches.<sup>14</sup> A fallback font is the font software uses when your main font is missing, or has no shape for a character in the text. | Expect two fonts at 16px to look the same size. |
| When a text mixes scripts, ask somebody who reads each one to check it. | Use an x-height rule in a script with no lowercase. [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) letters are commonly a little taller than the Latin x-height,<sup>15</sup> so compare them with the Latin letters by eye instead. |

### Common mistake

**Choosing a fallback font by name alone.** In a script with lowercase letters, if the x-height of a fallback font is taller or shorter at the same font size, the fallback text appears to be a different size and may be harder to read, even though no size value changed.<sup>16</sup> Compare each fallback font beside your main typeface at the sizes you use, the same way you would compare any two typefaces.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To change the typeface: will text of the same size look bigger or smaller? (8)</summary>

* [Design system](../design-system.md): saves its text sizes as numbers. When its typeface changes, check every size again, because the new x-height can make the text look bigger or smaller
* [Design token](../design-token.md): a named design decision that tools and code share. The font size in a token can stay the same while the text looks bigger or smaller, because a new typeface can have a different x-height
* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font software uses when the main one cannot show the text. If its x-height is different, that text can look like another size
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of a typeface. It can store the x-height as a number
* [Legibility](legibility.md): how easily a reader can tell characters apart. At small sizes, the x-height matters more than the height of the capitals
* [Line height](line-height.md): how much space each line takes up. When it is saved as a multiple of the font size, a bigger size for a typeface with a small x-height makes each line taller too
* [Text style](../design-systems/text-style.md): saves the font, the size and the line height together. The typeface can change there while the size stays the same, so set a new size when the x-height is different
* [Typeface](../../programming-terms/fonts/typeface.md): one with a large x-height looks bigger than others at the same font size

</details>

<details>

<summary>To support another script or language: does the x-height still help you? (7)</summary>

* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. For Chinese, Japanese and Korean fonts, CSS can match sizes by the width or the height set aside for the character 水, not by the x-height
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean text has no lowercase letters, so there is no x-height to compare
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has lowercase letters, so you can compare typefaces by their x-height
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark such as an accent. A very large x-height leaves less room for accents above the lowercase letters
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): has no lowercase letters. Its letters are commonly a little taller than the Latin x-height, so check text that mixes the two by eye
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has lowercase letters, and the measurement is named after its x
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. The x-height only means something in a script that has lowercase letters

</details>

<details>

<summary>To compare the heights of a typeface: which measurement is which? (6)</summary>

* [Ascender](ascender.md): the part of a glyph that rises above the x-height, such as the top of an h
* [Baseline](baseline.md): the invisible line that symbols are lined up on. The x-height is measured up from it
* [Cap height](cap-height.md): the matching measurement for capital letters, such as H
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a p. The x-height does not include it
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. A flat one, such as x, is easier to measure than a round one, such as o
* [Small caps](small-caps.md): capitals in a smaller design. They are usually a little taller than the x-height

</details>

<details>

<summary>Backlinks: 10 pages that link to x-height</summary>

**Typography (6):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Legibility](legibility.md) · [Small caps](small-caps.md)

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
3. "This metric specifies the distance between the baseline and the approximate height of non-ascending lowercase letters measured in font design units" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
4. "Because many glyphs have overshoots or rounded tops, the top of flat glyphs such as x, y, and z are easier to measure" - x-height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/x_height](https://fonts.google.com/knowledge/glossary/x_height)
5. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
6. "The point size of a typeface refers to the size of the body, the imaginary area that encompasses each character in a font" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
7. "the em square, an imaginary square that is used to size and align glyphs" and "portions of glyphs may extend outside the em square" - TrueType fundamentals, OpenType specification, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/ttch01](https://learn.microsoft.com/en-us/typography/opentype/spec/ttch01)
8. "A typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
9. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
10. "For text which uses diacritics, too large an x-height will actually decrease legibility as the diacritics become cramped" - CSS Fonts Module Level 4, W3C Working Draft, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop)
11. "for bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
12. "Normalize the horizontal wide pitch of the font, using the advance width of “水” (CJK water ideograph, U+6C34) divided by the font size" and "Normalize the vertical wide pitch of the font, using the advance height of “水” (CJK water ideograph, U+6C34) divided by the font size" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
13. "you need to let your eyes be the judge. Don’t just rely on the point size" - Point size, Butterick's Practical Typography [https://practicaltypography.com/point-size.html](https://practicaltypography.com/point-size.html)
14. "The font-size-adjust CSS property adjusts the size of a font to match a chosen font metric, such as the height of lowercase letters, to a specified proportion of the font-size. This property is intended for adjusting fallback fonts to have similar metrics as the first-choice font" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
15. "The Hebrew characters are commonly slightly taller than the Latin x-height" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
16. "fallback fonts might not share the same ratios as the desired font family for key typographic metrics, and will thus appear to be a different size and possibly be less readable" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
