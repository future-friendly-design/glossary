---
term: Sibling component
slug: sibling-component
aliases:
  - sibling components
  - sibling
  - siblings
keywords:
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
updated: 2026-12-26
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

A [variation](variation.md) is an alternate configuration of a [component](../component.md) for a specific use case, such as a button for deleting things. Sibling components are the separate components you get after the split, and they are still related. They belong to the same family, and their names can show that they go together, such as `button-neutral` and `button-danger`. In a design tool, the versions that stay together in one set are [variants](variant.md). After a split, they are not variants of each other any more, but they are still variations of the same idea. A [child component](child-component.md) is related in another way. It is made to go inside its parent, while a sibling can be used on its own.

"Sibling component" is our word for this. Other teams split components too, but we haven't found another design system that uses this name for it.

### Why it matters in design systems

A phone with a thousand settings on one screen can do everything, and nobody can find anything. A [component](../component.md), a reusable piece of an interface, can grow like that. One button with every colour, every size and every [state](interaction-state.md), such as how it looks when a pointer is over it, soon has hundreds of versions. A team can split it into several related components. In this glossary, those are called sibling components.

In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, splitting can help in three ways.

* **The file stays fast.** When you add one copy of a component, Figma loads all the versions in the same set.<sup>1</sup> Smaller sets are lighter.
* **People can see what exists.** Each sibling has its own picture in the list of components, so a designer can see that there is a danger button and doesn't have to open the neutral one to find out.
* **Each one can have only what it needs.** If a danger button never has an icon at the end, that option doesn't have to be there, and nobody can turn it on by mistake.

The cost is that the team has more components to look after. The first two reasons are about the design tool. In code, the whole family may be one component, and that is fine.

### How teams do it

These published design systems and libraries draw the line in different places. Here is what they do with two members of the button family.

| Who | A button for deleting things | A button with only an icon |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/components/button/examples) | A look of the same button<sup>2</sup> | Its own component, icon button<sup>3</sup> |
| [Primer](https://primer.style/product/components/button/), by GitHub | A variant of the same button<sup>4</sup> | [Its own component](https://primer.style/product/components/icon-button/), `IconButton`<sup>5</sup> |
| [shadcn/ui](https://ui.shadcn.com/docs/components/base/button), a library of code | A variant of the same button, `destructive`<sup>6</sup> | A size of the same button, `icon`<sup>7</sup> |
| [Carbon](https://carbondesignsystem.com/components/button/usage/), by IBM | A variant of the same button<sup>8</sup> | On the same page, as one of the kinds of button<sup>9</sup> |

None of these four splits off the button for deleting things. At least two of them make the icon button, which has different parts inside, a component of its own.

### Common mistake

Splitting things that belong together. The resting look and the hover look of a button should stay in one component, because the button moves between them while someone is using it. The same goes for versions that designers often swap while they work, such as a strong and a subtle button in the same row. If you split those, every swap becomes a search.

### Future friendly approach to sibling components

**Split what people never swap, and keep together what they often swap.** In Future Friendly UI, Sam Gordashko's design system, there are two fields for choosing from a list that come without a label, `select-standard` and `select-subtle`. They do the same job. The first always shows its box, which suits a panel full of settings. The second stays plain until you point at it or open it, which suits a toolbar. A designer picks one for the place it will be in, and doesn't swap them later.

The icon-only button is a sibling of the button with a label. It has different parts inside, because there are no words to show. In our code, the two are one button, and they share the same colours.

If one of your components is getting too big, try this.

* **Count, then look inside.** At about 25 versions, ask the question. The more layers (the pieces inside it) a component has, the lower that number can be.
* **Ask whether anyone would swap them.** Designers often change a small button into a medium one, so sizes can stay together. They rarely change a neutral button into a danger button, so those can be separate in the design file, even if they are one button in code.
* **Compare the anatomy.** When the [parts inside](component-anatomy.md) one version are very different from the rest, it can be easier to manage on its own. It is still a sibling.
* **Try a flat name.** `button-neutral` shows the whole name wherever it appears. With `button/neutral`, Figma may show only "neutral", and the designer can't tell what kind of thing it is. A slash suits [child components](child-component.md), which people don't need to pick from a list. Figma itself recommends names with a slash,<sup>10</sup> so if your team already uses them, that is fine too.

It is a choice, not a rule. If one component with all its versions works for your team, keep it.

***

## References

**Parent:** [Component](../component.md)

### Related terms and mentions

<details>

<summary>To decide whether to split a component: what can stay together? (3)</summary>

* [Component anatomy](component-anatomy.md): the parts inside a component. A version with very different parts, such as a button with only an icon, can be easier to manage on its own
* [Interaction state](interaction-state.md): how a component looks while somebody uses it. The resting look and the hover look can stay in one component, because the button moves between them
* [Variant](variant.md): one version in a set. Versions that designers often swap, such as small and medium, can stay in one set, so that a swap is not a search

</details>

<details>

<summary>Before you split: who gets more work, and who gets less? (3)</summary>

* [Component library](component-library.md): the collection a team publishes. Each sibling has a picture of its own there, so a designer can see that there is a danger button
* [Design system](../design-system.md): is looked after by a team. Each split gives them more components
* [Handoff](handoff.md): when a design goes to the people who build it. A split can make their checking quicker, even when it is more work for the design system team

</details>

<details>

<summary>To say how two components are related: is it a sibling? (3)</summary>

* [Child component](child-component.md): made only to go inside one parent. A sibling can be used on its own
* [Parent component](parent-component.md): holds other things. In Figma and on a web page, "siblings" share one parent. In this glossary they are components of the same family
* [Variation](variation.md): one way of setting up a component for a use. The delete button is still a variation of the button after you split it off

</details>

<details>

<summary>Backlinks: 8 pages that link to Sibling component</summary>

**Design systems (7):** [Child component](child-component.md) · [Component](../component.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Handoff](handoff.md) · [Variant](variant.md) · [Variation](variation.md)

**Systems thinking (1):** [Relationship](../systems-thinking/relationship.md)

</details>

### Further learning

* Design tools: [Create and use variants (Figma Learn)](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
* Design tools: [Reduce memory usage in files (Figma Learn)](https://help.figma.com/hc/en-us/articles/360040528173-Reduce-memory-usage-in-files)

## Cited sources

1. "When you add an instance with variants to a file, Figma will import every variant in that component set. Importing large component sets will impact Figma's speed and performance." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
2. "A danger button appears as a final confirmation for a destructive and irreversible action, such as deleting." - Button, Atlassian Design System [https://atlassian.design/components/button/examples](https://atlassian.design/components/button/examples)
3. "For an icon-only button, see icon button." - Button, Atlassian Design System [https://atlassian.design/components/button/examples](https://atlassian.design/components/button/examples)
4. "Danger: Used sparingly for destructive actions, typically prompt a confirmation dialog." - Button, Primer (GitHub) [https://primer.style/product/components/button/](https://primer.style/product/components/button/)
5. "IconButton is used for buttons that show an icon in place of a text label." - IconButton, Primer (GitHub) [https://primer.style/product/components/icon-button/](https://primer.style/product/components/icon-button/)
6. "default" | "outline" | "ghost" | "destructive" | "secondary" | "link" - Button, shadcn/ui documentation [https://ui.shadcn.com/docs/components/base/button](https://ui.shadcn.com/docs/components/base/button)
7. "default" | "xs" | "sm" | "lg" | "icon" | "icon-xs" | "icon-sm" | "icon-lg" - Button, shadcn/ui documentation [https://ui.shadcn.com/docs/components/base/button](https://ui.shadcn.com/docs/components/base/button)
8. "Danger button has three styles: primary, tertiary, and ghost." - Button, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
9. "4. Icon button A. Container B. Icon" - Button, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
10. "We recommend you use the slash-separated convention, such as Component/State or Icon/Name." - Name and organize components, Figma Learn [https://help.figma.com/hc/en-us/articles/360038663994-Name-and-organize-components](https://help.figma.com/hc/en-us/articles/360038663994-Name-and-organize-components)
