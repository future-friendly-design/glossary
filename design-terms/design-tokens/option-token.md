---
term: Option token
slug: option-token
aliases: [primitive token, primitive option, primitive, global token, base token, core token, foundation token, reference token]
tags: [design-token]
level: foundational
depth: deep
summary: "When it comes to describing token structure (also known as token architecture), option tokens are the first tier, the options you have to choose from when working on a project."
related: [token-structure, decision-token, component-specific-token, alias-token, design-token]
child_of: token-structure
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

# Option token

## Definition

When it comes to describing token structure (also known as token architecture), option tokens are the first tier, the options you have to choose from when working on a project.

These tokens represent the primitive decisions in a [design system](../design-system.md). [Decision tokens](decision-token.md) and [component-specific tokens](component-specific-token.md) are the other two tiers of a [token structure](token-structure.md), which is how the design decisions in a design system are organized and named.

A [design token](../design-token.md) expresses a design decision in a common language that can be shared across disciplines, tools and technologies. A design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. The primitives live in this first tier. A primitive is a token with a hard-coded [value](token-value.md), which means the value is typed straight in, such as a colour code, and does not [reference](alias-token.md) another token. Primitive tokens capture the hard-coded values that all the other design decisions in the system will inherit.

### Why it matters in design systems

There are more colours, sizes and [fonts](../../programming-terms/fonts/font.md) in the world than any product could use. You could think of every blue there is, in the whole colour space, as a primitive. A numeric [scale](scale.md), such as blue from step 1 to step 12, is a shortlist of those. You narrow them down a little bit and call this [colour scale](colour-ramp.md) the primitives that you have to choose from.

When you work on a project, these are the options you have to choose from.<sup>1</sup> They are not yet a choice about where anything goes. An option token does not describe an intended use. It only says that this value is available. Choosing what a value is for happens in the next tier.

If you have worked in design systems for any length of time, you probably have a secret file of all the colour palettes you have ever fallen in love with, and you like to hoard them. The option tier is where a full set like that can sit, so you keep an index of all the options you have to choose from. Not everybody needs access to them. The primitives and the options are for the design system people, who need to know where the actual hard-coded values live.

[Token structure](token-structure.md) compares the three tiers to painting a room. In that story, option tokens are the wall of paint palettes at the store.

### Examples

These come from Future Friendly UI, Sam Gordashko's design system.

| Option token           | Value     | What the name says                                |
| ---------------------- | --------- | ------------------------------------------------- |
| `colors.light.gray.12` | `#202020` | Colours, the light palette, grey, step 12         |
| `colors.dark.gray.12`  | `#eeeeee` | Colours, the dark palette, grey, step 12          |
| `spacing.dynamic.2`    | `0.5rem`  | [Spacing](spacing.md), the set that grows with text size, step 2 |

`#202020` is a hex code, a short way of writing a colour for screens. It is a very dark grey, and `#eeeeee` is a very light one. A `rem` is a unit based on the reader's base text size, so `0.5rem` is half of that size.

None of the three names says where to use the value. `colors.light.gray.12` could end up as text, as a border or nowhere at all.

### Also called

People use many names for this tier. You may see primitive token, base token, core token, foundation token or reference token.<sup>2</sup> Adobe's design system, [Spectrum](https://spectrum.adobe.com/page/design-tokens/), says primitive or global token.<sup>3</sup> Designers often call a single value like `blue-500` a primitive option.<sup>4</sup> Primitive on its own is the short form. A martinfowler.com article uses option token, a name it credits to Sam Gordashko.<sup>5</sup>

Watch out for reference token. Some people use it for this first tier. The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group that writes a shared file format for tokens, uses "reference" and "alias" to mean the same thing.<sup>6</sup> So another team may hear "reference token" as a token that references another token, which is an [alias token](alias-token.md). When you hear the name, ask which one is meant.

### Common mistake

Applying an option token straight to a design. It is easy to do, because the colour you want is right there. But `colors.light.gray.12` only says which grey it is. It does not say why you used it, so nobody can tell whether it was meant for body text or a border, and a [theme](../theme.md) has nothing to switch, because this token has the same value in every theme. A theme defines the styling decisions for a specific context, such as a [brand](brand.md), platform or user preference. Make the choice into a decision token first, then apply that.

### In practice

* **Name the value's place, not its job.** A primitive name starts with the property, such as `colors` or `spacing`, and ends with a position on a simple scale. Use the plural for option names, as in `colors`, and the singular in the tiers below. The name usually does not spell out the exact value, so step 1 of a radius (how round a corner is) could be 4 pixels on one project and 0 on a very sharp-edged one.
* **Start narrow for each project.** Ask your developers what they are building with, because a code library may already bring its own primitives. Keep the full set as your index, and keep a shortlist in each project. A smaller list is easier to maintain.
* **Keep options out of the way in Figma.** A [Figma variable](../figma-variable.md) is Figma's way of storing a reusable value, and you can use one to apply an option token in a design. Give these variables their own [collection](../design-systems/variable-collection.md), which is a named group of variables, and set their [scope](../design-systems/scoping.md). Scoping limits which properties a variable can be applied to, so it stops showing up for the others.<sup>7</sup> Then other people don't need to see them as they're working. Just because you type blue into the search doesn't mean you want to see every blue when you're building a card.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Colour ramp](colour-ramp.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Naming pattern](naming-pattern.md) · [Scale](scale.md) · [Scoping](../design-systems/scoping.md) · [Spacing](spacing.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Variable collection](../design-systems/variable-collection.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "When working on a project, these are the options I have to choose from." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "Option tokens (also called primitive tokens, base tokens, core tokens, foundation tokens or reference tokens) define what styles can be used in the application." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided](https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided)
3. "Primitive (aka Global) tokens" - Design tokens, Spectrum, Adobe [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
4. "they match what designers typically call a \"primitive option\" in their design system, like a color named blue-500." - I spent a year loving to hate Tailwind, Sam Gordashko [https://samiamdesigns.substack.com/p/i-spent-a-year-loving-to-hate-tailwind](https://samiamdesigns.substack.com/p/i-spent-a-year-loving-to-hate-tailwind)
5. "we'll use the terms proposed by Samantha Gordashko: option tokens, decision tokens and component tokens." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html](https://martinfowler.com/articles/design-token-based-ui-architecture.html)
6. "This spec considers the terms \"alias\" and \"reference\" to be synonyms and uses them interchangeably." - Design Tokens Format Module 2025.10, Design Tokens Community Group, Aliases / references [https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references](https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references)
7. "if you scope a number variable to corner radius, the variable can only be applied to corner radius and won't appear as an option for any other supported properties." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
