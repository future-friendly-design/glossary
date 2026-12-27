---
term: Composed component
slug: composed-component
aliases:
  - composed components
keywords:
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
updated: 2026-12-26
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

Composing is a building block approach. Each block is made once, as its own [component](../component.md), which is a reusable piece of an interface. A composed component is a bigger one that is put together from those blocks. When the label changes, the forms that use it can change with it.

In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, it also helps design and code to match. Developers can build from smaller pieces too, so a component that is composed in the design file is easier to compare with the code. The team still has a choice to make: does it give people the finished piece, the blocks, or both?

### How teams do it

A form field is a good example, because it needs a label, a box and a message. These libraries of code put the pieces together in different places.

| Library | Who puts the pieces together |
| --- | --- |
| [Material UI](https://mui.com/material-ui/react-text-field/) | The library. `TextField` comes complete, with a label, an input and help text.<sup>1</sup> It is made of smaller components that you can also use yourself<sup>2</sup> |
| [Base UI](https://base-ui.com/react/components/field) | You do. The library gives you the parts to assemble,<sup>3</sup> and the error message is one of them<sup>4</sup> |
| [shadcn/ui](https://ui.shadcn.com/docs/components/base/field) | You do. You combine labels, controls and help text into a field<sup>5</sup> |

A composed component doesn't have to be in the design system at all. Brad Frost, who writes about design systems, uses the word [recipe](https://bradfrost.com/blog/post/design-system-components-recipes-and-snowflakes/) for one that is made from the system's components but is too specific to one product to live in the system.<sup>6</sup>

### Future friendly approach to composed components

**Make small pieces that each do one job, and put them together.** People who are new to design systems often try to make one piece that does everything, with an option for every case. Small pieces are simpler to think about.

In Future Friendly UI, Sam Gordashko's design system, `split-button` is a composed component. It is a button with a second, smaller button attached to it that opens a menu.

* `split-button` is the parent. It holds the two buttons together and draws one border around the pair.
* `split-button-action` is the main button. It was made for this parent. When the main button has to show that something is switched on, `split-button-toggle` takes its place.
* `split-button-trigger` is the small part with the arrow. It was made for this parent too.

Someone who designs a screen only needs `split-button`. The smaller components are there for the people who build and maintain it.

When you compose one of your own, try giving the parent what belongs to the whole. An error message, for example, can belong to the form field, so the box you type in doesn't need to know about it. If your code library puts it somewhere else, you can follow the code.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Molecule and organism: the names in [Atomic Design](https://atomicdesign.bradfrost.com/chapter-2/), a method by Brad Frost. Molecules are small groups of elements, and organisms are larger ones

### Related terms and mentions

<details>

<summary>To put a composed component together: what is each piece, and what belongs to the whole? (4)</summary>

* [Child component](child-component.md): a piece made only for this parent, such as the arrow part of a split button
* [Component anatomy](component-anatomy.md): the parts inside a component and how they are related. In a composed component, some of those parts are components too
* [Nested component](nested-component.md): a piece that also works on its own, such as a button inside a pop-up window
* [Parent component](parent-component.md): the composed component is the parent of its pieces. An error message can belong to the form field as a whole, so the box you type in does not need to know about it

</details>

<details>

<summary>To share a composed component: the finished piece, the blocks, or both? (2)</summary>

* [Component library](component-library.md): the collection of components a team publishes. The finished piece can come first there. It depends on the smaller ones, so leaving those out can cause trouble
* [Design system](../design-system.md): its team can give people the finished piece, the blocks or both. A developer who can build from the same pieces can compare the design with the code more easily

</details>

<details>

<summary>Backlinks: 5 pages that link to Composed component</summary>

**Design systems (5):** [Child component](child-component.md) · [Component](../component.md) · [Design system](../design-system.md) · [Nested component](nested-component.md) · [Parent component](parent-component.md)

</details>

### Further learning

* Foundations: [Atomic Design, chapter 2 (Brad Frost)](https://atomicdesign.bradfrost.com/chapter-2/)
* Code & specs: [Understanding Your UI as a Tree (React)](https://react.dev/learn/understanding-your-ui-as-a-tree)

## Cited sources

1. "The TextField wrapper component is a complete form control including a label, input, and help text." - Text Field, Material UI documentation [https://mui.com/material-ui/react-text-field/](https://mui.com/material-ui/react-text-field/)
2. "TextField is composed of smaller components" - Text Field, Material UI documentation [https://mui.com/material-ui/react-text-field/](https://mui.com/material-ui/react-text-field/)
3. "Import the component and assemble its parts:" - Field, Base UI documentation [https://base-ui.com/react/components/field](https://base-ui.com/react/components/field)
4. "An error message displayed if the field control fails validation." - Field, Base UI documentation [https://base-ui.com/react/components/field](https://base-ui.com/react/components/field)
5. "Combine labels, controls, and help text to compose accessible form fields and grouped inputs." - Field, shadcn/ui documentation [https://ui.shadcn.com/docs/components/base/field](https://ui.shadcn.com/docs/components/base/field)
6. "Recipe components are specific compositions of design system components (for the most part) that are to be consistently used across a product, but aren't agnostic enough to live in the design system." - Design system components, recipes, and snowflakes, Brad Frost [https://bradfrost.com/blog/post/design-system-components-recipes-and-snowflakes/](https://bradfrost.com/blog/post/design-system-components-recipes-and-snowflakes/)
