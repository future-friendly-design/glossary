---
term: Systems map
slug: systems-map
aliases:
  - system map
  - systems mapping
  - system mapping
keywords:
  - system map
  - systems mapping
  - system mapping
tags:
  - systems-thinking
level: foundational
depth: core
summary: "A systems map visualizes the relationships between the parts of the system, providing a high-level understanding of how the system works."
related:
  - systems-thinking
  - system
  - relationship
  - system-boundary
  - design-system
child_of: systems-thinking
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Systems maps (OpenLearn, The Open University)"
    url: https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps
    type: authority
  - title: "Module 4: System Mapping (Policy Horizons Canada)"
    url: https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml
    type: resource
license: CC-BY-4.0
---

# Systems map

## Definition

A systems map visualizes the relationships between the parts of the system, providing a high-level understanding of how the system works.

A [system](system.md) is a set of related parts that work together within a specific context to achieve a goal, and a [relationship](relationship.md) is how two of those parts are connected. At its simplest, a map is a few notes with lines between them. It leaves out most of the detail on purpose, so that you can see how a change in one area may reach the others. It is one of the tools of [systems thinking](systems-thinking.md), which means exploring a topic by looking at how its parts are connected.

Some people draw systems maps with no lines at all. The section "[How teams do it](#how-teams-do-it)" shows why.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, is spread over many places. Some of it is in a design tool, some is in code and some is in people's heads. A systems map is a picture that puts the parts and the connections between them in one place.

Imagine that somebody asks "where does this blue come from?" Without a map, you open a file, find that the colour lives in another file, ask who owns that one, and wait for permission to see it. With a map, you follow a line.

A map also shows you what you don't know. If you can't draw the line between two parts, you have found a question to ask before you change anything, and not after. And it gives people who do different work the same thing to look at. A designer, a developer and a marketing lead can all point at one picture and say "yes, that's right" or "no, you missed something".

### How teams do it

People who draw maps of systems don't agree on what goes on them. The biggest difference is the lines.

| Kind of map | What it shows | Lines and arrows |
| --- | --- | --- |
| [Systems map](https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps), as The Open University teaches it | The parts as blobs, inside or outside a [boundary](system-boundary.md) | Not normally allowed<sup>1</sup> |
| [Structural system map](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml), from Policy Horizons Canada | The essential parts, and which ones are related | Connections with no direction<sup>2</sup> |
| [Causal loop diagram](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml), described on the same page | What makes something else grow or shrink | Links that say whether one thing increases or reduces the effect on another<sup>3</sup> |
| [GIGA-map](https://archive.nordes.org/index.php/n13/article/view/104), by Birger Sevaldson | Many layers and scales in one very large picture<sup>4</sup> | Relations between things that seem to be separate |

So before two people compare their maps, it helps to ask what each one means by a line.

### Future friendly approach to systems maps

**Use sticky notes and lines, and keep it rough.** Put one part on each note, and draw a line between the parts that are related. A whiteboard, a piece of paper or a tool such as FigJam all work.

This is part of a map for Future Friendly UI, Sam Gordashko's design system, zoomed in on the size of an icon.

| This note | Has a line to | Because |
| --- | --- | --- |
| [Font size](../typography/font-size.md) of a small label | Icon size beside a small label | The icon is the same size as the text |
| Icon size beside a small label | Button, menu, select, input | They all use it for their icons |

It is only two rows, and it already answers a real question: if the text gets bigger, what else has to be checked?

* **Keep it alive.** A systems map is a living thing that is never done, in the same way that a design system is never done. Use it to find the gaps in what you know, and not as something to finish and hand over.
* **Leave the arrowheads off.** You can read the same map from the top down or from the bottom up, and an arrow tells people that only one direction is right. Developers are often the first to notice when it is wrong.
* **Map one part at a time.** One huge map of everything gets overwhelming. Make one for colour, one for type and one for spacing, and connect them later.
* **Start from either end.** If you know what the system is, begin at the top and break it into parts. If you have a heap of parts, begin at the bottom and see what they add up to.
* **Stack notes for things that switch.** If there are three brands, put three notes in a stack. One note with no stack means that part stays the same everywhere. A switch such as brand, or light and dark, is called a [theme dimension](../design-tokens/theme-dimension.md), so a stack shows which parts it reaches.
* **Test it with a question.** Pick any part and ask "if I change this, can I see what it reaches?" If yes, the map works. If no, move things around.

A map can also be tidy, with rows and columns, or a list in a text file. The right mapping style is the one that works for you and your team.

***

## References

**Parent:** [Systems thinking](systems-thinking.md)

**Also called:**

* System map: also written like this in [a course by Policy Horizons Canada](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml), a government team that studies possible futures

### Related terms and mentions

<details>

<summary>To draw a map: what goes on the notes, and what goes between them? (5)</summary>

* [Font size](../typography/font-size.md): how large text is. On a map, it can be one of the notes, with a line to the icon that follows it
* [Relationship](relationship.md): how a change to one part influences another. On many maps it is a line. Some people add arrows and some leave them off, so ask what a line means before you compare two maps
* [System](system.md): a set of related parts that work together. Each part can be one note, and one map can be about one part of a bigger system
* [System boundary](system-boundary.md): the line between what is inside and what is outside. Some maps show the parts on both sides of it
* [Theme dimension](../design-tokens/theme-dimension.md): one switch, such as brand, or light and dark. A stack of notes can show which parts change with that switch

</details>

<details>

<summary>To use a map: which question can it answer? (3)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. Before you rename something, a map can show what uses the old name. It can miss something, so ask the developers too
* [Design system](../design-system.md): is spread over design files, code and people's heads. A map can show in one picture where a blue comes from and what uses it
* [Scaling](scaling.md): doing more without the same amount of extra work. Before you add a brand, the map can show which parts the brand will reach

</details>

<details>

<summary>Backlinks: 7 pages that link to Systems map</summary>

**Systems thinking (5):** [Relationship](relationship.md) · [Scaling](scaling.md) · [System](system.md) · [System boundary](system-boundary.md) · [Systems thinking](systems-thinking.md)

**Design tokens (1):** [Theme dimension](../design-tokens/theme-dimension.md)

**Design systems (1):** [Design system](../design-system.md)

</details>

### Further learning

* Foundations: [Systems maps (OpenLearn, The Open University)](https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps)
* Resource library: [Module 4: System Mapping (Policy Horizons Canada)](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml)

## Cited sources

1. "Note: linking lines, arrows, etc. are not normally permitted elements." - Systems maps, OpenLearn, The Open University [https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps](https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps)
2. "It shows the essential elements in the system, and which are related, but not the direction of the relationship." - Module 4: System Mapping, Policy Horizons Canada [https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml)
3. "A positive causal link means two elements in a system have an amplifying relationship, while a negative causal link means they have a dampening relationship." - Module 4: System Mapping, Policy Horizons Canada [https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml)
4. "GIGA-mapping is super extensive mapping across multiple layers and scales, investigating relations between seemingly separated categories" - Birger Sevaldson, GIGA-Mapping: Visualisation for complexity and systems thinking in design, Nordes [https://archive.nordes.org/index.php/n13/article/view/104](https://archive.nordes.org/index.php/n13/article/view/104)
