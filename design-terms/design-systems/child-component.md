---
term: Child component
slug: child-component
aliases:
  - child components
  - child
  - children
  - child element
keywords:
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

# Child component

## Definition

A child component is created as a dedicated part of a composed component (its parent component).

A [composed component](composed-component.md) is built by combining other parts, and it is the [parent](parent-component.md) of the parts inside it. "Dedicated" is the important word. A child component has one purpose, to be placed within its parent, and you would not use it alone. That is what makes it different from a [nested component](nested-component.md), which is a standalone component that happens to be inside another one. In code, "child" often covers both.

### Why it matters in design systems

Open a menu in any app. The menu is made of rows, and each row looks and acts the same. Someone designed that row once. But you would never put one menu row on a page without a menu around it.

That row is a child component, a piece that was made only to go inside a bigger one. Making it a [component](../component.md) of its own, which means a piece you can reuse, keeps all the rows the same. A change to one is a change to all of them.

It also affects who needs to see it. In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, a product designer who is looking for a menu wants the menu, not the seven parts it is made of. The people who maintain the system, and the developers who build it, need the parts. So a team has to decide what to call the children, and how easy they should be to find.

### How teams do it

These teams all have parts that belong to one parent. They write the names in different ways.

| Who | An example | How the name shows the parent |
| --- | --- | --- |
| [Nathan Curtis](https://nathanacurtis.substack.com/p/subcomponents-753ce9f6600a), who writes about design systems | `ListItem` | The parent's name comes first<sup>1</sup> |
| [shadcn/ui](https://ui.shadcn.com/docs/components/base/card), a library of code | `CardHeader` | The parent's name comes first<sup>2</sup> |
| [Base UI](https://base-ui.com/react/components/accordion), a library of code | `Accordion.Item` | The parent's name, then a period<sup>3</sup> |
| [Subframe](https://docs.subframe.com/design/components/subcomponents), a design tool | `Card.Header` | The parent's name, then a period<sup>4</sup> |

Teams also make different choices about who can see the children. An article by [Figma](https://www.figma.com/best-practices/components-styles-and-shared-libraries/) suggests leaving small components that designers don't need out of the published library, the collection a team shares.<sup>5</sup> That makes the list shorter. It also has a cost, which is the common mistake below.

### Common mistake

Hiding the children so that nobody uses them by accident. In Figma, you can add a period to the beginning of a component's name to keep it out of the published library.<sup>6</sup> That looks like a tidy solution, but the finished component depends on the hidden part, and that can cause trouble when you publish. You also can't move the hidden part to another file until you publish it.<sup>7</sup> Publish the children, and make them harder to find in another way.

### Future friendly approach to child components

**Make the finished component easy to find, and put its children one step further away.** In Future Friendly UI, Sam Gordashko's design system, `form-select` is a field where you choose one answer from a list. Each answer in the list is a `select-item`.

| | `form-select` | `select-item` |
| --- | --- | --- |
| What it is | The composed parent | A child component |
| What it holds | A label, a box, a message and the list | One answer |
| Can you use it alone? | Yes | No, it needs the list around it |
| Which choices does it have? | Whether the list is open, for example | Whether this answer is the selected one |

The last row shows why the two are separate. Being [selected](selection-state.md) belongs to one answer, not to the whole field, so that choice lives on the child.

Here are some things to try with your own.

* **Let the name show the family.** One way is to start the child's name with the parent's, such as `table-row` and `table-row-cell`. You can tell that the cell belongs to the row, and the row to the table.
* **Add a little distance.** Put the children in their own section, so they are one step further down. In Figma you can also use a slash, such as `menu/item`, which puts them in a group. The cost is that people may then see only the last part of the name, "item".
* **Say it in the description.** One sentence is enough, such as "Child of `split-button`. Use `split-button` in designs."
* **Ask whether it has a life of its own.** If people need the part somewhere else, it is not a child any more. You can make it a standalone component and nest it.

***

## References

**Parent:** [Component](../component.md)

**Also called:**

* Subcomponent: the word [Nathan Curtis](https://nathanacurtis.substack.com/p/subcomponents-753ce9f6600a), who writes about design systems, and [Subframe](https://docs.subframe.com/design/components/subcomponents), a design tool, use
* Child: a wider word. In [Figma](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships), it is anything inside a parent, so a text layer is a child too

### Related terms and mentions

<details>

<summary>To decide whether a component is a child: would anybody use it alone? (3)</summary>

* [Composed component](composed-component.md): built by combining other parts, such as a menu. A menu row is a child because it is made only for the menu
* [Nested component](nested-component.md): works on its own as well. When people need your child component somewhere else, you can turn it into one of these
* [Sibling component](sibling-component.md): a separate component of the same family. It can be used on its own, and a child cannot

</details>

<details>

<summary>To set up the choices: what belongs to the child, and what to the parent? (2)</summary>

* [Parent component](parent-component.md): sets the rules around the child, such as how far apart the rows of a menu are
* [Selection state](selection-state.md): shows a choice that stays. In a list of answers, being selected belongs to one answer, so that choice goes on the child

</details>

<details>

<summary>To publish a child component: who has to find it? (2)</summary>

* [Component library](component-library.md): the collection of components a team publishes. The finished component depends on the child, so leaving the child out can cause trouble. It can be there and still be harder to find
* [Design system](../design-system.md): serves product designers, who look for the finished menu, and the people who maintain the parts it is made of

</details>

<details>

<summary>Backlinks: 13 pages that link to Child component</summary>

**Design systems (11):** [Component](../component.md) · [Component anatomy](component-anatomy.md) · [Component library](component-library.md) · [Composed component](composed-component.md) · [Design element](design-element.md) · [Design system](../design-system.md) · [Nested component](nested-component.md) · [Parent component](parent-component.md) · [Selection state](selection-state.md) · [Sibling component](sibling-component.md) · [Wrapper](wrapper.md)

**Systems thinking (1):** [Relationship](../systems-thinking/relationship.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md)

</details>

### Further learning

* Design tools: [Parent, child, and sibling relationships (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039959014-Parent-child-and-sibling-relationships)
* Code & specs: [Understanding Your UI as a Tree (React)](https://react.dev/learn/understanding-your-ui-as-a-tree)

## Cited sources

1. "with names (ListItem or CardText) that prepend the parent name (List or Card) to establish scope and intent." - Subcomponents, Nathan Curtis [https://nathanacurtis.substack.com/p/subcomponents-753ce9f6600a](https://nathanacurtis.substack.com/p/subcomponents-753ce9f6600a)
2. "The CardHeader component is used for a title, description, and optional action." - Card, shadcn/ui documentation [https://ui.shadcn.com/docs/components/base/card](https://ui.shadcn.com/docs/components/base/card)
3. "`<Accordion.Item>`" - Accordion, Base UI documentation [https://base-ui.com/react/components/accordion](https://base-ui.com/react/components/accordion)
4. "In this example, Card is the parent component. Header, Body, and Footer are subcomponents." - Subcomponents, Subframe documentation [https://docs.subframe.com/design/components/subcomponents](https://docs.subframe.com/design/components/subcomponents)
5. "By excluding these from the publishing process, you can improve the experience for the users of the libraries" - Components, styles, and shared libraries, Figma [https://www.figma.com/best-practices/components-styles-and-shared-libraries/](https://www.figma.com/best-practices/components-styles-and-shared-libraries/)
6. "Add a period . to the beginning of the component's name." - Hide styles, components, and variables when publishing, Figma Learn [https://help.figma.com/hc/en-us/articles/360039238193-Hide-styles-components-and-variables-when-publishing](https://help.figma.com/hc/en-us/articles/360039238193-Hide-styles-components-and-variables-when-publishing)
7. "It's not possible to move hidden components between files." - Move published components, Figma Learn [https://help.figma.com/hc/en-us/articles/4404848314647-Move-published-components](https://help.figma.com/hc/en-us/articles/4404848314647-Move-published-components)
