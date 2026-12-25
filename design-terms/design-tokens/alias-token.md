---
term: Alias token
slug: alias-token
aliases:
  - alias
  - token alias
  - token reference
tags:
  - design-token
level: foundational
depth: core
summary: "An alias token has a value referencing another token and a unique name."
related:
  - design-token
  - token-structure
  - decision-token
  - figma-variable
child_of: design-token
contrasts_with:
  - decision-token
  - token-structure
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors:
  - sam-gordashko
further_reading:
  - title: "Aliases / References, Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references
    type: code
  - title: "Overview of variables, collections, and modes (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes
    type: design-tool
license: CC-BY-4.0
---

# Alias token

## Definition

An alias token has a value referencing another token and a unique name.

It is a kind of [design token](../design-token.md), and it is not a tier in a [token structure](token-structure.md), the way design decisions are organized and named. Instead of holding a colour or a size itself, it references another token, which means it takes that token's [value](token-value.md). Its new name helps to communicate where the design decision came from and what it is for.

### Why it matters in design systems

When a colour changes, nobody wants to hunt down every button that uses it. With alias tokens you change the value once, high up, and the change flows through the system to every token that references it. Developers don't have to recode every [component](../component.md) that has that token applied. A component is a part you reuse, such as a button or a card.

An alias token also lets you trace a value back to where it came from. You can follow the chain from a button's colour up to the palette it was chosen from. The same [token name](token-name.md) can reference a different value in each [theme](../theme.md), the styling decisions for a specific context such as a [brand](brand.md) or [dark mode](../design-systems/mode.md). This is covered in [decision token](decision-token.md).

In the [Design Tokens Community Group](design-tokens-community-group.md)'s format, a W3C community group's specification for token files, a reference is written inside curly braces as the path to the other token, its [group](token-group.md) names and its own name joined by periods, like `{spacing.dynamic.2}`.<sup>1</sup> Tools that follow the format must also support a second way of writing a reference, with a property called `$ref`.<sup>2</sup> A reference can point to another alias, and tools must keep following until they reach a written value.<sup>3</sup> References must not go in a circle.<sup>4</sup>

### Examples

These three tokens come from Future Friendly UI, Sam Gordashko's [design system](../design-system.md).

| Token name | Its value | What it comes to |
| --- | --- | --- |
| `spacing.dynamic.2` | `0.5rem`, a written value | `0.5rem` |
| `dimension.space.dynamic.sm` | `{spacing.dynamic.2}` | `0.5rem` |
| `action.button.sm.root.padding-inline` | `{dimension.space.dynamic.sm}` | `0.5rem` |

The second and third are alias tokens. `rem` is a unit that grows with the text size a reader has set. In the last name, `action` is the group of components, `button` is the component, `sm` is the small size, `root` is the button's outer part, and `padding-inline` is the space inside it before and after the label.

`spacing.dynamic.2` names an option: step 2 of the [spacing](spacing.md) that grows with text. `dimension.space.dynamic.sm` names a decision: this is the small (`sm`) amount of space to use, where `dimension` means a size and `space` means spacing.

### Also called

| Name | What to know |
| --- | --- |
| Alias, reference | The format treats these two words as meaning the same thing.<sup>5</sup> |
| Token alias | The same idea with the words turned around.<sup>6</sup> |
| Token reference | Also used for the curly brace way of writing it.<sup>7</sup> |
| Aliasing (Figma) | A [Figma variable](../figma-variable.md), Figma's own stored value, can reference another one, and Figma calls this aliasing.<sup>8</sup> |

Two names can be confusing. "Reference token" is another name some people use for an [option token](option-token.md), a token at the very top of the structure that the others reference.<sup>9</sup> "Alias token" is also used as the name of the middle of three kinds of token, between primitive and component-specific.<sup>10</sup> Here it means any token that references another, because [component-specific tokens](component-specific-token.md) are aliasing too. That is why the middle tier is called decision tokens.

***

### Related terms and mentions

[Brand](brand.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Elevation](elevation.md) · [Figma variable](../figma-variable.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Scale](scale.md) · [Spacing](spacing.md) · [Style Dictionary](style-dictionary.md) · [Theme](../theme.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [Design tokens](./)

### Further reading

* Code & specs: [Aliases / References, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references)
* Design tools: [Overview of variables, collections, and modes (Figma Learn)](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)

### Sources

1. "Extract token path from {group.token}" - Design Tokens Format Module 2025.10, 7.4.4 Curly Brace Resolution Algorithm [https://www.designtokens.org/tr/2025.10/format/#x7-4-4-curly-brace-resolution-algorithm](https://www.designtokens.org/tr/2025.10/format/#x7-4-4-curly-brace-resolution-algorithm)
2. "Tools MUST support JSON Pointer references as defined by [rfc6901], using the $ref property" - Design Tokens Format Module 2025.10, 6.6.2 JSON Pointer Support (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x6-6-2-json-pointer-support](https://www.designtokens.org/tr/2025.10/format/#x6-6-2-json-pointer-support)
3. "Aliases MAY reference other aliases. In this case, tools MUST follow each reference until they find a token with an explicit value." - Design Tokens Format Module 2025.10, 7.2.2 Chained References (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references](https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references)
4. "References MUST NOT be circular." - Design Tokens Format Module 2025.10, 7.2.3 Circular References (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x7-2-3-circular-references](https://www.designtokens.org/tr/2025.10/format/#x7-2-3-circular-references)
5. "This spec considers the terms "alias" and "reference" to be synonyms and uses them interchangeably." - Design Tokens Format Module 2025.10, 7. Aliases / References [https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references](https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references)
6. "due to the syntax used for token aliases" - Design Tokens Format Module 2025.10, 5.1.1 Character restrictions [https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions](https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions)
7. "Curly Brace Syntax (Token References)" - Design Tokens Format Module 2025.10, 7.1.1 [https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references](https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references)
8. "A variable can reference another variable. That is, you can apply a variable to another variable. Also called, "aliasing," this gives you the ability to implement design tokens." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
9. "Option tokens (also called primitive tokens, base tokens, core tokens, foundation tokens or reference tokens) define what styles can be used in the application." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided](https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided)
10. "Primitive tokens are the primitive values. blue-700 Alias tokens relates to specific context. bg-color Component-specific tokens relate to a component." - Romina Kavcic, Design Tokens, The Design System Guide [https://thedesignsystem.guide/design-tokens](https://thedesignsystem.guide/design-tokens)
