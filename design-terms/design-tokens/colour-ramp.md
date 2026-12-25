---
term: Colour ramp
slug: colour-ramp
aliases:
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
version_added: 0.1
updated: 2026-12-25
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

Without a ramp, everyone picks their own blue. With one, there are a few blues that work well together, and the steps give people rules to follow. The [scale](scale.md) page explains that part.

How you build your ramps also decides how light and dark [mode](../design-systems/mode.md) will work. There are two common ways to do it.

| | One ramp for each hue | Separate ramps for light and dark |
| --- | --- | --- |
| What you have | One blue ramp, used in both modes | A light blue ramp and a dark blue ramp |
| Where the switch happens | In each [decision token](decision-token.md), a token named for what it is for. A page background might use step 100 in light mode and step 900 in dark mode | It can happen when the ramp is chosen. A button's background uses step 3 in both modes, and the mode picks the light ramp or the dark one |
| What a step number tells you | How light or dark the colour is | What the colour is for |
| A published example | Tailwind CSS, with 11 steps from 50 to 950<sup>1</sup> | Radix Colors, with 12 steps<sup>2</sup> |

Both work. With one ramp there is less to set up, and every decision about colour has to hold two answers. With separate ramps there are more option tokens, and the decisions stay simple. When a designer says "use step 3 for a button's background", that is true in light and in dark. Ask your developers how they build colour before you choose, because the code they already use may come with ramps of its own.

### Example

These are the two blue ramps from Future Friendly UI, Sam Gordashko's design system, one for light and one for dark. The light steps are named `colors.light.blue.1` to `colors.light.blue.12`, and the dark steps are named the same way with `dark`.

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

The jobs in the last column come from Radix Colors, which these ramps are based on.<sup>3</sup> Backgrounds are at one end and text is at the other, in both modes. Steps 9 and 10 are the same in both. Step 9 is the purest version of the hue, with the least white or black mixed in.<sup>4</sup>

### Also called

Color ramp is the same word in American spelling,<sup>5</sup> and colour scale means the same thing. Some people also say palette, which can mean one ramp or all the ramps together, so ask which one they mean.

### Common mistake

Expecting a step number to mean the same thing in light and dark when there is only one ramp. On a single ramp, step 100 is a soft background in light mode. Put text in that same colour on a white page and it nearly disappears, while on a dark page it is easy to read. The number tells you how light the colour is, and nothing about its job.

### In practice

* **Borrow a ramp before you build one.** If working out colour is not your thing, use a published set that is free to use. If you already have a [brand](brand.md) colour, a tool such as Radix's custom palette can build a ramp from it.<sup>6</sup>
* **Measure the [contrast](../design-systems/accessibility.md) of every pair you use.** Contrast is how different two colours are in brightness. The Web Content Accessibility Guidelines (WCAG) 2.2 require at least 4.5:1 between text and its background, or 3:1 for large text, at level AA. Large means at least 18 point, about 24 pixels, or 14 point if it is bold. There are some exceptions, such as logos, decoration, and the text on a control that is turned off.<sup>7</sup> In the light ramp above, step 11 on step 3 measures 4.55:1, so it passes. On step 4 it measures 4.28:1, so it does not. White text on step 9 measures 3.26:1, so it passes only for large text.
* **Ask how a ramp's contrast was measured.** Radix promises that its text steps are readable on step 2, and it measures that with a newer method called APCA.<sup>8</sup> That is useful extra guidance. It is not what WCAG 2.2 requires, so check both.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Brand](brand.md) · [Component](../component.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Elevation](elevation.md) · [Emphasis](emphasis.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Scale](scale.md) · [Theme](../theme.md) · [Design tokens](./)

### Further reading

* Code & specs: [Understanding the scale (Radix Colors)](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
* Foundations: [Contrast (Minimum), Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum)

### Sources

1. "Every color in the default palette includes 11 steps, with 50 being the lightest, and 950 being the darkest:" - Colors, Tailwind CSS [https://tailwindcss.com/docs/colors](https://tailwindcss.com/docs/colors)
2. "There are 12 steps in each scale." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
3. "Each step was designed for at least one specific use case." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
4. "In other words, it's the purest step, the step mixed with the least amount of white or black." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
5. "Color ramp for light neutrals, and a separate color ramp for dark neutrals." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
6. "Use the custom color palette tool to generate a Radix Colors scale based just on a couple reference colors." - Custom palettes, Radix Colors [https://www.radix-ui.com/colors/docs/overview/custom-palettes](https://www.radix-ui.com/colors/docs/overview/custom-palettes)
7. "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1, except for the following:" and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1;" and "with at least 18 point or 14 point bold" and "Text or images of text that are part of an inactive user interface component, that are pure decoration," and "Text that is part of a logo or brand name has no contrast requirement." - Web Content Accessibility Guidelines (WCAG) 2.2, 1.4.3 Contrast (Minimum), Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#contrast-minimum](https://www.w3.org/TR/WCAG22/#contrast-minimum)
8. "Steps 11 and 12" and "which are designed for text" and "are guaranteed to Lc 60 and Lc 90 APCA contrast ratio on top of a step 2 background from the same scale." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
