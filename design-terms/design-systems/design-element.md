---
term: Design element
slug: design-element
aliases:
  - design elements
keywords:
  - design elements
  - Layer
  - Element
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
updated: 2026-12-26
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

Anatomic parts are the pieces a [component](../component.md), a reusable piece of an interface such as a button, is made of. Together they are its [component anatomy](component-anatomy.md). Common kinds are containers (boxes that hold other things), text, icons and other shapes. Motion can be one as well, when a component moves. A finished component can be a design element too, when it is placed inside a bigger one.

### Why it matters in design systems

Try to give a word round corners. You can't, because corners belong to a box and a word doesn't have any. The box and the word are two design elements, the basic parts a design is made of. A design property is one thing you can decide about how something looks, such as its colour, its size or its round corners. Each type of design element has a limited number of design properties that can be configured to control their styling. A design property is not the same as a [component property](component-property.md), which is a choice people can change on a component, such as its size or whether it shows an icon.

That limit is useful. It turns "how should this look?" into a short list of questions. In a design system, the set of related systems that manage a team's design decisions, it can also show you which [design tokens](../design-token.md) you need. A design token is a named design decision, and it only makes sense on an element that can use it. Here are three common kinds.

| Element | What you can usually decide |
| --- | --- |
| Container | Background colour, border, round corners, shadow, the space inside it and between its [children](child-component.md), the things it holds |
| Text | [Font](../../programming-terms/fonts/font.md), size, [line height](../typography/line-height.md), colour |
| Icon or other shape | Colour, size |

If a decision doesn't fit any element in your design, you probably don't need a token for it yet.

### How teams do it

Many people use the word "element" for the basic pieces of a design, and they don't all count the same pieces.

| Who | What the elements are |
| --- | --- |
| [Subframe](https://docs.subframe.com/design/elements), a design tool | Four kinds: stack (a container), text, icon and image<sup>1</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/overview/), a design system by IBM | When it names a colour token, the thing that gets the colour, such as the background, the text or the border<sup>2</sup> |
| [Atomic Design](https://atomicdesign.bradfrost.com/chapter-2/), a method by Brad Frost | Its smallest pieces, called atoms, include whole working pieces, such as a label, an input or a button<sup>3</sup> |
| [Interaction Design Foundation](https://ixdf.org/literature/topics/visual-design), a design school | Qualities you can see, not parts: line, shape, white space, volume, value, colour and texture<sup>4</sup> |

The last meaning is the one you may have learned in an art or graphic design class. If a conversation gets confusing, ask whether "element" means a part or a quality.

### Future friendly approach to design elements

**Look for the elements first, then make one decision at a time for each.** We also call them parts, because a component is a small system and these are the parts of it.

A small tag that says "New", with a star in front of it, has three design elements: a container, a text element and an icon. To make the tag green, you make up to three decisions, one for the background, one for the word and one for the star. They are often chosen to work together, but they are separate.

An icon looks like one element, and there are usually two inside it. The drawn shape sits in a container that you can't see. In many icons, the colour goes on the shape and not on the container. If you colour an icon and get a coloured square, you selected the container.

Try it with one component of your own. Write down every element you can find, also the ones you can't see, and what you can decide about each one. If your team uses another word for them, such as layers, keep it. What helps is that everyone means the same pieces.

***

## References

**Parent:** [Component anatomy](component-anatomy.md)

**Also called:**

* Layer: the word in [Figma](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers), a design tool

### Related terms and mentions

<details>

<summary>To style an element: what can it take? (5)</summary>

* [Component property](component-property.md): a choice people can make on a component, such as its size. A design property, such as a background colour, belongs to one element
* [Design token](../design-token.md): a design decision written down with a name. A token for round corners works on a container and not on text
* [Font](../../programming-terms/fonts/font.md): a file that holds the shapes software uses to show text. In a design file, you set it on the text. In code, it is often set on the container, and the text gets it from there
* [Line height](../typography/line-height.md): how much space each line of text takes up. It belongs to the text as well, so an icon or an empty container has none in a design file
* [Wrapper](wrapper.md): a container that is there only for spacing and alignment, so it usually has no background or border

</details>

<details>

<summary>To find every element: what sits inside what? (3)</summary>

* [Child component](child-component.md): a component made only to go inside one parent. An element inside a container is also called a child, even when it is just a word or a shape
* [Component](../component.md): a reusable piece that is made of elements. Inside a bigger component, the whole piece can count as one element
* [Parent component](parent-component.md): holds other things. An icon's shape often has a parent you cannot see. If you colour that one, you may get a coloured square

</details>

<details>

<summary>Backlinks: 8 pages that link to Design element</summary>

**Design systems (5):** [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Component property](component-property.md) · [Parent component](parent-component.md) · [Wrapper](wrapper.md)

**Writing systems & script terms (2):** [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md)

**Font terms (1):** [Font](../../programming-terms/fonts/font.md)

</details>

### Further learning

* Design tools: [Layers 101: Get started with layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)

## Cited sources

1. "Subframe has four elements that form the foundation of all designs:" - Elements, Subframe documentation [https://docs.subframe.com/design/elements](https://docs.subframe.com/design/elements)
2. "The first part of the token name references the general UI element the color is being applied to, like background, text, or border." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
3. "These atoms include basic HTML elements like form labels, inputs, buttons, and others that can’t be broken down any further without ceasing to be functional." - Atomic Design, chapter 2, Brad Frost [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
4. "we’ll introduce you to the elements of visual design: line, shape, negative/white space, volume, value, colour and texture." - Visual Design, Interaction Design Foundation [https://ixdf.org/literature/topics/visual-design](https://ixdf.org/literature/topics/visual-design)
