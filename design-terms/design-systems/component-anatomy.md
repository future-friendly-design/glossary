---
term: Component anatomy
slug: component-anatomy
aliases:
  - anatomy
  - component parts
  - anatomic parts
  - component architecture
keywords:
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
updated: 2026-12-26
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

A [design system](../design-system.md) is a [system](../systems-thinking/system.md) made of smaller systems, and a [component](../component.md), a reusable piece of an interface such as a button, is one of them. Anatomy is a word for the parts of a body and how they connect. When you zoom in on a component, you see its parts in the same way. Components are made from the same few kinds of parts. In a design file, there is always a container, a box that holds the rest, even when you can't see it. There is often text. Sometimes there are icons or other drawn shapes, and there can be motion. These parts are also known as [design elements](design-element.md). The container is the parent and what it holds are its children. A [child component](child-component.md) is narrower than that. It is a component of its own, made only to go inside its [parent component](parent-component.md).

### Why it matters in design systems

When something looks wrong on a button, the first question is where. Is it the box, the words or the icon? Those parts, and how they fit together, are the button's component anatomy. You can only answer the question if the parts have names, and if everyone uses the same ones.

In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, names for the parts connect three things.

* **The design file.** The layers, the named pieces inside a component, can carry these names, so a teammate can find the one to change.
* **The code.** Developers have names for the parts too. When the two match, nobody has to translate.
* **The [design tokens](../design-token.md).** A token is a named design decision, and a token made for one component can say which part it is for. In a name such as `button.label.color`, `label` is the part.

Knowing the parts also tells you which decisions are possible. Text can have a colour and a [font](../../programming-terms/fonts/font.md). A container can have a background, a border and [spacing](../design-tokens/spacing.md). Neither can take everything.

### How teams do it

A text field is where someone types a short answer. These published libraries of code all have one, and most of its parts are the same. The names are not.

| Library | The words that say what to type | The extra help | The message when something is wrong |
| --- | --- | --- | --- |
| [Base UI](https://base-ui.com/react/components/field) | `Field.Label` | `Field.Description` | `Field.Error`<sup>1</sup> |
| [Primer](https://primer.style/product/components/form-control/), by GitHub | `FormControl.Label` | `FormControl.Caption` | `FormControl.Validation`<sup>2</sup> |
| [shadcn/ui](https://ui.shadcn.com/docs/components/base/field) | `FieldLabel` | `FieldDescription` | `FieldError`<sup>3</sup> |

Teams also show the anatomy in different ways. [React Aria](https://react-aria.adobe.com/TextField), by Adobe, has a picture with labels that point to the parts.<sup>4</sup> [Carbon](https://carbondesignsystem.com/components/button/usage/), by IBM, puts a letter on each part of a button and lists what the letters mean.<sup>5</sup>

In code, the outermost part isn't always a box. In [Base UI](https://base-ui.com/react/components/dialog), the outer part of a dialog, a window that opens on top of the page, groups the other parts and adds nothing to the page itself.<sup>6</sup>

### Common mistake

Listing the styling when you were asked for the parts. "Colour, spacing, border, shadow" is a list of decisions. It is not wrong, it is one level deeper than the question. Find the parts first, then decide what each one can take. If you start with the styling, it is easy to miss a part or to give a decision to a part that can't use it.

### Future friendly approach to component anatomy

**Name the parts first, then decide what each one can take.** These are some of the parts of the `form-text-field` component in Future Friendly UI, Sam Gordashko's design system. It is where someone types a short answer.

| Part | What kind it is | What it does |
| --- | --- | --- |
| `label` | Text | Says what to type |
| `description` | Text | Gives extra help |
| `input-group` | Container | The box you type in |
| `icon-start` | Icon | An optional picture at the start of the box |
| `entered-text` | Text | What the person typed |
| `error` | Container | Holds a message when something is wrong |

You can't see all of them at once. The `error` appears only when the answer is [not valid](validation-state.md). It is still part of the anatomy.

The names of the parts are used in the tokens too. In `action.button.neutral.strong.rest.label.color`, which is the colour of the words on a button, `label` is the part.

To name the parts of your own components, try this.

* **Name a part for its job.** An icon that people may change can be called `icon`. The check mark inside a checkbox should never become a star, so a more specific name tells people not to change it.
* **Give each part its own name.** `icon`, `label`, `icon` is hard to read for a developer or a machine. `icon-start`, `label`, `icon-end` is clear.
* **Ask the people who build it.** Developers can often tell you what a part is called in code, and what it can't be called.
* **Look for the same part everywhere.** If the words on a button are called `label`, the words on a checkbox can be called `label` too.

If your code library already has names for the parts, you can start from those.

***

## References

**Parent:** [Component](../component.md)

### Related terms and mentions

<details>

<summary>To list the parts: what is easy to miss? (7)</summary>

* [Child component](child-component.md): a part that is a component of its own, made only for this parent. A label that is only text is a part too, and not a child component
* [Design element](design-element.md): a basic part, such as a container, text or an icon. An icon usually has two inside it, the shape and a container you cannot see
* [Nested component](nested-component.md): a component that also works on its own, used inside another one. In a number field, the plus and the minus can both be buttons like that. Each keeps its own state, so the plus can be switched off while the minus still works
* [Parent component](parent-component.md): holds other things. In a design file, the outer container is the parent of the other parts, and it is there even when you cannot see it
* [System](../systems-thinking/system.md): a set of related parts that work together. A list of parts leaves out how they affect each other, and the anatomy is about that too
* [Validation state](validation-state.md): the result of a check. The error message is part of the anatomy of a text field, although it shows only when the answer is not valid
* [Wrapper](wrapper.md): a container for spacing and alignment. Some wrappers exist only in the design tool, so a developer's list of parts may not have them

</details>

<details>

<summary>To decide how a part looks: what can it take? (2)</summary>

* [Font](../../programming-terms/fonts/font.md): in a design file, the text in a component can have one, and the container cannot. In code, the text can get its font from the container
* [Spacing](../design-tokens/spacing.md): the empty space between things and inside them. In Figma's auto layout, you set it on the container and not on the text

</details>

<details>

<summary>To name the parts: where will the names be used? (3)</summary>

* [Design system](../design-system.md): when the design file, the code and the tokens use the same names for the parts, nobody has to translate
* [Design token](../design-token.md): a design decision written down with a name. In `button.label.color`, `label` is the part that gets the colour
* [Naming pattern](../design-tokens/naming-pattern.md): the order of the parts in a name. The part of the component can have a set place in it, so people know where to look

</details>

<details>

<summary>Backlinks: 8 pages that link to Component anatomy</summary>

**Design systems (5):** [Component](../component.md) · [Composed component](composed-component.md) · [Design element](design-element.md) · [Sibling component](sibling-component.md) · [Validation state](validation-state.md)

**Design tokens (2):** [Naming pattern](../design-tokens/naming-pattern.md) · [Spacing](../design-tokens/spacing.md)

**Systems thinking (1):** [System](../systems-thinking/system.md)

</details>

### Further learning

* Code & specs: [Accordion, with its anatomy (Base UI)](https://base-ui.com/react/components/accordion)
* Design tools: [Layers 101: Get started with layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/26584819173271-Layers-101-Get-started-with-layers)

## Cited sources

1. "`<Field.Label />`", "`<Field.Description />`", "`<Field.Error />`" - Field, Base UI documentation [https://base-ui.com/react/components/field](https://base-ui.com/react/components/field)
2. "`<FormControl.Label>`", "`<FormControl.Caption>`", "`<FormControl.Validation`" - FormControl, Primer (GitHub) [https://primer.style/product/components/form-control/](https://primer.style/product/components/form-control/)
3. "`<FieldLabel`", "`<FieldDescription>`", "`<FieldError>`" - Field, shadcn/ui documentation [https://ui.shadcn.com/docs/components/base/field](https://ui.shadcn.com/docs/components/base/field)
4. "Shows a text field component with labels pointing to its parts, including the input, and label elements." - TextField, React Aria documentation (Adobe) [https://react-aria.adobe.com/TextField](https://react-aria.adobe.com/TextField)
5. "Anatomy of buttons 1. Button A. Label B. Container C. Icon (optional)" - Button, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
6. "Groups all parts of the dialog. Doesn’t render its own HTML element." - Dialog, Base UI documentation [https://base-ui.com/react/components/dialog](https://base-ui.com/react/components/dialog)
