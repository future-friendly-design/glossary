---
term: Design element
slug: design-element
aliases:
  - design elements
tags:
  - design-system
level: foundational
depth: core
summary: "Design elements refer to the anatomic parts used by designers in their tool of choice."
tool_names:
  figma: Layer
  html: Element
related:
  - component-anatomy
  - component
  - design-token
  - parent-component
child_of: component-anatomy
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Layers 101: Get started with layers (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers
    type: design-tool
license: CC-BY-4.0
---

# Design element

## Definition

Design elements refer to the anatomic parts used by designers in their tool of choice.

Anatomic parts are the pieces a [component](../component.md) is made of, and together they are its [component anatomy](component-anatomy.md). The main kinds are containers (boxes that hold other things), text, icons and other shapes. Motion is one as well, when a component moves. A finished component can be a design element too, when it is placed inside a bigger one.

### Why it matters in design systems

Try to give a word round corners. You can't, because corners belong to a box and a word doesn't have any. Each kind of element has a limited number of things you can decide about it.

That limit is useful. It turns "how should this look?" into a short list of questions, and it tells you which [design tokens](../design-token.md) you need. A design token is a named design decision, and it only makes sense on an element that can use it. These are the three kinds people talk about most.

| Element | What you can usually decide |
| --- | --- |
| Container | Background colour, border, round corners, shadow, the space inside it and between its [children](child-component.md) |
| Text | [Font](../../programming-terms/fonts/font.md), size, [line height](../typography/line-height.md), colour |
| Icon or other shape | Colour, size |

If a decision doesn't fit any element in your design, you don't need a token for it yet.

### Example

A small tag that says "New", with a star in front of it, has three design elements: a container, a text element and an icon. To make the tag green, you make up to three decisions, one for the background, one for the word and one for the star. They are often chosen to work together, but they are separate.

An icon looks like one element, and there are usually two inside it. The drawn shape sits in a container that you can't see. In many icons, the colour goes on the shape and not on the container. If you colour an icon and get a coloured square, you selected the container.

### Also called

Figma: layer. A design in Figma is usually a combination of shapes, text and other layers.<sup>1</sup> The container is most often a frame, and the drawn shape in an icon is a vector.

In HTML, the code that gives a web page its structure, the word is element, such as a paragraph or a button. The two don't match one to one. Something that takes three layers in a design tool can be one element in code.

***

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Composed component](composed-component.md) · [Design token](../design-token.md) · [Font](../../programming-terms/fonts/font.md) · [Line height](../typography/line-height.md) · [Parent component](parent-component.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Design systems](./)

### Further reading

* Design tools: [Layers 101: Get started with layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)

### Sources

1. "You’ll usually create designs from a combination of shapes, text, and other layers." - Layers 101: Get started with layers, Figma Learn [https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)
