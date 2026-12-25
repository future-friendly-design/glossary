---
term: Sibling component
slug: sibling-component
aliases:
  - sibling components
  - sibling
  - siblings
tags:
  - design-system
level: intermediate
depth: deep
summary: "When a component has many variations, it can be split into sibling components."
related:
  - component
  - variant
  - component-library
  - child-component
child_of: component
contrasts_with:
  - variant
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Create and use variants (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants
    type: design-tool
  - title: "Reduce memory usage in files (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360040528173-Reduce-memory-usage-in-files
    type: design-tool
license: CC-BY-4.0
---

# Sibling component

## Definition

When a component has many variations, it can be split into sibling components.

A variation is an alternate configuration of a [component](../component.md) for a specific use case, such as a button for deleting things. Sibling components are the separate components you get after the split, and they are still related. They belong to the same family, and they are named so that anyone can see they go together. Often the names start the same way, such as `button-neutral` and `button-danger`. In a design tool, the versions that stay together in one set are [variants](variant.md). After a split, they are not variants of each other any more, but they are still variations of the same idea.

### Why it matters in design systems

A phone with a thousand settings on one screen can do everything, and nobody can find anything. A component can grow like that. One button with every colour, every size and every [state](interaction-state.md) soon has hundreds of versions.

Splitting it helps in three ways.

* **The file stays fast.** When you add one copy of a component, Figma loads all the versions in the same set.<sup>1</sup> Smaller sets are lighter.
* **People can see what exists.** Each sibling has its own picture in the list of components, so a designer can see that there is a danger button and doesn't have to open the neutral one to find out.
* **Each one can have only what it needs.** If a danger button never has an icon at the end, that option doesn't have to be there, and nobody can turn it on by mistake. The cost is that the team has more components to look after.

The split is mostly for the design tool. In code, the whole family may be one component, and that is fine.

### Example

In Future Friendly UI, Sam Gordashko's [design system](../design-system.md), there are two fields for choosing from a list that come without a label, `select-standard` and `select-subtle`. They do the same job. The first always shows its box, which suits a panel full of settings. The second stays plain until you point at it or open it, which suits a toolbar. A designer picks one for the place it will be in, and doesn't swap them later.

The icon-only button is a sibling of the button with a label. It has different parts inside, because there are no words to show. In code, the two are one button, and they share the same colours.

### Also called

**Sibling** has another meaning that is more common. In Figma, siblings are objects contained within the same [parent](parent-component.md).<sup>2</sup> On a web page, siblings are on the same level under the same parent.<sup>3</sup> The label and the icon inside a button are siblings in that sense. Here the word is about a family of components in a library, and siblings don't have to be used together.

### Common mistake

Splitting things that belong together. The resting look and the hover look of a button should stay in one component, because the button moves between them while someone is using it. The same goes for versions that designers often swap while they work, such as a strong and a subtle button in the same row. If you split those, every swap becomes a search.

### In practice

* **Count, then look inside.** At about 25 versions, ask the question. The more layers (the pieces inside it) a component has, the lower that number should be.
* **Ask whether anyone would swap them.** Designers often change a small button into a medium one, so sizes can stay together. They rarely change a neutral button into a danger button, so those can be separate.
* **Compare the anatomy.** When the [parts inside](component-anatomy.md) one version are very different from the rest, it can be easier to manage on its own. It is still a sibling.
* **Use a flat name.** `button-neutral` shows the whole name wherever it appears. With `button/neutral`, Figma may show only "neutral", and the designer can't tell what kind of thing it is. A slash suits [child components](child-component.md), which people don't need to pick from a list.

***

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Handoff](handoff.md) · [Interaction state](interaction-state.md) · [Parent component](parent-component.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Create and use variants (Figma Learn)](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
* Design tools: [Reduce memory usage in files (Figma Learn)](https://help.figma.com/hc/en-us/articles/360040528173-Reduce-memory-usage-in-files)

### Sources

1. "When you add an instance with variants to a file, Figma will import every variant in that component set. Importing large component sets will impact Figma's speed and performance." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
2. "Siblings are objects that are contained within the same parent." - Parent, child, and sibling relationships, Figma Learn [https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
3. "Sibling nodes: Nodes that sit on the same level under the same parent node in the DOM tree." - DOM scripting introduction, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting)
