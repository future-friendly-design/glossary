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
updated: 2027-01-02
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
| [Typography](../../terms/typography.md) | The [typeface](../../programming-terms/fonts/typeface.md) and which [weights](../../programming-terms/fonts/font-weight.md) of it are used, such as regular or bold |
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

## References

**Parent:** [Theme](../theme.md)

**Also called:**

* Brand theme: the name in [an article by Clearleft](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system), a design agency, for the set of tokens that makes one brand look unique
* Skin: the name in [Mística](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md), the design system of Telefónica

### Related terms and mentions

<details>

<summary>To add a second brand: which tokens and names change, and which stay the same? (7)</summary>

* [Alias token](alias-token.md): takes its value from another token. A brand's token can keep its name and take a green in place of a purple
* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. Renaming a colour that is already in use, to make room for a second brand, can be one
* [Component-specific token](component-specific-token.md): says where in a component a decision goes. Not every system needs these. The name can stay while a brand changes the value behind it
* [Decision token](decision-token.md): named for how a value is meant to be used. It can take its colour from whichever brand is turned on, and keep its name
* [Option token](option-token.md): a value you can choose from, such as one green. That green can stay the same while each brand chooses a different colour
* [Token name](token-name.md): how design and code ask for a token. `signature` can be the name of the main colour in every brand, and `purple` is wrong as soon as the next brand is green
* [Token structure](token-structure.md): how tokens are organized and named, often in tiers. When each brand's choices have a step of their own, such as a second step in the first tier, the tiers after it can stay the same

</details>

<details>

<summary>To list what makes a brand different: what changes besides the main colour? (7)</summary>

* [Accessibility](../design-systems/accessibility.md): text has to be readable in every brand. White text can be easy to read on one brand's colour and hard to read on another's, so check the contrast again
* [Colour ramp](colour-ramp.md): one colour in steps, for jobs such as backgrounds, borders and text. Check the greys too, because a new brand that still has the old greys can look like the old brand
* [Density](density.md): how tight or roomy the spacing in an interface is. A team can make it part of the brand, or give it a separate switch that works with every brand
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. A brand chooses which ones it uses, such as regular and bold
* [Spacing](spacing.md): the empty space between things and inside them. All your brands may share it, because some differ only in colour and typeface
* [Typeface](../../programming-terms/fonts/typeface.md): the design of symbols and marks. A brand's typeface covers the scripts it was drawn for, so Thai or Arabic text may need another one
* [Typography](../../terms/typography.md): every choice about how text looks. A brand can bring a typeface and a choice of weights, such as regular and bold

</details>

<details>

<summary>To combine a brand with dark mode or a platform: what can be on at the same time? (4)</summary>

* [Design Tokens Community Group](design-tokens-community-group.md): writes a shared format for token files. In its document about theming, a brand and a dark theme can both set one colour, and the one applied last wins
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as dark mode. A brand's green can be a different green in dark mode
* [Platform](../design-systems/platform.md): an environment that apps are built for, such as Android or iOS. The brand colour can be the same on all of them while the colour for "something went wrong" follows each phone
* [Theme dimension](theme-dimension.md): one switch, such as brand, or light and dark. When each has a switch, a team can add a brand and use it with the light and dark modes they have, with no new theme for every mix

</details>

<details>

<summary>To look after several brands or clients: how do you avoid a copy for each one? (4)</summary>

* [Component](../component.md): a part you reuse, such as a button. One button can serve every brand when it gets its look from the brand that is turned on
* [Design system](../design-system.md): can hold one brand or many. If nobody knows which decisions belong to a brand, a team can end up looking after a button for each one
* [Scaling](../systems-thinking/scaling.md): doing more without the same amount of extra work. Another brand costs much less when it brings new values and the components are shared
* [White-label](white-label.md): a design system that could work for any brand, even for a client you have not met yet. A client's name in a shared component gets in the way of the next client

</details>

<details>

<summary>To set up brands in Figma: who sees which brand? (3)</summary>

* [Extended collection](../design-systems/extended-collection.md): a collection that follows a parent and changes only the values that are different. Designers who work on one brand can open only that brand's collection. It is only on some Figma plans
* [Figma variable](../figma-variable.md): a named value in Figma. It can keep its name and hold another value for each brand, if your Figma plan has modes
* [Variable collection](../design-systems/variable-collection.md): a group of related variables. When each brand is a mode in one collection, somebody who works on one brand still scrolls past the others

</details>

<details>

<summary>Backlinks: 43 pages that link to Brand</summary>

**Design tokens (15):** [Alias token](alias-token.md) · [Colour ramp](colour-ramp.md) · [Component-specific token](component-specific-token.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Decision token](decision-token.md) · [Density](density.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Option token](option-token.md) · [Style Dictionary](style-dictionary.md) · [Theme dimension](theme-dimension.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [White-label](white-label.md)

**Typography (8):** [Kerning](../typography/kerning.md) · [Leading](../typography/leading.md) · [Legibility](../typography/legibility.md) · [Letter spacing](../typography/letter-spacing.md) · [Line length](../typography/line-length.md) · [Measure](../typography/measure.md) · [Readability](../typography/readability.md) · [Script (typeface)](../typography/script-typeface.md)

**Design systems (11):** [Accessibility](../design-systems/accessibility.md) · [Breaking change](../breaking-change.md) · [Component](../component.md) · [Design system](../design-system.md) · [Extended collection](../design-systems/extended-collection.md) · [Figma variable](../figma-variable.md) · [Platform](../design-systems/platform.md) · [Source of truth](../source-of-truth.md) · [Style](../design-systems/style.md) · [Theme](../theme.md) · [Variable collection](../design-systems/variable-collection.md)

**Programming Terms (2):** [CSS](../../programming-terms/css.md) · [Script (programming)](../../programming-terms/script-programming.md)

**Font terms (6):** [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Font](../../programming-terms/fonts/font.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [SIL fonts](../../programming-terms/fonts/sil.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Text shaping & layout terms (1):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md)

</details>

### Further learning

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Resource library: [Designing with tokens for a flexible multi-brand design system (Clearleft)](https://clearleft.com/thinking/designing-with-tokens-for-a-flexible-multi-brand-design-system)

## Cited sources

1. "Controls the color palette and identity layer applied on top of the base tokens" - Theme and mode, Dialtone (Dialpad) [https://dialtone.dialpad.com/guides/theme-and-mode/](https://dialtone.dialpad.com/guides/theme-and-mode/)
2. "determines the look and feel used by the lib (colors, font weight, etc)." - Theme config, Mística (Telefónica) [https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md)
3. "These properties allow you to adapt core visual decisions such as colors and logos" - Themes, Halstack (DXC Technology) [https://developer.assure.dxc.com/halstack/16/guidelines/themes/](https://developer.assure.dxc.com/halstack/16/guidelines/themes/)
4. "There are three categories of design tokens: typography, colors, and border radii." - Theming, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/theming/](https://cloudscape.design/foundation/visual-foundation/theming/)
