---
term: Cap height
slug: cap-height
aliases: []
level: foundational
depth: core
summary: In typography, cap height is the distance from the baseline to the top of flat-topped capital letters, such as H.
related:
  - x-height
  - baseline
  - ascender
  - vertical-trim
  - typography
status: voice-passed
updated: 2026-12-28
contributors:
  - sam-gordashko
further_reading:
  - title: CSS Inline Layout Module Level 3 (W3C)
    url: https://www.w3.org/TR/2024/WD-css-inline-3-20241218/
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/expertise/typography-terms-and-definitions
    type: authority
  - title: Cap height (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/cap_height
    type: resource
child_of: typography
contrasts_with:
  - x-height
license: CC-BY-4.0
tags:
  - typography
---

# Cap height

## Definition

In [typography](../../terms/typography.md), cap height is the distance from the baseline to the top of flat-topped capital letters, such as H.<sup>1</sup>

The [baseline](baseline.md) is the invisible line that symbols are lined up on. The measurement leaves out [diacritics](../../language-terms/writing-systems-and-scripts/diacritic.md), the accents and other small [marks](../../language-terms/writing-systems-and-scripts/mark.md) that can sit above a capital, as in É.<sup>2</sup> Type designers record cap height as one of four vertical measurements of a [typeface](../../programming-terms/fonts/typeface.md). The other three are the [x-height](x-height.md), which is the height of short lowercase letters such as x, the height of the [ascenders](ascender.md), and the reach of the [descenders](descender.md) below the baseline.<sup>3</sup> A [font](../../programming-terms/fonts/font.md) file also stores an [ascent and a descent](../../programming-terms/fonts/ascent-and-descent.md). Those two tell software how much room to leave above and below the baseline, and they do not have to match any one letter.<sup>4</sup>

### Why it matters in design systems

In a [design system](../design-system.md), typography has to work with things that are not text. A button label, for example, has to line up with the icon beside it. The cap height is one of the measurements a team can use for that: halfway between the baseline and the top of the capitals is the middle of a capital letter such as H, and a team can centre the icon there. It matters most when a design system changes its typeface, and when a label is shown in a language that is written without capital letters.

An icon is often centred in the button or the text box. But some icon sets place it at a set distance from the baseline instead, so it moves with the text.<sup>5</sup> Say a team does that beside a heading, so that the icon is centred on the capitals. Then the design system changes its typeface. Type a capital H in the old and the new one at the same font size, and one can be taller than the other.<sup>6</sup> If the new capitals are taller, their middle is higher above the baseline, and the icon is still at the old height, so it looks a little too low beside the words. The team moves it up by half the difference, and a person sees the icon and the heading level again. If the new capitals are shorter, the icon looks a little too high, so it moves down.

For example, in a heading of 40 pixels, the capitals of the typeface Lora are 3 pixels taller than those of Cormorant Garamond, as we measured in Chrome in December 2026. So the icon moves up by 1.5 pixels. If the icon is meant to be as tall as the capitals, it also gets 3 pixels taller.

Measure with a letter that has a flat top. Round letters such as O reach a little higher, so that they do not look smaller, and the extra amount is called overshoot.<sup>7</sup>

Software uses the cap height as well. A font file can store its cap height, and [vertical trim](vertical-trim.md), which cuts off the empty space above and below text, can cut the text box there.<sup>8</sup> When a label is trimmed to the capitals and the baseline, and a new font has taller capitals at the same font size, the text box gets taller. If the button grows with its text, and the padding stays the same, the button gets taller by the same amount. With shorter capitals, both get shorter. Cap height leaves out accents, so the accent on É sits outside that box. It is still drawn, unless the box, or something around it, hides it.<sup>9</sup>

Then the product adds a language in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used for writing. Cap height belongs to scripts with capitals, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) and [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md).<sup>10</sup> [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) has none.<sup>11</sup> CSS, the code that styles web pages, still defines a cap height for every font,<sup>12</sup> but in a script with no capitals, that number may not match the height of any symbol.

So a rule such as "centre the icon on the cap height" is a rule for scripts with capitals. For any other script, a team has to decide again what the icon and the label line up with, together with somebody who reads it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To line up a label with an icon or a button: what changes when the font does? (4)</summary>

* [Design system](../design-system.md): a rule such as "centre the icon on the cap height" works for scripts with capitals, so a system that supports other scripts needs another rule for them
* [Font](../../programming-terms/fonts/font.md): a font file can store its cap height, so a new font can move the line that an icon is centred on
* [Typeface](../../programming-terms/fonts/typeface.md): capitals can be taller in one typeface than in another at the same font size, so check the icon beside a label again
* [Vertical trim](vertical-trim.md): can cut the text box at the top of the capitals. When the font changes, the box can get taller or shorter, and the button with it

</details>

<details>

<summary>To add a language: does the script have capitals, and do they carry accents? (7)</summary>

* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has capital letters, so a Cyrillic font has a cap height to line up with
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark such as the accent on É. The cap height leaves it out, so it sits outside a box that is trimmed to the capitals
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): has capital letters, so a rule about cap height can work for Greek text
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): has no capitals. CSS still defines a cap height for every font, but the number may not match the height of any Hebrew letter
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has capital letters. The ones with accents reach above the cap height, so test a label with a letter such as É
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A capital can carry one or more, and the cap height stays the same
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. If it has no capitals, ask somebody who reads it what an icon should line up with

</details>

<details>

<summary>To compare the heights of a typeface: which measurement is which? (6)</summary>

* [Ascender](ascender.md): the tall part of a letter such as h. It can be taller than the capitals, so its height is measured separately from the cap height
* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): how much room a font asks for above and below the baseline. The ascent is a different number from the cap height
* [Baseline](baseline.md): the invisible line that symbols are lined up on. The cap height is measured up from it
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a p. The cap height does not include it
* [Figure styles](figure-styles.md): the different designs of digits in a font. Lining digits are usually as tall as the capitals, so they suit a heading in capitals
* [x-height](x-height.md): the matching measurement for short lowercase letters, such as x

</details>

<details>

<summary>Backlinks: 6 pages that link to Cap height</summary>

**Typography (5):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Figure styles](figure-styles.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [CSS Inline Layout Module Level 3 (W3C)](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Cap height (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/cap_height)

## Cited sources

1. "Cap height is the height of a typeface’s uppercase letters, measured from the baseline to the top of flat-topped glyphs" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
2. "The height from the baseline to the top of the uppercase letters (not including diacritics)" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
4. "these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "vertical-align: -.125em" - Bootstrap Icons 1.13.2, bootstrap-icons.css [https://unpkg.com/bootstrap-icons@1.13.2/font/bootstrap-icons.css](https://unpkg.com/bootstrap-icons@1.13.2/font/bootstrap-icons.css)
6. "This is usually slightly lower than the ascender height, and cap height can vary between typefaces" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
7. "The amount to which a round or pointed letter extends beyond comparable letters with flat tops or bottoms. This optical correction prevents those letters from appearing smaller" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
8. "Use the cap-height baseline as the over edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. "Content and ink overflowing a box due to non-initial values of text-box-trim is handled the same as content that would overflow the box or line box otherwise" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
10. "Corresponds to the top of capital letters (such as “T”, “Б”, “Σ”) in Latin, Cyrillic, Greek, etc." - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. "There is no case distinction" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
12. "However, a cap is defined even for fonts that do not contain Latin letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
