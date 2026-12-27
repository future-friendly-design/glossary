---
term: Variable font
slug: variable-font
aliases:
  - VF
  - OpenType variable font
keywords:
  - VF
  - OpenType variable font
level: intermediate
depth: core
summary: "A variable font is a kind of font file that holds a range of styles of a typeface, such as its weights, in a single file."
related:
  - font-weight
  - typeface
  - font
  - font-subsetting
child_of: font
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: Variable fonts (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts
    type: code
  - title: Explore text properties (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: OpenType Font Variations Overview (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Variable font

## Definition

A variable font is a kind of font file that holds a range of styles of a typeface, such as its weights, in a single file.<sup>1</sup>

This is different from a standard [font](font.md), which has only one style or weight per file. This means to support a normal font weight and a bold font weight, with a variable font that holds both weights the product only needs to load one font file, and with a standard font it would need to load two font files.

### Why it matters in design systems

A font's style menu usually offers a range of weights: Light, Regular, Semibold, Bold. Behind each name on that list there is normally a separate font file.<sup>2</sup> With a variable font the list can become a slider, because the weight changes along a line called an axis.

Weight is one of five axes with agreed names (weight, width, slant, italic and optical size),<sup>3</sup> and a type designer can add axes of their own.<sup>4</sup> The type designer can also give familiar names to points along an axis, so a style menu can still show Light and Semibold the way an ordinary [typeface](typeface.md) family does.<sup>5</sup> Variable fonts are a later addition to [OpenType](opentype.md), the most widely used font format.<sup>6</sup>

A variable font can suit a system where [typography](../../terms/typography.md) is part of the visual identity, because it gives finer control, and better quality than a faked weight. A font weight taken from a variable font is worked out from the type designer's own drawings, and it is not counted as a fake, unlike [faux bold](faux-bold.md), where a browser thickens the regular shapes because no bold was available.<sup>7</sup> [Font weight](font-weight.md) also becomes a number you can set exactly: a [design token](../../design-terms/design-token.md) can ask for `550`, or even `425.5`.<sup>8</sup>

A variable font is not automatically a smaller file than a standard font. The file is larger than a single ordinary font,<sup>9</sup> so it saves anything only when a product would otherwise load several styles. In most cases it is smaller than, or about the same size as, the four files a page might load for its body text.<sup>10</sup> So count the styles your product uses before you choose.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* OpenType Font Variations: the name of the technology in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)

### Related terms and mentions

<details>

<summary>To decide on a variable font: what does it give that ordinary fonts do not? (4)</summary>

* [Faux bold](faux-bold.md): bold that software imitates by thickening the regular shapes. The bold in a variable font comes from the type designer's own drawings
* [Font](font.md): an ordinary one holds one weight or style. A variable font is a larger file, so it saves something only when it takes the place of several
* [Font weight](font-weight.md): how thick the strokes are. In a variable font it can be any number inside the range, such as 550
* [Typography](../../terms/typography.md): a variable font gives finer control over the look of text, which helps most when typography is part of what people recognize

</details>

<details>

<summary>To set it up: what do you check in the design and in the code? (3)</summary>

* [Design token](../../design-terms/design-token.md): a design decision with a name. It can hold a weight such as `550`. When the font does not have that weight, software uses a nearby one
* [OpenType](opentype.md): the most widely used format for font files. Variable fonts were added to it later, so check that each tool you use supports them
* [Typeface](typeface.md): the design that a font carries. The type designer decides which styles can be changed and how far, so look at the ranges before you plan with them

</details>

<details>

<summary>Backlinks: 7 pages that link to Variable font</summary>

**Font terms (6):** [Faux bold](faux-bold.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font weight](font-weight.md) · [OpenType](opentype.md) · [Typeface](typeface.md)

**Design systems (1):** [Variation](../../design-terms/design-systems/variation.md)

</details>

### Further learning

* Code & specs: [Variable fonts (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [OpenType Font Variations Overview (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)

## Cited sources

1. "OpenType Font Variations allow a font designer to incorporate multiple font faces within a font family into a single font resource" - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
2. "each font would represent one specific width/weight/style combination" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
3. "The five currently registered axes are weight, width, slant, italic, and optical size" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
4. "Fonts may use tags defined in this registry, or may use foundry-defined tags" - OpenType Design-Variation Axis Tag Registry, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg](https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg)
5. "the designer may identify particular variation instances as “Light” or “Semibold”" - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
6. "Variable fonts are an evolution of the OpenType font specification" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
7. "Variable fonts, where the font designer has provided one or more axes of variation do not count as font synthesis" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
8. "Fractional weights are valid" - CSS Fonts Module Level 4, W3C Working Draft: 2.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-4/#font-weight-prop](https://www.w3.org/TR/css-fonts-4/#font-weight-prop)
9. "That file would be larger than a single font" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
10. "in most cases smaller or about the same size as the 4 you might load for body copy" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
