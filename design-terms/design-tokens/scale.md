---
term: Scale
slug: scale
aliases:
  - token scale
  - palette
keywords:
  - token scale
  - palette
tags:
  - design-token
level: foundational
depth: deep
summary: "A scale represents a range of design decisions, organized and named to communicate a progressional relationship."
related:
  - scaling
  - design-token
  - option-token
  - decision-token
  - token-name
child_of: design-token
contrasts_with:
  - scaling
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Ordered scales, Design Tokens Color Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales
    type: code
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Scale

## Definition

A scale represents a range of design decisions, organized and named to communicate a progressional relationship.

A progressional relationship means there is an order you move through step by step, such as small to large or light to dark. Each step on a scale can be saved as a [design token](../design-token.md), a design decision written in a common language. Its [name](token-name.md) says its position on the scale, often in the last part.

### Why it matters in design systems

Every amount of space and every blue is possible. A scale narrows those endless choices down to a short list of steps in order, such as small, medium and large. People choose a step, and they don't have to invent a value.

Without a scale, one designer leaves 14 pixels between two cards, and another leaves 17. Neither is wrong, and the page still looks uneven. If they use the same scale, and it has a step of 12 pixels and a step of 16, both can choose 16, and the spaces match. With [spacing](spacing.md), the empty space between things, that is what gives a layout its visual rhythm, a regular, repeated pattern of space.

Because a scale has an order, people can say "one step bigger" and mean the same thing. That makes it easier for a [design system](../design-system.md), the set of related systems that manage a team's design decisions, to set some rules, such as "the space inside a card is one step smaller than the space around it".

### How teams do it

These published scales all put steps in order. The numbers in their names mean different things.

| Design system | What the scale is for | What a step's name tells you |
| --- | --- | --- |
| [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale) | Colour, in 12 steps<sup>1</sup> | Its job. Each step was made for at least one use,<sup>2</sup> such as step 1 for the background of an app<sup>3</sup> |
| [USWDS](https://designsystem.digital.gov/design-tokens/color/overview/), the U.S. government's design system | Colour | How light or dark it is, from 0 for white to 100 for black<sup>4</sup> |
| [Primer](https://primer.style/product/getting-started/foundations/color-usage/), by GitHub | Greys, one scale for light and one for dark | Its place in the order. The light scale starts with white, and the dark scale starts with black.<sup>5</sup> [Colour ramp](colour-ramp.md) shows what some of the steps are for |
| [Atlassian](https://atlassian.design/foundations/spacing) | Space | Its size, as a percentage of 8 pixels. `space.200` is 16 pixels<sup>6</sup> |

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a colour module that advises against numbering colours 1, 2, 3, so that there is room to add one in between.<sup>7</sup> That advice is a recommendation, and Radix Colors uses 1 to 12. Choose what your team can live with.

### Common mistake

Adding steps to a scale that are nearly the same. If one spacing step is 72 pixels and the next is 80, the difference is negligible, and people have to choose between two things they can barely tell apart.

### Future friendly approach to scales

**Start with a few steps, and keep the small ones close together.** You pick a few values that work together, with enough space between them that you can create some rules. In a user interface, you need tighter shifts between small numbers. As things get larger, you can take bigger steps between the spots on the scale.

In our approach, a [colour scale](colour-ramp.md) is a set of options, so it sits with the [option tokens](option-token.md). Each step is an option you can choose from.<sup>8</sup>

You can name the steps with numbers or with t-shirt sizes (`sm`, `md`, `lg`). Agree which way the numbers run, for example that `1` is always the smallest and it gets bigger from there, and keep it consistent. Headings run the other way: `H1` is bigger than `H2`. That makes sense if you have worked with web pages or text documents for ages. Other people may not know it, so tell them which way each scale runs.

[Decision tokens](decision-token.md) can use an [emphasis](emphasis.md) scale, words that say how much something stands out, such as `strong`, `standard` and `subtle`. In light and [dark mode](../design-systems/mode.md), the same decision token can reference a different step or a different scale, as part of a [theme](../theme.md).

These come from Future Friendly UI, Sam Gordashko's design system.

**A colour scale.** `colors.light.gray` holds grey for the light mode, in steps 1 to 12.

| Token name | Value |
| --- | --- |
| `colors.light.gray.1` | `#fcfcfc` |
| `colors.light.gray.2` | `#f9f9f9` |
| `colors.light.gray.3` | `#f0f0f0` |
| `colors.light.gray.4` | `#e8e8e8` |
| `colors.light.gray.5` | `#e0e0e0` |
| `colors.light.gray.6` | `#d9d9d9` |
| `colors.light.gray.7` | `#cecece` |
| `colors.light.gray.8` | `#bbbbbb` |
| `colors.light.gray.9` | `#8d8d8d` |
| `colors.light.gray.10` | `#838383` |
| `colors.light.gray.11` | `#646464` |
| `colors.light.gray.12` | `#202020` |

Step 1 is nearly white and step 12 is nearly black. These are hex codes, a short way of writing colours for screens. `colors.dark.gray` is a separate scale for dark mode.

**A spacing scale.** `dimension.space.dynamic` is mostly named with t-shirt sizes, short names like the ones on clothing, plus `half` and `none`. `dimension` means a size, `space` means spacing, and `dynamic` means it grows with the [text size](../typography/font-size.md) a reader has set. These are decision tokens, and each one except `none` [references](alias-token.md) a step of the option scale `spacing.dynamic`.

| Step | What it comes to (pixels at the usual 16px text size) |
| --- | --- |
| `3xl` | `2.5rem` (40px) |
| `2xl` | `2rem` (32px) |
| `xl` | `1.5rem` (24px) |
| `lg` | `1rem` (16px) |
| `md` | `0.75rem` (12px) |
| `sm` | `0.5rem` (8px) |
| `xs` | `0.25rem` (4px) |
| `half` | `0.125rem` (2px) |
| `none` | `0rem` (0px) |

The steps are close together at the small end, 2px or 4px apart, and 8px apart at the large end.

To try this in your own system, start here.

* **Start with few steps.** A short list is easier to choose from. If a design needs something in between, ask your team whether you can introduce a half step, and agree on how to name it.
* **Use a tool to work out the numbers.** There are tools that create [typography](../../terms/typography.md) scales and spacing scales from well-known number patterns, such as harmonic ones, which help to create visual rhythm.
* **Write down which way the scale runs.** Say which end is smallest or weakest, so nobody has to guess from the names. If `1` is the smallest in one place and the biggest in another, someone will pick the wrong end.

***

## References

**Parent:** [Design token](../design-token.md)

### Related terms and mentions

<details>

<summary>To build a scale: how many steps, and how far apart? (5)</summary>

* [Colour ramp](colour-ramp.md): a scale for one colour, in steps between light and dark. The step number can mean how light the colour is or what it is for, so check which before you use a scale from somebody else
* [Font size](../typography/font-size.md): the number that sets how large text is. Font sizes can have a scale of their own. Look at two steps side by side, because people have to see the difference
* [Option token](option-token.md): a value you can choose from. Each step of a scale can be one, so a long scale means a long list to look after
* [Spacing](spacing.md): the empty space between things and inside them. Small steps can be close together and large ones further apart, because 72 and 80 pixels look nearly the same
* [Typography](../../terms/typography.md): every choice about how text looks. A tool can work out a scale of font sizes from a number pattern, so you do not have to invent each size

</details>

<details>

<summary>To name the steps: what does the next person need to know? (4)</summary>

* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. Its document about colour recommends room between the numbers, so that a step can be added later
* [Emphasis](emphasis.md): how much something stands out. Teams can use a scale of words for it, such as `subtle`, `standard` and `strong`, where each word is stronger than the one before
* [Token flattening](token-flattening.md): joins the parts of a name into one for code. A half step called `1-5` can end up with the same name as step `15`
* [Token name](token-name.md): how people and code ask for a token. Its last part is often the step, so say if `1` is the smallest or the largest

</details>

<details>

<summary>To use the steps: which one, and when does it change? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token. A name such as `sm` can take its value from step 2, so the step can change and the name stay
* [Decision token](decision-token.md): named for how a value is meant to be used. It can use one step in light mode and another in dark mode, and keep its name
* [Design system](../design-system.md): when its spacing has a scale, the team can set rules such as "one step smaller inside a card than around it"
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as light and dark. A soft background on a light page can be far too bright on a dark one, so the same step may not work in both
* [Theme](../theme.md): the styling decisions for one context. A dark theme does not always need a separate scale, because it can use other steps of the one you have
* [x-height](../typography/x-height.md): the height of short lowercase letters. After a change of typeface, text on the same step can look smaller or larger, and it can happen that no step looks like the old size

</details>

<details>

<summary>To avoid a mix-up: which other word sounds the same? (1)</summary>

* [Scaling](../systems-thinking/scaling.md): doing more without the same amount of extra work. "To scale a design system" means this, and has nothing to do with steps in an order

</details>

<details>

<summary>Backlinks: 12 pages that link to Scale</summary>

**Design tokens (7):** [Colour ramp](colour-ramp.md) · [Decision token](decision-token.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Option token](option-token.md) · [Spacing](spacing.md) · [Token flattening](token-flattening.md)

**Typography (2):** [Font size](../typography/font-size.md) · [x-height](../typography/x-height.md)

**Design systems (1):** [Governance](../design-systems/governance.md)

**Systems thinking (1):** [Scaling](../systems-thinking/scaling.md)

**Font terms (1):** [Font weight](../../programming-terms/fonts/font-weight.md)

</details>

### Further learning

* Code & specs: [Ordered scales, Design Tokens Color Module 2025.10](https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "There are 12 steps in each scale." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
2. "Each step was designed for at least one specific use case." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
3. "Step Use Case 1 App background" - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
4. "USWDS uses a 100-point scale to communicate a color token’s grade, where 0 is pure white and 100 is pure black." - Color tokens, U.S. Web Design System [https://designsystem.digital.gov/design-tokens/color/overview/](https://designsystem.digital.gov/design-tokens/color/overview/)
5. "The light and dark scale directions are inverted, with the light scale starting with white and the dark scale starting with black." - Color usage, Primer (GitHub) [https://primer.style/product/getting-started/foundations/color-usage/](https://primer.style/product/getting-started/foundations/color-usage/)
6. "space.200 is 200% of the size of the base unit, therefore represents 16px." - Spacing, Atlassian Design System [https://atlassian.design/foundations/spacing](https://atlassian.design/foundations/spacing)
7. "We recommend not using sequential numbers (ex: 1, 2, 3, 4) for scalability in case future colors need to be added in between two existing colors." - Design Tokens Color Module 2025.10, Ordered scales (a recommendation) [https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales](https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales)
8. "Looking at color, each step in a color scale is an option I have to choose from:" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
