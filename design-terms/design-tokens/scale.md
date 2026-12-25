---
term: Scale
slug: scale
aliases:
  - token scale
  - palette
tags:
  - design-token
level: foundational
depth: deep
summary: "A scale represents a range of design decisions, organized and named to communicate a progressional relationship."
related:
  - design-token
  - option-token
  - decision-token
  - token-name
child_of: design-token
status: voice-passed
version_added: 0.1
updated: 2026-12-24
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

A progressional relationship means there is an order you move through step by step, such as small to large or light to dark. Each step on a scale is a [design token](../design-token.md), a design decision written in a common language. Its [name](token-name.md) says its position on the scale, often in the last part.

### Why it matters in design systems

A scale narrows endless choices down to a shortlist. Every spacing value and every blue is possible, and you pick a few that work together, with enough space between them that you can create some rules. With [spacing](spacing.md), that is what gives a layout its visual rhythm, a regular, repeated pattern of space.

In a user interface, you need tighter shifts between small numbers. As things get larger, you can take bigger steps between the spots on the scale.

A [colour scale](colour-ramp.md) is a set of options, so it sits with the [option tokens](option-token.md). Each step is an option you can choose from.<sup>1</sup>

You can name the steps with numbers or with t-shirt sizes (`sm`, `md`, `lg`). Agree which way the numbers run, for example that `1` is always the smallest and it gets bigger from there, and keep it consistent. Headings run the other way: `H1` is bigger than `H2`. That makes sense if you have worked with web pages or text documents for ages. Other people may not know it, so tell them which way each scale runs.

[Decision tokens](decision-token.md) can use an [emphasis](emphasis.md) scale, words that say how much something stands out, such as `strong`, `standard` and `subtle`. In light and [dark mode](../design-systems/mode.md), the same decision token can reference a different step or a different scale, as part of a [theme](../theme.md).

### Examples

These come from Future Friendly UI, Sam Gordashko's [design system](../design-system.md).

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

**A spacing scale.** `dimension.space.dynamic` is mostly named with t-shirt sizes, short names like the ones on clothing, plus `half` and `none`. `dimension` means a size, `space` means spacing, and `dynamic` means it grows with the text size a reader has set. These are decision tokens, and each one except `none` [references](alias-token.md) a step of the option scale `spacing.dynamic`.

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

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a colour module that advises against numbering colours 1, 2, 3, so that there is room to add one in between.<sup>2</sup> Future Friendly UI uses 1 to 12, and so does [Radix Colors](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale), a published set of colour scales.<sup>3</sup> That advice is a recommendation, so choose what your team can live with.

### Also called

You may hear ramp, for colour,<sup>4</sup> or palette, which some people use for one scale and others for several scales together. The members of a scale are its steps.

"To scale" a design system is something else: it means to grow it.

### Common mistake

Adding steps to a scale that are nearly the same. If one spacing step is 72 pixels and the next is 80, the difference is negligible, and people have to choose between two things they can barely tell apart.

### In practice

* **Start with few steps.** A short list is easier to choose from. If a design needs something in between, ask your team whether you can introduce a half step, and agree on how to name it.
* **Use a tool to work out the numbers.** There are tools that create [typography](../../terms/typography.md) scales and spacing scales from well-known number patterns, such as harmonic ones, which help to create visual rhythm.
* **Write down which way the scale runs.** Say which end is smallest or weakest, so nobody has to guess from the names. If `1` is the smallest in one place and the biggest in another, someone will pick the wrong end.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Colour ramp](colour-ramp.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Emphasis](emphasis.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Governance](../design-systems/governance.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Spacing](spacing.md) · [Theme](../theme.md) · [Token flattening](token-flattening.md) · [Token name](token-name.md) · [Typography](../../terms/typography.md) · [Design tokens](./)

### Further reading

* Code & specs: [Ordered scales, Design Tokens Color Module 2025.10](https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Looking at color, each step in a color scale is an option I have to choose from:" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "We recommend not using sequential numbers (ex: 1, 2, 3, 4) for scalability in case future colors need to be added in between two existing colors." - Design Tokens Color Module 2025.10, Ordered scales (a recommendation) [https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales](https://www.designtokens.org/tr/2025.10/color/#x7-2-1-2-1-ordered-scales)
3. "There are 12 steps in each scale." - Understanding the scale, Radix Colors [https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale)
4. "Color ramp for light neutrals, and a separate color ramp for dark neutrals." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
