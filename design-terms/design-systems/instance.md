---
term: Instance
slug: instance
aliases:
  - instances
  - component instance
  - component copy
  - linked copy
keywords:
  - instances
  - component instance
  - component copy
  - linked copy
tags:
  - design-system
level: foundational
depth: core
summary: "An instance is a linked copy of a component that you can use in your designs."
tool_names:
  figma: Instance
related:
  - main-component
  - component
  - component-property
  - variant
child_of: component
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Guide to components in Figma (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma
    type: design-tool
  - title: "Your First Component (React)"
    url: https://react.dev/learn/your-first-component
    type: code
license: CC-BY-4.0
---

# Instance

## Definition

An instance is a linked copy of a component that you can use in your designs.

The original it is linked to is called the [main component](main-component.md). An instance follows the way that original is built. You can still change some things on it, such as the words on a button, and how much you can change depends on the tool. The choices the team has set up for you are its [component properties](component-property.md), such as which [variant](variant.md) (which version) is showing. When the main component changes, its instances can receive the change too.<sup>1</sup>

### Why it matters in design systems

An instance is a linked copy of a [component](../component.md), a reusable piece of a user interface such as a button. Think about how many times one button appears in a product. If each one was an ordinary copy, a new colour would mean finding and editing every one of them. Because instances are linked, the team changes the button once.

Say you add three instances of a button to a sign-up form. On the first you change the words to "Save", on the second to "Next" and on the third to "Cancel". Later, the design systems team makes the corners of the original button rounder. After the update, all three buttons have rounder corners, and they still say "Save", "Next" and "Cancel".

The link is also what makes people fast. Designers, product managers and others take instances of the components a design systems team has made and customize what they need for the screen they are working on.

Being linked means being limited. Some things on an instance can be changed, and others belong to the original. In a design tool you can break the link, which is called detaching. Then you can change anything, but that copy stops getting updates.

### How teams do it

These design tools all have linked copies. They differ in what you can change on one, and in what is left when you detach it.

| Design tool | What you can change | What it becomes when you detach it |
| --- | --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances) | The text, the colours and the effects, for example.<sup>2</sup> You can't move the layers (the pieces inside it) or change their order<sup>3</sup> | A regular frame, a plain box with layers in it<sup>4</sup> |
| [Sketch](https://www.sketch.com/docs/components-and-styles/overrides/) | The text, colours, images, saved styles and the components inside it.<sup>5</sup> The person who builds the component can switch some of these off<sup>6</sup> | A frame. The original and the other instances stay as they were<sup>7</sup> |
| [Penpot](https://help.penpot.app/user-guide/design-systems/components/) | Specific things, such as a text, a colour or an icon<sup>8</sup> | A group of layers<sup>9</sup> |

Figma has one exception. A [slot](slot.md) is an area that the team has left open for your own content, and there you can add and arrange things without detaching.<sup>10</sup>

### Future friendly approach to instances

**Treat a detached instance as a signal, not as a mistake.** Detaching is not bad. People need a safe space to try things. But when the same component is detached again and again, it is telling you something. The component may not fit the work people are doing, its names may not be clear, or it may have a bug.

Take `button-neutral` in Future Friendly UI, Sam Gordashko's design system. On an instance, you can choose how much the button stands out with `emphasis`, change the words with `label-copy` and pick another icon with `icon-start`. None of that needs detaching. If people detach it anyway, that is worth a conversation.

* **If something won't move, check whether you are inside an instance.** The layer may belong to the main component.
* **When you see a detached copy, ask what the person needed.** The answer can be a missing choice, a clearer name or a bug to fix.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Component copy: the name in [Penpot](https://help.penpot.app/user-guide/design-systems/components/), a design tool

### Related terms and mentions

<details>

<summary>To change something on an instance: what can you do without breaking the link? (4)</summary>

* [Component property](component-property.md): a choice the team has set up for you, such as the words on a button
* [Nested component](nested-component.md): a component used inside another one. It can keep its own settings, apart from those of the instance around it
* [Slot](slot.md): an area left open for your own content. In Figma you can add and arrange things there, which you cannot do in the rest of an instance
* [Variant](variant.md): one version of the component, such as the small one. When you switch to another version, Figma needs matching layer names to keep the changes you made

</details>

<details>

<summary>When the original changes: will your copy change too? (2)</summary>

* [Component library](component-library.md): the collection a team publishes. When the original is in one, you may have to accept the update before your instance changes
* [Main component](main-component.md): the original. Its changes can reach your instance, but not a copy that you have detached

</details>

<details>

<summary>Backlinks: 8 pages that link to Instance</summary>

**Design systems (7):** [Component](../component.md) · [Component library](component-library.md) · [Component property](component-property.md) · [Main component](main-component.md) · [Nested component](nested-component.md) · [Slot](slot.md) · [Variant](variant.md)

**Systems thinking (1):** [Relationship](../systems-thinking/relationship.md)

</details>

### Further learning

* Design tools: [Guide to components in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)
* Code & specs: [Your First Component (React)](https://react.dev/learn/your-first-component)

## Cited sources

1. "Instances are linked to the main component and receive any updates made to the component." - Guide to components in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)
2. "Figma lets you change text, fill, stroke, and effect properties." - Apply changes to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
3. "It’s not possible to make changes to the underlying structure of an instance." - Apply changes to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
4. "Make the instance a regular frame, while keeping the current layers and properties." - Detach an instance from the component, Figma Learn [https://help.figma.com/hc/en-us/articles/360038665754-Detach-an-instance-from-the-component](https://help.figma.com/hc/en-us/articles/360038665754-Detach-an-instance-from-the-component)
5. "You can apply and manage overrides for nested components, colors, text properties, images, and Layer Styles." - Overrides, Sketch documentation [https://www.sketch.com/docs/components-and-styles/overrides/](https://www.sketch.com/docs/components-and-styles/overrides/)
6. "To restrict certain overrides, uncheck the box next to their name." - Overrides, Sketch documentation [https://www.sketch.com/docs/components-and-styles/overrides/](https://www.sketch.com/docs/components-and-styles/overrides/)
7. "Detaching converts the instance to a frame, leaving the source and other instances untouched." - Components, Sketch documentation [https://www.sketch.com/docs/components-and-styles/components/](https://www.sketch.com/docs/components-and-styles/components/)
8. "You will usually need to change specific things (like a text, a color or an icon) in a component while maintaining the inheritance of the rest of it properties." - Components, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/components/](https://help.penpot.app/user-guide/design-systems/components/)
9. "Detach a component copy to unlink it from its Main component and transform it into a group layer." - Components, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/components/](https://help.penpot.app/user-guide/design-systems/components/)
10. "Slots, a type of component property, are flexible areas placed inside main components that let you freely add, resize, and arrange content within an instance without having to detach it." - Create and use slots to build flexible components, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
