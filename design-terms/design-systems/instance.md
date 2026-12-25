---
term: Instance
slug: instance
aliases:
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
version_added: 0.1
updated: 2026-12-25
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

The original it is linked to is called the [main component](main-component.md). An instance is locked to match the way that original is built. You can still change some things on it, such as the words on a button. The choices the team has set up for you are its [component properties](component-property.md), such as which [variant](variant.md) (which version) is showing. When the main component changes, its instances can receive the change too.<sup>1</sup>

### Why it matters in design systems

Think about how many times one button appears in a product. If each one was an ordinary copy, a new colour would mean finding and editing every one of them. Because instances are linked, the team changes the button once.

The link is also what makes people fast. Designers, product managers and others take instances of the [components](../component.md) a design systems team has made and customize what they need for the screen they are working on.

Being linked means being limited. In Figma you can change the text, the colours and the effects of an instance, but you can't move the layers (the pieces inside it) or change their order.<sup>2</sup> If something won't move, check whether you are inside an instance. The exception is a [slot](slot.md), an area that the team has left open for your own content.

You can break the link, which is called detaching. In Figma, a detached instance becomes a regular frame, a plain box with layers in it, and no longer receives changes made to the component.<sup>3</sup> Detaching is not bad. People need a safe space to try things. But when the same component is detached again and again, it is telling you something. The component may not fit the work people are doing, its names may not be clear, or it may have a bug.

### Example

You add three instances of a button to a sign-up form. On the first you change the words to "Save", on the second to "Next" and on the third to "Cancel". Later, the design systems team makes the corners of the main component rounder. After the update, all three buttons have rounder corners, and they still say "Save", "Next" and "Cancel".

### Also called

Figma: instance · Sketch: instance<sup>4</sup> · Penpot: component copy, also known as instance.<sup>5</sup> In a design file, the changes you make to one instance are often called overrides.

In code, the same idea is using a component. A developer writes the button once and then uses it in as many places as needed.<sup>6</sup> There the choices are passed in as props, which are the code's version of component properties.

***

### Related terms and mentions

[Component](../component.md) · [Component library](component-library.md) · [Component property](component-property.md) · [Main component](main-component.md) · [Nested component](nested-component.md) · [Slot](slot.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Guide to components in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)
* Code & specs: [Your First Component (React)](https://react.dev/learn/your-first-component)

### Sources

1. "Instances are linked to the main component and receive any updates made to the component." - Guide to components in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)
2. "It’s not possible to make changes to the underlying structure of an instance." - Apply changes to instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances](https://help.figma.com/hc/en-us/articles/360039150733-Apply-overrides-to-instances)
3. "Make the instance a regular frame, while keeping the current layers and properties." - Detach an instance from the component, Figma Learn [https://help.figma.com/hc/en-us/articles/360038665754-Detach-an-instance-from-the-component](https://help.figma.com/hc/en-us/articles/360038665754-Detach-an-instance-from-the-component)
4. "When you create a component, we create both a source and an instance of it." - Components, Sketch documentation [https://www.sketch.com/docs/components-and-styles/components/](https://www.sketch.com/docs/components-and-styles/components/)
5. "Component copy (also known as instance): A duplicate of the main component that inherits its properties." - Components, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/components/](https://help.penpot.app/user-guide/design-systems/components/)
6. "you can define a component once, and then use it in as many places and as many times as you like." - Your First Component, React [https://react.dev/learn/your-first-component](https://react.dev/learn/your-first-component)
