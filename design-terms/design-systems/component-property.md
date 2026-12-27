---
term: Component property
slug: component-property
aliases:
  - component properties
  - component prop
  - props
  - prop
keywords:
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
updated: 2026-12-26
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

Each property has a name, such as `size`, and a value, such as `small`. In a design tool, the person who builds the [component](../component.md) sets the properties up on the [main component](main-component.md), the original that its copies are linked to. The people who use it change the values on an [instance](instance.md), which is one of those copies. In code, the developer who writes the component decides which properties it accepts.

### Why it matters in design systems

A washing machine has a few dials on the front, and you never have to open it to wash your clothes. Component properties do that for a [component](../component.md), a reusable piece of the interface such as a button. The things you are meant to change are in one place, and you don't need to dig through the layers, the named pieces in a design file, to find them.

The names matter as much as the choices. The names of components, their properties and their layers are what designers share with developers, and with the AI agents that read the files. An agent is software that does tasks for you. When the property in the design file and the one in code have the same name, nobody has to translate. If a button has a `size` in the design file and a `scale` in code, someone has to know that they are the same thing.

### How teams do it

These design tools and code frameworks, which are sets of code that developers build interfaces with, all have settings on a component. The word and what a setting can hold are different.

| Who | Its word | What it is for |
| --- | --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties), a design tool | Component property | The things that can be changed on a component, shown together in one panel<sup>1</sup> |
| [Penpot](https://help.penpot.app/user-guide/design-systems/variants/), a design tool | Property | What makes one [variant](variant.md), or version, different from another, such as colour, size or state<sup>2</sup> |
| [React](https://react.dev/learn/passing-props-to-a-component), a code framework | Prop | Any value a developer wants to give the component, not only how it looks<sup>3</sup> |
| [Angular](https://angular.dev/guide/components/inputs), a code framework | Input | The data a component accepts. Angular says inputs are similar to props<sup>4</sup> |

### Common mistake

Using the tool's own words as names. If a text property called "text" changes a text layer called "text", you can't explain to a teammate or an agent which one you mean. Figma already has text layers and text properties, so the word tells nobody anything new. Name the property for the thing it changes, such as `label-copy`. Copy is what writers call the words in a design, so this is the words of the label.

### Future friendly approach to component properties

**Name each property for the thing it changes, and try to use the same name in the design file and in code.** These are some of the properties of `button-neutral` in Future Friendly UI, Sam Gordashko's [design system](../design-system.md). In Figma, component properties come in different types.<sup>5</sup> There are five at the moment, and this button uses all of them.

| Type | What it lets you change | In this button |
| --- | --- | --- |
| [Variant](variant.md) | Which version of the component you see | `emphasis` ([how much something stands out](../design-tokens/emphasis.md)), with `strong`, `standard` and `subtle` |
| Boolean (true or false) | Whether a layer is shown or hidden | `has-icon-start` |
| Instance swap | Which component is used in that spot | `icon-start`, to choose a different icon |
| Text | The words | `label-copy` |
| [Slot](slot.md) | An area where you can put your own content | `slot-start` |

Look at how the names work together. The layer that holds the text is called `label`, and the property that changes its words is called `label-copy`. A developer who sees the property knows which layer it belongs to.

Your names can be different from these. To find yours, try this.

* **Make optional things look optional.** Pick one way of saying it, such as `has-icon-start` or `show-icon-start`, and use it in every component.
* **Name positions so they work in every direction.** `icon-left` is wrong as soon as the text runs from [right to left](../../language-terms/writing-systems-and-scripts/right-to-left.md). `icon-start` is right in both directions.
* **When a name differs from the code, write down which one matches which.** Then nobody has to guess.
* **Write the decision down.** It matters less which words you choose than that they are the same everywhere. Record them where everyone can find them, because renaming a property later can be a [breaking change](../breaking-change.md), an update that someone else has to fix in the code or in their designs.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Prop: the word in [React](https://react.dev/learn/passing-props-to-a-component), a common way of building interfaces in code
* Input: the word in [Angular](https://angular.dev/guide/components/inputs), a set of code for building web applications

### Related terms and mentions

<details>

<summary>To choose the kind of property: what will people be able to change? (5)</summary>

* [Design element](design-element.md): one part of a component, such as a box. Its round corners are a design property. A component property is a choice people can change on the whole component, such as its size
* [Emphasis](../design-tokens/emphasis.md): how much something stands out. It can be one property with a few values, such as `strong`, `standard` and `subtle`
* [Interaction state](interaction-state.md): how a component looks while somebody uses it. When it has a property of its own, a designer can combine `hover` with the other choices
* [Slot](slot.md): one type of component property in Figma. It leaves an area open, for when nobody can know ahead of time what will go inside
* [Variant](variant.md): one version of a component. In Figma, each new value of a variant property can add many versions, and a true or false property that shows or hides a layer adds none

</details>

<details>

<summary>To name a property: will the name match the code, and still be right later? (5)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. Renaming a property that people already use can be one
* [Casing](../design-tokens/casing.md): how capital letters are used in a name. `labelCopy` in code and `label-copy` in the design file are easier to match when a team has written down how one becomes the other
* [Design system](../design-system.md): is shared by designers, developers and AI agents. If a property has one name in design and in code, nobody has to translate
* [Naming convention](../design-tokens/naming-convention.md): a team's rules for names. With one rule, a choice is called `has-icon-start` on every component, and not `show-icon-start` on some of them
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. A property called `icon-left` is wrong there, and `icon-start` still works

</details>

<details>

<summary>To use a property: where is it set up, and where do you choose? (2)</summary>

* [Instance](instance.md): a linked copy. The person who designs a screen chooses the values there
* [Main component](main-component.md): the original. The person who builds the component sets up the properties there

</details>

<details>

<summary>Backlinks: 15 pages that link to Component property</summary>

**Design systems (10):** [Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Design element](design-element.md) · [Design system](../design-system.md) · [Instance](instance.md) · [Interaction state](interaction-state.md) · [Main component](main-component.md) · [Slot](slot.md) · [Variant](variant.md)

**Writing systems & script terms (1):** [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md)

**Design tokens (2):** [Casing](../design-tokens/casing.md) · [Naming convention](../design-tokens/naming-convention.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md)

</details>

### Further learning

* Design tools: [Explore component properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
* Code & specs: [Passing Props to a Component (React)](https://react.dev/learn/passing-props-to-a-component)

## Cited sources

1. "Anyone using a component with component properties can view a single set of consolidated controls in the right panel" - Explore component properties, Figma Learn [https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
2. "Properties define the dimensions that distinguish your variants (for example: Color, Size, State)." - Variants, Penpot Help Center [https://help.penpot.app/user-guide/design-systems/variants/](https://help.penpot.app/user-guide/design-systems/variants/)
3. "you can pass any JavaScript value through them, including objects, arrays, and functions." - Passing Props to a Component, React [https://react.dev/learn/passing-props-to-a-component](https://react.dev/learn/passing-props-to-a-component)
4. "If you're familiar with other web frameworks, input properties are similar to props." - Accepting data with input properties, Angular [https://angular.dev/guide/components/inputs](https://angular.dev/guide/components/inputs)
5. "Component properties come in different types" - Explore component properties, Figma Learn [https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties)
