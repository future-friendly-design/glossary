---
term: Decision token
slug: decision-token
aliases: [semantic token, system token]
tags: [design-token]
level: foundational
depth: deep
summary: "When it comes to describing token structure (also known as token architecture), decision tokens are the middle tier, the decisions you make about how you intend things to work in your system once you start to narrow down your options."
related: [token-structure, option-token, component-specific-token, alias-token, design-token, theme]
child_of: token-structure
contrasts_with:
  - alias-token
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors: [sam-gordashko]
further_reading:
  - title: Design Tokens Format Module 2025.10 (Design Tokens Community Group)
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
  - title: A new approach to naming design tokens (Sam Gordashko)
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Decision token

## Definition

When it comes to describing token structure (also known as token architecture), decision tokens are the middle tier, the decisions you make about how you intend things to work in your system once you start to narrow down your options.

These tokens provide meaningful context about your intentions. They sit between [option tokens](option-token.md) and [component-specific tokens](component-specific-token.md) in a [token structure](token-structure.md), which is how the design decisions in a [design system](../design-system.md) are organized and named.

A [design token](../design-token.md) expresses a design decision in a common language that can be shared across disciplines, tools and technologies. A design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. A decision token usually [references](alias-token.md) another token for its [value](token-value.md), instead of holding a value of its own.

### Why it matters in design systems

A colour code such as `#202020` tells a computer which colour to show, but it tells a person nothing about where to use it. Once you start to narrow down your options and make some decisions about how you intend things to work in your system,<sup>1</sup> you have a smaller group of things, and each one gets a name that has some meaning to the intended use case. Decision tokens provide meaningful context about your intentions.<sup>2</sup>

This is the tier that gets shared with cross-functional team members, meaning the people in other roles who work with the design, such as product and marketing. These are the tokens most people use, so the names have to be friendly to the way those people work.

A decision token could be applied to anything. Anytime you need something that looks and feels like the [brand](brand.md), you can use it.

[Theming](../theme.md) happens here too. A theme defines the styling decisions for a specific context, such as a brand, platform or user preference. You keep one [token name](token-name.md), such as a strong information colour, and in light mode it references a dark blue while in dark mode it references a light blue. The name stays the same, but the value changes, and that is what lets the code switch themes.

[Token structure](token-structure.md) compares the three tiers to painting a room. In that story, decision tokens are the paint swatches you mark with a heart and a star.

### Examples

This one comes from Future Friendly UI, Sam Gordashko's design system.

`mode-color.neutral.on-theme.solid-standard-styling.container`

The name reads from left to right. `mode-color` is a colour that changes between light and [dark mode](../design-systems/mode.md). `neutral` is the grey family. `on-theme` means it is for use on the theme's usual background. `solid-standard-styling` is a filled style at standard strength. `container` is the box behind the content, such as the fill of a button.

| Theme | What its value references                  |
| ----- | ------------------------------------------ |
| Light | `{brand-identity.colors.light.neutral.12}` |
| Dark  | `{brand-identity.colors.dark.neutral.12}`  |

The curly brackets mean "take the value of the token with this name". The token it takes from is the brand's choice of neutral colour, which references a primitive. So the chain ends at the grey `#202020` in the light theme and `#eeeeee` in the dark theme. The name you apply never changes. [Token structure](token-structure.md) follows this chain one step at a time.

Decisions are not only about colour. In the same system, `dimension.space.dynamic.sm` is a small (`sm`) amount of space that grows with the reader's text size. It references `{spacing.dynamic.2}`.

### Also called

Other teams call these semantic tokens or system tokens.<sup>3</sup> Adobe's design system, [Spectrum](https://spectrum.adobe.com/page/design-tokens/), calls this tier semantic tokens.<sup>4</sup>

Take care with the word semantic. It means that a name has meaning, but the option names and the component-specific names are meaningful too, so decision token is the simpler name for this tier. Some people also call everything in the middle an alias. In this glossary [alias token](alias-token.md) is its own term, for any token that references another, in any tier.

Design decision is another phrase to watch. Every design token records a design decision, but a decision token is only the middle tier.

### Common mistake

Naming a decision token after its value. A token called something like `purple-button` is fine until the theme changes and that button turns green. Then the name is wrong, and someone has to rename it and update every place that used it. Name the intended use instead, so the name stays technically accurate when the design decision changes.

The other version of this is a name that only makes sense to the person who wrote it. If a teammate can't guess what a token is for, they will pick a different one.

### In practice

* **Keep the list small.** Give designers a small range of things they can use. A short list of clear choices is easier to pick from than every colour in the system.
* **Make your modes switch here.** Light mode can take step 500 of a [scale](scale.md) while dark mode takes step 300, under the same token name, so nothing that uses the token has to change.
* **Ask the people who will use the names.** Work with cross-functional team members to figure out what to call these things in the middle, so it makes sense to everyone else.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Alias token](alias-token.md) · [Brand](brand.md) · [Breaking change](../breaking-change.md) · [Breakpoint](breakpoint.md) · [Colour ramp](colour-ramp.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Elevation](elevation.md) · [Emphasis](emphasis.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Scale](scale.md) · [Spacing](spacing.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [White-label](white-label.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Once I start to narrow down my options and make some decisions about how I intend things to work in my system." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "These tokens provide meaningful context about my intentions." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "Decision tokens (also called semantic tokens or system tokens) specify how those style options should be applied contextually across the UI." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#DecisionTokensDefiningHowStylesAreApplied](https://martinfowler.com/articles/design-token-based-ui-architecture.html#DecisionTokensDefiningHowStylesAreApplied)
4. "Semantic tokens define how design decisions are used throughout the system." - Design tokens, Spectrum, Adobe [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
