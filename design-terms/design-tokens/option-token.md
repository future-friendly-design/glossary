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
| `spacing.dynamic.2`    | `0.5rem`  | [Spacing](spacing.md), the set that grows with [text size](../typography/font-size.md), step 2 |

`#202020` is a hex code, a short way of writing a colour for screens. It is a very dark grey, and `#eeeeee` is a very light one. A `rem` is a unit based on the reader's base text size, so `0.5rem` is half of that size.

None of the three names says where to use the value. `colors.light.gray.12` could end up as text, as a border or nowhere at all.

To try this in your own system, start here.

* **Name the value's place, not its job.** In Future Friendly UI, a primitive name starts with the property, such as `colors` or `spacing`, and ends with a position on a simple scale. We use the plural for option names, as in `colors`, and the singular in the tiers below. The name usually does not spell out the exact value, so step 1 of a radius (how round a corner is) could be 4 pixels on one project and 0 on a very sharp-edged one.
* **Start narrow for each project.** Ask your developers what they are building with, because a code library may already bring its own primitives. Keep the full set as your index, and keep a shortlist in each project. A smaller list is easier to maintain.
* **Keep options out of the way in Figma.** A [Figma variable](../figma-variable.md) is Figma's way of storing a reusable value, and you can use one to apply an option token in a design. Give these variables their own [collection](../design-systems/variable-collection.md), which is a named group of variables, and set their [scope](../design-systems/scoping.md). Scoping limits which properties a variable can be applied to, so it stops showing up for the others.<sup>9</sup> Then other people don't need to see them as they're working. Just because you type blue into the search doesn't mean you want to see every blue when you're building a card.

***

## References

**Parent:** [Token structure](token-structure.md)

**Also called:**

* Primitive token, base token, core token, foundation token: names listed in [an article on martinfowler.com](https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided), which uses "option token" and credits the name to Sam Gordashko
* Global token: the other name in [Spectrum](https://spectrum.adobe.com/page/design-tokens/), Adobe's design system, which calls these tokens primitive too
* Reference token: the name in [Material Design](https://github.com/material-components/material-web/blob/main/docs/theming/README.md#reference), by Google. Other people use it for a token that references another one, which is an [alias token](alias-token.md), so ask which meaning they have in mind

### Related terms and mentions

<details>

<summary>To choose what goes in: how many options do you need? (8)</summary>

* [Brand](brand.md): one kind of theme. With several brands, this tier can have a second step for each brand's choices. Those can change with the brand, and the full set of colours behind them stays the same
* [Colour ramp](colour-ramp.md): one colour in steps. The code library your developers use may bring its own, so ask before you build another
* [Design system](../design-system.md): its team can keep a full set of options as an index, and give each project a short list
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. Most products use a few fonts, and the option tokens can say which ones are available
* [Font size](../typography/font-size.md): the number that sets how large text is. An option in `rem` grows with the text size that a reader has set, and one in pixels does not
* [Scale](scale.md): steps in an order, such as small to large. A short scale is easier to choose from and to look after than every possible value
* [Spacing](spacing.md): the empty space between things and inside them. Each amount can be an option, and its name can say its place on the scale and not its size
* [Token value](token-value.md): the answer a token holds. Option tokens are where most of the typed-in values are, so this is the place to change one

</details>

<details>

<summary>To use an option in a design: which token comes in between? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token. Through it, a new value for one option can reach every token that depends on that option
* [Component-specific token](component-specific-token.md): says where in a component a decision goes. It usually takes its value from a decision token, so the reason for the choice is not lost
* [Decision token](decision-token.md): named for how a value is meant to be used. It adds what the option leaves out: whether this grey is for text or for a border
* [Design token](../design-token.md): a design decision with a name. An option token is one too, and what it records is only that the value is available
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. The format has no tiers, so it does not mark a token as an option, and the names in your files can
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. A colour from the full set, such as `blue-500`, has one value in every theme, so a button that uses it directly stays that blue in light and dark

</details>

<details>

<summary>To set options up in Figma: who should see them? (3)</summary>

* [Figma variable](../figma-variable.md): Figma's own stored value. Every option that is saved as one shows up in the list designers choose from, until you hide or limit it
* [Scoping](../design-systems/scoping.md): limits which properties a variable shows up for. It can keep a blue made for text out of the list when somebody picks a background, but it is not a lock
* [Variable collection](../design-systems/variable-collection.md): a group of related variables. Options can have one of their own, apart from the variables people apply in designs

</details>

<details>

<summary>Backlinks: 16 pages that link to Option token</summary>

**Design tokens (14):** [Alias token](alias-token.md) · [Brand](brand.md) · [Colour ramp](colour-ramp.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design token](../design-token.md) · [Naming pattern](naming-pattern.md) · [Scale](scale.md) · [Spacing](spacing.md) · [Token description](token-description.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md)

**Design systems (2):** [Scoping](../design-systems/scoping.md) · [Variable collection](../design-systems/variable-collection.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "blue-800 gray-100 corner-radius-75" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
2. "Because they communicate values with no intent, they are typically used indirectly through semantic tokens as an alias." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
3. "the constant design token name color.purple.100 references the #e1d8f9 hex code for the value." - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
4. "Constant design tokens are not intended to be used directly." - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
5. "Example base tokens base-size-4 base-color-green-5 brand-base-color-lime-5 base-fontWeight-semibold" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
6. "base tokens are the lowest level and are generally used as a reference for functional tokens (the next step above)." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
7. "we can change the theme color by changing colorPrimary, and the algorithm inside antd will automatically calculate and apply a series of corresponding colors according to the Seed Token" - Customize theme, Ant Design [https://ant.design/docs/react/customize-theme](https://ant.design/docs/react/customize-theme)
8. "When working on a project, these are the options I have to choose from." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
9. "if you scope a number variable to corner radius, the variable can only be applied to corner radius and won't appear as an option for any other supported properties." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
