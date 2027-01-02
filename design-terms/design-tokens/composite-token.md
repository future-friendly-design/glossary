---
term: Composite token
slug: composite-token
aliases:
  - composite design token
  - composite design decision
keywords:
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
updated: 2027-01-02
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

Think of the look of a heading. It seems like one decision, but when you break it open, it has a lot of design decisions inside it: which [font](../../programming-terms/fonts/font.md), how thick, how big, how much space between the lines and how much between the letters. A composite token keeps those decisions together under one name, such as `heading-large`. (This name is made up.) A [design token](../design-token.md) is a design decision written down with a name, and composite means made of several parts.

Without a composite token, somebody may have to put the five parts together by hand every time they make a heading. Miss one, and the heading is almost right, with the correct size and the wrong space between the lines. With a composite token, people choose one name and get all the parts, so every heading in the [design system](../design-system.md), the set of related systems that manage a team's design decisions, matches. When the team changes one part, such as the size, they change it in one place.

Not every decision needs this. A colour is not a composite, for the most part. It is one little piece of a design decision, and it works on its own. A shadow, a border and a text style are different, because their parts only make sense together.

### How teams do it

These design systems and tools all keep several values under one name. They use it for different things.

| Who | What it keeps together | An example |
| --- | --- | --- |
| [Primer](https://primer.style/product/primitives/typography/), by GitHub | For text: the weight, size, [line height](../typography/line-height.md) and font<sup>2</sup> | `--text-body-shorthand-large`<sup>3</sup> |
| [Telerik](https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/), by Progress | For text: all the settings for a heading | `$Header 1`<sup>4</sup> |
| [Fluent 2](https://fluent2.microsoft.design/design-tokens), by Microsoft | Shadows and text<sup>5</sup> | |
| [Penpot](https://help.penpot.app/user-guide/design-systems/design-tokens/), a design tool | Text,<sup>6</sup> and shadows<sup>7</sup> | |

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, publishes a format for token files. It defines composite [types](token-type.md), or kinds of value, for border,<sup>8</sup> shadow,<sup>9</sup> gradient,<sup>10</sup> [typography](../../terms/typography.md) (text styles),<sup>11</sup> transition (how a change is animated)<sup>12</sup> and stroke style (solid, dashed and so on).<sup>13</sup> In this format, a typography token must hold five parts: font family, [font weight](../../programming-terms/fonts/font-weight.md), [font size](../typography/font-size.md), [line height](../typography/line-height.md) and [letter spacing](../typography/letter-spacing.md).<sup>14</sup> A border holds a colour, a width and a style.<sup>15</sup> Corner radius, meaning how round the corners are, is not part of it.

In Figma, a [variable](../figma-variable.md) holds a single value, and a [style](../design-systems/style.md) holds a combination of values.<sup>16</sup>

### Future friendly approach to composite tokens

**Keep the primitives single, and put them together in your decisions.** Where do you use composite tokens? Primitives, the values typed straight in as [option tokens](option-token.md), are usually defined on their own, such as a font family by itself. The shared [decision tokens](decision-token.md), and especially [component-specific tokens](component-specific-token.md), can use composites.

Think of one text style, the saved look of a piece of text such as a heading. In Figma it looks like one thing. At the very least, a [font family](../../programming-terms/fonts/typeface.md), a font weight, a font size, a line height and letter spacing have to work in harmony in order to define a font style. That is why a [text style](../design-systems/text-style.md) is a composite.

Shadows are composites too, because they have many decisions within them. A border is a composite because it includes what colour, what width and what style. Corner radius is its own token. You can apply it without a border.

This border comes from Future Friendly UI, Sam Gordashko's design system. It is the border of a text input at rest, when nobody is using it.

`form.input.rest.input-group.border`

`form` is the group of [components](../component.md), `input` is the component, `rest` is the [state](../design-systems/interaction-state.md), `input-group` is the box that holds the text and any icons, and `border` is the line around that box. Its type is `border`, and its value has three parts.

| Part | What the token holds | What it comes to |
| --- | --- | --- |
| `color` | `{mode-color.neutral.container.stroke-alpha-highlight}` | `#000000` at about 45% opacity, in the light [theme](../theme.md) |
| `width` | `{dimension.stroke-width.standard}` | `1px` |
| `style` | `solid`, typed straight in | a solid line |

Each part can [reference](alias-token.md) another token.<sup>17</sup> The curly braces mean "take the value of the token with this name". `color` is which colour the line is, a partly see-through black here. `width` is how thick the line is, one pixel. `style` is what kind of line it is.

So one token can gather decisions from several places. Change the standard stroke width once, and every border that references it follows.

Try it with one heading from your own system. Write down every setting it has, and check whether each one is typed in or takes its value from another token.

***

## References

**Parent:** [Design token](../design-token.md)

**Also called:**

* Composite (design) token: the full name in the [shared format for token files](https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token)

### Related terms and mentions

<details>

<summary>To decide if you need one: do the values belong together? (5)</summary>

* [Elevation](elevation.md): how far something looks lifted off the page. Its shadow has a position, a blur, a spread and a colour, so it can be saved as one composite token
* [Token group](token-group.md): holds separate tokens together, like a folder. Another token can take its value from a composite token, and not from a group
* [Token name](token-name.md): how people and code ask for a token. One name brings all the parts, so nobody has to remember each setting
* [Token type](token-type.md): says what kind of value a token holds. The shared format has composite types for border, shadow, gradient, typography, transition and stroke style. How round the corners are is not part of a border
* [Token value](token-value.md): the answer a token holds. In a composite token, it has several named parts, and a part can be typed in or taken from another token

</details>

<details>

<summary>To save the look of text: which settings go in? (7)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes software uses to show text. A family name in the token does not say which font files your product has, so check those too
* [Font size](../typography/font-size.md): the number that sets how large text is. It is one of the five parts, and the line height is a multiple of it
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes are. A weight that is in the token and not in the font files can come out as another weight or an imitation
* [Letter spacing](../typography/letter-spacing.md): the space between the characters in a piece of text. The shared format allows only `px` or `rem` for it, so ask whether your tool can read a share of the font size, such as `0.02em`. The line height is a number with no unit
* [Line height](../typography/line-height.md): how much space each line takes up. It is one of the five parts, and it is easy to miss when the settings are put together by hand
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares, called a font family in code. It is one of the settings that have to work together in a text style
* [Typography](../../terms/typography.md): every choice about how text looks. In the shared format, it is the name of the composite type for text, with five required parts

</details>

<details>

<summary>To place it in your tokens: where do the parts get their values? (8)</summary>

* [Alias token](alias-token.md): takes its value from another token. A part of a composite token can do that too, so one new border width can reach every border that uses it
* [Component](../component.md): a part you reuse, such as a text input. When its border is one token, nobody has to add the colour, the width and the style one by one
* [Component-specific token](component-specific-token.md): says where in a component a decision goes. One token for the border of a text input can hold its colour, width and style
* [Decision token](decision-token.md): named for how a value is meant to be used. A shared decision, such as the style of a heading, can be a composite token
* [Design system](../design-system.md): when the team changes one part, such as the size of a heading, every heading that uses the token can follow
* [Interaction state](../design-systems/interaction-state.md): a temporary change, such as when a pointer is over something. A border can have a composite token for each state
* [Option token](option-token.md): a value you can choose from. These usually hold one value each, such as a font family by itself, and a composite token can put them together
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. A theme can change one part, such as the colour of a border, and leave the width and the style

</details>

<details>

<summary>To bring it into another tool: what can hold several values? (4)</summary>

* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. A tool can support that format and still not read every composite type, so test a shadow and a text style
* [Figma variable](../figma-variable.md): holds a single value at a time, so one variable cannot hold a whole text style or shadow
* [Style](../design-systems/style.md): holds a combination of values in Figma, so it is the closest thing there to a composite token. Figma has no style for borders
* [Text style](../design-systems/text-style.md): a Figma style for text. It can also save letter case and underlines, which are not among the five parts of a typography token

</details>

<details>

<summary>Backlinks: 12 pages that link to Composite token</summary>

**Design tokens (6):** [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Elevation](elevation.md) · [Token group](token-group.md) · [Token type](token-type.md) · [Token value](token-value.md)

**Typography (1):** [Line height](../typography/line-height.md)

**Design systems (3):** [Figma variable](../figma-variable.md) · [Style](../design-systems/style.md) · [Text style](../design-systems/text-style.md)

**Font terms (1):** [Font weight](../../programming-terms/fonts/font-weight.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Composite types, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
* Design tools: [The difference between variables and styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)

## Cited sources

1. "A design token whose value is made up of multiple, named child values." - Design Tokens Format Module 2025.10, 3.9 Composite (design) token [https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token)
2. "Use the font declaration to set all font properties at once ( font-weight , font-size , line-height , and font-family )." - Typography, Primer (GitHub) [https://primer.style/product/primitives/typography/](https://primer.style/product/primitives/typography/)
3. "--text-body-shorthand-large" - Typography, Primer (GitHub) [https://primer.style/product/primitives/typography/](https://primer.style/product/primitives/typography/)
4. "the $Header 1 design token can store the values for multiple properties that define specific typography." - Introduction to design tokens, Telerik and Kendo UI (Progress) [https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/](https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/)
5. "For more complex elements, like shadows and type, alias tokens condense many values into one easily digestible format." - Design tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/design-tokens](https://fluent2.microsoft.design/design-tokens)
6. "Typography tokens are composite entities that group several text properties into a single token definition." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
7. "Shadow tokens are composite entities that encapsulate the properties of one or more shadows into a single token definition." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
8. "The $type property MUST be set to the string border." - Design Tokens Format Module 2025.10, 9.4 Border (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-4-border](https://www.designtokens.org/tr/2025.10/format/#x9-4-border)
9. "The $type property MUST be set to the string shadow." - Design Tokens Format Module 2025.10, 9.6 Shadow (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-6-shadow](https://www.designtokens.org/tr/2025.10/format/#x9-6-shadow)
10. "The $type property MUST be set to the string gradient." - Design Tokens Format Module 2025.10, 9.7 Gradient (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-7-gradient](https://www.designtokens.org/tr/2025.10/format/#x9-7-gradient)
11. "The $type property MUST be set to the string typography." - Design Tokens Format Module 2025.10, 9.8 Typography (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-8-typography](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
12. "The $type property MUST be set to the string transition." - Design Tokens Format Module 2025.10, 9.5 Transition (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-5-transition](https://www.designtokens.org/tr/2025.10/format/#x9-5-transition)
13. "The $type property MUST be set to the string strokeStyle." - Design Tokens Format Module 2025.10, 9.3 Stroke style (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-3-stroke-style](https://www.designtokens.org/tr/2025.10/format/#x9-3-stroke-style)
14. "The value MUST be an object with the following properties:" and, in the list that follows, "letterSpacing: The horizontal spacing between characters. The value of this property MUST be a valid dimension value or a reference to a dimension token. lineHeight: The vertical spacing between lines of typography.", and for a dimension, "$value.unit may only be "px" or "rem"" ([8.2.1](https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation)) - Design Tokens Format Module 2025.10, 9.8 Typography (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-8-typography](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
15. "color : The color of the border." and "width : The width or thickness of the border." and "style : The border's style." - Design Tokens Format Module 2025.10, 9.4 Border (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-4-border](https://www.designtokens.org/tr/2025.10/format/#x9-4-border)
16. "Variables can store single, raw values." and "Styles are built to hold a combination of values, where all values get expressed all at once." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
17. "Sub-values may be explicit values (e.g. color values) or references to other design tokens that have the sub-value's type" - Design Tokens Format Module 2025.10, 9. Composite types [https://www.designtokens.org/tr/2025.10/format/#x9-composite-types](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
