---
term: Component anatomy
slug: component-anatomy
aliases:
  - anatomy
  - component parts
  - anatomic parts
  - component architecture
tags:
  - design-system
level: foundational
depth: deep
summary: "Component anatomy is the parts that live inside a component and how we understand the relationships between them."
related:
  - component
  - design-element
  - parent-component
  - child-component
child_of: component
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Accordion, with its anatomy (Base UI)"
    url: https://base-ui.com/react/components/accordion
    type: code
  - title: "Layers 101: Get started with layers (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers
    type: design-tool
license: CC-BY-4.0
---

# Component anatomy

## Definition

Component anatomy is the parts that live inside a component and how we understand the relationships between them.

A design system is a system made of smaller systems, and a [component](../component.md) is one of them. Anatomy is a word for the parts of a body and how they connect. When you zoom in on a component, you see its parts in the same way. Every component is made from the same few kinds of parts. In a design file, it always has a container, a box that holds the rest, even when you can't see it. It often has text. It sometimes has icons or other drawn shapes, and it can have motion. These parts are also known as [design elements](design-element.md). The container is the parent and what it holds are its children, in the same way that a [parent component](parent-component.md) holds a [child component](child-component.md).

### Why it matters in design systems

When something looks wrong on a button, the first question is where. Is it the box, the words or the icon? You can only answer that if the parts have names, and if everyone uses the same ones.

Names for the parts connect three things.

* **The design file.** The layers, the named pieces inside a component, carry these names, so a teammate can find the one to change.
* **The code.** Developers have names for the parts too. When the two match, nobody has to translate.
* **The [design tokens](../design-token.md).** A token is a named design decision, and a token made for one component often says which part it is for. In `action.button.neutral.strong.rest.label.color`, `label` is the part.

Knowing the parts also tells you which decisions are possible. Text can have a colour and a [font](../../programming-terms/fonts/font.md). A container can have a background, a border and [spacing](../design-tokens/spacing.md). Neither can take everything.

### Example

These are some of the parts of the `form-text-field` component in Future Friendly UI, Sam Gordashko's [design system](../design-system.md). It is where someone types a short answer.

| Part | What kind it is | What it does |
| --- | --- | --- |
| `label` | Text | Says what to type |
| `description` | Text | Gives extra help |
| `input-group` | Container | The box you type in |
| `icon-start` | Icon | An optional picture at the start of the box |
| `entered-text` | Text | What the person typed |
| `error` | Container | Holds a message when something is wrong |

You can't see all of them at once. The `error` appears only when the answer is [not valid](validation-state.md). It is still part of the anatomy.

### Also called

People also say component parts, or component architecture. Libraries of ready-made components for developers use the word anatomy as well. The documentation for Base UI has an "Anatomy" section that shows the parts to assemble,<sup>1</sup> and Radix Primitives does the same.<sup>2</sup>

Some of the names differ from a design file. The outermost part is often called `root` in code. In a design file it is the component itself, so people know it by the component's name.

### Common mistake

Listing the styling when you were asked for the parts. "Colour, spacing, border, shadow" is a list of decisions. It is not wrong, it is one level deeper than the question. Find the parts first, then decide what each one can take. If you start with the styling, it is easy to miss a part or to give a decision to a part that can't use it.

### In practice

* **Name a part for its job.** An icon that people may change can be called `icon`. The check mark inside a checkbox should never become a star, so a more specific name tells people not to change it.
* **Give each part its own name.** `icon`, `label`, `icon` is hard to read for a developer or a machine. `icon-start`, `label`, `icon-end` is clear.
* **Ask the people who build it.** Developers can often tell you what a part is called in code, and what it can't be called.
* **Look for the same part everywhere.** If the words on a button are called `label`, the words on a checkbox can be called `label` too.

***

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Composed component](composed-component.md) · [Design element](design-element.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Font](../../programming-terms/fonts/font.md) · [Naming pattern](../design-tokens/naming-pattern.md) · [Nested component](nested-component.md) · [Parent component](parent-component.md) · [Sibling component](sibling-component.md) · [Spacing](../design-tokens/spacing.md) · [Validation state](validation-state.md) · [Design systems](./)

### Further reading

* Code & specs: [Accordion, with its anatomy (Base UI)](https://base-ui.com/react/components/accordion)
* Design tools: [Layers 101: Get started with layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)

### Sources

1. "Import the component and assemble its parts:" - Accordion, Base UI documentation [https://base-ui.com/react/components/accordion](https://base-ui.com/react/components/accordion)
2. "Import all parts and piece them together." - Dialog, Radix Primitives documentation [https://www.radix-ui.com/primitives/docs/components/dialog](https://www.radix-ui.com/primitives/docs/components/dialog)
