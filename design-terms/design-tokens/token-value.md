---
term: Token value
slug: token-value
aliases:
  - design token value
  - raw value
  - hard-coded value
  - "$value"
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
status: voice-passed
version_added: 0.1
updated: 2026-12-24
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

### Why it matters in design systems

Ask two people for "the brand green" and you may get two different greens. A token value settles it, because the answer is written down with the decision.

There are two kinds of token value. A hard-coded value is the thing itself, typed straight in, such as a hex code (a short code for a colour) like `#202020`. A reference is the name of another token, and it means "take that token's value". A token whose value is a reference is an [alias token](alias-token.md). References allow you to follow the chain, or the flow of information, through your [design system](../design-system.md), a set of related systems that manage shared design decisions. The flow runs from the [option tokens](option-token.md), which are all the options you have to choose from, to the decisions you've made, where you give them a new name, sometimes called an alias.

At the top level of a [token structure](token-structure.md), the way tokens are organized and named, you are going to see raw, hard-coded values. Lower down, you will mostly see references.

You can change the value and keep the name. Everything that asks for the name then gets the new value, and nothing else has to change. So there is no [breaking change](../breaking-change.md), an update to design tokens that requires an engineer to manually update the code. The same idea is what makes [themes](../theme.md) work, the sets of styling decisions for a [brand](brand.md) or for [dark mode](../design-systems/mode.md). [Decision token](decision-token.md) shows it.

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a format for writing tokens in JSON files, which are text files that software can read. In that format, the value is written under `$value`, and anything with a `$value` is a token.<sup>1</sup> As a requirement, the value must follow the writing rules for the token's type.<sup>2</sup> So each type has its own specific way of describing the decision that the token is capturing.

### Example

These tokens come from Future Friendly UI, Sam Gordashko's design system.

| Token name | Its value | Kind of value |
| --- | --- | --- |
| `colors.light.gray.12` | `#202020`, a very dark grey | hard-coded |
| `spacing.dynamic.2` | `0.5rem` | hard-coded |
| `form.switch.checked.rest.root.background-color` | `{mode-color.signature.on-theme.solid-standard-styling.container}` | a reference |

The last one is the background of a switch that is turned on. Its curly brackets hold the name of a decision token, so the switch takes whatever colour that decision gives it.

The amount of space in `spacing.dynamic.2` is a `dimension`, which is a number plus a unit. The format allows `px` (pixels) or `rem`.<sup>3</sup> A `rem` is a unit based on the default text size, which a reader may be able to change.<sup>4</sup> Here is how `spacing.dynamic.2` is written in its file:

```json
"2": {
  "$type": "dimension",
  "$value": { "value": 0.5, "unit": "rem" }
}
```

The `"2"` is the last part of the name, `$type` says what kind of value this is, and `$value` holds the number and the unit separately.

### Also called

| Name | What to know |
| --- | --- |
| `$value` | How the value is labelled in a token file. |
| Explicit value | The format's words for a value that is written out and is not a reference.<sup>5</sup> |
| Raw value | The same everyday idea, the value itself in place of a name.<sup>6</sup> |
| Hard-coded value | Another everyday way to say a value typed straight in. |
| Resolved value | What you get after following the references to the end.<sup>7</sup> |

Take care with the last one. For an alias token, what is written is a reference and what it comes to is the resolved value, so say which one you mean.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Breaking change](../breaking-change.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

### Sources

1. "An object with a $value property is a token." - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
2. "that token's value MUST then follow rules and syntax for the chosen type as defined by this spec." - Design Tokens Format Module 2025.10, 8. Types (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-types](https://www.designtokens.org/tr/2025.10/format/#x8-types)
3. "The value MUST be an object containing a numeric value (integer or floating-point) and unit of measurement ("px" or "rem")." - Design Tokens Format Module 2025.10, 8.2 Dimension (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension](https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension)
4. "rem: Represents a multiple of the system's default font size (which MAY be configurable by the user)." - Design Tokens Format Module 2025.10, 8.2.1 Validation [https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation](https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation)
5. "tools MUST follow each reference until they find a token with an explicit value." - Design Tokens Format Module 2025.10, 7.2.2 Chained References [https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references](https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references)
6. "Documentation tools can display design token names rather than the raw values in design specs and style guides." - Design Tokens Format Module 2025.10, 2. Introduction [https://www.designtokens.org/tr/2025.10/format/#x2-introduction](https://www.designtokens.org/tr/2025.10/format/#x2-introduction)
7. "Return value: Extract and return the resolved value" - Design Tokens Format Module 2025.10, 7.2.1 Resolution Algorithms [https://www.designtokens.org/tr/2025.10/format/#x7-2-1-resolution-algorithms](https://www.designtokens.org/tr/2025.10/format/#x7-2-1-resolution-algorithms)
