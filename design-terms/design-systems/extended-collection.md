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
updated: 2026-12-26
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

## References

**Parent:** [Variable collection](variable-collection.md)

**Also called:**

* Extended variable collection: the name in [Figma's documentation for developers](https://developers.figma.com/docs/plugins/api/VariableCollection/)

### Related terms and mentions

<details>

<summary>To set up several brands: is this the right tool? (4)</summary>

* [Brand](../design-tokens/brand.md): one kind of theme. Each brand can have an extended collection, so the people who work on one brand do not have to scroll past the others
* [Design system](../design-system.md): with one shared parent, its team changes a grey once, and every brand without its own grey follows. If nearly every value is different, a separate collection may be easier to understand
* [Mode](mode.md): one of the sets of values you can switch between. Brands can be modes in one collection too. More Figma plans have them, with a limit on how many, and everybody sees every brand
* [Theme](../theme.md): the styling decisions for one context. An extended collection is one place in Figma to keep them, and it is not the theme

</details>

<details>

<summary>To change values for a brand: what does an extended collection not allow? (2)</summary>

* [Figma variable](../figma-variable.md): a value saved under a name. You can change its value for a brand, and you cannot add a new variable, so it has to go in the parent
* [Scoping](scoping.md): limits where a variable shows up. You can change it only in the parent, and then it changes for every brand

</details>

<details>

<summary>Backlinks: 7 pages that link to Extended collection</summary>

**Design systems (6):** [Design system](../design-system.md) · [Figma variable](../figma-variable.md) · [Mode](mode.md) · [Scoping](scoping.md) · [Theme](../theme.md) · [Variable collection](variable-collection.md)

**Design tokens (1):** [Brand](../design-tokens/brand.md)

</details>

### Further learning

* Code & specs: [ExtendedVariableCollection (Figma developer docs)](https://developers.figma.com/docs/plugins/api/ExtendedVariableCollection/)
* Design tools: [Extend a variable collection (Figma Learn)](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)

## Cited sources

1. "An extended collection is tied to its parent collection and will inherit updates made to any variables that have not been explicitly overridden." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
2. "Education (K-12), Government, and Enterprise plans" - Extend a variable collection, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
3. "You cannot add additional variables or modes, or change a variable’s description or scope from an extended collection." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
4. "click Reset change to revert the override back to the parent collection’s values." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
5. "Up to 10 modes per collection" and "Up to 20 modes per collection" - Figma plans and features, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/360040328273-Figma-plans-and-features](https://help.figma.com/hc/en-us/articles/360040328273-Figma-plans-and-features)
6. "For color variables, the color value and opacity are considered a single entity when it comes to overrides in extended collections." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
7. "Accepting the library updates will remove any previously set variable modes from your designs." - Extend a variable collection, Figma Learn [https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection](https://help.figma.com/hc/en-us/articles/36346281624471-Extend-a-variable-collection)
