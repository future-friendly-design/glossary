---
term: Brand
slug: brand
aliases:
  - brand theme
  - brand identity
keywords:
  - brand theme
  - brand identity
tags:
  - design-token
level: foundational
depth: deep
summary: "In a design system, a brand is an optional theme that brings together the decisions that make a product look and feel unique."
related:
  - theme
  - theme-dimension
  - white-label
  - density
  - option-token
  - token-structure
  - design-system
child_of: theme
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

In a design system, a brand is an optional theme that brings together the decisions that make a product look and feel unique.

A [theme](../theme.md) is the styling decisions for one context, and a brand is one of those contexts, like a [platform](../design-systems/platform.md) or a user preference. It is optional because a system with only one look may not need a separate set of brand tokens. A [design system](../design-system.md) is a set of related systems that manage design decisions, and it can hold one brand or many. Outside design systems, brand is a much bigger word. It takes in a company's name, its reputation and the way it speaks. Here it means the part of that you can see and feel in the interface.

### Why it matters in design systems

Cover the logo on an app you use every day, and you can probably still tell whose app it is. The colour gives it away, or the typeface, or how round the buttons are. In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, those choices are the brand. They are design decisions, and a design system has to keep them somewhere.

With one brand, it is easy not to notice them. They are simply how things look. Then the company buys another company, or your agency takes on a new client, and you need to know which decisions belong to the brand and which belong to everyone. If nobody knows, a team can end up making a button for brand A and another button for brand B, and looking after both.

When the design system keeps each brand's decisions together, you only need one button. You turn on brand A or brand B, and the button takes on that brand's look. A new brand is then a new set of decisions, not a new set of buttons.

Brands usually differ in a few places.

| What can change | What to look at |
| --- | --- |
| Colour | The signature colour, which is the one people know the brand by, an accent colour to go with it, and a neutral, such as a grey, for boxes and containers |
| [Typography](../../terms/typography.md) | The [typeface](../../programming-terms/fonts/typeface.md) and which weights of it are used, such as regular or bold |
| Shape | How round or square things are. Some brands are round and playful, and others are square, sharp and serious |
| [Density](density.md) | How tight or roomy the [spacing](spacing.md) is. It can also be a switch of its own |

Your list may be shorter. In some companies every brand has the same shape, and only the colour and the typeface change.

### How teams do it

These published design systems can all take on the look of a brand. They use different words for it, and they let a brand change different things.

| Design system | Its word for it | What a brand can change |
| --- | --- | --- |
| [Dialtone](https://dialtone.dialpad.com/guides/theme-and-mode/), by Dialpad | Brand. It is a layer that goes on top of a base set of tokens, which are named design decisions | The colour palette and what Dialtone calls the identity<sup>1</sup> |
| [Mística](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md), by Telefónica | Skin | The look and feel, such as colours and font weight<sup>2</sup> |
| [Halstack](https://developer.assure.dxc.com/halstack/16/guidelines/themes/), by DXC Technology | Theme | Decisions such as colours and logos<sup>3</sup> |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/theming/), by Amazon Web Services | Theme | Colours, typography and how round the corners are<sup>4</sup> |

### Common mistake

Thinking a brand is one colour. A team swaps the main colour, turns on the new brand, and it still looks like the old one wearing a different shirt. The greys are still the old greys, and the corners are still the old corners. Before you build, make two lists for each brand: what is unique to it, and what stays the same as the others. The first list is your brand. The second list belongs to everyone.

### Future friendly approach to brands

**Put everything that makes a brand unique behind one switch.** The person using your system wants to turn on their brand and have it work. They should not have to know that the brand includes a colour, a typeface and a shape.

These choices belong to the Future Friendly brand in Future Friendly UI, Sam Gordashko's design system. The second brand is made up, to show the switch.

| Token name | Future Friendly brand | A made-up second brand |
| --- | --- | --- |
| `brand-identity.colors.light.signature.9` | `{colors.light.iris.9}`, a purple | `{colors.light.grass.9}`, a green |
| `brand-identity.font-families.body` | `{typeface.font-families.dm-sans}`, DM Sans | `{typeface.font-families.noto-serif}`, Noto Serif |
| `brand-identity.shape.radius-button` | `{shape.profile-full.full}`, fully round | `{shape.profile-small.full}`, a 4 pixel corner |

The curly brackets mean "take the value of the token with this name". The names on the left are the same in both brands, and only the values change. That is why nobody has to touch the button when the brand is switched. [White-label](white-label.md) follows one of these choices all the way to a button.

**Where the brand sits.** Not every design system needs a brand theme. When one does, we put the brand in the first tier of the [token structure](token-structure.md), which is how design decisions are organized and named. That is the tier of [option tokens](option-token.md), all the options you have to choose from. Other teams may place it somewhere else, and if another way suits your team, use it.

Token structure tells a story about painting a room, and the brand has a place in it. At the store you could choose from every palette on the wall. You take home only a few that you like, and those are your brand's options. You have narrowed things down, but you have not yet decided which colour goes on which wall. Those are the decisions, and they come next, in the [decision tokens](decision-token.md).

A brand can be set up in two ways, and it can depend on the token. Both use the word primitive, which means a token with its value typed straight in.

* **Split from the primitives.** The brand has its own tokens, and they reference the primitives. In the table above, `brand-identity.colors.light.signature.9` references `colors.light.iris.9`. This gives you room to add more brands.
* **The brand is the primitives.** With one brand and no plans for more, you can name the primitives by their role in the brand, as in `colors.primary.500`, and leave out the extra step. One token can also work this way inside a bigger system. In Future Friendly UI, `brand-identity.focus-indicator.outline-width` is simply `2px`. It is the thickness of the ring around the item you have reached with a keyboard, and there is no primitive behind it.

Light mode and dark mode are themes too, but they sit in the decision tier. A token such as `mode-color.neutral.on-theme.solid-standard-styling.container` takes its colour from whichever brand is turned on. In the Future Friendly brand it is a very dark grey in light mode and a very light grey in dark mode.

A brand and a [mode](../design-systems/mode.md), such as dark mode, can both be on at once. A company that sells plants still has its own green in dark mode. It may be a different green, chosen to work on a dark background. We keep brand and colour mode as two separate [theme dimensions](theme-dimension.md), or switches, and each has its own options.

When you set up your own brands, try this.

* **Name the role, not the colour.** Call it `signature`, `accent` or `neutral`, and use the same names in every brand. If the [name](token-name.md) of a brand's main colour is `purple`, it is wrong as soon as the second brand arrives. An option token such as `colors.light.iris.9` can keep its colour name, because it only says which colour it is. [Theme](../theme.md) explains why a brand's own name in the token causes the same trouble.
* **Find where the brand shows.** The signature colour usually lands on buttons and switches, on tags and badges, and on navigation and menus. Look at those first, because they are the parts most likely to change.
* **Check contrast again for every brand.** Contrast is the difference in lightness between text and its background. White text that is easy to read on one brand's purple may be hard to read on another brand's yellow.

***

### Also called

| Name | What to know |
| --- | --- |
| Brand theme | The set of tokens that make up one brand.<sup>5</sup> |
| Brand identity | Often used for the visual side of a brand: its colours, type and shape. |
| Product | Some teams say they have four products and no brands. You can call it either one, as long as everyone on the team agrees. |
| Context | The word for one option in a theming document by the [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group. In one of its examples, brand is the switch, and `brandA` and `brandB` are its options.<sup>6</sup> |

Brand, theme and product get mixed up. A brand is one kind of theme, and a brand can have products.

| Word | What it means | Example |
| --- | --- | --- |
| Brand | One context, and the decisions that make it unique | A company that sells plants |
| Theme | The styling decisions for any context. A brand is one, and so is dark mode | The plant company's colours, or its dark mode |
| Product | Something a brand offers. A brand can have several, and each can have its own look | The plant company's ordering app, its website and its stock system |

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Alias token](alias-token.md) · [Breaking change](../breaking-change.md) · [Colour ramp](colour-ramp.md) · [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Decision token](decision-token.md) · [Density](density.md) · [Design system](../design-system.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Emphasis](emphasis.md) · [Extended collection](../design-systems/extended-collection.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Figma variable](../figma-variable.md) · [Hierarchy](hierarchy.md) · [Kerning](../typography/kerning.md) · [Mode](../design-systems/mode.md) · [Naming convention](naming-convention.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Option token](option-token.md) · [Platform](../design-systems/platform.md) · [Script (typeface)](../typography/script-typeface.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Source of truth](../source-of-truth.md) · [Spacing](spacing.md) · [Style](../design-systems/style.md) · [Style Dictionary](style-dictionary.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Variable collection](../design-systems/variable-collection.md) · [White-label](white-label.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Resource library: [Designing with tokens for a flexible multi-brand design system (Clearleft)](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system)

### Sources

1. "Controls the color palette and identity layer applied on top of the base tokens" - Theme and mode, Dialtone (Dialpad) [https://dialtone.dialpad.com/guides/theme-and-mode/](https://dialtone.dialpad.com/guides/theme-and-mode/)
2. "determines the look and feel used by the lib (colors, font weight, etc)." - Theme config, Mística (Telefónica) [https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md)
3. "These properties allow you to adapt core visual decisions such as colors and logos" - Themes, Halstack (DXC Technology) [https://developer.assure.dxc.com/halstack/16/guidelines/themes/](https://developer.assure.dxc.com/halstack/16/guidelines/themes/)
4. "There are three categories of design tokens: typography, colors, and border radii." - Theming, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/theming/](https://cloudscape.design/foundation/visual-foundation/theming/)
5. "A set of unique tokens that make up a unique brand theme." - Designing with tokens for a flexible multi-brand design system, Clearleft [https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system)
6. "A brand modifier has the values brandA and brandB." - Design Tokens Resolver Module 2025.10, Orthogonality [https://www.designtokens.org/tr/2025.10/resolver/#orthogonality](https://www.designtokens.org/tr/2025.10/resolver/#orthogonality)
