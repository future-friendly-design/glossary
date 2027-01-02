---
term: System
slug: system
aliases:
  - systems
keywords:
  - systems
tags:
  - systems-thinking
level: foundational
depth: core
summary: "A system is a set of related parts that work together within a specific context to achieve a goal."
related:
  - systems-thinking
  - system-boundary
  - relationship
  - systems-map
  - design-system
child_of: systems-thinking
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Systems are for user interfaces (Brad Frost)"
    url: https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/
    type: authority
license: CC-BY-4.0
---

# System

## Definition

A system is a set of related parts that work together within a specific context to achieve a goal.

The parts, the way they are connected, the context and the goal all belong to the definition. A box of loose buttons is a set of parts. It becomes a system when the parts are connected and do something together. How two parts are connected is called a [relationship](relationship.md), and the line between the system and everything around it is the [system boundary](system-boundary.md).

A part can be a system too. The Government of Canada's foresight team puts it this way: parts are often systems themselves, and systems are generally parts of other systems.<sup>1</sup>

### Why it matters in design systems

The word "system" is half of the name "[design system](../design-system.md)", and it is easy to read past it. A system is a group of parts that work together towards a goal. So a design system is more than a collection of things to download. Its [components](../component.md) (reusable pieces of an interface, such as a button), its [design tokens](../design-token.md) (design decisions written down with a name) and its documentation have to work together.

Say a team has a beautiful set of buttons in a design file, a different set in the code and a guide that describes a third. Every part exists, and each one may be good. They don't work together, so the people who build the product still have to guess which one is right.

When a team sees all of this as one system, it checks the connections as well as the parts. It asks "is this button good?" and also "is it the same button in the design file, in the code and in the written guide?" Problems like the three buttons show up earlier, and a fix is made in every place that needs it.

### Future friendly approach to systems

**Everything can be a system, if you look at it from the right perspective.** You are a part of your team, your team is a part of a company, and the company is a part of something bigger. In a design system you can move in the other direction, and zoom in.

| Zoom level | The system you are looking at | Some of its parts |
| --- | --- | --- |
| Zoomed out | The design system | Naming, [typography](../../terms/typography.md), [components](../component.md), [design tokens](../design-token.md), code, [documentation](../design-systems/documentation.md) |
| One step in | Typography | [Font family](../../programming-terms/fonts/typeface.md), [font weight](../../programming-terms/fonts/font-weight.md), [font size](../typography/font-size.md), [line height](../typography/line-height.md), [letter spacing](../typography/letter-spacing.md) |

You can zoom in on naming, or on components, in the same way. Each one opens up into parts of its own.

To describe a system you work on, try writing down four things, one idea per sticky note.

* **Parts.** What is it made of? List them first, and organize them later.
* **Inputs.** What influences how the parts are arranged? The size of the team, the technology, the accessibility goals and the needs of the business are all inputs. A design system used by 5 designers needs different decisions from one used by 500.
* **Outputs.** What comes out of it? It could be an interface that people can use, or less time between design and code. Outputs are observed, so they may not be the ones you predicted. Fewer support requests could be one.
* **Feedback loops.** How do the outputs change the next inputs? If the design system helps the business grow, there may be more budget for the team, and that is a new input.

***

## References

**Parent:** [Systems thinking](systems-thinking.md)

**Also called:**

* Subsystem: the word [Brad Frost](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/), who writes about design systems, uses for a system inside a bigger one

### Related terms and mentions

<details>

<summary>To describe a system: what is inside it, what holds it together, and what can change it? (5)</summary>

* [Documentation](../design-systems/documentation.md): the part of a design system that shows people how to use it. It can say what the other parts are for
* [Relationship](relationship.md): how a change to one part influences another. Without relationships, a set of parts is not a system
* [Scaling](scaling.md): doing more without the same amount of extra work. The number of people is an input, so 500 designers need other decisions than 5
* [System boundary](system-boundary.md): the line between the system and everything around it. It says what is inside, and it can move when your question changes
* [Systems map](systems-map.md): a picture of the parts and how they are related. A line you cannot draw is a question to ask

</details>

<details>

<summary>To zoom in on a design system: what smaller parts do you find? (10)</summary>

* [Component](../component.md): a reusable piece of an interface, and a small system of its own. The container of a button sets rules for the label and the icon inside it
* [Component anatomy](../design-systems/component-anatomy.md): the parts inside a component and how they are related. It is what you see when you zoom in on one component
* [Design system](../design-system.md): made of several systems, such as naming, theming and components. Each one can be good, and they still have to work together
* [Design token](../design-token.md): a design decision written down with a name. When two parts of the system use the same one, a new value changes both
* [Font size](../typography/font-size.md): the number that sets how large text is. It is one part of typography, and the line height and the line length depend on it
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. It is one part of typography
* [Letter spacing](../typography/letter-spacing.md): the space between the characters in a piece of text. It is one part of typography, and it can depend on the typeface and the size
* [Line height](../typography/line-height.md): how much space each line takes up. It is one part of typography, and a taller line can mean that a button has to grow
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. It is one part of typography, and a new one can change how the other parts fit
* [Typography](../../terms/typography.md): every choice about how text looks. It is one part of a design system, and has smaller parts of its own, such as the line height

</details>

<details>

<summary>Backlinks: 7 pages that link to System</summary>

**Systems thinking (5):** [Relationship](relationship.md) · [Scaling](scaling.md) · [System boundary](system-boundary.md) · [Systems map](systems-map.md) · [Systems thinking](systems-thinking.md)

**Design systems (2):** [Component anatomy](../design-systems/component-anatomy.md) · [Design system](../design-system.md)

</details>

### Further learning

* Foundations: [Design Systems are for user interfaces (Brad Frost)](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/)

## Cited sources

1. "Parts are often systems themselves, just as systems are generally parts of other systems." - Module 4: System Mapping, Policy Horizons Canada [https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml)
