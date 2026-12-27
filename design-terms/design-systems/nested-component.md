---
term: Nested component
slug: nested-component
aliases:
  - nested components
  - nested instance
  - nested instances
keywords:
  - nested components
  - nested instance
  - nested instances
tags:
  - design-system
level: intermediate
depth: core
summary: "A nested component is any standalone component that is currently being used within a composed component."
tool_names:
  figma: Nested instance
related:
  - composed-component
  - child-component
  - parent-component
  - component
child_of: component
contrasts_with:
  - child-component
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Explore component properties: expose nested instances (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties
    type: design-tool
license: CC-BY-4.0
---

# Nested component

## Definition

A nested component is any standalone component that is currently being used within a composed component.

Standalone means it works without the others. A [composed component](composed-component.md) is one that is built from other parts. So "nested" only tells you where a [component](../component.md) is right now, not what it is. The same button is nested when it sits in a pop-up window, and it is just a button when it sits on a page.

A nested component is different from a [child component](child-component.md). A child is created with the sole purpose of being placed within its [parent](parent-component.md). Some tools, such as Figma, use "nested" for both.

### Why it matters in design systems

You have probably seen a small "x" that closes a window, and the same "x" that clears a search box. A team doesn't need to design it twice. It can put the one it already has inside both. Then it is a nested component: a [component](../component.md), or reusable piece, that works on its own and is being used inside a bigger one.

Nesting helps a [design system](../design-system.md), the set of related systems that manage a team's design decisions, to stay small. It also tells you where to make a change. A nested component can keep its own settings and its own styling, so if every close button should be rounder, you change the button, and the places where it is nested can follow.

There can be a cost. In Figma, a component brings all of its [variants](variant.md) with it, which are the versions you can choose from.<sup>1</sup> If a button has 100 variants, a table row with one small button in it brings all 100 along.

### How teams do it

A team can choose exactly what is nested inside a component, or leave a space for other people to fill. Tools have their own ways to leave that space.

| Where | How you put something of your own inside |
| --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma), a design tool | A slot, an area in the component where you can add and arrange content<sup>2</sup> |
| [Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots), a set of web technologies | Also called a slot. It has a name, and you fill it when you use the component<sup>3</sup> |
| [Angular](https://angular.dev/guide/components/content-projection), a set of tools for building web applications | A placeholder called `ng-content`, which marks where your content goes<sup>4</sup> |
| [Radix Primitives](https://www.radix-ui.com/primitives/docs/guides/composition), a library of code | A setting called `asChild`. Your own component takes the place of the part that would be there, and gets its behaviour<sup>5</sup> |

Nathan Curtis, who writes about design systems, separates the two kinds of piece in a similar way to this page. A button, an icon or an image is nested and generic. A subcomponent, his word for a child component, is more specific.<sup>6</sup>

### Future friendly approach to nested components

**Use the piece you already have, and name it for the job it does there.** In Future Friendly UI, Sam Gordashko's design system, `form-number-field` is a box for typing a number, with a minus and a plus beside it. The minus and the plus are both the system's icon-only button, placed inside the field. In the field's layers, the named pieces inside it, they are called `decrement` and `increment`, for the job they do there.

They are nested because the icon-only button has a life of its own. It also closes a pop-up window, for example, or sits alone on a page. Each one also keeps its own [state](interaction-state.md), so when the number reaches its limit, the plus can be switched off while the minus still works.

Before you nest a component many times in Figma, try checking what is inside it. If it brings a lot of variants along, a smaller set may be a better choice.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Nested instance: the name in [Figma](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties), for a linked copy that sits inside another component

### Related terms and mentions

<details>

<summary>To say what a piece is: is it nested, or a child? (3)</summary>

* [Child component](child-component.md): made only to go inside one parent. A nested component also works on its own, like a close button
* [Composed component](composed-component.md): built from other parts. A button is nested only while it sits inside one
* [Parent component](parent-component.md): holds other things and sets rules for them, such as the space around a nested button. The button can keep its own styling

</details>

<details>

<summary>To change a nested component: where do you make the change? (2)</summary>

* [Instance](instance.md): a linked copy. In Figma, that is what you place inside, so you change the original button and the places where it is nested can follow
* [Interaction state](interaction-state.md): how a component looks while somebody uses it. You can set it on each nested button, so in a number field the plus can be disabled while the minus works

</details>

<details>

<summary>Before you nest a component many times: what do you save, and what does it cost? (2)</summary>

* [Design system](../design-system.md): has fewer pieces to look after when one close button is used in a window and in a search box
* [Variant](variant.md): one version of a component. In Figma, a small button in a table row brings all of its variants into the file, so a button with fewer of them may be a better choice

</details>

<details>

<summary>Backlinks: 7 pages that link to Nested component</summary>

**Design systems (7):** [Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Composed component](composed-component.md) · [Instance](instance.md) · [Interaction state](interaction-state.md) · [Variant](variant.md)

</details>

### Further learning

* Design tools: [Explore component properties: expose nested instances (Figma Learn)](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)

## Cited sources

1. "When you add an instance with variants to a file, Figma will import every variant in that component set." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
2. "Slots, a type of component property, are flexible areas placed inside main components that let you freely add, resize, and arrange content within an instance without having to detach it." - Create and use slots to build flexible components in Figma Design, Figma Learn [https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma](https://help.figma.com/hc/en-us/articles/38231200344599-Use-slots-to-build-flexible-components-in-Figma)
3. "Slots are identified by their name attribute, and allow you to define placeholders in your template that can be filled with any markup fragment you want when the element is used in the markup." - Using templates and slots, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots)
4. "You can use the `<ng-content>` element as a placeholder to mark where content should go" - Content projection with ng-content, Angular documentation [https://angular.dev/guide/components/content-projection](https://angular.dev/guide/components/content-projection)
5. "When asChild is set to true, Radix will not render a default DOM element, instead cloning the part's child and passing it the props and behavior required to make it functional." - Composition, Radix Primitives documentation [https://www.radix-ui.com/primitives/docs/guides/composition](https://www.radix-ui.com/primitives/docs/guides/composition)
6. "Beyond simple nested yet generic components like a Button or Icon or Image, subcomponents are more specific" - Subcomponents, Nathan Curtis [https://nathanacurtis.substack.com/p/subcomponents-753ce9f6600a](https://nathanacurtis.substack.com/p/subcomponents-753ce9f6600a)
