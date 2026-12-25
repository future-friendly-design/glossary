---
term: Parent component
slug: parent-component
aliases:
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
version_added: 0.1
updated: 2026-12-25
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

The rules are things like how much space goes between the [children](child-component.md), how they line up and which direction they flow in. The children provide the content. In this sense, a child is anything inside the parent, such as a label. A child component is narrower, a component that was made only for one parent. This works at every size. Inside one button, the button's container is the parent of its label and its icon. In a form, the form is the parent of the fields. A parent is always a container, even if you can't see it.

### Why it matters in design systems

Most of the time, parents set the rules for their children. That is true in life, and it is a good way to understand why an interface does what it does.

When a [component](../component.md) doesn't behave the way you expect, the reason is usually here. Either the rules set by the parent are not cooperating with the children, or the children are not cooperating with the parent. So when a label sits too close to an icon, don't move the label. Look at the container around it, because the space belongs to the parent.

It also explains [themes](../theme.md), the sets of styling decisions a design can switch between, such as light and dark. A theme set on the parent applies to its children. If one child has a theme of its own, it keeps it and ignores the parent.

### Example

Think of a list of settings, where each row has a label and a switch.

1. The row is a parent. It says that the switch and the label sit side by side, how far apart they are, and what happens when the label is long.
2. The list is also a parent. It says that the rows go one below the other, and that each row fills the width of the list.
3. So each row is a child of the list and a parent to what is inside it.

A row is meant to stay inside the boundaries the list gives it. Inside those boundaries, it sets its own rules.

### Also called

Figma: parent. It uses the word for any object that contains other objects.<sup>1</sup> In React, a common way of building interfaces, a parent component is one that holds other components, and it can be a child of another one.<sup>2</sup> HTML, the code that gives a web page its structure, uses parent and child for elements in the same way.<sup>3</sup>

The people who make a design system sometimes mean the [main component](main-component.md) when they say "the parent". That is a different thing. The main component is the original that copies are linked to. A parent is the container that something sits in.

### Common mistake

Expecting text to be a parent. Text is not a container, so it can't hold anything. The same goes for the drawn shape of an icon. As soon as you put a container around the text, the container is the parent, and then it can hold more than one thing.

### In practice

* **Troubleshoot from the inside out.** Start with the child that looks wrong, then go up one parent at a time until you find the rule that causes it.
* **Add a parent when two things need a rule between them.** Two buttons side by side don't know about each other. Put them in a container, and the container sets the space between them.
* **Call it a wrapper when that is its only job.** A container that only sets [spacing](../design-tokens/spacing.md) and alignment is often named with the word wrapper, such as `label-wrapper`. A developer can see at once what it is for.

***

### Related terms and mentions

[Child component](child-component.md) · [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Composed component](composed-component.md) · [Design element](design-element.md) · [Main component](main-component.md) · [Nested component](nested-component.md) · [Sibling component](sibling-component.md) · [Spacing](../design-tokens/spacing.md) · [Theme](../theme.md) · [Design systems](./)

### Further reading

* Design tools: [Parent, child, and sibling relationships (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
* Code & specs: [Understanding Your UI as a Tree (React)](https://react.dev/learn/understanding-your-ui-as-a-tree)

### Sources

1. "Parents are objects - namely frames, components and groups - that contain other objects." - Parent, child, and sibling relationships, Figma Learn [https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
2. "As we nest components, we have the concept of parent and child components, where each parent component may itself be a child of another component." - Understanding Your UI as a Tree, React [https://react.dev/learn/understanding-your-ui-as-a-tree](https://react.dev/learn/understanding-your-ui-as-a-tree)
3. "Parent node: A node which has another node inside it." - DOM scripting introduction, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting)
