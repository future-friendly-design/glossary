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

Each decision is written down as a [design token](../design-token.md), and cross-functional teams are the people with different jobs, such as design, engineering, product and marketing, who build a product together. A token structure has three tiers, and information flows from the top down. [Option tokens](option-token.md) are at the top, [decision tokens](decision-token.md) are in the middle, and [component-specific tokens](component-specific-token.md) come last and are optional. An [alias token](alias-token.md) is not a tier. It is any token whose value references another token, in any tier.

### Why it matters in design systems

If you have to look at one list of a few hundred things, with primitive values, decisions and choices for single parts all mixed in, it becomes very overwhelming. Structure is what sorts that list, so each person can find the part that is meant for them.

It also shapes the [names](token-name.md). I think about this as tiers of design decisions captured as design tokens.<sup>1</sup> Each tier holds different design decisions, with different uses and purposes, so the names in each tier can be written to suit it.<sup>2</sup> That way a name tells you where the token lives in the [design system](../design-system.md), the shared set of parts and rules a team builds with. The name becomes self-addressing, like an address you can read.

The three words in the definition are the goals. Scaling means the system can grow to more brands, products and [themes](../theme.md), which are the sets of styling choices for one brand or setting. Automation means software can carry a change from design into code. Adoption means people on your team actually use it.

Three tiers is the simple picture, and it is often overly simplified. When you map out a real system, it tends to look more complicated, and most of that growth is in the middle. Draw your own map and look at its shape. If it looks more like a column, you probably don't need component-specific tokens. The more it looks like a diamond, the more likely you do, because so many things are changing and switching.

### Examples

**Painting a room.** Think about token structure like painting a room. The primitives, all the options to choose from, are like going to the store and seeing all the paint palettes there. I'm like, holy smokes. Do I even know what kind of colour I want to go? Maybe it's purple. Maybe it's blue. I grab a few options of each. This is the place where I'm going to buy my paint, so I want to make sure I have stuff that works with what I have access to.

Then I bring it home and try it on. At the very minimum, I'm going to tape the paint swatch to the wall and go, do I like this or not? I think about what else is going on in the room. I don't want anything too distracting, and I've got some fabrics around here I really like, so I narrow it down. That to me is the specific use case.

I've decided on a purple theme. This is my decision. I like two or three options that go well with everything, and I mark them, so that when I send someone else to pick up the paint, a contractor or whoever, they know which ones. One gets a heart and one gets a star. We just need a small can of the heart one, because it's only going on one wall. We need lots of the star one, because it's going on everything else. So now the colour has a name with some meaning to it: heart for the wall I love, and star for everything else.

Then the contractors come and the paint is there. I took a marker and drew the heart on the wall I wanted painted the darker colour, and drew the heart on the paint can, so they really got it. The can also has the code for how to mix the paint, which traces all the way back up to the primitives. I could bring that can, or a photograph of it, back to the store and say I need more paint for touch-ups, or I hated this colour and want to shift to a different part of the palette. This is kind of how design systems are structured.

The palettes in the store are your option tokens. The marked paints are your decision tokens. Drawing the heart on the wall is like writing a component-specific token for the people who are building.

**A real chain.** These token names come from Future Friendly UI, Sam Gordashko's design system. Each value in curly braces references the token with that name.

| Tier | Token name | Its value |
| --- | --- | --- |
| Option token | `colors.light.gray.12` | `#202020`, a hard-coded colour (a primitive) |
| The brand's choice | `brand-identity.colors.light.neutral.12` | `{colors.light.gray.12}` |
| Decision token | `mode-color.neutral.on-theme.solid-standard-styling.container` | `{brand-identity.colors.light.neutral.12}` in the light theme |
| Component-specific token | `action.button.neutral.strong.hover.root.background-color` | `{mode-color.neutral.on-theme.solid-standard-styling.container}` |

Read the last name one part at a time. `action` is the group of [components](../component.md), `button` is the component, `neutral` is the variation, `strong` is how much it stands out, `hover` is the moment the pointer is over it, `root` is the button's outer part, and `background-color` is what gets coloured. In the decision token's name, `mode-color` is the set of colours that change between light and dark, `neutral` is the greys, `on-theme` means it is used on the theme's usual background, `solid-standard-styling` is a solid fill at standard strength, and `container` is the shape being filled.

In the dark theme, the decision token references the dark neutral instead, and the chain ends at `colors.dark.gray.12`, which is `#eeeeee`. The button's token does not change at all. In this system, the brand's choice sits between the primitive and the decision, which is one way the three tiers are a simplification.

### Also called

Token architecture is the technical term for the same thing, and design token architecture means the same. Token structure is the simpler way to say it. You may also read about three layers, as in "a three-layer architecture",<sup>3</sup> or about token tiers.<sup>4</sup>

Watch for one other use. The Design Tokens Community Group's format, a W3C community group's specification for token files, also talks about structure when it means the way groups arrange tokens inside a file.<sup>5</sup>

### Common mistake

Treating the three tiers as a rule that every system has to fit. A small system may have no component-specific tokens at all, and a system with several brands or themes may need extra layers in the middle. Start from the decisions your team has to make, then check whether the three tiers describe them.

### In practice

* **Draw the map before you add more tokens.** Mapping is the easier way to understand how your system is structured, and it shows where the middle is getting crowded.
* **Let the name show the tier.** When each tier has its own naming pattern, a person can tell from the name alone where to look and whether they are meant to use it.
* **Agree on the words.** If your team calls a tier something else, that is okay, as long as everyone agrees, knows what each part is called and knows how to find it.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Option token](option-token.md) · [Theme](../theme.md) · [Token name](token-name.md) · [Design tokens](./)

### Further reading

* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "I think about this as tiers of design decisions captured as design tokens." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "Recalling that each tier of our token structure represents different design decisions with different use cases and purposes in our system, let's write token names that are optimized for that!" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "A three-layer architecture should offer the best developer experience." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html](https://martinfowler.com/articles/design-token-based-ui-architecture.html)
4. "Spectrum uses multiple token tiers to represent design decisions at different levels of abstraction." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
5. "Groups organize design tokens into logical collections and provide a hierarchical structure for token files." - Design Tokens Format Module 2025.10, 6. Groups [https://www.designtokens.org/tr/2025.10/format/#x6-groups](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
