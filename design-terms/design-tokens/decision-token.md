---
term: Decision token
slug: decision-token
aliases: [semantic token, system token]
keywords:
  - semantic token
  - system token
tags: [design-token]
level: foundational
depth: deep
summary: "When it comes to describing token structure (also known as token architecture), decision tokens are the middle tier, the decisions you make about how you intend things to work in your system once you start to narrow down your options."
related: [token-structure, option-token, component-specific-token, alias-token, design-token, theme]
child_of: token-structure
contrasts_with:
  - alias-token
status: voice-passed
updated: 2027-01-02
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

These tokens provide meaningful context about your intentions. In a [token structure](token-structure.md), which is how the design decisions in a [design system](../design-system.md) are organized and named, they come after [option tokens](option-token.md), the values you have to choose from. Some teams add a tier after them, called [component-specific tokens](component-specific-token.md). In a structure with only two tiers, decision tokens are the second one.

A [design token](../design-token.md) expresses a design decision in a common language that can be shared across disciplines, tools and technologies. A design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. A decision token usually [references](alias-token.md) another token for its [value](token-value.md), instead of holding a value of its own.

### Why it matters in design systems

A colour code such as `#202020` tells a computer which colour to show, but it tells a person nothing about where to use it. A decision token does. It is a [design token](../design-token.md), a design decision written down with a name, and its name says how you intend a value to be used. For example, `text-subtle` could be the name for the grey you use for less important text. (This name is made up.)

Without decision tokens, a [design system](../design-system.md), the set of related systems that manage a team's design decisions, gives people a list of greys and leaves each person to choose. Two designers pick two different greys for the same kind of text. Later, nobody can tell which greys were chosen on purpose. With decision tokens, the team decides once, and everyone can find that decision by its name.

Decision tokens also let a design change without anyone rebuilding it. In light mode, `text-subtle` takes its value from a dark grey, and in dark mode it takes its value from a light grey. The name stays the same, but the value changes, and that is what lets the code switch [themes](../theme.md). A theme defines the styling decisions for a specific context, such as a [brand](brand.md), platform or user preference.

### How teams do it

These published design systems all have a tier like this one. They give it different names, and they name the tokens in it in different ways.

| Design system | Its name for the tier | An example | What the example's name tells you |
| --- | --- | --- | --- |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | functional | `borderColor-default`<sup>1</sup> | It is for a border, and it is the usual one |
| [Carbon](https://carbondesignsystem.com/elements/color/tokens/), by IBM | core, for its colours | `$layer-01` | The part of the interface it is for. Carbon groups these tokens that way<sup>2</sup> |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | semantic | `negative-content-color-default`<sup>3</sup> | Its meaning, and what it colours |
| [Fluent 2](https://fluent2.microsoft.design/design-tokens), by Microsoft | alias<sup>4</sup> | `colorNeutralBackground1`<sup>5</sup> | It is a neutral background colour, and the first in a set |

Spectrum says these tokens are the main way people use its design tokens.<sup>6</sup>

### Common mistake

Naming a decision token after its value. A token called something like `purple-button` is fine until the theme changes and that button turns green. Then the name is wrong, and someone has to rename it and update every place that used it. Name the intended use instead, so the name stays technically accurate when the design decision changes.

The other version of this is a name that only makes sense to the person who wrote it. If a teammate can't guess what a token is for, they will pick a different one.

### Future friendly approach to decision tokens

**Name what you intend, and keep the list small enough to share.** Once you start to narrow down your options and make some decisions about how you intend things to work in your system,<sup>7</sup> you have a smaller group of things, and each one gets a name that has some meaning to the intended use case. Decision tokens provide meaningful context about your intentions.<sup>8</sup>

This is the tier that gets shared with cross-functional team members, meaning the people in other roles who work with the design, such as product and marketing. These are the tokens most people use, so the names have to be friendly to the way those people work.

In our approach, a decision token could be applied to anything. Anytime you need something that looks and feels like the brand, you can use it. Some teams, such as Carbon, tie each one to a part of the interface.

[Theming](../theme.md) happens here too. You keep one [token name](token-name.md), such as a strong information colour, and in light mode it references a dark blue while in dark mode it references a light blue.

[Token structure](token-structure.md) compares the three tiers to painting a room. In that story, decision tokens are the paint swatches you mark with a heart and a star.

This one comes from Future Friendly UI, Sam Gordashko's design system.

`mode-color.neutral.on-theme.solid-standard-styling.container`

The name reads from left to right. `mode-color` is a colour that changes between light and [dark mode](../design-systems/mode.md). `neutral` is the grey family. `on-theme` means it is for use on the theme's usual background. `solid-standard-styling` is a filled style at standard strength. `container` is the box behind the content, such as the fill of a button.

| Theme | What its value references                  |
| ----- | ------------------------------------------ |
| Light | `{brand-identity.colors.light.neutral.12}` |
| Dark  | `{brand-identity.colors.dark.neutral.12}`  |

The curly brackets mean "take the value of the token with this name". The token it takes from is the brand's choice of neutral colour, which references a primitive. So the chain ends at the grey `#202020` in the light theme and `#eeeeee` in the dark theme. The name you apply never changes. [Token structure](token-structure.md) follows this chain one step at a time.

Decisions are not only about colour. In the same system, `dimension.space.dynamic.sm` is a small (`sm`) amount of space that grows with the reader's [text size](../typography/font-size.md). It references `{spacing.dynamic.2}`.

To try this in your own system, start here.

* **Keep the list small.** Give designers a small range of things they can use. A short list of clear choices is easier to pick from than every colour in the system.
* **Make your modes switch here.** Under one token name, light mode and dark mode can each reference their own [colour ramp](colour-ramp.md) at the same step, or two different steps of one [scale](scale.md), such as 500 and 300. Either way, nothing that uses the token has to change.
* **Ask the people who will use the names.** Work with cross-functional team members to figure out what to call these things in the middle, so it makes sense to everyone else.

***

## References

**Parent:** [Token structure](token-structure.md)

**Also called:**

* Semantic token: the name in [Spectrum](https://spectrum.adobe.com/page/design-tokens/), Adobe's design system. Names in the other tiers have meaning too, so this glossary uses "decision token"
* System token: listed in [an article on martinfowler.com](https://martinfowler.com/articles/design-token-based-ui-architecture.html#DecisionTokensDefiningHowStylesAreApplied), and used by [Material Design](https://github.com/material-components/material-web/blob/main/docs/theming/README.md), by Google
* Functional token: the name in [Primer](https://primer.style/product/primitives/token-names/), GitHub's design system

### Related terms and mentions

<details>

<summary>To make a decision: which option does it take, and what is it for? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token. Most decision tokens do, and so do tokens in other tiers, so the two names do not mean the same
* [Colour ramp](colour-ramp.md): one colour in steps. When light and dark each have a ramp, a decision token can reference the same step in both
* [Font size](../typography/font-size.md): the number that sets how large text is. A decision can be saved in `rem`, and then it grows with the text size that a reader has set
* [Option token](option-token.md): a value you can choose from. It says which grey this is, and the decision token says what the grey is for
* [Scale](scale.md): steps in an order. A decision token can reference step 500 in light mode and step 300 in dark mode, and keep its name
* [Token value](token-value.md): the answer a token holds. In a decision token it is usually the name of another token, and not a colour code

</details>

<details>

<summary>To name it: will people understand the name, and will it stay true? (3)</summary>

* [Design system](../design-system.md): its team can share these tokens with people in other jobs, such as product and marketing, so the names have to fit the way those people work
* [Design token](../design-token.md): a design decision with a name. A name for the intended use can stay true when the button turns green, and `purple-button` cannot
* [Token name](token-name.md): how people and code ask for a token. A name that only its writer understands sends other people to a different token, so ask the people who will use it, such as marketing

</details>

<details>

<summary>To switch the look: what changes, and what keeps its name? (5)</summary>

* [Brand](brand.md): one kind of theme. When a team changes the brand's colour, the decision token can take the new colour and keep its name
* [Component-specific token](component-specific-token.md): says where in a component a decision goes. When a decision token takes another value, the button's own token can follow and keep its name
* [Elevation](elevation.md): how far something looks lifted off the page. A level called `low` or `high` is a decision, and it still fits after the shadow is drawn again
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as light and dark. If text is easy to read in one and not in the other, the decision token can take another step of the scale there
* [Theme](../theme.md): the styling decisions for one context, such as a brand or dark mode. The theme gives the decision token another value, and a button that uses the token still asks for the same name

</details>

<details>

<summary>Backlinks: 22 pages that link to Decision token</summary>

**Design tokens (18):** [Alias token](alias-token.md) · [Brand](brand.md) · [Breakpoint](breakpoint.md) · [Colour ramp](colour-ramp.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design token](../design-token.md) · [Elevation](elevation.md) · [Emphasis](emphasis.md) · [Option token](option-token.md) · [Scale](scale.md) · [Spacing](spacing.md) · [Token description](token-description.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [White-label](white-label.md)

**Design systems (4):** [Accessibility](../design-systems/accessibility.md) · [Breaking change](../breaking-change.md) · [Component](../component.md) · [Theme](../theme.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "Functional tokens represent global UI patterns. Example functional tokens bgColor-inset borderColor-default" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "Core tokens are global colors that are used across components. They are named and grouped by the common UI element that they are applied to." - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
3. "Examples: accent-background-color-default negative-content-color-default container-padding-medium group-gap-small" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
4. "Alias tokens are Fluent’s second token layer and add semantic meaning to the stored values." - Design tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/design-tokens](https://fluent2.microsoft.design/design-tokens)
5. "colorNeutralBackground1 Copy alias name Rest white grey[16]" - Color tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/color-tokens](https://fluent2.microsoft.design/color-tokens)
6. "Semantic tokens are the primary way consumers interact with Spectrum design tokens." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
7. "Once I start to narrow down my options and make some decisions about how I intend things to work in my system." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
8. "These tokens provide meaningful context about my intentions." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
