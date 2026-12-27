---
term: Parent component
slug: parent-component
aliases:
  - parent
  - parent element
  - parent container
  - parent components
keywords:
  - parent
  - parent element
  - parent container
  - parent components
tags:
  - design-system
level: foundational
depth: deep
summary: "A parent component defines the boundaries and the rules for all the children within it."
tool_names:
  figma: Parent
related:
  - child-component
  - composed-component
  - component-anatomy
  - component
  - main-component
child_of: component
contrasts_with:
  - main-component
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Parent, child, and sibling relationships (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships
    type: design-tool
  - title: "Understanding Your UI as a Tree (React)"
    url: https://react.dev/learn/understanding-your-ui-as-a-tree
    type: code
license: CC-BY-4.0
---

# Parent component

## Definition

A parent component defines the boundaries and the rules for all the children within it.

The rules are things like how much space goes between the [children](child-component.md), how they line up and which direction they flow in. The children provide the content. In this sense, a child is anything inside the parent, such as a label. A child component is narrower, a component that was made only for one parent. This works at every size. Inside one button, the button's container is the parent of its label and its icon. In a form, the form is the parent of the fields. In a design file, a parent is a container, even if you can't see it. In code, it can also be a part that holds other parts and has no box of its own.

### Why it matters in design systems

Most of the time, parents set the rules for their children. That is true in life, and it is a good way to understand why an interface does what it does. A parent component is the one that holds other things, the way a button holds its label and its icon.

When a [component](../component.md), a reusable piece of an interface, doesn't behave the way you expect, the reason is often here. Either the rules set by the parent are not cooperating with the children, or the children are not cooperating with the parent. So when a label sits too close to an icon, look at the container around it before you move the label. The space between them is often set there.

In a design system, the set of related systems that manage a team's design decisions, this also helps to explain [themes](../theme.md). A theme is a set of styling decisions a design can switch to, such as light or dark. In Figma, for example, the things inside a container take on its light or dark setting, which Figma calls a [mode](mode.md), unless they have one of their own.<sup>1</sup>

### How teams do it

What a parent passes on to its children depends on the tool.

| Where | What the parent gives its children |
| --- | --- |
| [Figma](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout), a design tool | A layout. A frame with auto layout arranges what is inside it by direction, spacing and alignment<sup>2</sup> |
| [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance), the language that styles web pages | Some of its styling. A child with no text colour of its own gets the colour of its parent<sup>3</sup> |
| [React](https://react.dev/learn/passing-props-to-a-component), a common way of building interfaces | Information, through settings called props<sup>4</sup> |
| [Base UI](https://base-ui.com/react/components/dialog), a library of code | Sometimes only a group. The parent of a dialog, a window that opens on top of the page, has no box of its own<sup>5</sup> |

The boundaries can be strict or loose too. On a web page, content that is too big for its parent can still be seen outside it, unless someone changes that.<sup>6</sup> In Figma, it is a setting called "Clip content".<sup>7</sup>

### Common mistake

Expecting text to be a parent. Text is not a container, so it can't hold anything. The same goes for the drawn shape of an icon. As soon as you put a container around the text, the container is the parent, and then it can hold more than one thing.

### Future friendly approach to parent components

**Let the parent set the rules, and let the children provide the content.** Think of a list of settings, where each row has a label and a switch.

1. The row is a parent. It says that the switch and the label sit side by side, how far apart they are, and what happens when the label is long.
2. The list is also a parent. It says that the rows go one below the other, and that each row fills the width of the list.
3. So each row is a child of the list and a parent to what is inside it.

A row is meant to stay inside the boundaries the list gives it. Inside those boundaries, it sets its own rules.

Here are some things to try.

* **Troubleshoot from the inside out.** Start with the child that looks wrong, then go up one parent at a time until you find the rule that causes it.
* **Look for a theme on the child.** A theme set on the parent applies to its children. If one child has a theme of its own, it keeps it and ignores the parent.
* **Add a parent when two things need a rule between them.** Two buttons side by side don't know about each other. Put them in a container, and the container sets the space between them.
* **Call it a wrapper when that is its only job.** A container that only sets [spacing](../design-tokens/spacing.md) and alignment can be named with the word [wrapper](wrapper.md), such as `label-wrapper`. A developer can see at once what it is for. If your team has another word for it, use that one.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Parent: the word in [Figma](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships), for any object that contains other objects

### Related terms and mentions

<details>

<summary>When something looks wrong: is the cause on the parent? (4)</summary>

* [Child component](child-component.md): made to go inside a parent. Start with the child that looks wrong, and go up one parent at a time until you find the rule that causes it
* [Mode](mode.md): one of the sets of values you can switch between, such as light and dark. In Figma, a layer set to Auto takes its mode from the container it sits in
* [Spacing](../design-tokens/spacing.md): the empty space between things. The space between a label and an icon is often set on the parent, so look there before you move the label
* [Theme](../theme.md): the styling decisions for one context, such as a brand. A theme set on the parent applies to its children, unless a child has one of its own

</details>

<details>

<summary>To build or name a parent: what kind is it? (4)</summary>

* [Composed component](composed-component.md): a component built from other parts, and the parent of those parts
* [Design element](design-element.md): a basic part of a design, such as text or a container. Text cannot hold anything, so only a container around it can be the parent
* [Main component](main-component.md): the original that copies are linked to. Some people call it "the parent", and it is not the container that something sits in
* [Wrapper](wrapper.md): a parent that usually sets only spacing and alignment. With that word in its name, a developer can see what the box is for

</details>

<details>

<summary>Backlinks: 13 pages that link to Parent component</summary>

**Design systems (11):** [Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Composed component](composed-component.md) · [Design element](design-element.md) · [Main component](main-component.md) · [Mode](mode.md) · [Nested component](nested-component.md) · [Sibling component](sibling-component.md) · [Theme](../theme.md) · [Wrapper](wrapper.md)

**Design tokens (1):** [Spacing](../design-tokens/spacing.md)

**Systems thinking (1):** [Relationship](../systems-thinking/relationship.md)

</details>

### Further learning

* Design tools: [Parent, child, and sibling relationships (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
* Code & specs: [Understanding Your UI as a Tree (React)](https://react.dev/learn/understanding-your-ui-as-a-tree)

## Cited sources

1. "This means they take on the mode of their parent container." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
2. "Elements in an auto layout frame are automatically arranged in a frame based on direction, spacing, padding, alignment, and other auto layout properties." - Guide to auto layout, Figma Learn [https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout)
3. "When no value for an inherited property has been specified on an element, the element gets the computed value of that property on its parent element." - Inheritance, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Inheritance)
4. "Every parent component can pass some information to its child components by giving them props." - Passing Props to a Component, React [https://react.dev/learn/passing-props-to-a-component](https://react.dev/learn/passing-props-to-a-component)
5. "Groups all parts of the dialog. Doesn’t render its own HTML element." - Dialog, Base UI documentation [https://base-ui.com/react/components/dialog](https://base-ui.com/react/components/dialog)
6. "Overflow content is not clipped and may be visible outside the element's padding box." - overflow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow)
7. "Clip Content: Hide any objects within the frame that extend beyond the frame's bounds." - Frames in Figma Design, Figma Learn [https://help.figma.com/hc/en-us/articles/360041539473-Frames-in-Figma-Design](https://help.figma.com/hc/en-us/articles/360041539473-Frames-in-Figma-Design)
