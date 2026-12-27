---
term: Token structure
slug: token-structure
aliases:
  - token architecture
  - design token architecture
  - three-tier token architecture
  - token tiers
keywords:
  - token architecture
  - design token architecture
  - three-tier token architecture
  - token tiers
tags:
  - design-token
level: foundational
depth: deep
summary: "Token structure is how your design decisions are organized and named to support scaling, automation, and adoption across cross-functional teams in the tools and technology of their choice."
related:
  - design-token
  - option-token
  - decision-token
  - component-specific-token
  - alias-token
  - token-name
  - design-system
child_of: design-token
contrasts_with:
  - alias-token
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Token structure

## Definition

Token structure is how your design decisions are organized and named to support scaling, automation, and adoption across cross-functional teams in the tools and technology of their choice.

Each decision is written down as a [design token](../design-token.md), and cross-functional teams are the people with different jobs, such as design, engineering, product and marketing, who build a product together. A token structure often sorts those tokens into tiers, which are levels. Some tokens hold a [value](token-value.md), such as a colour code. Others say how a value is meant to be used, and some are made for one component. How many tiers there are, and what each one is called, is different from team to team. In this glossary, an [alias token](alias-token.md) is not a tier. It is any token whose value references another token, in any tier.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, can have hundreds of design tokens. Each one is a design decision written down with a name, such as a colour or a size. Without a token structure, they all sit in one long list: every colour you could choose, the colours your team did choose, and the ones made for a single button. It becomes very overwhelming. A designer looking for a background colour has to guess, and two people can pick two different ones.

A token structure, also called token architecture, sorts the design tokens into tiers, or levels. Say your [brand](brand.md) colour is green. One tier holds every green you could use, such as `green-500`. The next tier holds what your team decided, such as a token called `main-action`. That token is for the background of the main buttons, and it takes its colour from `green-500`. (These names are made up.)

Sorting design tokens this way helps a design system in three ways.

* **It can support more without the same amount of extra work, which is called [scaling](../systems-thinking/scaling.md).** A second brand arrives, and its colour is purple. For that brand, you tell `main-action` to take its colour from a purple, and every main button follows. Nobody has to rebuild a button. The same works for a new product, or for another [theme](../theme.md), which is the styling for a context such as dark mode.
* **Software can do some of the work, which is called automation.** When `main-action` changes, a tool can read the new value and carry it from the design into the code, everywhere the website or app uses it. Nobody has to find and replace the colour by hand.
* **People use it, which is called adoption.** When the [name](token-name.md) shows which tier a design token is in, people know which one to pick. `green-500` is a colour to choose from, and `main-action` is a choice your team has already made.

### How teams do it

These published design systems sort design tokens in a similar way, and use different words for the tiers.

| Design system | The values | How a value is used | For one component |
| --- | --- | --- | --- |
| [Material Design](https://github.com/material-components/material-web/blob/main/docs/theming/README.md), by Google | reference | system | component<sup>1</sup> |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | primitive, also called global | semantic | component-specific<sup>2</sup> |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | base | functional | component or pattern<sup>3</sup> |
| [Fluent 2](https://fluent2.microsoft.design/design-tokens), by Microsoft | global | alias | No tier for this, because it uses two layers<sup>4</sup> |

Watch the words when you move between design systems. "Alias" is a tier in [Fluent 2](https://fluent2.microsoft.design/design-tokens).<sup>5</sup> In other places, an alias token means any design token that references another one.

Teams also picture the tiers in different directions. [Primer](https://primer.style/product/primitives/token-names/) calls the tokens that hold raw values the lowest level.<sup>6</sup> Others put them at the top. It is the same idea, drawn the other way up.

### Common mistake

Treating the three tiers of a token structure as a rule that every system has to fit. Three tiers is the simple picture, and it is often overly simplified. When you map out a real system, it tends to look more complicated, and most of that growth is in the middle. A small system may have no component-specific tokens at all, and a system with several themes may need extra layers in the middle. One with several brands may need an extra layer in the first tier, for each brand's choices. Start from the decisions your team has to make, then check whether the three tiers describe them.

### Future friendly approach to token structure

**Name each tier for the kind of decision it holds.** Think about this as tiers of design decisions captured as design tokens.<sup>7</sup> We use three, and information flows from the top down.

| Tier | What it holds | Who it is for |
| --- | --- | --- |
| [Option tokens](option-token.md), at the top | All the options you have to choose from | The people who look after the design system |
| [Decision tokens](decision-token.md), in the middle | The decisions you have made, named for their intended use | Everyone on the cross-functional team |
| [Component-specific tokens](component-specific-token.md), last and optional | Where each decision goes | Developers and machines |

**Painting a room.** Think of painting a room. You go to the paint store and see all the paint palettes there: all the options you could choose from. Holy smokes. Do you even know what kind of colour you want? Maybe it's purple. Maybe it's blue. You grab a few options of each. This is where you are going to buy your paint, so you want to make sure you have colours that work with what you can get there.

Then you bring them home and try them on. At the very minimum, you tape the paint swatch to the wall and ask, do I like this or not? You think about what else is going on in the room. You don't want anything too distracting, and you have some fabrics around that you really like, so you narrow it down. That is the specific use case.

You decide on purple. This is your decision. You like two or three options that go well with everything, and you mark them, so that when you send someone else to pick up the paint, a contractor or whoever, they know which ones. One gets a heart and one gets a star. You only need a small can of the heart one, because it is going on just one wall. You need lots of the star one, because it is going on everything else. Now each colour has a name with some meaning to it: heart for the wall you love, and star for everything else.

Then the painters come and the paint is there. You have drawn a heart on the wall you want painted the darker colour, and a heart on the paint can, so they really get it. The can also has the code for how to mix the paint, which traces all the way back up to the palettes you started with. You could take that can, or a photograph of it, back to the store to get more paint for touch-ups, or, if you end up hating the colour, to move to a different part of the palette. This is kind of how design systems are structured.

The palettes in the store are your option tokens. The marked paints are your decision tokens. Drawing the heart on the wall is like writing a component-specific token for the people who are building.

**A real chain.** These token names come from Future Friendly UI, Sam Gordashko's design system. Each value in curly braces references the token with that name.

| Step in the chain | Token name | Its value |
| --- | --- | --- |
| Option token | `colors.light.gray.12` | `#202020`, a hard-coded colour (a primitive) |
| Option token, the brand's choice | `brand-identity.colors.light.neutral.12` | `{colors.light.gray.12}` |
| Decision token | `mode-color.neutral.on-theme.solid-standard-styling.container` | `{brand-identity.colors.light.neutral.12}` in the light theme |
| Component-specific token | `action.button.neutral.strong.hover.root.background-color` | `{mode-color.neutral.on-theme.solid-standard-styling.container}` |

Read the last name one part at a time. `action` is the group of [components](../component.md), `button` is the component, `neutral` and `strong` are the [variation](../design-systems/variation.md) (the grey family of colours, and how much the button stands out), `hover` is the moment the pointer is over it, `root` is the button's outer part, and `background-color` is what gets coloured. In the decision token's name, `mode-color` is the set of colours that change between light and dark, `neutral` is the greys, `on-theme` means it is used on the theme's usual background, `solid-standard-styling` is a solid fill at standard strength, and `container` is the shape being filled. That strength describes the fill, not the button. In the light theme, this `strong` button has a different solid fill at rest, a dark grey with a little colour in it (`solid-saturated-styling`), and changes to this one when a pointer is over it.

In the dark theme, the decision token references the dark neutral instead, and the chain ends at `colors.dark.gray.12`, which is `#eeeeee`. The button's token does not change at all. In this system the first tier has two steps, the primitive and the brand's choice, which is one way the three tiers are a simplification.

To try this with your own system, start here.

* **Follow one colour.** Pick one colour you already use, and follow it through each tier, the way the table does.
* **Draw the map before you add more tokens.** Mapping is the easier way to understand how your system is structured, and it shows where the middle is getting crowded. Look at the shape of your map. If it looks more like a column, you probably don't need component-specific tokens. The more it looks like a diamond, the more likely you do, because so many things are changing and switching.
* **Let the name show the tier.** Each tier holds different design decisions, with different uses and purposes, so the names in each tier can be written to suit it.<sup>8</sup> When each tier has its own [naming pattern](naming-pattern.md), a person can tell from the name alone where to look and whether they are meant to use it. The name becomes self-addressing, like an address you can read.
* **Agree on the words.** If your team calls a tier something else, that is okay, as long as everyone agrees, knows what each part is called and knows how to find it.

***

## References

**Parent:** [Design token](../design-token.md)

**Also called:**

* Token architecture: the more technical name, as in "a three-tier design token architecture" in [an article by Brad Frost](https://bradfrost.com/blog/post/the-many-faces-of-themeable-design-systems/#a-three-tiered-token-architecture), who writes about design systems
* Token tiers: the words in [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe, for the levels themselves. Other people say layers

### Related terms and mentions

<details>

<summary>To sort tokens into tiers: what kind of decision does each one hold? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token, in any tier. In some design systems it is the name of the middle tier, so ask which meaning people have in mind
* [Component-specific token](component-specific-token.md): says where in a component a decision goes. A small system may have none, and a component with many variations is a sign that they can help
* [Decision token](decision-token.md): named for how a value is meant to be used. In many systems, people mostly apply the tokens in this tier, and most of the growth is often here too
* [Option token](option-token.md): a value you can choose from. A system with several brands may need a second step here, for each brand's choices
* [Token group](token-group.md): holds related tokens together, like a folder. The shared format for token files uses "structure" for how groups arrange a file, and that is not the same as tiers
* [Token value](token-value.md): the answer a token holds. Values are often typed in at one end of the structure, and are mostly references after that

</details>

<details>

<summary>To let people find the right tier: what does the name have to show? (5)</summary>

* [Component](../component.md): a part you reuse, such as a button. A token's name that starts with a component, or with a group of components, can show that the token is in the last tier
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. It has no rule about tiers, so a token file may not show which tier a token is in, and a name can
* [Naming pattern](naming-pattern.md): the order of the parts in a name. Each tier can have its own, because each one holds different decisions for different people
* [Token name](token-name.md): how people and code ask for a token. When the name shows the tier, people can tell a colour to choose from and a choice the team has made
* [Variation](../design-systems/variation.md): an alternate setup of a component, such as a quiet button. The words for it, such as `neutral.subtle`, can be part of a component-specific token's name

</details>

<details>

<summary>To grow: what can you add without rebuilding? (4)</summary>

* [Brand](brand.md): one kind of theme. Decide which tier holds a brand's choices before the second brand arrives, because it is the place where the values will differ
* [Design system](../design-system.md): can have hundreds of tokens. Drawing them as a map shows where the structure is getting crowded, before you add more
* [Scaling](../systems-thinking/scaling.md): doing more without the same amount of extra work. Tiers help when a new brand changes a few tokens and the components stay as they are
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. A team with several themes may need extra layers in the middle

</details>

<details>

<summary>Backlinks: 16 pages that link to Token structure</summary>

**Design tokens (10):** [Alias token](alias-token.md) · [Brand](brand.md) · [Component-specific token](component-specific-token.md) · [Decision token](decision-token.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Naming pattern](naming-pattern.md) · [Option token](option-token.md) · [Token group](token-group.md) · [Token value](token-value.md)

**Design systems (5):** [Component](../component.md) · [Design system](../design-system.md) · [Theme](../theme.md) · [Variable collection](../design-systems/variable-collection.md) · [Variation](../design-systems/variation.md)

**Systems thinking (1):** [Scaling](../systems-thinking/scaling.md)

</details>

### Further learning

* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "Each component token maps to a system token, which has a concrete reference value." - Theming, Material Web (Google) [https://github.com/material-components/material-web/blob/main/docs/theming/README.md](https://github.com/material-components/material-web/blob/main/docs/theming/README.md)
2. "Primitive (aka Global) tokens", "Semantic tokens" and "Component-specific tokens" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
3. "This naming convention is broken down into three categories: base, component/pattern, functional." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
4. "Fluent uses two layers of tokens." - Design tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/design-tokens](https://fluent2.microsoft.design/design-tokens)
5. "Alias tokens are Fluent’s second token layer and add semantic meaning to the stored values." - Design tokens, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/design-tokens](https://fluent2.microsoft.design/design-tokens)
6. "Base tokens are the lowest level tokens and map directly to a raw value." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
7. "I think about this as tiers of design decisions captured as design tokens." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
8. "Recalling that each tier of our token structure represents different design decisions with different use cases and purposes in our system, let's write token names that are optimized for that!" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
