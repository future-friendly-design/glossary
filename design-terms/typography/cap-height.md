---
term: Cap height
slug: cap-height
aliases: []
level: foundational
depth: core
summary: >-
  Cap height is the distance from the baseline to the top of the uppercase
  letters.
related:
  - x-height
  - baseline
  - ascender
  - vertical-trim
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: CSS Inline Layout Module Level 3 (W3C)
    url: https://www.w3.org/TR/2024/WD-css-inline-3-20241218/
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/studio/typography-terms
    type: authority
  - title: Cap height (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/cap_height
    type: resource
license: CC-BY-4.0
tags:
  - typography
---

# Cap height

## Definition

Cap height is the distance from the baseline to the top of the uppercase letters.<sup>1</sup>

Cap height is one of the measurements of a typeface that [typography](../../terms/typography.md), the work of deciding how written text looks, works with.<sup>2</sup>

The [baseline](baseline.md) is the invisible line that letters rest on. The measurement leaves out [diacritics](../../language-terms/writing-systems-and-scripts/diacritic.md), the accents and other small [marks](../../language-terms/writing-systems-and-scripts/mark.md) that can sit above a capital, as in É.<sup>3</sup> Type designers record cap height as one of four vertical measurements of a [typeface](../../programming-terms/fonts/typeface.md). The other three are the [x-height](x-height.md), which is the height of short lowercase letters such as x, the reach of the [ascenders](ascender.md) above it, and the reach of the [descenders](descender.md) below the baseline.<sup>4</sup>

### Why it matters in design systems

Type a capital H and a capital O side by side at a very large size and look at their tops. In most typefaces the O is a little taller. This is on purpose. Round and pointed letters extend slightly past the flat ones so that they do not look smaller, and the extra amount is called overshoot.<sup>5</sup> The capitals C, G, O, Q and S are among the round ones.<sup>6</sup>

So a letter with a flat top is the safer place to read cap height. A [font](../../programming-terms/fonts/font.md), the file that holds a typeface's shapes, stores the cap height as a number, and when the type designer has not supplied one, the font format allows it to be taken from the top of the capital H.<sup>7</sup>

Software uses the stored number in places a designer can see. It can line up the top of a drop capital, the large first letter of a paragraph, with the capitals in the first line of text.<sup>8</sup> It is also a top edge for [vertical trim](vertical-trim.md), which removes the extra room a font reserves above and below its letters. In CSS, the code that styles web pages, the top of a trimmed text box can be set to the cap height.<sup>9</sup> Because cap height leaves out accents, the accent on a capital É sits outside a box trimmed this way.

Cap height belongs to scripts that have capital letters. The CSS standard describes it for scripts such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md).<sup>10</sup> A [script](../../language-terms/writing-systems-and-scripts/script.md) with a single case, such as [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md), has no capital letters at all.<sup>11</sup> Software still needs a number, so CSS defines a cap height for every font, including a font that holds no Latin letters.<sup>12</sup> The font format, for its part, tells a font with no capital H to store zero when its designer has not set a value.<sup>13</sup>

For your work, this means a rule such as "trim to the cap height" or "centre the icon on the cap height" is a rule written for scripts with capitals. In a script without them, the number software uses may not match anything a reader sees. Decide the top reference for that script with someone who reads it. The baseline page shows how several scripts align.

### Examples

* **Where to see it.** In most typefaces the top of an `H` sits at the cap height.
* **Used as a size.** Some systems set the size of type by its cap height in millimetres, in place of a font size.<sup>14</sup>

***

### Related terms and mentions

[Ascender](ascender.md) · [Baseline](baseline.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](descender.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Figure styles](figure-styles.md) · [Font](../../programming-terms/fonts/font.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [CSS Inline Layout Module Level 3 (W3C)](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/studio/typography-terms)
* Resource library: [Cap height (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/cap_height)

### Sources

1. "Cap height is the height from the baseline to the top of the uppercase letters" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "The height from the baseline to the top of the uppercase letters (not including diacritics)" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
4. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
5. "The amount to which a round or pointed letter extends beyond comparable letters with flat tops or bottoms. This optical correction prevents those letters from appearing smaller" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
6. "This is the value of uppercase round heights such as the C,G,O,Q,S,J and U" - Uppercase characters, Character design standards, Microsoft Learn [https://learn.microsoft.com/en-us/typography/develop/character-design-standards/uppercase](https://learn.microsoft.com/en-us/typography/develop/character-design-standards/uppercase)
7. "the value may be set equal to the top of the unscaled and unhinted glyph bounding box of the glyph encoded at U+0048 (LATIN CAPITAL LETTER H)" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
8. "the top of a drop capital, for instance, can be aligned to the sCapHeight metric of the first line of text" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
9. "Use the cap-height baseline as the over edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
10. "Corresponds to the top of capital letters (such as “T”, “Б”, “Σ”) in Latin, Cyrillic, Greek, etc." - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. "There is no case distinction" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
12. "However, a cap is defined even for fonts that do not contain Latin letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
13. "If no glyph is encoded in this position the field should be set to 0" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
14. "This metric, if specified, can be used in systems that specify type size by capital height measured in millimeters" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
