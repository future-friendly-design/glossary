---
term: Systems thinking
slug: systems-thinking
aliases:
  - system thinking
  - thinking in systems
keywords:
  - system thinking
  - thinking in systems
tags:
  - design-system
level: foundational
depth: deep
summary: "Systems thinking is a framework for exploring complex topics by mapping the relationships and interactions between the parts of the system."
related:
  - system
  - system-boundary
  - relationship
  - systems-map
  - scaling
  - design-system
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Dancing With Systems (Donella Meadows)"
    url: https://donellameadows.org/archives/dancing-with-systems/
    type: authority
  - title: "Four building blocks of systems thinking (Derek Cabrera and Laura Cabrera)"
    url: https://i2insights.org/2022/04/12/dsrp-systems-thinking-building-blocks/
    type: resource
license: CC-BY-4.0
---

# Systems thinking

## Definition

Systems thinking is a framework for exploring complex topics by mapping the relationships and interactions between the parts of the system.

The simplest way to say it is thinking about all things as systems. A [system](system.md) is a set of related parts that work together within a specific context to achieve a goal, and a [relationship](relationship.md) is how two of those parts are connected. So instead of studying one part alone, you look at what it is connected to, and at what happens to the others when it changes. A [systems map](systems-map.md) is a tool for doing that, and a [system boundary](system-boundary.md) says how much of the world you are looking at.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, is full of parts that depend on each other. Systems thinking is a way to look at the parts and the connections between them at the same time. Without it, a team fixes one part and is surprised by what happens to another.

Here is an example. A company chooses a new [typeface](../../programming-terms/fonts/typeface.md). It looks like one decision about type. But the guidelines say that each icon has to match the height of the line of text beside it, so the icons are part of the decision too. Somebody who looks only at the type finds out after the change is made. Somebody who asks "what is this connected to?" finds out before.

Systems thinking also makes a big topic small enough to work on. You can zoom in on one part, such as colour, work on that, and zoom out again to see where it fits.

### How teams do it

There is more than one framework for systems thinking, and the term can mean different things to different people.<sup>1</sup> These three start from different questions.

| Approach | What it asks you to look at |
| --- | --- |
| [DSRP](https://i2insights.org/2022/04/12/dsrp-systems-thinking-building-blocks/), by Derek Cabrera and Laura Cabrera | Four patterns: distinctions, systems, relationships and perspectives<sup>2</sup> |
| [The iceberg](https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/), as Michael Goodman describes it in The Systems Thinker | Three levels of a problem: events, patterns and structure<sup>3</sup> |
| [Policy Horizons Canada](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml), a government team that studies possible futures | How the parts act on each other, and what that does to the whole<sup>4</sup> |

### Common mistake

Trying to solve a problem with many sides using a flat tool. A design system may need light and dark mode, several brands, small and large screens, and options for accessibility, all at once. A spreadsheet or a table of [variables](../figma-variable.md), the values stored in a design tool, has rows and columns. It is a two-dimensional solution to a multidimensional problem, so people open it, look at the empty grid and can't work out where anything should go. Think it through outside the grid first, and fill in the grid when you know how the parts are connected.

### Future friendly approach to systems thinking

**Ask four questions before you change anything.** The questions come from DSRP, the framework by the Cabreras in the table above. We find it the simplest one to remember and to use on a design system. This is how it can work when somebody asks for a dark mode.

| Pattern | The question | For a dark mode |
| --- | --- | --- |
| Distinctions | What is it, and what is it not? | It is a second set of colours. It is not a new brand. Brand is a separate [theme dimension](../design-tokens/theme-dimension.md), or switch |
| Systems | What are its parts? | Backgrounds, text, borders, shadows, icons |
| Relationships | What is connected to what? | Text may need a different [font weight](../../programming-terms/fonts/font-weight.md) to stay easy to read on a dark background, so type is connected too |
| Perspectives | How does it look to each person who touches it? | A developer needs to know how it switches. Someone in marketing needs a logo that works on both |

To try it with your team, start with these.

* **Start with "is not".** When you are stuck on what something is, think of the opposite. Ask a child what they want for dinner and you may get "I don't know". Offer tacos, and you find out very quickly what dinner is not.
* **Ask different groups the same question.** Put the "is" and "is not" question to designers, developers and the people who pay for the work, and look at where the answers overlap. They will not all think the same parts are important.
* **Look at a few parts at a time.** Five to seven is plenty. Zoom in on one part, look one step out at what it touches, and leave the rest for later.

If another framework suits your team better, use it. The habit of asking what something is connected to matters more than the name of the method.

***

## References

**Also called:**

* System thinking: the name of [a course by MIT xPRO](https://learn-xpro.mit.edu/system-thinking)

### Related terms and mentions

<details>

<summary>To look at the whole before you change a part: what do you have to find? (4)</summary>

* [Relationship](relationship.md): how a change to one part influences another. Ask what each part is connected to, and not only whether it is good
* [System](system.md): a set of related parts that work together. In systems thinking, a button, a design system and a company can each be one
* [System boundary](system-boundary.md): the line between what you are looking at and everything else. It can move when your question changes
* [Systems map](systems-map.md): a picture of the parts and how they are related. It lets several people check one idea of the system together

</details>

<details>

<summary>To use systems thinking on a design system: what is easy to miss? (6)</summary>

* [Design system](../design-system.md): full of parts that depend on each other, so a fix to one part can change another
* [Figma variable](../figma-variable.md): a value saved under a name in Figma. The variables are in rows and columns, and a system with brands, modes and screen sizes has more sides than that
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Light text on a dark background may need another weight, so dark mode is not only about colours
* [Scaling](scaling.md): doing more without the same amount of extra work. Before you add a brand, look at which parts it will reach
* [Theme dimension](../design-tokens/theme-dimension.md): one switch, such as brand, or light and dark. Asking "is this a brand or a mode?" keeps two switches from being mixed up
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. Changing it can also change line heights, icons and the room for other languages

</details>

<details>

<summary>Backlinks: 6 pages that link to Systems thinking</summary>

**Systems thinking (5):** [Relationship](relationship.md) · [Scaling](scaling.md) · [System](system.md) · [System boundary](system-boundary.md) · [Systems map](systems-map.md)

**Design systems (1):** [Design system](../design-system.md)

</details>

### Further learning

* Foundations: [Dancing With Systems (Donella Meadows)](https://donellameadows.org/archives/dancing-with-systems/)
* Resource library: [Four building blocks of systems thinking (Derek Cabrera and Laura Cabrera)](https://i2insights.org/2022/04/12/dsrp-systems-thinking-building-blocks/)

## Cited sources

1. "It’s important to remember that the term “systems thinking” can mean different things to different people." - Michael Goodman, Systems Thinking: What, Why, When, Where, and How?, The Systems Thinker [https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/](https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/)
2. "We briefly present DSRP theory which describes four universal patterns" - Derek Cabrera and Laura Cabrera, Four building blocks of systems thinking, i2Insights [https://i2insights.org/2022/04/12/dsrp-systems-thinking-building-blocks/](https://i2insights.org/2022/04/12/dsrp-systems-thinking-building-blocks/)
3. "Have the group describe the problem from all three angles: events, patterns, and structure" - Michael Goodman, Systems Thinking: What, Why, When, Where, and How?, The Systems Thinker [https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/](https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/)
4. "Systems thinking focuses on analyzing how individual parts of the system interact with other parts to produce significant impacts on the system as a whole." - Module 4: System Mapping, Policy Horizons Canada [https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml](https://horizons.service.canada.ca/en/our-work/learning-materials/foresight-training-manual-module-4-system-mapping/2/index.shtml)
