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
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: font-size-adjust (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/studio/typography-terms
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

In [typography](../../terms/typography.md), the x-height is the distance from the baseline to the top of short, flat-topped lowercase letters, such as x.<sup>1</sup> The [baseline](baseline.md) is the invisible line that letters are lined up on.

It is named after the lowercase x.<sup>2</sup> A [font](../../programming-terms/fonts/font.md), the file that holds a [typeface](../../programming-terms/fonts/typeface.md)'s shapes, stores it as a number.<sup>3</sup> Round letters such as o reach slightly above the x-height, so a flat letter is easier to measure.<sup>4</sup>

A [glyph](../../programming-terms/fonts/glyph.md) is the shape a font holds for a character. An [ascender](ascender.md) is the part of a glyph, such as the top of an h, that rises above the x-height. A [descender](descender.md) is the part of a glyph, such as the tail of a p, that drops below the baseline. The [cap height](cap-height.md) is the matching measurement for capital letters.

### Why it matters in design systems

Set the same sentence in two typefaces at 16 pixels, and one will often look bigger than the other. Nothing is wrong with the size field. A font size measures an imaginary box around each letter, not the letter you see.<sup>5</sup> What fills that box differs from one typeface to the next, and a typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size.<sup>6</sup>

Looking bigger is only part of it. The size of the lowercase letters does more than the size of the capitals to decide a font's [legibility](legibility.md), how easily a reader can see and recognise characters, and tell one from another, especially at small font sizes.<sup>7</sup> A very large x-height can work against this in text with [accents](../../language-terms/writing-systems-and-scripts/diacritic.md), because the accents have less room.<sup>8</sup> So x-height is worth checking when you choose a typeface for captions, labels and other small text.

All of this holds for [scripts](../../language-terms/writing-systems-and-scripts/script.md) that have uppercase and lowercase letters, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) and [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md), where the height of the lowercase compared with the capitals is one of the things that decides legibility.<sup>9</sup> A script with a single case has no lowercase x to take the height from. For Chinese, Japanese and Korean text, known together as [CJK](../../language-terms/writing-systems-and-scripts/cjk.md), CSS, the code that styles web pages, offers a different measurement, which is the space taken up by one full [character](../../programming-terms/text-in-software/character.md), 水 ("water"). In [vertical text](../../terms/vertical-text.md), that space is the character's height.<sup>10</sup>

For your work, this means the number in a size field tells you less than it seems to. Two typefaces, or two scripts, at one font size are not promised to look the same size, so compare them by eye at the sizes you will ship.

### Examples

* At the same point size, a font with a tall x-height looks larger than one with a small x-height.
* The typefaces Sabon, Times New Roman and Arno, all set at 12 point, are not the same size to the eye.<sup>11</sup>

### Common mistake

**Choosing a fallback font by name alone.** A [fallback font](../../programming-terms/fonts/fallback-font.md) is the font software uses when your main font is missing, or has no shape for a character in the text. If its lowercase letters are a different share of the font size, the fallback text appears to be a different size and may be harder to read, even though no size value changed.<sup>12</sup> Compare each fallback font beside your main typeface at the sizes you use, the same way you would compare any two typefaces.

### In practice

* **Judge size by eye when a typeface changes.** A typeface is often stored in a [design token](../design-token.md), a named design decision that tools and code share. When that token changes, every size token keeps its number, and the text can still look larger or smaller than before. Set the old and the new typeface side by side and adjust the sizes until they look alike, because the size value alone will not tell you.<sup>13</sup>
* **Ask for `font-size-adjust` on fallback fonts.** This CSS property changes the size of a font so that a chosen measurement, such as the height of its lowercase letters, stays at a set share of the font size. It is meant for making fallback fonts match the first-choice font.<sup>14</sup> A developer sets it. Your part is to say which typeface is the reference.
* **Do not carry an x-height rule into another script.** [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) letters are commonly a little taller than the Latin x-height.<sup>15</sup> When software cannot work out an x-height for a font, CSS tells it to assume half the font size.<sup>16</sup> Check text that mixes scripts with a person who reads each one.

***

### Related terms and mentions

[Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](descender.md) · [Design token](../design-token.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Legibility](legibility.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Small caps](small-caps.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Typography](./)

### Further reading

* Code & specs: [font-size-adjust (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/studio/typography-terms)
* Resource library: [x-height (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/x_height)

### Sources

1. "measured from the type’s baseline to the height of lowercase glyphs, not including any ascender or overshoot" - x-height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/x_height](https://fonts.google.com/knowledge/glossary/x_height)
2. "The x-height is so called because it is often equal to the height of the lowercase "x"" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
3. "This metric specifies the distance between the baseline and the approximate height of non-ascending lowercase letters measured in font design units" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
4. "Because many glyphs have overshoots or rounded tops, the top of flat glyphs such as x, y, and z are easier to measure" - x-height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/x_height](https://fonts.google.com/knowledge/glossary/x_height)
5. "The point size of a typeface refers to the size of the body, the imaginary area that encompasses each character in a font" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
6. "A typeface with a large x-height looks much bigger than a typeface with a small x-height at the same size" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
7. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
8. "For text which uses diacritics, too large an x-height will actually decrease legibility as the diacritics become cramped" - CSS Fonts Module Level 4, W3C Working Draft, 2.6 Relative sizing: the font-size-adjust property [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-size-adjust-prop)
9. "for bicameral scripts such as Latin or Cyrillic that distinguish between upper and lowercase letters, the relative height of lowercase letters compared to their uppercase counterparts is a determining factor of legibility" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
10. "Normalize the vertical wide pitch of the font, using the advance height of “水” (CJK water ideograph, U+6C34) divided by the font size" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
11. "are set at 12 point, but they’re not the same size visually" - Point size, Butterick's Practical Typography [https://practicaltypography.com/point-size.html](https://practicaltypography.com/point-size.html)
12. "fallback fonts might not share the same ratios as the desired font family for key typographic metrics, and will thus appear to be a different size and possibly be less readable" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/](https://www.w3.org/TR/2026/WD-css-fonts-5-20261217/)
13. "you need to let your eyes be the judge. Don’t just rely on the point size" - Point size, Butterick's Practical Typography [https://practicaltypography.com/point-size.html](https://practicaltypography.com/point-size.html)
14. "The font-size-adjust CSS property adjusts the size of a font to match a chosen font metric, such as the height of lowercase letters, to a specified proportion of the font-size. This property is intended for adjusting fallback fonts to have similar metrics as the first-choice font" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
15. "The Hebrew characters are commonly slightly taller than the Latin x-height" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
16. "In the cases where it is impossible or impractical to determine the x-height, a value of 0.5em must be assumed" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
