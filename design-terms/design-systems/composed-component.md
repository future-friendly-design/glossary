---
term: Composed component
slug: composed-component
aliases:
  - composed components
tags:
  - design-system
level: foundational
depth: core
summary: "When a component is built by combining other parts from the system, it is referred to as being composed."
related:
  - parent-component
  - child-component
  - nested-component
  - component
child_of: component
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Atomic Design, chapter 2 (Brad Frost)"
    url: https://atomicdesign.bradfrost.com/chapter-2/
    type: authority
  - title: "Understanding Your UI as a Tree (React)"
    url: https://react.dev/learn/understanding-your-ui-as-a-tree
    type: code
license: CC-BY-4.0
---

# Composed component

## Definition

When a component is built by combining other parts from the system, it is referred to as being composed.

The composed [component](../component.md) is the [parent](parent-component.md), and the components inside it come in two kinds. A [child component](child-component.md) was made only for this parent. A [nested component](nested-component.md) is one that also works on its own somewhere else.

### Why it matters in design systems

Look at a form on any website. The same pieces come back again and again: a label, a box to type in, a message when something is wrong. Building every form from nothing would mean drawing those pieces every time.

Composing is a building block approach. Each block is made once, as its own component, and the bigger components are put together from the blocks. When the label changes, every form that uses it changes with it.

It is also simpler to think about. People who are new to design systems often try to make one piece that does everything, with an option for every case. It is easier to make small pieces that each do one job, and put them together. The composed parent then holds what belongs to the whole. An error message, for example, can belong to the form field, so the box you type in doesn't need to know about it.

Developers work this way too, so a component that is composed in the design file is easier to match to the code.

### Example

In Future Friendly UI, Sam Gordashko's [design system](../design-system.md), `split-button` is a composed component. It is a button with a second, smaller button attached to it that opens a menu.

* `split-button` is the parent. It holds the two buttons together and draws one border around the pair.
* `split-button-action` is the main button. It was made for this parent. When the main button has to show that something is switched on, `split-button-toggle` takes its place.
* `split-button-trigger` is the small part with the arrow. It was made for this parent too.

Someone who designs a screen only needs `split-button`. The smaller components are there for the people who build and maintain it.

### Also called

Brad Frost's Atomic Design has names for the sizes. Small groups of elements are molecules,<sup>1</sup> and larger groups are organisms.<sup>2</sup> Both are composed. In this glossary, composed covers them all, whatever their size.

You may also hear **compound component**. In React, a common way of building interfaces, it is usually the name for one way of writing code, where the parts share information with each other behind the scenes.<sup>3</sup> A component can be composed without being written like that, so this glossary doesn't use the two words for the same thing.

***

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Design element](design-element.md) · [Design system](../design-system.md) · [Nested component](nested-component.md) · [Parent component](parent-component.md) · [Design systems](./)

### Further reading

* Foundations: [Atomic Design, chapter 2 (Brad Frost)](https://atomicdesign.bradfrost.com/chapter-2/)
* Code & specs: [Understanding Your UI as a Tree (React)](https://react.dev/learn/understanding-your-ui-as-a-tree)

### Sources

1. "In interfaces, molecules are relatively simple groups of UI elements functioning together as a unit." - Atomic Design, chapter 2, Brad Frost [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
2. "Organisms are relatively complex UI components composed of groups of molecules and/or atoms and/or other organisms." - Atomic Design, chapter 2, Brad Frost [https://atomicdesign.bradfrost.com/chapter-2/](https://atomicdesign.bradfrost.com/chapter-2/)
3. "The `<MenuButton>`, `<MenuList>`, and `<MenuItem>` components each access and/or manipulate that state, and it's all done implicitly." - React Hooks: Compound Components, Kent C. Dodds [https://kentcdodds.com/blog/compound-components-with-react-hooks](https://kentcdodds.com/blog/compound-components-with-react-hooks)
