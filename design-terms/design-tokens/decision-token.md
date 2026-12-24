---
term: Decision token
slug: decision-token
aliases: [semantic token, system token]
tags: [design-token]
level: foundational
depth: deep
summary: "A decision token is a design token for a decision that has been made, with a name that has meaning for its intended use case."
related: [token-structure, option-token, component-specific-token, alias-token, design-token, theme]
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

A decision token is a design token for a decision that has been made, with a name that has meaning for its intended use case.

Decision tokens are the middle of the three tiers in a [token structure](token-structure.md), which is how the design decisions in a [design system](../design-system.md) are organized and named. [Option tokens](option-token.md) and [component-specific tokens](component-specific-token.md) are the other two.

A [design token](../design-token.md) is a design decision saved with a name and a value, so that people and software can share it. A design system is the shared set of styles, parts and guidance that a team builds its products from. A use case is the job something is for, such as the text on a page. A decision token usually [references](alias-token.md) another token for its value, instead of holding a value of its own.

### Why it matters in design systems

A colour code such as `#202020` tells a computer which colour to show, but it tells a person nothing about where to use it. Once I start to narrow down my options and make some decisions about how I intend things to work in my system,<sup>1</sup> I have a smaller group of things, and each one gets a name that has some meaning to the intended use case. These tokens provide meaningful context about my intentions.<sup>2</sup>

This is the tier that gets shared with cross-functional team members, meaning the people in other roles who work with the design, such as product and marketing. Those are the things that most people use. So the names have to be friendly to the way those people work.

A decision token could be applied to anything. Anytime you need something that looks and feels like the brand, you can use it.

This is also where [theming](../theme.md) happens. A theme is a set of styling decisions that changes under certain conditions, such as light and dark mode, or one brand and another. You keep one [token name](token-name.md), such as a strong information colour, and in one brand it references a blue while in another brand it references a green. The name stays the same, but the value changes, and that is what enables theme switching under the hood.

In the paint store story on [Token structure](token-structure.md), decision tokens are the paint swatches you mark with a heart and a star.

### Examples

This one comes from Future Friendly UI, Sam Gordashko's design system.

`mode-color.neutral.on-theme.solid-standard-styling.container`

The name reads from left to right. `mode-color` is a colour that changes between light and dark mode. `neutral` is the gray family. `on-theme` means it is for use on the theme's usual background. `solid-standard-styling` is a filled style at standard strength. `container` is the box behind the content, such as the fill of a button.

| Theme | What its value references                  |
| ----- | ------------------------------------------ |
| Light | `{brand-identity.colors.light.neutral.12}` |
| Dark  | `{brand-identity.colors.dark.neutral.12}`  |

The curly brackets mean "take the value of the token with this name". The token it takes from is the brand's choice of neutral colour. In this system a brand's choice sits between the primitive (an option token with a typed-in value) and the decision, which is one way the three tiers are a simplification. In the light theme, the chain ends at the gray `#202020`. In the dark theme, it ends at `#eeeeee`. The name you apply never changes.

Decisions are not only about colour. In the same system, `dimension.space.dynamic.sm` is a small (`sm`) amount of space that grows with the reader's text size. It references `{spacing.dynamic.2}`.

### Also called

Other teams call these semantic tokens or system tokens.<sup>3</sup> Adobe's design system, Spectrum, calls this tier semantic tokens.<sup>4</sup>

Sam doesn't love the word semantic for this tier. Semantic means that a name has meaning, but the option names and the component-specific names are meaningful too. Some people also call everything in the middle an alias. An alias is just another name for another name, and component-specific tokens are aliasing other tokens as well. So [alias token](alias-token.md) is its own term in this glossary, for any token that references another, in any tier.

Design decision is another phrase to watch. Every design token records a design decision, but a decision token is only the middle tier. You can name your tiers differently, as long as everyone agrees, knows what everything is called and knows how to find it.

### Common mistake

Naming a decision token after its value. A token called something like `purple-button` is fine until the theme changes and that button turns green. Then the name is wrong, and someone has to rename it and update every place that used it. Name the intended use instead, so the name stays technically accurate when the design decision changes.

The other version of this is a name that only makes sense to the person who wrote it. If a teammate can't guess what a token is for, they will pick a different one.

### In practice

* **Keep the list small.** Give designers a little tiny range of things they can use. A short list of clear choices is easier to pick from than every colour in the system.
* **Make your themes switch here.** Keep the same token names in every theme and change only what they reference. Light mode can take step 500 of a scale while dark mode takes step 300, and nothing that uses the token has to change.
* **Ask the people who will use the names.** Work with cross-functional team members to figure out what to call these things in the middle, so it makes sense to everyone else.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Component-specific token](component-specific-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Option token](option-token.md) · [Theme](../theme.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Once I start to narrow down my options and make some decisions about how I intend things to work in my system." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "These tokens provide meaningful context about my intentions." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "Decision tokens (also called semantic tokens or system tokens) specify how those style options should be applied contextually across the UI." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#DecisionTokensDefiningHowStylesAreApplied](https://martinfowler.com/articles/design-token-based-ui-architecture.html#DecisionTokensDefiningHowStylesAreApplied)
4. "Semantic tokens define how design decisions are used throughout the system." - Design tokens, Spectrum, Adobe [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
