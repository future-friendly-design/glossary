---
term: Option token
slug: option-token
aliases: [primitive token, primitive option, primitive, global token, base token, core token, foundation token, reference token]
keywords:
  - primitive token
  - primitive option
  - primitive
  - global token
  - base token
  - core token
  - foundation token
  - reference token
tags: [design-token]
level: foundational
depth: deep
summary: "When it comes to describing token structure (also known as token architecture), option tokens are the first tier, the options you have to choose from when working on a project."
related: [token-structure, decision-token, component-specific-token, alias-token, design-token]
child_of: token-structure
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

# Option token

## Definition

When it comes to describing token structure (also known as token architecture), option tokens are the first tier, the options you have to choose from when working on a project.

These tokens represent the primitive decisions in a [design system](../design-system.md). A [token structure](token-structure.md) is how the design decisions in a design system are organized and named, often in tiers, which are levels. The tiers that usually come after this one are [decision tokens](decision-token.md), which say how an option is meant to be used, and [component-specific tokens](component-specific-token.md), which are made for one part of the interface. Teams use different names for all three.

A [design token](../design-token.md) expresses a design decision in a common language that can be shared across disciplines, tools and technologies. A design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. The primitives live in this first tier. A primitive is a token with a hard-coded [value](token-value.md), which means the value is typed straight in, such as a colour code, and does not [reference](alias-token.md) another token. Primitive tokens capture the hard-coded values that the other design decisions in the system can inherit.

### Why it matters in design systems

There are more colours, sizes and [fonts](../../programming-terms/fonts/font.md) in the world than any product could use. Option tokens hold the values that are available in your [design system](../design-system.md), the set of related systems that manage a team's design decisions. Each option token is a name with a value, such as `blue-500` for one blue. You may also hear them called primitive tokens.

Without option tokens, people type values in by hand. One designer uses `#0066cc` for a blue, and another uses `#0067cd`. The two look the same, and nobody knows which one is right or why there are two. When everything starts from the same option tokens, there is one blue with one name, and one place where the actual value lives. If that blue has to change, you change it once.

An option token usually does not say where to use the value. `blue-500` could be a button, a link or nothing at all. It only says that this blue is available. Choosing what a value is for is a separate decision, and many design systems record it in another token, called a [decision token](decision-token.md). Keeping the two apart lets a team change its mind about where a colour goes without losing the colour.

### How teams do it

These published design systems all have a first tier that holds the values. They call it different things, and they differ on whether people should use it directly.

| Design system | Its name for the tier | An example | Who uses it |
| --- | --- | --- | --- |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | primitive, also called global | `blue-800`<sup>1</sup> | Typically other tokens, not people directly<sup>2</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens/) | constant | `color.purple.100`<sup>3</sup> | Not meant to be used directly<sup>4</sup> |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | base | `base-size-4`<sup>5</sup> | Generally other tokens, which reference it<sup>6</sup> |
| [Ant Design](https://ant.design/docs/react/customize-theme) | seed | `colorPrimary` | People do. You change it to make a theme, and matching colours are worked out from it<sup>7</sup> |

### Common mistake

Applying an option token straight to a design. It is easy to do, because the colour you want is right there. But `colors.light.gray.12` only says which grey it is. It does not say why you used it, so nobody can tell whether it was meant for body text or a border, and a [theme](../theme.md) has nothing to switch, because this token has the same value in every theme. A theme defines the styling decisions for a specific context, such as a [brand](brand.md), platform or user preference. Make the choice into a decision token first, then apply that.

### Future friendly approach to option tokens

**Keep a full set of options as your index, and put a short list in each project.** When you work on a project, these are the options you have to choose from.<sup>8</sup> They are not yet a choice about where anything goes. This tier can also have a second step, a [brand](brand.md)'s choice, which references a primitive. For example, `brand-identity.colors.light.neutral.12` references `colors.light.gray.12`.

If you have worked in design systems for any length of time, you probably have a secret file of all the colour palettes you have ever fallen in love with, and you like to hoard them. The option tier is where a full set like that can sit, so you keep an index of all the options you have to choose from. You could think of every blue there is, in the whole colour space, as a primitive. A numeric [scale](scale.md), such as blue from step 1 to step 12, is a shortlist of those. You narrow them down a little bit and call this [colour scale](colour-ramp.md) the primitives that you have to choose from.

Not everybody needs access to them. The primitives and the options are for the design system people, who need to know where the actual hard-coded values live.

[Token structure](token-structure.md) compares the three tiers to painting a room. In that story, option tokens are the wall of paint palettes at the store.

These come from Future Friendly UI, Sam Gordashko's design system.

| Option token           | Value     | What the name says                                |
| ---------------------- | --------- | ------------------------------------------------- |
| `colors.light.gray.12` | `#202020` | Colours, the light palette, grey, step 12         |
| `colors.dark.gray.12`  | `#eeeeee` | Colours, the dark palette, grey, step 12          |
| `spacing.dynamic.2`    | `0.5rem`  | [Spacing](spacing.md), the set that grows with text size, step 2 |

`#202020` is a hex code, a short way of writing a colour for screens. It is a very dark grey, and `#eeeeee` is a very light one. A `rem` is a unit based on the reader's base text size, so `0.5rem` is half of that size.

None of the three names says where to use the value. `colors.light.gray.12` could end up as text, as a border or nowhere at all.

To try this in your own system, start here.

* **Name the value's place, not its job.** In Future Friendly UI, a primitive name starts with the property, such as `colors` or `spacing`, and ends with a position on a simple scale. We use the plural for option names, as in `colors`, and the singular in the tiers below. The name usually does not spell out the exact value, so step 1 of a radius (how round a corner is) could be 4 pixels on one project and 0 on a very sharp-edged one.
* **Start narrow for each project.** Ask your developers what they are building with, because a code library may already bring its own primitives. Keep the full set as your index, and keep a shortlist in each project. A smaller list is easier to maintain.
* **Keep options out of the way in Figma.** A [Figma variable](../figma-variable.md) is Figma's way of storing a reusable value, and you can use one to apply an option token in a design. Give these variables their own [collection](../design-systems/variable-collection.md), which is a named group of variables, and set their [scope](../design-systems/scoping.md). Scoping limits which properties a variable can be applied to, so it stops showing up for the others.<sup>9</sup> Then other people don't need to see them as they're working. Just because you type blue into the search doesn't mean you want to see every blue when you're building a card.

***

### Also called

People use many names for this tier. You may see primitive token, base token, core token, foundation token or reference token.<sup>10</sup> Adobe's design system, [Spectrum](https://spectrum.adobe.com/page/design-tokens/), says primitive or global token.<sup>11</sup> Designers often call a single value like `blue-500` a primitive option.<sup>12</sup> Primitive on its own is the short form. A martinfowler.com article uses option token, a name it credits to Sam Gordashko.<sup>13</sup>

Watch out for reference token. Some people use it for this first tier, and so does [Material Design](https://github.com/material-components/material-web/blob/main/docs/theming/README.md), by Google.<sup>14</sup> The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group that writes a shared file format for tokens, uses "reference" and "alias" to mean the same thing.<sup>15</sup> So another team may hear "reference token" as a token that references another token, which is an [alias token](alias-token.md). When you hear the name, ask which one is meant.

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Colour ramp](colour-ramp.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Naming pattern](naming-pattern.md) · [Scale](scale.md) · [Scoping](../design-systems/scoping.md) · [Spacing](spacing.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Variable collection](../design-systems/variable-collection.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "blue-800 gray-100 corner-radius-75" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
2. "Because they communicate values with no intent, they are typically used indirectly through semantic tokens as an alias." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
3. "the constant design token name color.purple.100 references the #e1d8f9 hex code for the value." - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
4. "Constant design tokens are not intended to be used directly." - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
5. "Example base tokens base-size-4 base-color-green-5 brand-base-color-lime-5 base-fontWeight-semibold" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
6. "base tokens are the lowest level and are generally used as a reference for functional tokens (the next step above)." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
7. "we can change the theme color by changing colorPrimary, and the algorithm inside antd will automatically calculate and apply a series of corresponding colors according to the Seed Token" - Customize theme, Ant Design [https://ant.design/docs/react/customize-theme](https://ant.design/docs/react/customize-theme)
8. "When working on a project, these are the options I have to choose from." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
9. "if you scope a number variable to corner radius, the variable can only be applied to corner radius and won't appear as an option for any other supported properties." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
10. "Option tokens (also called primitive tokens, base tokens, core tokens, foundation tokens or reference tokens) define what styles can be used in the application." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided](https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided)
11. "Primitive (aka Global) tokens" - Design tokens, Spectrum, Adobe [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
12. "they match what designers typically call a \"primitive option\" in their design system, like a color named blue-500." - I spent a year loving to hate Tailwind, Sam Gordashko [https://samiamdesigns.substack.com/p/i-spent-a-year-loving-to-hate-tailwind](https://samiamdesigns.substack.com/p/i-spent-a-year-loving-to-hate-tailwind)
13. "we'll use the terms proposed by Samantha Gordashko: option tokens, decision tokens and component tokens." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html](https://martinfowler.com/articles/design-token-based-ui-architecture.html)
14. "Reference tokens hold concrete values, such as a hex color, pixel size, or font family name." - Theming, Material Web (Google) [https://github.com/material-components/material-web/blob/main/docs/theming/README.md](https://github.com/material-components/material-web/blob/main/docs/theming/README.md)
15. "This spec considers the terms \"alias\" and \"reference\" to be synonyms and uses them interchangeably." - Design Tokens Format Module 2025.10, Design Tokens Community Group, Aliases / references [https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references](https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references)
