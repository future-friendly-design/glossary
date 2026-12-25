---
term: Brand
slug: brand
aliases:
  - brand theme
  - brand identity
tags:
  - design-token
level: foundational
depth: deep
summary: "In a design system, a brand is a context for a theme, and it brings together the decisions that make a product look and feel unique."
related:
  - theme
  - theme-dimension
  - white-label
  - density
  - design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Resolver Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/resolver/
    type: code
  - title: "Designing with tokens for a flexible multi-brand design system (Clearleft)"
    url: https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system
    type: resource
license: CC-BY-4.0
---

# Brand

## Definition

In a design system, a brand is a context for a theme, and it brings together the decisions that make a product look and feel unique.

A [theme](../theme.md) is the styling decisions for one context, and a brand is one of those contexts, like a platform or a user preference. A [design system](../design-system.md) is a set of related systems that manage design decisions, and it can hold one brand or many. Outside design systems, brand is a much bigger word. It takes in a company's name, its reputation and the way it speaks. Here it means the part of that you can see and feel in the interface.

### Why it matters in design systems

Cover the logo on an app you use every day, and you can probably still tell whose app it is. The colour gives it away, or the typeface, or how round the buttons are. Those are design decisions, and a design system has to keep them somewhere.

With one brand, it is easy not to notice them. They are simply how things look. Then the company buys another company, or your agency takes on a new client, and you need to know which decisions belong to the brand and which belong to everyone. You don't want to make a button for brand A and a button for brand B. You want one button, and to turn on the theme for brand A or brand B.

Brands usually differ in a few places.

| What can change | What to look at |
| --- | --- |
| Colour | The signature colour, which is the one people know the brand by, an accent colour to go with it, and a neutral, such as a grey, for boxes and containers |
| [Typography](../../terms/typography.md) | The [typeface](../../programming-terms/fonts/typeface.md) and which weights of it are used, such as regular or bold |
| Shape | How round or square things are. Some brands are round and playful, and others are square, sharp and serious |
| [Density](density.md) | How tight or roomy the spacing is |

Your list may be shorter. In some companies every brand has the same shape, and only the colour and the typeface change.

### Examples

These choices belong to the Future Friendly brand in Future Friendly UI, Sam Gordashko's design system. The second brand is made up, to show the switch.

| Token name | Future Friendly brand | A made-up second brand |
| --- | --- | --- |
| `brand-identity.colors.light.signature.9` | `{colors.light.iris.9}`, a purple | `{colors.light.grass.9}`, a green |
| `brand-identity.font-families.body` | `{typeface.font-families.dm-sans}`, DM Sans | `{typeface.font-families.noto-serif}`, Noto Serif |
| `brand-identity.shape.radius-button` | `{shape.profile-full.full}`, fully round | `{shape.profile-small.full}`, a 4 pixel corner |

The curly brackets mean "take the value of the token with this name". The names on the left are the same in both brands, and only the values change. That is why nobody has to touch the button when the brand is switched. [White-label](white-label.md) follows one of these choices all the way to a button.

### Brand, theme and product

These three words get mixed up, because a brand can be all of them.

| Word | What it means | Example |
| --- | --- | --- |
| Brand | One context, and the decisions that make it unique | A company that sells plants |
| Theme | The styling decisions for any context. A brand is one, and so is dark mode | The plant company's colours, or its dark mode |
| Product | Something a brand offers. A brand can have several, and each can have its own look | The plant company's ordering app, its website and its stock system |

A brand and a [mode](../design-systems/mode.md), such as dark mode, can both be on at once. The plant company still has its own green in dark mode. It may be a different green, chosen to work on a dark background. Each one is a separate [theme dimension](theme-dimension.md), which is a kind of switch.

### Also called

| Name | What to know |
| --- | --- |
| Brand theme | The set of values for one brand.<sup>1</sup> |
| Brand identity | Often used for the visual side of a brand: its colours, type and shape. |
| Product | Some teams say they have four products and no brands. You can call it either one, as long as everyone on the team agrees. |
| Context | The word in the Design Tokens Community Group's document for theming. In one of its examples, brand is the switch, and `brandA` and `brandB` are its contexts.<sup>2</sup> |

### Common mistake

Thinking a brand is one colour. A team swaps the main colour, turns on the new brand, and it still looks like the old one wearing a different shirt. The greys are still the old greys, and the corners are still the old corners. Before you build, make two lists for each brand: what is unique to it, and what stays the same as the others. The first list is your brand. The second list belongs to everyone.

### In practice

* **Name the role, not the colour.** Call it `signature`, `accent` or `neutral`, and use the same names in every brand. A [token name](token-name.md) such as `purple` is wrong as soon as the second brand arrives, and [Theme](../theme.md) explains why a brand's own name in the token causes the same trouble.
* **Find where the brand shows.** The signature colour usually lands on buttons and switches, on tags and badges, and on navigation and menus. Look at those first, because they are the parts most likely to change.
* **Make it one switch.** The person using your system wants to turn on their brand and have it work. They should not have to know that the brand includes a colour, a typeface and a shape.
* **Check contrast again for every brand.** Contrast is the difference in lightness between text and its background. White text that is easy to read on one brand's purple may be hard to read on another brand's yellow.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Breaking change](../breaking-change.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Decision token](decision-token.md) · [Density](density.md) · [Design system](../design-system.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Figma variable](../figma-variable.md) · [Kerning](../typography/kerning.md) · [Mode](../design-systems/mode.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Option token](option-token.md) · [Script (typeface)](../typography/script-typeface.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Source of truth](../source-of-truth.md) · [Style](../design-systems/style.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Variable collection](../design-systems/variable-collection.md) · [White-label](white-label.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Resource library: [Designing with tokens for a flexible multi-brand design system (Clearleft)](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system)

### Sources

1. "These can be changed for each brand theme with consideration in how they are applied." - Designing with tokens for a flexible multi-brand design system, Clearleft [https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system)
2. "A brand modifier has the values brandA and brandB." - Design Tokens Resolver Module 2025.10, Orthogonality [https://www.designtokens.org/tr/2025.10/resolver/#orthogonality](https://www.designtokens.org/tr/2025.10/resolver/#orthogonality)
