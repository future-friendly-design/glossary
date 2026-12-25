---
term: Token structure
slug: token-structure
aliases:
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
version_added: 0.1
updated: 2026-12-24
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

Each decision is written down as a [design token](../design-token.md), and cross-functional teams are the people with different jobs, such as design, engineering, product and marketing, who build a product together. A token structure often has three tiers, and information flows from the top down. [Option tokens](option-token.md) are at the top: all the options you have to choose from. [Decision tokens](decision-token.md) are in the middle: the decisions you have made, named for their intended use and shared with cross-functional teams. [Component-specific tokens](component-specific-token.md) come last. They are optional and written for developers and machines. An [alias token](alias-token.md) is not a tier. It is any token whose value references another token, in any tier.

### Why it matters in design systems

If you have to look at one list of a few hundred things, with primitive [values](token-value.md) (values typed straight in, such as a colour code), decisions and choices for single components all mixed in, it becomes very overwhelming. Token structure is what sorts that list, so each person can find the part that is meant for them.

It also shapes the [names](token-name.md). Think about this as tiers of design decisions captured as design tokens.<sup>1</sup> Each tier holds different design decisions, with different uses and purposes, so the names in each tier can be written to suit it.<sup>2</sup> That way a name tells you where the token lives in the [design system](../design-system.md), a set of related systems that manage the design decisions shared across teams, tools and technologies. The name becomes self-addressing, like an address you can read.

The three words in the definition are the goals. Scaling means the system can grow to more [brands](brand.md), products and [themes](../theme.md), which are the styling decisions for a specific context, such as a brand, platform or user preference. Automation means software can carry a change from design into code. Adoption means people on your team actually use it.

### Examples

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

Read the last name one part at a time. `action` is the group of [components](../component.md), `button` is the component, `neutral` is the variation, `strong` is how much it stands out, `hover` is the moment the pointer is over it, `root` is the button's outer part, and `background-color` is what gets coloured. In the decision token's name, `mode-color` is the set of colours that change between light and dark, `neutral` is the greys, `on-theme` means it is used on the theme's usual background, `solid-standard-styling` is a solid fill at standard strength, and `container` is the shape being filled.

In the dark theme, the decision token references the dark neutral instead, and the chain ends at `colors.dark.gray.12`, which is `#eeeeee`. The button's token does not change at all. In this system the first tier has two steps, the primitive and the brand's choice, which is one way the three tiers are a simplification.

### Also called

Token architecture is the technical term for the same thing, and design token architecture means the same. Token structure is the simpler way to say it. You may also read about three layers, as in "a three-layer architecture",<sup>3</sup> or about token tiers.<sup>4</sup>

Watch for one other use. The [Design Tokens Community Group](design-tokens-community-group.md)'s format, a W3C community group's specification for token files, also talks about structure when it means the way [groups](token-group.md) arrange tokens inside a file.<sup>5</sup>

### Common mistake

Treating the three tiers of a token structure as a rule that every system has to fit. Three tiers is the simple picture, and it is often overly simplified. When you map out a real system, it tends to look more complicated, and most of that growth is in the middle. A small system may have no component-specific tokens at all, and a system with several themes may need extra layers in the middle. One with several brands may need an extra layer in the first tier, for each brand's choices. Start from the decisions your team has to make, then check whether the three tiers describe them.

### In practice

* **Draw the map before you add more tokens.** Mapping is the easier way to understand how your system is structured, and it shows where the middle is getting crowded. Look at the shape of your map. If it looks more like a column, you probably don't need component-specific tokens. The more it looks like a diamond, the more likely you do, because so many things are changing and switching.
* **Let the name show the tier.** When each tier has its own [naming pattern](naming-pattern.md), a person can tell from the name alone where to look and whether they are meant to use it.
* **Agree on the words.** If your team calls a tier something else, that is okay, as long as everyone agrees, knows what each part is called and knows how to find it.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Naming pattern](naming-pattern.md) · [Option token](option-token.md) · [Theme](../theme.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token value](token-value.md) · [Variable collection](../design-systems/variable-collection.md) · [Design tokens](./)

### Further reading

* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "I think about this as tiers of design decisions captured as design tokens." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "Recalling that each tier of our token structure represents different design decisions with different use cases and purposes in our system, let's write token names that are optimized for that!" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "A three-layer architecture should offer the best developer experience." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html](https://martinfowler.com/articles/design-token-based-ui-architecture.html)
4. "Spectrum uses multiple token tiers to represent design decisions at different levels of abstraction." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
5. "Groups organize design tokens into logical collections and provide a hierarchical structure for token files." - Design Tokens Format Module 2025.10, 6. Groups [https://www.designtokens.org/tr/2025.10/format/#x6-groups](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
