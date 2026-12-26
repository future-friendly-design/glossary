---
term: Token value
slug: token-value
aliases:
  - design token value
  - raw value
  - hard-coded value
  - "$value"
keywords:
  - design token value
  - raw value
  - hard-coded value
  - $value
tags:
  - design-token
level: foundational
depth: core
summary: "The token value is the part of a design token that tells us what was actually decided."
related:
  - design-token
  - token-name
  - token-type
  - token-description
  - alias-token
child_of: design-token
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
license: CC-BY-4.0
---

# Token value

## Definition

The token value is the part of a design token that tells us what was actually decided.

A [design token](../design-token.md) has four main parts, and the [name](token-name.md), the [type](token-type.md) and the [description](token-description.md) make up the other three. The name says which decision you are looking at, and the value holds the answer, such as which colour or how much space.

A value can be hard-coded, which means the thing itself is typed straight in, such as a hex code (a short code for a colour) like `#202020`. It can also be a reference, which is the name of another token, and means "take that token's value". A token whose value is a reference is an [alias token](alias-token.md).

### Why it matters in design systems

Ask two people for "the brand green" and you may get two different greens. A token value settles it. It is the part of a [design token](../design-token.md) that holds the exact answer. A design token is a design decision with a name, such as `brand-green`, and its token value is the green itself, such as `#1a7f37`. (This name and colour are made up.) Without a token value, a name is only a promise. Everyone agrees to use the brand green, and each person still has to guess which one it is.

The name and the token value are kept apart on purpose. The design and the code ask for `brand-green` by name. If the team picks a new green, they change the token value in one place, and everything that asks for the name gets the new colour. Nobody has to find each copy of the old one. The same idea is what makes [themes](../theme.md) work, the sets of styling decisions for a [brand](brand.md) or for [dark mode](../design-systems/mode.md): the name stays, and the value is different in each. The page about [decision tokens](decision-token.md) has an example.

### How teams do it

These published [design systems](../design-system.md) put different things in a token value.

| Design system | What a value can be |
| --- | --- |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | A final value, such as a colour, or a reference to another token<sup>1</sup> |
| [Material Web](https://github.com/material-components/material-web/blob/main/docs/theming/README.md), by Google | For a component's token, either a shared token or a value typed straight in<sup>2</sup> |
| [Ant Design](https://ant.design/docs/react/customize-theme) | Some are worked out for you. You choose one main colour, and a calculation makes the matching ones<sup>3</sup> |
| [Telerik](https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/), by Progress | A hard-coded value,<sup>4</sup> or a set of values that stay together, such as all the settings for a heading<sup>5</sup> |

A set of values that stay together is called a [composite token](composite-token.md).

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a format for writing tokens in JSON files, which are text files that software can read. In that format, the value is written under `$value`, and anything with a `$value` is a token.<sup>6</sup> As a requirement, the value must follow the writing rules for the token's type.<sup>7</sup> So each type has its own specific way of describing the decision that the token is capturing.

### Future friendly approach to token values

**Change the value and keep the name.** When you do, nothing that asks for the name has to change. So we don't count it as a [breaking change](../breaking-change.md), an update to a design system that requires an engineer to manually update the code. Your team may decide that a big change to a value counts as one too.

References allow you to follow the chain, or the flow of information, through your design system. The flow runs from the [option tokens](option-token.md), which are all the options you have to choose from, to the decisions you've made, where you give them a new name, sometimes called an alias. At the top level of our [token structure](token-structure.md), the way tokens are organized and named, you are going to see raw, hard-coded values. Lower down, you will mostly see references.

These tokens come from Future Friendly UI, Sam Gordashko's design system.

| Token name | Its value | Kind of value |
| --- | --- | --- |
| `colors.light.gray.12` | `#202020`, a very dark grey | hard-coded |
| `spacing.dynamic.2` | `0.5rem` | hard-coded |
| `form.switch.checked.rest.root.background-color` | `{mode-color.signature.on-theme.solid-standard-styling.container}` | a reference |

The last one is the background of a switch that is turned on. Its curly brackets hold the name of a decision token, so the switch takes whatever colour that decision gives it.

The amount of space in `spacing.dynamic.2` is a `dimension`, which is a number plus a unit. The format allows `px` (pixels) or `rem`.<sup>8</sup> A `rem` is a unit based on the default text size, which a reader may be able to change.<sup>9</sup> Here is how `spacing.dynamic.2` is written in its file:

```json
"2": {
  "$type": "dimension",
  "$value": { "value": 0.5, "unit": "rem" }
}
```

The `"2"` is the last part of the name, `$type` says what kind of value this is, and `$value` holds the number and the unit separately.

Try it with one token from your own system. Look at its value and ask whether it is typed in or taken from another token. If it is taken from another token, follow it until you reach a value that is typed in.

***

### Also called

| Name | What to know |
| --- | --- |
| `$value` | How the value is labelled in a token file. |
| Explicit value | The format's words for a value that is written out and is not a reference.<sup>10</sup> |
| Raw value | The same everyday idea, the value itself in place of a name.<sup>11</sup> |
| Hard-coded value | Another everyday way to say a value typed straight in. |
| Resolved value | What you get after following the references to the end.<sup>12</sup> |

Take care with the last one. For an alias token, what is written is a reference and what it comes to is the resolved value, so say which one you mean.

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Breaking change](../breaking-change.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

### Sources

1. "It may also be a reference to another token through aliasing." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
2. "They can be system tokens or concrete values." - Theming, Material Web (Google) [https://github.com/material-components/material-web/blob/main/docs/theming/README.md](https://github.com/material-components/material-web/blob/main/docs/theming/README.md)
3. "we can change the theme color by changing colorPrimary, and the algorithm inside antd will automatically calculate and apply a series of corresponding colors according to the Seed Token" - Customize theme, Ant Design [https://ant.design/docs/react/customize-theme](https://ant.design/docs/react/customize-theme)
4. "Design tokens hold hard-coded values." - Introduction to design tokens, Telerik and Kendo UI (Progress) [https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/](https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/)
5. "A collection of indivisible values—For example, the $Header 1 design token can store the values for multiple properties that define specific typography." - Introduction to design tokens, Telerik and Kendo UI (Progress) [https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/](https://www.telerik.com/design-system/docs/foundation/guides/design-tokens/introduction/)
6. "An object with a $value property is a token." - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
7. "that token's value MUST then follow rules and syntax for the chosen type as defined by this spec." - Design Tokens Format Module 2025.10, 8. Types (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-types](https://www.designtokens.org/tr/2025.10/format/#x8-types)
8. "The value MUST be an object containing a numeric value (integer or floating-point) and unit of measurement ("px" or "rem")." - Design Tokens Format Module 2025.10, 8.2 Dimension (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension](https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension)
9. "rem: Represents a multiple of the system's default font size (which MAY be configurable by the user)." - Design Tokens Format Module 2025.10, 8.2.1 Validation [https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation](https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation)
10. "tools MUST follow each reference until they find a token with an explicit value." - Design Tokens Format Module 2025.10, 7.2.2 Chained References [https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references](https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references)
11. "Documentation tools can display design token names rather than the raw values in design specs and style guides." - Design Tokens Format Module 2025.10, 2. Introduction [https://www.designtokens.org/tr/2025.10/format/#x2-introduction](https://www.designtokens.org/tr/2025.10/format/#x2-introduction)
12. "Return value: Extract and return the resolved value" - Design Tokens Format Module 2025.10, 7.2.1 Resolution Algorithms [https://www.designtokens.org/tr/2025.10/format/#x7-2-1-resolution-algorithms](https://www.designtokens.org/tr/2025.10/format/#x7-2-1-resolution-algorithms)
