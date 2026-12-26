---
term: Alias token
slug: alias-token
aliases:
  - alias
  - token alias
  - token reference
keywords:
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
updated: 2026-12-25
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

It is a kind of [design token](../design-token.md). Instead of holding a colour or a size itself, it references another token, which means it takes that token's [value](token-value.md). Its new name helps to communicate where the design decision came from and what it is for.

Some teams also use "alias token" as the name of a tier, or level, in a [token structure](token-structure.md), the way design decisions are organized and named. In this glossary it is not a tier. It means any token that references another.

### Why it matters in design systems

In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, one colour can be used in hundreds of places. Without alias tokens, the colour's code is copied into each of those places. When the colour changes, somebody has to hunt down every button that uses it, and any copy they miss stays the old colour. An alias token means nobody has to do that. It is a [design token](../design-token.md), a design decision written down with a name, and instead of a colour code, it holds the name of another token.

Say `link-colour` is an alias token, and its value is "use whatever `blue-500` is". (These names are made up.) You change `blue-500` once, and `link-colour` changes with it, along with every other token that references `blue-500`. Developers don't have to recode every [component](../component.md) that has that token applied. A component is a part you reuse, such as a button or a card.

An alias token also lets you trace a value back to where it came from. You can follow the chain from a button's colour up to the palette, the set of colours it was chosen from. And because the name and the value are separate, the same [token name](token-name.md) can reference a different value in each [theme](../theme.md), the styling decisions for a specific context such as a [brand](brand.md) or [dark mode](../design-systems/mode.md). The [decision token](decision-token.md) page shows how that works.

### How teams do it

These teams mostly use "alias" for a token that references another one. They differ on whether the name covers every token that does, or only one tier.

| Who | What they call an alias | An example |
| --- | --- | --- |
| [Design Tokens Community Group](https://www.designtokens.org/glossary/), a W3C community group that writes a shared format for token files | Any value that is a reference to another token<sup>1</sup> | `color.text.base` has the value `{color.palette.black}`<sup>2</sup> |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | Any token that references another one<sup>3</sup> | `accent-content-color-default` references `accent-color-900`<sup>4</sup> |
| [Fluent 2](https://fluent2.microsoft.design/design-tokens), by Microsoft | Its second layer, which adds meaning to the stored values<sup>5</sup> | `colorNeutralBackground1`<sup>6</sup> |
| [Ant Design](https://ant.design/docs/react/customize-theme) | The last of its three layers.<sup>7</sup> It controls the style of some common components<sup>8</sup> | `colorTextHeading`<sup>9</sup> |

In the [Design Tokens Community Group](design-tokens-community-group.md)'s format, a reference is written inside curly braces as the path to the other token, its [group](token-group.md) names and its own name joined by periods, like `{spacing.dynamic.2}`.<sup>10</sup> Tools that follow the format must also support a second way of writing a reference, with a property called `$ref`.<sup>11</sup> A reference can point to another alias, and tools must keep following until they reach a written value.<sup>12</sup> References must not go in a circle.<sup>13</sup>

### Future friendly approach to alias tokens

**Use "alias" for any token that references another, and give the middle tier its own name.** [Component-specific tokens](component-specific-token.md) are aliasing too, so calling only the middle tier "alias" can be confusing. That is why we call the middle tier [decision tokens](decision-token.md).

These three tokens come from Future Friendly UI, Sam Gordashko's design system.

| Token name | Its value | What it comes to |
| --- | --- | --- |
| `spacing.dynamic.2` | `0.5rem`, a written value | `0.5rem` |
| `dimension.space.dynamic.sm` | `{spacing.dynamic.2}` | `0.5rem` |
| `action.button.sm.root.padding-inline` | `{dimension.space.dynamic.sm}` | `0.5rem` |

The second and third are alias tokens. `rem` is a unit that grows with the text size a reader has set. In the last name, `action` is the group of components, `button` is the component, `sm` is the small size, `root` is the button's outer part, and `padding-inline` is the space inside it before and after the label.

`spacing.dynamic.2` names an option: step 2 of the [spacing](spacing.md) that grows with text. `dimension.space.dynamic.sm` names a decision: this is the small (`sm`) amount of space to use, where `dimension` means a size and `space` means spacing.

Try it with one value from your own system. Follow the references until you reach a written value, and count the steps. If your team already uses "alias" for a tier, you can keep it. Write down which meaning you use, so a new person doesn't have to guess.

***

### Also called

| Name | What to know |
| --- | --- |
| Alias, reference | The format treats these two words as meaning the same thing.<sup>14</sup> |
| Token alias | The same idea with the words turned around.<sup>15</sup> |
| Token reference | Also used for the curly brace way of writing it.<sup>16</sup> |
| Aliasing (Figma) | A [Figma variable](../figma-variable.md), Figma's own stored value, can reference another one, and Figma calls this aliasing.<sup>17</sup> |

Two names can be confusing. "Reference token" is another name some people use for an [option token](option-token.md), a token at the very top of the structure that the others reference.<sup>18</sup> It is the official name for that tier in [Material Design](https://github.com/material-components/material-web/blob/main/docs/theming/README.md), by Google.<sup>19</sup> "Alias token" is also used as the name of the middle of three kinds of token, between primitive and component-specific.<sup>20</sup>

### Related terms and mentions

[Brand](brand.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Elevation](elevation.md) · [Figma variable](../figma-variable.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Scale](scale.md) · [Spacing](spacing.md) · [Style Dictionary](style-dictionary.md) · [Theme](../theme.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [Design tokens](./)

### Further reading

* Code & specs: [Aliases / References, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references)
* Design tools: [Overview of variables, collections, and modes (Figma Learn)](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)

### Sources

1. "A token value that is a reference to another token." - Glossary, Design Tokens Community Group [https://www.designtokens.org/glossary/](https://www.designtokens.org/glossary/)
2. "The value of color.text.base is black, because it references color.palette.black" - Glossary, Design Tokens Community Group [https://www.designtokens.org/glossary/](https://www.designtokens.org/glossary/)
3. "A token that references another token instead of a final value." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
4. "accent-content-color-default accent-color-900" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
5. "Alias tokens are Fluent’s second token layer and add semantic meaning to the stored values." - Design tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/design-tokens](https://fluent2.microsoft.design/design-tokens)
6. "colorNeutralBackground1 Copy alias name Rest white grey[16]" - Color tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/color-tokens](https://fluent2.microsoft.design/color-tokens)
7. "Map Tokens are derived from Seed Tokens, and Alias Tokens are derived from Map Tokens." - Customize theme, Ant Design [https://ant.design/docs/react/customize-theme](https://ant.design/docs/react/customize-theme)
8. "Alias Token is used to control the style of some common components in batches" - Customize theme, Ant Design [https://ant.design/docs/react/customize-theme](https://ant.design/docs/react/customize-theme)
9. "colorTextHeading Control the font color of heading." - Customize theme, Ant Design [https://ant.design/docs/react/customize-theme](https://ant.design/docs/react/customize-theme)
10. "Extract token path from {group.token}" - Design Tokens Format Module 2025.10, 7.4.4 Curly Brace Resolution Algorithm [https://www.designtokens.org/tr/2025.10/format/#x7-4-4-curly-brace-resolution-algorithm](https://www.designtokens.org/tr/2025.10/format/#x7-4-4-curly-brace-resolution-algorithm)
11. "Tools MUST support JSON Pointer references as defined by [rfc6901], using the $ref property" - Design Tokens Format Module 2025.10, 6.6.2 JSON Pointer Support (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x6-6-2-json-pointer-support](https://www.designtokens.org/tr/2025.10/format/#x6-6-2-json-pointer-support)
12. "Aliases MAY reference other aliases. In this case, tools MUST follow each reference until they find a token with an explicit value." - Design Tokens Format Module 2025.10, 7.2.2 Chained References (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references](https://www.designtokens.org/tr/2025.10/format/#x7-2-2-chained-references)
13. "References MUST NOT be circular." - Design Tokens Format Module 2025.10, 7.2.3 Circular References (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x7-2-3-circular-references](https://www.designtokens.org/tr/2025.10/format/#x7-2-3-circular-references)
14. "This spec considers the terms "alias" and "reference" to be synonyms and uses them interchangeably." - Design Tokens Format Module 2025.10, 7. Aliases / References [https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references](https://www.designtokens.org/tr/2025.10/format/#x7-aliases-references)
15. "due to the syntax used for token aliases" - Design Tokens Format Module 2025.10, 5.1.1 Character restrictions [https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions](https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions)
16. "Curly Brace Syntax (Token References)" - Design Tokens Format Module 2025.10, 7.1.1 [https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references](https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references)
17. "A variable can reference another variable. That is, you can apply a variable to another variable. Also called, "aliasing," this gives you the ability to implement design tokens." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
18. "Option tokens (also called primitive tokens, base tokens, core tokens, foundation tokens or reference tokens) define what styles can be used in the application." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided](https://martinfowler.com/articles/design-token-based-ui-architecture.html#OptionTokensDefiningWhatDesignOptionsAreProvided)
19. "Reference tokens hold concrete values, such as a hex color, pixel size, or font family name." - Theming, Material Web (Google) [https://github.com/material-components/material-web/blob/main/docs/theming/README.md](https://github.com/material-components/material-web/blob/main/docs/theming/README.md)
20. "Primitive tokens are the primitive values. blue-700 Alias tokens relates to specific context. bg-color Component-specific tokens relate to a component." - Romina Kavcic, Design Tokens, The Design System Guide [https://thedesignsystem.guide/design-tokens](https://thedesignsystem.guide/design-tokens)
