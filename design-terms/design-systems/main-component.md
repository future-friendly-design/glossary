---
term: Main component
slug: main-component
aliases:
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
version_added: 0.1
updated: 2026-12-25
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

It is the original of a [component](../component.md) in a design tool, and an [instance](instance.md) is a linked copy of it. Properties are the choices the team has set up for you, such as the size, and each one is called a [component property](component-property.md). A design tool may let you change other things on an instance too, such as a colour, but the way the component is built stays the same as the main component. The exception is a [slot](slot.md), an area left open for people to fill.

### Why it matters in design systems

If you have ever edited a shared document and seen it change for everyone, you already know how a main component behaves. There is one original, and many people depend on it. If it is shared through a [component library](component-library.md), the team publishes the change first, and then people can accept it in their own files.

It is also where the design systems team makes its promises. Making a main component is like telling every designer who will use it "these are the things you're allowed to change". You decide which [variants](variant.md) exist, which text can be edited, and which icons can be swapped in. A good set of choices makes the component quick to customize. A missing choice sends people looking for a way around it.

Because so many designs are linked to it, take care when you change one. Renaming the layers inside it can undo the changes people have already made to their instances. That makes it a [breaking change](../breaking-change.md), an update that someone else has to fix in the code or in their designs. Try the change in a copy of the file first.

### Example

A team makes an avatar, the small round picture that stands for a person. In the main component they set up three properties. The shape can be round or square, it can have a border or no border, and it has three sizes. Two times two times three makes 12 versions, and together they are the original. In Figma, each of those versions is called a variant.

A designer who needs an avatar never has to open the main component. They add an instance, then choose round, no border and small from the menus. If something looks wrong with the avatar itself, they can go from the instance to the main component. In Figma, right-click the instance and select "Go to main component".<sup>1</sup>

### Also called

Figma: main component · Penpot: main component, described as the original [source of truth](../source-of-truth.md)<sup>2</sup> · Sketch: component source.<sup>3</sup>

**Master component** is an older name. Figma renamed it in the tools it offers to developers in 2020.<sup>4</sup> You may still find it in older files and tutorials. This glossary uses main component.

In code, the original is the component as a developer wrote it, and every place that uses it follows it.

***

### Related terms and mentions

[Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Component property](component-property.md) · [Instance](instance.md) · [Parent component](parent-component.md) · [Slot](slot.md) · [Source of truth](../source-of-truth.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Guide to components in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360038662654-Guide-to-components-in-Figma)

### Sources

1. "Right-click any instance and select Go to main component" - Create and insert component instances, Figma Learn [https://help.figma.com/hc/en-us/articles/360039150173-Create-and-insert-component-instances](https://help.figma.com/hc/en-us/articles/360039150173-Create-and-insert-component-instances)
2. "Main component: The original source of truth. It defines the core properties of the component." - Components, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/components/](https://help.penpot.app/user-guide/design-systems/components/)
3. "You can create as many instances of the same component as you like, but you’ll only ever have one source." - Components, Sketch documentation [https://www.sketch.com/docs/components-and-styles/components/](https://www.sketch.com/docs/components-and-styles/components/)
4. "The masterComponent property has been renamed to mainComponent" - Version 1, Update 16 (July 7, 2020), Figma developer documentation [https://developers.figma.com/docs/plugins/updates/2020/07/07/version-1-update-16/](https://developers.figma.com/docs/plugins/updates/2020/07/07/version-1-update-16/)
