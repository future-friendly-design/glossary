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
version_added: 0.1
updated: 2026-12-25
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
| Zoomed out | The design system | Naming, typography, components, design tokens, code, documentation |
| One step in | Typography | Font family, font weight, font size, [line height](../typography/line-height.md), [letter spacing](../typography/letter-spacing.md) |

You can zoom in on naming, or on components, in the same way. Each one opens up into parts of its own.

To describe a system you work on, try writing down four things, one idea per sticky note.

* **Parts.** What is it made of? List them first, and organize them later.
* **Inputs.** What influences how the parts are arranged? The size of the team, the technology, the accessibility goals and the needs of the business are all inputs. A design system used by 5 designers needs different decisions from one used by 500.
* **Outputs.** What comes out of it? It could be an interface that people can use, or less time between design and code. Outputs are observed, so they may not be the ones you predicted. Fewer support requests could be one.
* **Feedback loops.** How do the outputs change the next inputs? If the design system helps the business grow, there may be more budget for the team, and that is a new input.

***

### Also called

People rarely use another word for the whole, but the parts have many names. Donella Meadows, who wrote *Thinking in Systems*, calls them elements.<sup>2</sup> A course from MIT xPRO calls them entities.<sup>3</sup> The Open University calls them components,<sup>4</sup> which is confusing in design, where a component is a reusable piece of an interface. When a system is a part of a bigger one, you may hear subsystem. Brad Frost uses that word for the tokens, the colours, the icons and the components inside a design system.<sup>5</sup>

### Related terms and mentions

[Component](../component.md) · [Component anatomy](../design-systems/component-anatomy.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Relationship](relationship.md) · [Scaling](scaling.md) · [System boundary](system-boundary.md) · [Systems map](systems-map.md) · [Systems thinking](systems-thinking.md) · [Systems thinking terms](./)

### Further reading

* Foundations: [Design Systems are for user interfaces (Brad Frost)](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/)

### Sources

1. "Parts are often systems themselves, just as systems are generally parts of other systems." - Module 4: System Mapping, Policy Horizons Canada [https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml)
2. "A system is an interconnected set of elements that is coherently organized in a way that achieves something." - Donella Meadows, Thinking in Systems, page 11, quoted in Susan Stepney's book review [https://www-users.cs.york.ac.uk/ss44/books/pages/m/DonellaHMeadows.htm](https://www-users.cs.york.ac.uk/ss44/books/pages/m/DonellaHMeadows.htm)
3. "You'll be able to identify and describe the relationships among entities in systems" - System Thinking, MIT xPRO [https://learn-xpro.mit.edu/system-thinking](https://learn-xpro.mit.edu/system-thinking)
4. "System components represented by blobs, and described in words or short phrases within the boundary." - Systems maps, OpenLearn, The Open University [https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps](https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps)
5. "A design system often contains many subsystems that make an interface tick" - Brad Frost, Design Systems are for user interfaces [https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/)
