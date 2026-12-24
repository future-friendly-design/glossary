---
term: Ascender
slug: ascender
aliases: []
level: foundational
depth: core
summary: An ascender is the part of a letter that rises above the height of the short letters around it, such as the x-height in the Latin script.
related:
  - descender
  - x-height
  - cap-height
  - baseline
status: voice-passed
version_added: 0.1
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/os2
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/studio/typography-terms
    type: authority
  - title: Ascenders & descenders (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/ascenders_descenders
    type: resource
license: CC-BY-4.0
tags:
  - typography
---

# Ascender

## Definition

An ascender is the part of a letter that rises above the height of the short letters around it, such as the x-height in the Latin script.<sup>1</sup>

An ascender is one of the parts of a letter that [typography](../../terms/typography.md), the work of deciding how written text looks, works with.<sup>2</sup>

The [x-height](x-height.md) is the height of the short lowercase letters, such as x. In the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), the letters b, d, f, h and k all have ascenders.<sup>3</sup> A typeface's ascender height is recorded separately from its [cap height](cap-height.md), the height of its capital letters, so the two do not have to match.<sup>4</sup> The part of a letter that drops below the [baseline](baseline.md), the invisible line that letters rest on, is called a [descender](descender.md).

### Why it matters in design systems

Look at the word `bold`. Three of its four letters stand taller than the `o`, and those tall strokes are ascenders. They give a word in lowercase its uneven top edge.

The trouble is that "ascender" names two different things, and a designer and a developer can each mean a different one.

| Where the word is used | What "ascender" means there |
| ---------------------- | --------------------------- |
| One letter | The part of that letter that rises above the x-height. A type designer draws it. |
| A [font](../../programming-terms/fonts/font.md), the file that holds a [typeface](../../programming-terms/fonts/typeface.md)'s shapes | A number for the whole font. The font format recommends that software use it to decide how far below the top of a text box the first baseline sits.<sup>5</sup> |

The number in the font file belongs to the font as a whole. It does not have to match the ascender of the letter h, or of any other letter.<sup>6</sup> In [OpenType](../../programming-terms/fonts/opentype.md), the most widely used font file format, one such number is stored under the name `sTypoAscender`, next to a matching number for the room below the baseline. The CSS standard, the rules that browsers follow to lay out a web page, recommends that browsers use both numbers to place each line of text. When a font does not have them, browsers should use a second pair that the font stores in another place, called the `hhea` table.<sup>7</sup> So the room above a line of text comes from a number the type designer chose, and it changes when the font changes. [Vertical trim](vertical-trim.md), a setting in the design tool Figma, is there to remove the extra space above and below text.<sup>8</sup>

Everything above describes scripts whose letters come in two cases, uppercase and lowercase. The x-height that an ascender rises above is a measurement of short lowercase letters in scripts such as Latin, [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md).<sup>9</sup> The word is not limited to those [scripts](../../language-terms/writing-systems-and-scripts/script.md), though. [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) has no uppercase and lowercase,<sup>10</sup> and its letters still have ascenders and descenders.<sup>11</sup> In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), ascenders and descenders reach much further from the baseline than they do in Latin.<sup>12</sup> Some [Indic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) are aligned at the top instead, on a line called the [hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md).<sup>13</sup>

For your work, this means a [line height](line-height.md) that was tuned for Latin ascenders is not automatically right for another script. When a product adds Arabic, set real Arabic text at the line height you already use before you decide to keep it, and ask someone who reads the script whether anything looks cramped or cut off.

### Examples

* **In a letter.** The vertical stroke of a lowercase `h` that extends above the `x` is its ascender.
* **In a font file.** The fonts of the Minion Pro family are designed on a grid of 1,000 units. The distance from the font's ascender number to its descender number is the full 1,000 units, and the font asks for a further 200 units between lines. The spacing the font recommends is therefore 1,200 units from one baseline to the next, which is 120% of the grid.<sup>14</sup>

***

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Baseline](baseline.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Cap height](cap-height.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Descender](descender.md) · [Font](../../programming-terms/fonts/font.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Line height](line-height.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md) · [Typography](./)

### Further reading

* Code & specs: [OS/2 and Windows metrics table (OpenType specification, Microsoft Learn)](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/studio/typography-terms)
* Resource library: [Ascenders & descenders (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/ascenders_descenders)

### Sources

1. "Any part in a lowercase letter that extends above the x-height" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
2. "Typography encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "found for example in ‘b’, ‘d’, ‘f’, ‘h’, ‘k’, etc." - Typography terms and definitions, Monotype [https://www.monotype.com/resources/studio/typography-terms](https://www.monotype.com/resources/studio/typography-terms)
4. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
5. "sTypoAscender should be used to determine an optimal default offset from the top of a text frame to the first baseline" - Recommendations for OpenType fonts, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
6. "Note that these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
7. "It is recommended that implementations that use OpenType or TrueType fonts use the metrics sTypoAscender and sTypoDescender from the font’s OS/2 table (after scaling to the current element’s font size) to find the ascent metric and descent metric for CSS layout. In the absence of these metrics, the "Ascent" and "Descent" metrics from the HHEA table should be used" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
8. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
9. "Corresponds to the top of short lowercase letters (such as “m”, “л”, “α”) in Latin, Cyrillic, Greek, etc." - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
10. "There is no case distinction" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
11. "shows ascenders and descenders for Hebrew letters in the Noto Serif fonts" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
12. "Arabic ascenders and descenders extend much further than those of the Latin script" - Text Layout Requirements for the Arabic Script, W3C Group Draft Note, 2 October 2025 [https://www.w3.org/TR/2025/DNOTE-alreq-20251002/](https://www.w3.org/TR/2025/DNOTE-alreq-20251002/)
13. "In Indic scripts that have a hanging baseline, the top alignment point is the hanging baseline" - Indic Layout Requirements, W3C Working Draft, 29 May 2020 [https://www.w3.org/TR/2020/WD-ilreq-20200529/](https://www.w3.org/TR/2020/WD-ilreq-20200529/)
14. "in the Minion Pro font family, fonts are designed on a 1000 units-per-em grid, the (sTypoAscender - sTypoDescender) distance is one em, and the sTypoLineGap value is set to 200" - Recommendations for OpenType fonts, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/recom](https://learn.microsoft.com/en-us/typography/opentype/spec/recom)
