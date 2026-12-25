---
term: Child component
slug: child-component
aliases:
  - child components
  - child
  - children
  - child element
tags:
  - design-system
level: intermediate
depth: deep
summary: "A child component is created as a dedicated part of a composed component (its parent component)."
tool_names:
  figma: Child
related:
  - parent-component
  - composed-component
  - nested-component
  - component
child_of: component
contrasts_with:
  - nested-component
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

# Child component

## Definition

A child component is created as a dedicated part of a composed component (its parent component).

A [composed component](composed-component.md) is built by combining other parts, and it is the [parent](parent-component.md) of the parts inside it. "Dedicated" is the important word. A child component has one purpose, to be placed within its parent, and you would not use it alone. That is what makes it different from a [nested component](nested-component.md), which is a standalone component that happens to be inside another one.

### Why it matters in design systems

Open a menu in any app. The menu is made of rows, and each row looks and acts the same. Someone designed that row once. But you would never put one menu row on a page without a menu around it.

That row is a child component. Making it a [component](../component.md) of its own keeps all the rows the same, and a change to one is a change to all of them.

It also affects who needs to see it. A product designer who is looking for a menu wants the menu, not the seven parts it is made of. The people who maintain the system, and the developers who build it, need the parts. A good library makes the finished component easy to find and puts the children one step further away.

### Example

In Future Friendly UI, Sam Gordashko's [design system](../design-system.md), `form-select` is a field where you choose one answer from a list. Each answer in the list is a `select-item`.

| | `form-select` | `select-item` |
| --- | --- | --- |
| What it is | The composed parent | A child component |
| What it holds | A label, a box, a message and the list | One answer |
| Can you use it alone? | Yes | No, it needs the list around it |
| Which choices does it have? | Whether the list is open, for example | Whether this answer is the selected one |

The last row shows why the two are separate. Being [selected](selection-state.md) belongs to one answer, not to the whole field, so that choice lives on the child.

### Also called

In everyday use, **child** is wider than this. In Figma, children are any objects contained within a parent,<sup>1</sup> so a text layer is a child too. In HTML, the code that gives a web page its structure, a child is anything directly inside something else.<sup>2</sup> People say child element when they mean a part, such as the label of a button, and child component when that part is a component of its own.

React, a common way of building interfaces, uses parent and child for any components that are nested.<sup>3</sup> It doesn't matter there whether it was made only for that parent.

### Common mistake

Hiding the children so that nobody uses them by accident. In Figma, you can add a period to the beginning of a component's name to keep it out of the published library.<sup>4</sup> That looks like a tidy solution, but the finished component depends on the hidden part, and that can cause trouble when you publish. You also can't move the hidden part to another file until you publish it.<sup>5</sup> Publish the children, and make them harder to find in another way.

### In practice

* **Let the name show the family.** One way is to start the child's name with the parent's, such as `table-row` and `table-row-cell`. You can tell that the cell belongs to the row, and the row to the table.
* **Add a little distance.** Put the children in their own section, so they are one step further down. In Figma you can also use a slash, such as `menu/item`, which puts them in a group. The cost is that people may then see only the last part of the name, "item".
* **Say it in the description.** One sentence is enough, such as "Child of `split-button`. Use `split-button` in designs."
* **Ask whether it has a life of its own.** If people need the part somewhere else, it is not a child any more. Make it a standalone component and nest it.

***

### Related terms and mentions

[Component](../component.md) · [Component anatomy](component-anatomy.md) · [Composed component](composed-component.md) · [Design element](design-element.md) · [Design system](../design-system.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Nested component](nested-component.md) · [Parent component](parent-component.md) · [Selection state](selection-state.md) · [Sibling component](sibling-component.md) · [Design systems](./)

### Further reading

* Design tools: [Parent, child, and sibling relationships (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
* Code & specs: [Understanding Your UI as a Tree (React)](https://react.dev/learn/understanding-your-ui-as-a-tree)

### Sources

1. "Children are objects that are contained within a parent." - Parent, child, and sibling relationships, Figma Learn [https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
2. "Child node: A node directly inside another node." - DOM scripting introduction, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/DOM_scripting)
3. "As we nest components, we have the concept of parent and child components, where each parent component may itself be a child of another component." - Understanding Your UI as a Tree, React [https://react.dev/learn/understanding-your-ui-as-a-tree](https://react.dev/learn/understanding-your-ui-as-a-tree)
4. "Add a period . to the beginning of the component's name." - Hide styles, components, and variables when publishing, Figma Learn [https://help.figma.com/hc/en-us/articles/360039238193-Hide-styles-components-and-variables-when-publishing](https://help.figma.com/hc/en-us/articles/360039238193-Hide-styles-components-and-variables-when-publishing)
5. "It's not possible to move hidden components between files." - Move published components, Figma Learn [https://help.figma.com/hc/en-us/articles/4404848314647-Move-published-components](https://help.figma.com/hc/en-us/articles/4404848314647-Move-published-components)
