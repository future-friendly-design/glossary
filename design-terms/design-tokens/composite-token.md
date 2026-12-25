---
term: Composite token
slug: composite-token
aliases:
  - composite design token
  - composite design decision
tags:
  - design-token
level: foundational
depth: core
summary: "If a token is a design decision, a composite token is a composite design decision, meaning its value requires more than just one property."
related:
  - design-token
  - alias-token
  - token-group
  - token-type
child_of: design-token
contrasts_with:
  - token-group
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors:
  - sam-gordashko
further_reading:
  - title: "Composite types, Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/#x9-composite-types
    type: code
  - title: "The difference between variables and styles (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles
    type: design-tool
license: CC-BY-4.0
---

# Composite token

## Definition

If a token is a design decision, a composite token is a composite design decision, meaning its value requires more than just one property.

Composite means made of several parts. A composite token is a kind of [design token](../design-token.md), which is a design decision written in a common language that can be shared across disciplines, tools and technologies. It has one [name](token-name.md), and its [value](token-value.md) is made up of several named parts,<sup>1</sup> each one its own design decision, mapped together.

### Why it matters in design systems

Think of one text [style](../design-systems/style.md), the saved look of a piece of text such as a heading. In Figma it looks like one thing, but when you break it open, it has a lot of design decisions inside it. At the very least, a font family, a [font weight](../../programming-terms/fonts/font-weight.md), a font size, a [line height](../typography/line-height.md) and [letter spacing](../typography/letter-spacing.md) have to work in harmony in order to define a [font](../../programming-terms/fonts/font.md) style. That is why a [text style](../design-systems/text-style.md) is a composite. A composite token keeps those five decisions together under one name, so nobody has to recreate them by hand.

A colour is not a composite, for the most part. It is one little piece of a design decision, and it works on its own.

Shadows are composites too, because they have many decisions within them. A border is a composite because it includes what colour, what width and what style. Corner radius, meaning how round the corners are, is its own token. You can apply it without a border.

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, publishes a format for token files. It defines composite [types](token-type.md), or kinds of value, for border,<sup>2</sup> shadow,<sup>3</sup> gradient,<sup>4</sup> [typography](../../terms/typography.md) (text styles),<sup>5</sup> transition (how a change is animated)<sup>6</sup> and stroke style (solid, dashed and so on).<sup>7</sup> In this format, a typography token must hold all five of the parts named above.<sup>8</sup>

In Figma, a [variable](../figma-variable.md) holds a single value, and a style holds a combination of values.<sup>9</sup>

Where do you use composite tokens? Primitives, the values typed straight in as [option tokens](option-token.md), are usually defined on their own, such as a font family by itself. The shared [decision tokens](decision-token.md), and especially [component-specific tokens](component-specific-token.md), use composites.

### Example

This border comes from Future Friendly UI, Sam Gordashko's [design system](../design-system.md). It is the border of a text input at rest, when nobody is using it.

`form.input.rest.input-group.border`

`form` is the group of [components](../component.md), `input` is the component, `rest` is the [state](../design-systems/interaction-state.md), `input-group` is the box that holds the text and any icons, and `border` is the line around that box. Its type is `border`, and its value has three parts.

| Part | What the token holds | What it comes to |
| --- | --- | --- |
| `color` | `{mode-color.neutral.container.stroke-alpha-highlight}` | `#000000` at about 45% opacity, in the light [theme](../theme.md) |
| `width` | `{dimension.stroke-width.standard}` | `1px` |
| `style` | `solid`, typed straight in | a solid line |

Each part can [reference](alias-token.md) another token.<sup>10</sup> The curly braces mean "take the value of the token with this name". `color` is which colour the line is, a partly see-through black here. `width` is how thick the line is, one pixel. `style` is what kind of line it is.

So one token can gather decisions from several places. Change the standard stroke width once, and every border that references it follows.

### Also called

The format says composite token, or composite design token.<sup>11</sup> Composite design decision is another way to say it. In Figma, the closest thing you will work with is a style, such as a text style.

A composite token is not the same as a [token group](token-group.md). A composite token is one token with one value made of parts. A group is a container that holds separate tokens.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Component-specific token](component-specific-token.md) · [Component](../component.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Elevation](elevation.md) · [Figma variable](../figma-variable.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Font](../../programming-terms/fonts/font.md) · [Interaction state](../design-systems/interaction-state.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Option token](option-token.md) · [Style](../design-systems/style.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Typography](../../terms/typography.md) · [Design tokens](./)

### Further reading

* Code & specs: [Composite types, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
* Design tools: [The difference between variables and styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)

### Sources

1. "A design token whose value is made up of multiple, named child values." - Design Tokens Format Module 2025.10, 3.9 Composite (design) token [https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token)
2. "The $type property MUST be set to the string border." - Design Tokens Format Module 2025.10, 9.4 Border (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-4-border](https://www.designtokens.org/tr/2025.10/format/#x9-4-border)
3. "The $type property MUST be set to the string shadow." - Design Tokens Format Module 2025.10, 9.6 Shadow (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-6-shadow](https://www.designtokens.org/tr/2025.10/format/#x9-6-shadow)
4. "The $type property MUST be set to the string gradient." - Design Tokens Format Module 2025.10, 9.7 Gradient (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-7-gradient](https://www.designtokens.org/tr/2025.10/format/#x9-7-gradient)
5. "The $type property MUST be set to the string typography." - Design Tokens Format Module 2025.10, 9.8 Typography (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-8-typography](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
6. "The $type property MUST be set to the string transition." - Design Tokens Format Module 2025.10, 9.5 Transition (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-5-transition](https://www.designtokens.org/tr/2025.10/format/#x9-5-transition)
7. "The $type property MUST be set to the string strokeStyle." - Design Tokens Format Module 2025.10, 9.3 Stroke style (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-3-stroke-style](https://www.designtokens.org/tr/2025.10/format/#x9-3-stroke-style)
8. "The value MUST be an object with the following properties:" and, in the list that follows, "letterSpacing: The horizontal spacing between characters. The value of this property MUST be a valid dimension value or a reference to a dimension token. lineHeight: The vertical spacing between lines of typography." - Design Tokens Format Module 2025.10, 9.8 Typography (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-8-typography](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
9. "Variables can store single, raw values." and "Styles are built to hold a combination of values, where all values get expressed all at once." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
10. "Sub-values may be explicit values (e.g. color values) or references to other design tokens that have the sub-value's type" - Design Tokens Format Module 2025.10, 9. Composite types [https://www.designtokens.org/tr/2025.10/format/#x9-composite-types](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
11. "A design token whose type happens to be a composite type is sometimes also called a composite (design) token." - Design Tokens Format Module 2025.10, 9. Composite types [https://www.designtokens.org/tr/2025.10/format/#x9-composite-types](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
