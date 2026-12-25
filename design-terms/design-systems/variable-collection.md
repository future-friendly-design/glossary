---
term: Variable collection
slug: variable-collection
aliases:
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
version_added: 0.1
updated: 2026-12-24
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

Open a Figma file with every colour, space and font size in one long list, and it is hard to know where to look. Variable collections split that list into parts that make sense on their own.

They also decide what switches together. A mode belongs to one collection, so everything in the collection changes when you change the mode. Colours that change between light and dark belong in one collection, and sizes that change between desktop and mobile belong in another. Then you can switch the colours and leave the sizes alone.

The name matters too. When you choose a mode for a frame, you hover over the name of a collection and then pick one of its modes.<sup>4</sup> A collection called `color-themes` tells people what they are about to change. A collection called `Collection 1` does not.

If you have a map of your [token structure](../design-tokens/token-structure.md), how your design decisions are organized and named, think of each section of the map as a collection. The [option tokens](../design-tokens/option-token.md), the full set of choices, can go in one. The values that change with a [theme](../theme.md), the styling decisions for a specific context such as a [brand](../design-tokens/brand.md), can go in others. The tokens for [components](../component.md), the parts you reuse such as buttons, can go in one of their own. This is one way to do it, and Figma does not require it.

Be careful when you tidy up. Deleting a collection also deletes every variable in it.<sup>5</sup>

### Example

These are some of the collections in Future Friendly UI, Sam Gordashko's [design system](../design-system.md).

| Collection | Its modes | What switches |
| --- | --- | --- |
| `color-themes` | `dark-mode`, `light-mode` | The colours |
| `responsive-themes` | `desktop`, `mobile` | The sizes that depend on the screen |
| `language-themes` | `en`, `fr`, `de`, `nl`, `uk` | The [typefaces](../../programming-terms/fonts/typeface.md) for each [language](../../language-terms/linguistics/language.md): English, French, German, Dutch and Ukrainian |
| `options-primitives` | `primitives` | Nothing, because it has only one mode |

The last row shows that a collection does not need to switch at all. It can simply keep related variables together.

### Also called

Figma's own word is "collection". It is not the same as a group, which is a smaller folder of variables inside a collection.<sup>6</sup> It is also not a [style](style.md), which saves a set of properties and not a set of variables.

***

### Related terms and mentions

[Brand](../design-tokens/brand.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Component](../component.md) · [Design system](../design-system.md) · [Extended collection](extended-collection.md) · [Figma variable](../figma-variable.md) · [Language](../../language-terms/linguistics/language.md) · [Mode](mode.md) · [Option token](../design-tokens/option-token.md) · [Scoping](scoping.md) · [Style](style.md) · [Theme](../theme.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Token group](../design-tokens/token-group.md) · [Token structure](../design-tokens/token-structure.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Design systems](./)

### Further reading

* Design tools: [Create and manage variables and collections (Figma Learn)](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)

### Sources

1. "The ID of the collection that contains this variable." - Variable, Figma developer docs [https://developers.figma.com/docs/plugins/api/Variable/](https://developers.figma.com/docs/plugins/api/Variable/)
2. "each mode stores one value per variable" - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
3. "Professional, Education, Organization, Government, and Enterprise plans" - Modes for variables, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
4. "Hover over a variable collection and choose a mode." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
5. "Deleting a variable collection also deletes all of its containing variables." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
6. "You can further organize variables by adding them to groups within a collection." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
