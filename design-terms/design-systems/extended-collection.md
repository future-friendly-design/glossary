---
term: Extended collection
slug: extended-collection
aliases:
  - extended variable collection
  - extended collections
keywords:
  - extended variable collection
  - extended collections
tags:
  - design-system
level: intermediate
depth: deep
summary: "An extended collection is a variable collection in Figma that keeps its connection to a parent collection and changes only the values that are different."
tool_names:
  figma: Extended collection
related:
  - variable-collection
  - mode
  - figma-variable
  - theme
  - scoping
child_of: variable-collection
contrasts_with:
  - theme
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "ExtendedVariableCollection (Figma developer docs)"
    url: https://developers.figma.com/docs/plugins/api/ExtendedVariableCollection/
    type: code
  - title: "Extend a variable collection (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection
    type: design-tool
license: CC-BY-4.0
---

# Extended collection

## Definition

An extended collection is a variable collection in Figma that keeps its connection to a parent collection and changes only the values that are different.

A [variable collection](variable-collection.md) is a group of related [variables](../figma-variable.md), named values you can reuse. When you extend a collection, the new one starts with everything the parent has. A value you change is called an override. Everything you leave alone keeps following the parent.<sup>1</sup>

You can only use it on some Figma plans. On 25 December 2026, Figma's help page listed Enterprise, Education (K-12) and Government.<sup>2</sup>

### Why it matters in design systems

Imagine a company with ten [brands](../design-tokens/brand.md) that share one [design system](../design-system.md), the set of related systems that manage a team's design decisions. The buttons, the spacing and the greys are the same, and only the brand colour is different. In Figma, a design tool, those values are saved as [variables](../figma-variable.md), named values you can reuse, and a collection is a group of them.

You could copy the whole collection for each brand. Then a change to the shared grey has to be made ten times, and sooner or later one brand is missed.

Another way is to use [modes](mode.md), sets of values you can switch between. Give each brand a mode in one collection, and it works. The trouble is that everybody sees everything. Someone who only ever works on brand A still has to scroll past the other nine.

An extended collection is a third way. It stays connected to a parent collection, and it changes only the values that are different. Each brand gets a collection of its own, so the people on brand A only need to look at brand A's. When the shared grey changes in the parent, all ten brands get the new grey, and each keeps its own brand colour.

### Common mistake

Trying to add something new to an extended collection. The names, the modes and the order all come from the parent, and you cannot add a variable or a mode of your own. You can't change a variable's description or its [scoping](scoping.md) either, the setting that limits where it shows up.<sup>3</sup> If Brand B needs a variable that Brand A doesn't have, it has to be added to the parent, and then every brand gets it. So work out what all the brands have in common before you decide which collection is the parent.

### Future friendly approach to extended collections

**Put what the brands share in the parent, and change as little as you can in each brand.** This is a made-up parent collection for one brand, and an extended collection for a second brand. The colours are from Radix Colors, a free set of colours.

| Variable | Parent, Brand A | Extended, Brand B | What happened |
| --- | --- | --- | --- |
| `signature/9` | blue, `#0090ff` | violet, `#6e56cf` | Brand B overrides it |
| `neutral/9` | grey, `#8d8d8d` | grey, `#8d8d8d` | It follows the parent |

If the parent's grey is changed, Brand B's grey changes too. If the parent's blue is changed, Brand B stays violet. You can undo an override at any time, and the value goes back to the parent's.<sup>4</sup>

If you think extended collections could suit your team, try this.

* **Check your plan first.** If your company is not on one of the plans that have extended collections, you can use modes on the Professional and Organization plans. Check how many you can have, because the number depends on your plan. On 25 December 2026 it was up to 10 in each collection on Professional and up to 20 on Organization.<sup>5</sup>
* **Compare how much really changes.** If a second brand only has a different colour, extending fits well. If nearly every value is different, there is not much left to follow, and a separate collection may be easier to understand.
* **Watch colours that are partly see-through.** In an override, a colour and its opacity count as one value. If you change only the opacity, that variable stops following the parent's colour as well.<sup>6</sup>
* **Plan the move.** If your brands are already set up as modes, moving them clears the modes that were set on your designs once people accept the library update, and they have to be chosen again.<sup>7</sup> Pick a quiet week and tell the people who use the library.

***

### Also called

Figma's help pages say extended collection, and its developer documentation says extended variable collection. You may hear people say overrides, which are the changed values inside it. Code can work in a similar way. [Primer](https://github.com/primer/primitives/blob/main/README.md), GitHub's design system, can make a new mode in its token files by listing only what changes from the main one, and it calls that overrides too.<sup>8</sup>

An extended collection is not a [theme](../theme.md), which is the styling decisions for a context such as a brand. It is one place in Figma to keep a theme's values.

### Related terms and mentions

[Brand](../design-tokens/brand.md) · [Design system](../design-system.md) · [Figma variable](../figma-variable.md) · [Mode](mode.md) · [Scoping](scoping.md) · [Theme](../theme.md) · [Variable collection](variable-collection.md) · [Design systems](./)

### Further reading

* Code & specs: [ExtendedVariableCollection (Figma developer docs)](https://developers.figma.com/docs/plugins/api/ExtendedVariableCollection/)
* Design tools: [Extend a variable collection (Figma Learn)](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)

### Sources

1. "An extended collection is tied to its parent collection and will inherit updates made to any variables that have not been explicitly overridden." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
2. "Education (K-12), Government, and Enterprise plans" - Extend a variable collection, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
3. "You cannot add additional variables or modes, or change a variable’s description or scope from an extended collection." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
4. "click Reset change to revert the override back to the parent collection’s values." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
5. "Up to 10 modes per collection" and "Up to 20 modes per collection" - Figma plans and features, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/360040328273-Figma-plans-and-features](https://help.figma.com/hc/en-us/articles/360040328273-Figma-plans-and-features)
6. "For color variables, the color value and opacity are considered a single entity when it comes to overrides in extended collections." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
7. "Accepting the library updates will remove any previously set variable modes from your designs." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
8. "We added a way to create a mode by only including the changes from the main mode. We call this overrides" - Primer Primitives README, Primer (GitHub) [https://github.com/primer/primitives/blob/main/README.md](https://github.com/primer/primitives/blob/main/README.md)
