---
term: Component property
slug: component-property
aliases:
  - component properties
  - component prop
  - props
  - prop
tags:
  - design-system
level: foundational
depth: deep
summary: "A component property is something you are allowed to change on a component, such as its size, its label or whether it shows an icon."
tool_names:
  figma: Component property
  react: props
related:
  - component
  - main-component
  - instance
  - variant
  - slot
child_of: component
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Explore component properties (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties
    type: design-tool
  - title: "Passing Props to a Component (React)"
    url: https://react.dev/learn/passing-props-to-a-component
    type: code
license: CC-BY-4.0
---

# Component property

## Definition

A component property is something you are allowed to change on a component, such as its size, its label or whether it shows an icon.

Each property has a name, such as `emphasis` ([how much something stands out](../design-tokens/emphasis.md)), and a value, such as `strong`. The person who builds the [component](../component.md) sets the properties up on the [main component](main-component.md), the original that every copy is linked to. The people who use it change the values on an [instance](instance.md), which is one of those copies.

### Why it matters in design systems

A washing machine has a few dials on the front, and you never have to open it to wash your clothes. Component properties do that for a component. Everything you are meant to change is in one place, and you don't need to dig through the layers, the named pieces in a design file, to find it.

The names matter as much as the choices. The way we name components, their properties and their layers is what we share with developers, and with the AI agents that read our files. When the property in the design file and the one in code have the same name, nobody has to translate. When they differ, write down which one matches which.

### Example

These are some of the properties of `button-neutral` in Future Friendly UI, Sam Gordashko's [design system](../design-system.md). In Figma, component properties come in different types.<sup>1</sup> There are five at the moment, and this button uses all of them.

| Type | What it lets you change | In this button |
| --- | --- | --- |
| [Variant](variant.md) | Which version of the component you see | `emphasis`, with `strong`, `standard` and `subtle` |
| Boolean (true or false) | Whether a layer is shown or hidden | `has-icon-start` |
| Instance swap | Which component is used in that spot | `icon-start`, to choose a different icon |
| Text | The words | `label-copy` |
| [Slot](slot.md) | An area where you can put your own content | `slot-start` |

Look at how the names work together. The layer that holds the text is called `label`, and the property that changes its words is called `label-copy`. A developer who sees the property knows which layer it belongs to.

### Also called

Figma: component property. People often say "prop" for short. **Props** is also the word in code. In React, a common way of building interfaces, props are described as "knobs" that you can adjust.<sup>2</sup>

The two do not always match one to one. A value such as `hover` may be something you choose only in the design file, because in code the browser already knows when someone is pointing at the button. A prop in code may change nothing you can see, so the design file may leave it out.

A component property is not a CSS property. CSS, the code that styles web pages, has properties such as `color`, and each one controls a single part of how something looks.

### Common mistake

Using the tool's own words as names. If a text property called "text" changes a text layer called "text", you can't explain to a teammate or an agent which one you mean. Figma already has text layers and text properties, so the word tells nobody anything new. Name the property for the thing it changes, such as `label-copy`. Copy is what writers call the words in a design, so this is the words of the label.

### In practice

* **Make optional things look optional.** Pick one way of saying it, such as `has-icon-start` or `show-icon-start`, and use it in every component.
* **Name positions so they work in every direction.** `icon-left` is wrong as soon as the text runs from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md). `icon-start` is right in both directions.
* **Write the decision down.** It matters less which words you choose than that they are the same everywhere. Record them where everyone can find them, because renaming a property later can be a [breaking change](../breaking-change.md).

***

### Related terms and mentions

[Breaking change](../breaking-change.md) · [Casing](../design-tokens/casing.md) · [Component](../component.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Emphasis](../design-tokens/emphasis.md) · [Instance](instance.md) · [Interaction state](interaction-state.md) · [Main component](main-component.md) · [Naming convention](../design-tokens/naming-convention.md) · [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Slot](slot.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Design tools: [Explore component properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
* Code & specs: [Passing Props to a Component (React)](https://react.dev/learn/passing-props-to-a-component)

### Sources

1. "Component properties come in different types" - Explore component properties, Figma Learn [https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
2. "You can think of props like “knobs” that you can adjust." - Passing Props to a Component, React [https://react.dev/learn/passing-props-to-a-component](https://react.dev/learn/passing-props-to-a-component)
