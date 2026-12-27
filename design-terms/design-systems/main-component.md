---
term: Main component
slug: main-component
aliases:
  - main components
  - master component
  - component source
  - source component
keywords:
  - main components
  - master component
  - component source
  - source component
tags:
  - design-system
level: foundational
depth: core
summary: "The main component is where you assign the properties that can be configured when someone uses an instance of that component."
tool_names:
  figma: Main component
related:
  - instance
  - component
  - component-property
  - component-library
  - parent-component
child_of: component
contrasts_with:
  - parent-component
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Guide to components in Figma (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma
    type: design-tool
license: CC-BY-4.0
---

# Main component

## Definition

The main component is where you assign the properties that can be configured when someone uses an instance of that component.

It is the original of a [component](../component.md) in a design tool, and an [instance](instance.md) is a linked copy of it. Properties are the choices the team has set up for you, such as the size, and each one is called a [component property](component-property.md). A design tool may let you change other things on an instance too, such as a colour, but the way the component is built comes from the main component. In Figma, the exception is a [slot](slot.md), an area left open for people to fill. People sometimes say "the parent" when they mean the main component, but a [parent component](parent-component.md) is something else, a component that holds other things inside it.

### Why it matters in design systems

If you have ever edited a shared document and seen it change for everyone, you already know how a main component behaves. It is the original of a [component](../component.md), a reusable piece of the interface such as a button, and many people depend on it. If it is shared through a [component library](component-library.md), the collection a team publishes for others, the team often publishes the change first, and then people can accept it in their own files.

It is also where the design systems team makes its promises. Making a main component is like telling every designer who will use it "these are the things you're allowed to change". You decide which [variants](variant.md) (versions) exist, which text can be edited, and which icons can be swapped in. A good set of choices makes the component quick to customize. A missing choice sends people looking for a way around it. If a button has no small size, someone will shrink it by hand, and the next person will do it a little differently.

Because so many designs are linked to it, a change can reach further than you expect. Renaming the layers inside it, which are the pieces it is built from, can undo the changes people have already made to their copies. Figma and Penpot, two design tools, both look at layer names when they decide which of those changes to keep as someone switches from one variant to another.<sup>1</sup><sup>2</sup> That can make a new name a [breaking change](../breaking-change.md), an update that someone else has to fix in the code or in their designs.

### How teams do it

Each of these tools has one original. They use different words for it, and each has its own way of working with it.

| Who | What the original is called | How it works there |
| --- | --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances), a design tool | Main component | You can send a change from a copy back to the original, but only when both are in the same file<sup>3</sup> |
| [Penpot](https://help.penpot.app/user-guide/design-systems/components/), a design tool | Main component | If the original has been deleted, you can use a copy to restore it<sup>4</sup> |
| [Sketch](https://www.sketch.com/docs/components-and-styles/components/), a design tool | Component source | You decide which page it goes on, such as a page called "Components".<sup>5</sup> Until version 2026.4, components in Sketch were called Symbols<sup>6</sup> |
| [React](https://react.dev/learn/your-first-component), a common way of building interfaces in code | The component itself | It is a function, a piece of code that a developer writes and gives a name<sup>7</sup> |

### Future friendly approach to main components

**Decide what people are allowed to change, and set those choices up before they need them.** Say your team makes an avatar, the small round picture that stands for a person. In the main component you set up three properties. The shape can be round or square, it can have a border or no border, and it has three sizes. Two times two times three makes 12 versions, and together they are the original. In Figma, each of those versions is called a variant.

A designer who needs an avatar can leave the main component alone. They add an instance, then choose round, no border and small from the menus. If something looks wrong with the avatar itself, they can go from the instance to the main component. In Figma, right-click the instance and select "Go to main component".<sup>8</sup>

* **Take care when you change one.** Many designs are linked to it, so try the change in a copy of the file first. Do that for a new layer name too.
* **Listen for missing choices.** When people keep looking for a way around the component, the main component is the place to add what they need.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Component source: the name in [Sketch](https://www.sketch.com/docs/components-and-styles/components/), a design tool
* Master component: an older name. [Figma changed it in its tools for developers](https://developers.figma.com/docs/plugins/updates/2020/07/07/version-1-update-16/) in 2020

### Related terms and mentions

<details>

<summary>To set up a main component: what can people change on their copies? (3)</summary>

* [Component property](component-property.md): one thing people are allowed to change, such as the size. You set it up on the main component, and they choose a value on their copy
* [Slot](slot.md): an area left open for other content. In Figma, people can add and move things there, and their copy stays linked
* [Variant](variant.md): one version of the component in a set. If the set has no small button, somebody may shrink the medium one by hand

</details>

<details>

<summary>Before you change a main component: who gets the change, and what can they lose? (3)</summary>

* [Breaking change](../breaking-change.md): an update that other people have to fix, in code or in their designs. A new layer name can be one, so try it in a copy of the file first
* [Component library](component-library.md): the collection a team publishes. When the main component is in one, people in other files often get your change only after you publish it and they accept it
* [Instance](instance.md): a linked copy. After a layer in the original gets a new name, people can lose their changes when they switch to another variant

</details>

<details>

<summary>To talk about the original: do people mean the same thing? (2)</summary>

* [Parent component](parent-component.md): a component that holds other things inside it. Some people say "the parent" when they mean the main component
* [Source of truth](../source-of-truth.md): the place a team trusts for the current version of a decision. For your team that can be the code, and not the main component in the design file

</details>

<details>

<summary>Backlinks: 10 pages that link to Main component</summary>

**Design systems (9):** [Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Component property](component-property.md) · [Instance](instance.md) · [Parent component](parent-component.md) · [Slot](slot.md) · [Source of truth](../source-of-truth.md) · [Variant](variant.md)

**Systems thinking (1):** [Relationship](../systems-thinking/relationship.md)

</details>

### Further learning

* Design tools: [Guide to components in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)

## Cited sources

1. "The layer names of the current instance and the variant or instance you’re selecting must match." - Apply changes to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
2. "Changing any of these (e.g., renaming or grouping a layer) breaks the connection, but reverting the change will restore it." - Variants, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/variants/](https://help.penpot.app/user-guide/design-systems/variants/)
3. "You can only push changes if the main component is in the same file as the instance." - Apply changes to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
4. "If a main component has been deleted and you have access to a copy of it, you can use the copy to restore its main." - Components, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/components/](https://help.penpot.app/user-guide/design-systems/components/)
5. "You can also create or choose a Group for it, and decide which Page its source goes on: the current page, another page in your document, or a “Components” page" - Components, Sketch documentation [https://www.sketch.com/docs/components-and-styles/components/](https://www.sketch.com/docs/components-and-styles/components/)
6. "Before Ghent (2026.4), components were called Symbols." - Components, Sketch documentation [https://www.sketch.com/docs/components-and-styles/components/](https://www.sketch.com/docs/components-and-styles/components/)
7. "React components are regular JavaScript functions" - Your First Component, React [https://react.dev/learn/your-first-component](https://react.dev/learn/your-first-component)
8. "Right-click any instance and select Go to main component" - Create and insert component instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150173-Create-and-insert-component-instances](https://help.figma.com/hc/en-us/articles/360039150173-Create-and-insert-component-instances)
