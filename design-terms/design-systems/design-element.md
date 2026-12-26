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

### Also called

Figma: layer. A design in Figma is usually a combination of shapes, text and other layers.<sup>5</sup> The container is most often a frame, and the drawn shape in an icon is a vector.

In HTML, the code that gives a web page its structure, the word is element, such as a paragraph or a button. The two don't match one to one. Something that takes three layers in a design tool can be one element in code.

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Component property](component-property.md) · [Composed component](composed-component.md) · [Design token](../design-token.md) · [Font](../../programming-terms/fonts/font.md) · [Line height](../typography/line-height.md) · [Parent component](parent-component.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Wrapper](wrapper.md) · [Design systems](./)

### Further reading

* Design tools: [Layers 101: Get started with layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)

### Sources

1. "Subframe has four elements that form the foundation of all designs:" - Elements, Subframe documentation [https://docs.subframe.com/design/elements](https://docs.subframe.com/design/elements)
2. "The first part of the token name references the general UI element the color is being applied to, like background, text, or border." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
3. "These atoms include basic HTML elements like form labels, inputs, buttons, and others that can’t be broken down any further without ceasing to be functional." - Atomic Design, chapter 2, Brad Frost [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
4. "we’ll introduce you to the elements of visual design: line, shape, negative/white space, volume, value, colour and texture." - Visual Design, Interaction Design Foundation [https://ixdf.org/literature/topics/visual-design](https://ixdf.org/literature/topics/visual-design)
5. "You’ll usually create designs from a combination of shapes, text, and other layers." - Layers 101: Get started with layers, Figma Learn [https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)
