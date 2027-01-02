---
term: Variable collection
slug: variable-collection
aliases:
  - collection
keywords:
  - collection
tags:
  - design-system
level: foundational
depth: core
summary: "A variable collection is a group of related variables in Figma."
tool_names:
  figma: Collection
related:
  - figma-variable
  - mode
  - theme
  - token-structure
  - scoping
  - token-group
child_of: figma-variable
contrasts_with:
  - token-group
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Create and manage variables and collections (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections
    type: design-tool
license: CC-BY-4.0
---

# Variable collection

## Definition

A variable collection is a group of related variables in Figma.

Every [Figma variable](../figma-variable.md), a named and reusable value in Figma, sits in a collection.<sup>1</sup> The collection also holds the [modes](mode.md), the sets of values you can switch between, and every variable in the collection has one value for each of them.<sup>2</sup> You need a Professional, Education, Organization, Government or Enterprise plan to use modes.<sup>3</sup> You can picture a collection as a table. The variables are the rows, and the modes are the columns.

### Why it matters in design systems

A [Figma variable](../figma-variable.md) is a value saved under a name in Figma, a design tool, such as a colour or an amount of space. Open a file with every colour, space and [font size](../typography/font-size.md) in one long list, and it is hard to know where to look. Variable collections split that list into parts that make sense on their own.

They also decide what switches together. A collection can have [modes](mode.md), which are sets of values you can switch between, such as light and dark. A mode belongs to one collection, so everything in the collection changes when you change the mode.

Say your colours change between light and dark, and your sizes change between desktop and mobile. If they are all in one variable collection, you need a mode for every mix: light desktop, light mobile, dark desktop and dark mobile. In two variable collections, you can switch the colours and leave the sizes alone. That keeps the file of a [design system](../design-system.md), the set of related systems that manage a team's design decisions, easier to look after.

### How teams do it

Figma gives examples, and it does not require one way to split your variables into collections. Writers suggest different ones.

| Who | What they suggest |
| --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes), in its help pages | As an example, one collection for text in different languages and another for spacing values<sup>4</sup> |
| [Structuring Variables in Figma](https://dev.to/planetabhi_/structuring-variables-in-figma-32d8), an article by one designer | By level, from raw values to values with a purpose. It uses four collections, and one is for text in different languages<sup>5</sup> |
| [Figma Variables Architecture](https://brainy.ink/paper/figma-variables-architecture), an article from Brainy | By level and by topic. It asks for at least three collections, one for each level,<sup>6</sup> and it keeps colour and spacing apart<sup>7</sup> |

The split can be written down in code too. [Primer](https://github.com/primer/primitives/blob/main/README.md), by GitHub, can store the name of the Figma collection beside a token in its token files.<sup>8</sup>

### Future friendly approach to variable collections

**Give each section of your token map its own collection.** If you have a map of your [token structure](../design-tokens/token-structure.md), how your design decisions are organized and named, think of each section of the map as a collection. The [option tokens](../design-tokens/option-token.md), the full set of choices, can go in one. The values that change with a [theme](../theme.md), the styling decisions for a specific context such as a [brand](../design-tokens/brand.md), can go in others. The tokens for [components](../component.md), the parts you reuse such as buttons, can go in one of their own. This is one way to do it, and Figma does not require it.

These are some of the collections in Future Friendly UI, Sam Gordashko's design system.

| Collection | Its modes | What switches |
| --- | --- | --- |
| `color-themes` | `dark-mode`, `light-mode` | The colours |
| `responsive-themes` | `desktop`, `mobile` | The sizes that depend on the screen |
| `language-themes` | `en`, `fr`, `de`, `nl`, `uk` | The [typefaces](../../programming-terms/fonts/typeface.md) for each [language](../../language-terms/linguistics/language.md): English, French, German, Dutch and Ukrainian |
| `options-primitives` | `primitives` | Nothing, because it has only one mode |

The last row shows that a collection does not need to switch at all. It can simply keep related variables together.

To try this in your own file, start here.

* **Keep things that switch together in one collection.** We put colours that change between light and dark in one, and sizes that change between desktop and mobile in another.
* **Name the collection for what people are about to change.** When you choose a mode for a frame, you hover over the name of a collection and then pick one of its modes.<sup>9</sup> A collection called `color-themes` tells people what they are about to change. A collection called `Collection 1` does not.
* **Be careful when you tidy up.** Deleting a collection also deletes every variable in it.<sup>10</sup>

***

## References

**Parent:** [Figma variable](../figma-variable.md)

**Also called:**

* Collection: Figma's own word, in [its overview of variables](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)

### Related terms and mentions

<details>

<summary>To split your variables: what belongs together? (6)</summary>

* [Component](../component.md): a reusable piece of an interface. The values made for components can have a collection of their own
* [Font size](../typography/font-size.md): the number that sets how large text is. If it changes with the screen and the colours do not, keep the two in separate collections
* [Option token](../design-tokens/option-token.md): a value you can choose from, such as one grey. All of them can go in one collection that has one mode and never switches
* [Style](style.md): a set of settings saved in Figma. A collection holds variables, and it cannot hold a style
* [Token group](../design-tokens/token-group.md): holds related tokens together, like a folder. In Figma, a group is a smaller folder inside a collection, and it has no modes of its own
* [Token structure](../design-tokens/token-structure.md): how tokens are organized and named. Each part of a map of your tokens can become a collection, and Figma does not require that

</details>

<details>

<summary>To decide what switches together: one collection, or several? (8)</summary>

* [Brand](../design-tokens/brand.md): one kind of theme. Each brand can be a mode in one collection, and then everybody sees all the brands
* [Design system](../design-system.md): if its colours change with light and dark and its sizes with the screen, one collection for both needs a mode for every mix
* [Extended collection](extended-collection.md): gives each brand a collection of its own that follows a shared parent. It is only on some Figma plans
* [Language](../../language-terms/linguistics/language.md): a collection can have a mode for each one, such as English and Ukrainian
* [Mode](mode.md): one of the sets of values you can switch between. It belongs to one collection. Switch a frame to it, and only variables from that collection change there
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. The colours that change with it can share a collection, away from sizes that do not
* [Theme dimension](../design-tokens/theme-dimension.md): one switch, such as brand, or light and dark. With a collection for each switch, you do not need a mode for every mix
* [Typeface](../../programming-terms/fonts/typeface.md): the design of the symbols and marks of a script. Its name can be a value in a collection for languages, because each typeface is drawn for some scripts and not for others

</details>

<details>

<summary>Backlinks: 10 pages that link to Variable collection</summary>

**Design systems (5):** [Extended collection](extended-collection.md) · [Figma variable](../figma-variable.md) · [Mode](mode.md) · [Scoping](scoping.md) · [Theme](../theme.md)

**Design tokens (5):** [Brand](../design-tokens/brand.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Option token](../design-tokens/option-token.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Token group](../design-tokens/token-group.md)

</details>

### Further learning

* Design tools: [Create and manage variables and collections (Figma Learn)](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)

## Cited sources

1. "The ID of the collection that contains this variable." - Variable, Figma developer docs [https://developers.figma.com/docs/plugins/api/Variable/](https://developers.figma.com/docs/plugins/api/Variable/)
2. "each mode stores one value per variable" - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
3. "Professional, Education, Organization, Government, and Enterprise plans" - Modes for variables, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
4. "use one collection to localize text in different languages, and another collection for spatial values." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
5. "Organize collections by abstraction levels. You can organize Figma variables into four collections, each serving a distinct purpose." - Structuring Variables in Figma, planetabhi, DEV Community [https://dev.to/planetabhi_/structuring-variables-in-figma-32d8](https://dev.to/planetabhi_/structuring-variables-in-figma-32d8)
6. "Three collections minimum: primitives, semantic, component (or equivalent naming)" - Figma Variables Architecture, Boone, Brainy [https://brainy.ink/paper/figma-variables-architecture](https://brainy.ink/paper/figma-variables-architecture)
7. "one collection per concern, modes for variants of the same concern. Color is one concern. Spacing is one concern." - Figma Variables Architecture, Boone, Brainy [https://brainy.ink/paper/figma-variables-architecture](https://brainy.ink/paper/figma-variables-architecture)
8. "collection the collection that the token is added to within Figma" - Primer Primitives README, Primer (GitHub) [https://github.com/primer/primitives/blob/main/README.md](https://github.com/primer/primitives/blob/main/README.md)
9. "Hover over a variable collection and choose a mode." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
10. "Deleting a variable collection also deletes all of its containing variables." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
