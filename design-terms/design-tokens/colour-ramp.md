---
term: Colour ramp
slug: colour-ramp
aliases:
  - color ramp
  - ramp
  - colour scale
  - color scale
keywords:
  - color ramp
  - ramp
  - colour scale
  - color scale
tags:
  - design-token
level: intermediate
depth: deep
summary: "A colour ramp is a scale for one hue, such as blue, narrowed down to a short list of steps you have to choose from."
related:
  - scale
  - option-token
  - decision-token
  - mode
  - theme
child_of: scale
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Understanding the scale (Radix Colors)"
    url: https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale
    type: code
  - title: "Contrast (Minimum), Web Content Accessibility Guidelines 2.2"
    url: https://www.w3.org/TR/WCAG22/#contrast-minimum
    type: authority
license: CC-BY-4.0
---

# Colour ramp

## Definition

A colour ramp is a scale for one hue, such as blue, narrowed down to a short list of steps you have to choose from.

A hue is a colour family, such as blue or red, and a [scale](scale.md) is a range of design decisions in an order you can move through. Each step on a ramp is a [design token](../design-token.md), a design decision written in a common language. Ramps usually sit with the [option tokens](option-token.md), the full set of choices a [design system](../design-system.md) starts from.

### Why it matters in design systems

A colour ramp is a short list of versions of one colour, set out in order. Without a ramp, everyone picks their own blue. One designer's button ends up a slightly different blue from the next one's, and nobody can say which is right. With one, there are a few blues that work well together, and the steps give people rules to follow. The [scale](scale.md) page explains that part.

A ramp also makes a colour easier to change. If every blue in a product comes from the ramp, a team can adjust the ramp, and everything that uses it follows.

How you build your ramps also affects how light and dark [mode](../design-systems/mode.md) will work, which is the switch between a light and a dark version of a design. The pale blue that makes a soft background on a white page is far too bright for a background on a dark one. So a dark mode needs a different step, or a ramp of its own.

### How teams do it

These published colour systems all have ramps, and a step number does not tell you the same thing in each one.

| Colour system | Steps in a ramp | What a step number tells you | Light and dark |
| --- | --- | --- | --- |
| [Tailwind CSS](https://tailwindcss.com/docs/colors) | 11, from `50` to `950`<sup>1</sup> | How light or dark the colour is | One ramp for both. A background can be `white` in light mode and `gray-800` in dark mode<sup>2</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/overview/), by IBM | 10 for each hue<sup>3</sup> | How light or dark the colour is. Counting the steps between two colours helps you check their contrast<sup>4</sup> | One ramp for both. Apart from text and icons, light themes mostly use White to Gray 20, and dark themes use Gray 100 to Gray 70<sup>5</sup> |
| [Primer](https://primer.style/product/getting-started/foundations/color-usage/), by GitHub | For its greys, `0` to `13`<sup>6</sup> | Partly what the grey is for. The first six steps are mostly backgrounds<sup>7</sup> | Two grey ramps. The light one starts with white, and the dark one starts with black<sup>8</sup> |
| [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale) | 12<sup>9</sup> | What the colour is for<sup>10</sup> | A light ramp and a dark ramp for each hue<sup>11</sup> |

The last column shows two ways to handle light and dark, and both work.

* **One ramp for each hue.** The switch happens in each [decision token](decision-token.md), a token named for what it is for. A page background might use step 100 in light mode and step 900 in dark mode. There is less to set up, and every decision about colour has to hold two answers.
* **Separate ramps for light and dark.** The switch can happen when the ramp is chosen. With Radix Colors, a button's background uses step 3 in both modes, and the mode picks the light ramp or the dark one. There are more option tokens, and the decisions stay simple.

A ramp is made for one hue, but the hue can shift a little along the way. [Spectrum](https://spectrum.adobe.com/page/color-system/), by Adobe, does this with some colours to keep them bright or easy to recognize.<sup>12</sup>

### Common mistake

Expecting a step number to mean the same thing in light and dark when there is only one ramp. On a single ramp, step 100 is a soft background in light mode. Put text in that same colour on a white page and it nearly disappears, while on a dark page it is easy to read. The number tells you how light the colour is, and nothing about its job.

### Future friendly approach to colour ramps

**Give light and dark a ramp each, so a step number has the same job in both.** When a designer says "use step 3 for a button's background", that is true in light and in dark.

These are the two blue ramps from Future Friendly UI, Sam Gordashko's design system. The light steps are named `colors.light.blue.1` to `colors.light.blue.12`, and the dark steps are named the same way with `dark`.

| Step | Light | Dark | What it is for |
| --- | --- | --- | --- |
| 1 | `#fbfdff` | `#0d1520` | Page background |
| 2 | `#f4faff` | `#111927` | Subtle background |
| 3 | `#e6f4fe` | `#0d2847` | Background of a [component](../component.md), a reusable piece of an interface |
| 4 | `#d5efff` | `#003362` | The same background when the pointer is over it |
| 5 | `#c2e5ff` | `#004074` | The same background when it is pressed or selected |
| 6 | `#acd8fc` | `#104d87` | Subtle borders |
| 7 | `#8ec8f6` | `#205d9e` | Borders of things you can use |
| 8 | `#5eb1ef` | `#2870bd` | Stronger borders |
| 9 | `#0090ff` | `#0090ff` | Solid backgrounds |
| 10 | `#0078d6` | `#0078d6` | Solid backgrounds when the pointer is over them |
| 11 | `#016fc9` | `#70b8ff` | Quieter text |
| 12 | `#113264` | `#c2e6ff` | Strongest text |

The jobs in the last column come from Radix Colors, which these ramps are based on.<sup>13</sup> Backgrounds are at one end and text is at the other, in both modes. In these two ramps, steps 9 and 10 are the same. Step 9 is the purest version of the hue, with the least white or black mixed in.<sup>14</sup>

If one ramp suits your team better, use one. Whichever way you go, try this.

* **Ask your developers first.** Ask how they build colour before you choose, because the code they already use may come with ramps of its own.
* **Borrow a ramp before you build one.** If working out colour is not your thing, use a published set that is free to use. If you already have a [brand](brand.md) colour, a tool such as Radix's custom palette can build a ramp from it.<sup>15</sup>
* **Measure the [contrast](../design-systems/accessibility.md) of every pair you use.** Contrast is how different two colours are in brightness. The Web Content Accessibility Guidelines (WCAG) 2.2 require at least 4.5:1 between text and its background, or 3:1 for large text, at level AA. Large means at least 18 point, about 24 pixels, or 14 point if it is bold. For Chinese, Japanese and Korean fonts, it means a size that is equivalent to those. There are some exceptions, such as logos, decoration, and the text on a control that is turned off.<sup>16</sup> In the light ramp above, step 11 on step 3 measures 4.55:1, so it passes. On step 4 it measures 4.28:1, so it does not. White text on step 9 measures 3.26:1, so it passes only for large text.
* **Ask how a ramp's contrast was measured.** Radix promises that its text steps are readable on step 2, and it measures that with a newer method called APCA.<sup>17</sup> That is useful extra guidance. It is not what WCAG 2.2 requires, so check both.

***

## References

**Parent:** [Scale](scale.md)

**Also called:**

* Color ramp: the American spelling, as in [GitLab's design system](https://design.gitlab.com/product-foundations/color)
* Color scale: the name in [Spectrum](https://spectrum.adobe.com/page/color-system/), Adobe's design system
* Tonal palette: the name on [Android](https://developer.android.com/develop/ui/compose/designsystems/material3), for the tones of one colour. "Palette" by itself often means all the colours together, so ask which one people mean

### Related terms and mentions

<details>

<summary>To build a ramp: where do the steps come from? (4)</summary>

* [Brand](brand.md): one kind of theme. If a brand has only one colour, a team can use a tool to build a ramp from it
* [Design system](../design-system.md): many designs can share the same steps. If a team takes every blue from the ramp, a change to the ramp can reach every design that uses it
* [Design token](../design-token.md): a design decision with a name. A step's name says which colour it is, and usually not what the colour is for
* [Option token](option-token.md): a value you can choose from. Each step can be one, and two ramps for each colour mean twice as many to look after

</details>

<details>

<summary>To use a step: does the number tell you what it is for? (3)</summary>

* [Accessibility](../design-systems/accessibility.md): text needs enough contrast with its background. In one light ramp, step 11 passes on step 3 and not on step 4, so measure every pair you use
* [Component](../component.md): a part you reuse, such as a button. In some ramps, separate steps are made for its background, the same background under a pointer, and its border
* [Decision token](decision-token.md): named for how a value is meant to be used. With one ramp for light and dark, this is where a background can switch from step 100 to step 900

</details>

<details>

<summary>To plan light and dark: one ramp or two? (2)</summary>

* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as light and dark. A pale blue that is a soft background on a white page is far too bright on a dark one
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. When light and dark each have a ramp, a theme can take its colours from one ramp or the other, and designers can use the same step in both

</details>

<details>

<summary>Backlinks: 11 pages that link to Colour ramp</summary>

**Design tokens (6):** [Brand](brand.md) · [Decision token](decision-token.md) · [Elevation](elevation.md) · [Emphasis](emphasis.md) · [Option token](option-token.md) · [Scale](scale.md)

**Design systems (5):** [Accessibility](../design-systems/accessibility.md) · [Component](../component.md) · [Design system](../design-system.md) · [Mode](../design-systems/mode.md) · [Theme](../theme.md)

</details>

### Further learning

* Code & specs: [Understanding the scale (Radix Colors)](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
* Foundations: [Contrast (Minimum), Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum)

## Cited sources

1. "Every color in the default palette includes 11 steps, with 50 being the lightest, and 950 being the darkest:" - Colors, Tailwind CSS [https://tailwindcss.com/docs/colors](https://tailwindcss.com/docs/colors)
2. "bg-white dark:bg-gray-800" - Dark mode, Tailwind CSS [https://tailwindcss.com/docs/dark-mode](https://tailwindcss.com/docs/dark-mode)
3. "The IBM palette is comprised of twelve color grades—Black, White and ten values for each hue." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
4. "The following table indicates the minimum number of steps required to achieve commonly used contrast ratios between any two colors." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
5. "For enabled UI colors light themes primarily use the color range of White to Gray 20," and "For enabled UI colors, dark themes primarily use the color range of Gray 100 through Gray 70," - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
6. "Primer's neutral scales offer shades of gray between 0 and 13, including white and black." - Color usage, Primer (GitHub) [https://primer.style/product/getting-started/foundations/color-usage/](https://primer.style/product/getting-started/foundations/color-usage/)
7. "The first six steps of the neutral scales are typically used for background colors." - Color usage, Primer (GitHub) [https://primer.style/product/getting-started/foundations/color-usage/](https://primer.style/product/getting-started/foundations/color-usage/)
8. "There are two versions of the neutral scale: light, and dark. The light and dark scale directions are inverted, with the light scale starting with white and the dark scale starting with black." - Color usage, Primer (GitHub) [https://primer.style/product/getting-started/foundations/color-usage/](https://primer.style/product/getting-started/foundations/color-usage/)
9. "There are 12 steps in each scale." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
10. "Each step was designed for at least one specific use case." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
11. "Dark scales apply their CSS variables to the .dark and .dark-theme classes." - Usage, Radix Colors [https://www.radix-ui.com/colors/docs/overview/usage](https://www.radix-ui.com/colors/docs/overview/usage)
12. "some key colors shift the actual hue in order to keep colors bright or recognizable," - Color system, Spectrum (Adobe) [https://spectrum.adobe.com/page/color-system/](https://spectrum.adobe.com/page/color-system/)
13. "Each step was designed for at least one specific use case." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
14. "In other words, it's the purest step, the step mixed with the least amount of white or black." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
15. "Use the custom color palette tool to generate a Radix Colors scale based just on a couple reference colors." - Custom palettes, Radix Colors [https://www.radix-ui.com/colors/docs/overview/custom-palettes](https://www.radix-ui.com/colors/docs/overview/custom-palettes)
16. "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1, except for the following:" and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1;" and "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts" and "Text or images of text that are part of an inactive user interface component, that are pure decoration," and "Text that is part of a logo or brand name has no contrast requirement." - Web Content Accessibility Guidelines (WCAG) 2.2, 1.4.3 Contrast (Minimum), Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#contrast-minimum](https://www.w3.org/TR/WCAG22/#contrast-minimum)
17. "Steps 11 and 12" and "which are designed for text" and "are guaranteed to Lc 60 and Lc 90 APCA contrast ratio on top of a step 2 background from the same scale." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
