---
term: Letter spacing
slug: letter-spacing
aliases:
  - letterspacing
  - character spacing
keywords:
  - letterspacing
  - character spacing
level: foundational
depth: core
entry_type: pointer
summary: In typography, letter spacing is another name for tracking, the adjustment of the space between all the characters in a piece of text by the same amount.
tool_names:
  figma: Letter spacing
  css: letter-spacing
related:
  - tracking
  - kerning
  - typography
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: letter-spacing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing
    type: code
  - title: Explore text properties (Figma Learn)
    url: https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: "Understanding SC 1.4.12: Text Spacing (WCAG 2.2, W3C)"
    url: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html
    type: authority
child_of: tracking
contrasts_with:
  - kerning
license: CC-BY-4.0
tags:
  - typography
---

# Letter spacing

## Definition

In [typography](../../terms/typography.md), letter spacing is another name for [tracking](tracking.md), the adjustment of the space between all the characters in a piece of text by the same amount.<sup>1</sup>

It is the name of the setting in Figma<sup>2</sup> and in CSS, the code that styles web pages.<sup>3</sup> Some typographers use it as well. Butterick's Practical Typography, a style guide, writes it as one word, "letterspacing", and gives tracking as another name for it.<sup>4</sup>

This glossary uses tracking as the main entry. See [Tracking](tracking.md) for when to add space, and for the scripts where space between letters can break the words. This page is about the numbers, because the two names often come with different units:

| Where you meet it | How the same value is written |
| --- | --- |
| Tracking, for example in Adobe InDesign, counted in thousandths of the font size<sup>5</sup> | `50` |
| `letter-spacing` in CSS, counted in em, which is equal to the font size<sup>6</sup> | `0.05em` |
| Letter spacing in Figma, as a percentage<sup>7</sup> | `5%` |

A brand guideline may give only the number, such as "tracking 50". To turn it into em, divide it by 1000.<sup>8</sup> So 50 becomes `0.05em`, and that is 0.8 pixels on 16 pixel text and 1.6 pixels on 32 pixel text. A positive value moves the characters apart, a negative value moves them closer together,<sup>9</sup> and zero adds nothing.<sup>10</sup>

A value in pixels does not follow the font size. `1px` is a lot on small text and almost nothing on a large heading. This matters for a [Figma variable](../figma-variable.md), a named value that you can use again: Figma reads a number variable on letter spacing as pixels, and not as a percentage.<sup>11</sup> So check what a [design token](../design-token.md) for letter spacing turns into in each tool before you rely on it.

***

## References

**Parent:** [Tracking](tracking.md)

**Also called:**

* `letter-spacing`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing), the code that styles web pages
* Letterspacing, or character spacing: in [Butterick's Practical Typography](https://practicaltypography.com/letterspacing.html), a style guide

### Related terms and mentions

<details>

<summary>To choose a value: how much space, and in which script? (2)</summary>

* [Kerning](kerning.md): the space between one pair of letters. In Figma, the Letter spacing field changes only that pair when the cursor is between the two letters
* [Tracking](tracking.md): the main page for this term. It says when to add space, and which scripts have letters that must not be pulled apart

</details>

<details>

<summary>To save the value: what does each tool do with the number? (3)</summary>

* [Design token](../design-token.md): a named design decision that tools and code share. Check whether the number arrives as pixels or as a share of the font size in each tool
* [Figma variable](../figma-variable.md): a named value that you can use again in Figma. A number variable for letter spacing is read as pixels, so it does not follow the font size
* [Typography](../../terms/typography.md): the work of deciding how text looks. Letter spacing is one of its settings

</details>

<details>

<summary>Backlinks: 28 pages that link to Letter spacing</summary>

**Typography (3):** [Kerning](kerning.md) · [Readability](readability.md) · [Tracking](tracking.md)

**Writing systems & script terms (8):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Design tokens (3):** [Composite token](../design-tokens/composite-token.md) · [Density](../design-tokens/density.md) · [Design token](../design-token.md)

**Design systems (4):** [Accessibility](../design-systems/accessibility.md) · [Figma variable](../figma-variable.md) · [Style](../design-systems/style.md) · [Text style](../design-systems/text-style.md)

**Systems thinking (1):** [System](../systems-thinking/system.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Font terms (5):** [Font](../../programming-terms/fonts/font.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Glyph](../../programming-terms/fonts/glyph.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [letter-spacing (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding SC 1.4.12: Text Spacing (WCAG 2.2, W3C)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

## Cited sources

1. "Tracking is the spacing between glyphs applied to an entire piece of text. In CSS, this is called letter-spacing" - Tracking, or letter-spacing, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/tracking_letter_spacing](https://fonts.google.com/knowledge/glossary/tracking_letter_spacing)
2. "Letter spacing lets you define the space between characters in a word, line, or paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
3. "This property specifies additional spacing (commonly called tracking) between adjacent typographic character units" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
4. "Letterspacing (also known as character spacing or tracking)" - Letterspacing, Butterick's Practical Typography [https://practicaltypography.com/letterspacing.html](https://practicaltypography.com/letterspacing.html)
5. "Kerning and tracking are measured in 1/1000 em, a unit relative to the current type size" - About kerning and tracking, Adobe InDesign help [https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html](https://helpx.adobe.com/indesign/desktop/format-and-style-text/tabs-indents-and-spacing/about-kerning-and-tracking.html)
6. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
7. "An object representing a number with a unit. This is similar to how you can set either 100% or 100px in a lot of CSS properties" - LetterSpacing, Figma Developer Docs [https://developers.figma.com/docs/plugins/api/LetterSpacing/](https://developers.figma.com/docs/plugins/api/LetterSpacing/)
8. "You can use this formula to convert tracking to letter spacing: letter spacing = tracking/1000" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
9. "Positive values of letter-spacing spread characters further apart, while negative values of letter-spacing bring characters closer together" - letter-spacing, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing](https://developer.mozilla.org/en-US/docs/Web/CSS/letter-spacing)
10. "No additional spacing is applied. Computes to zero" - CSS Text Module Level 3, W3C Candidate Recommendation Draft, 7.2 Tracking: the letter-spacing property [https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property](https://www.w3.org/TR/2026/CRD-css-text-3-20260814/#letter-spacing-property)
11. "Letter spacing (interpreted as Px, not %)" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
