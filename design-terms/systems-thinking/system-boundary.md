---
term: System boundary
slug: system-boundary
aliases:
  - system boundaries
  - boundary
  - scope of a system
keywords:
  - system boundaries
  - boundary
  - scope of a system
tags:
  - systems-thinking
level: intermediate
depth: core
summary: "A system boundary defines what is inside a system and what is outside it."
related:
  - system
  - systems-thinking
  - systems-map
  - relationship
  - governance
  - design-system
child_of: system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Systems are for user interfaces (Brad Frost)"
    url: https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/
    type: authority
  - title: "(Re)drawing System Boundaries (Jorge Arango)"
    url: https://jarango.com/2021/04/21/redrawing-system-boundaries/
    type: resource
license: CC-BY-4.0
---

# System boundary

## Definition

A system boundary defines what is inside a system and what is outside it.

A [system](system.md) is a set of related parts that work together within a specific context to achieve a goal. The boundary separates the parts from the context. Things in the context are not part of the system, but they can affect it, or be affected by it.<sup>1</sup>

The boundary is a line that people choose. The Open University describes it as a notional line, an idea that doesn't have to match a real-life barrier, such as the limits of an organization.<sup>2</sup> Donella Meadows, who wrote *Thinking in Systems*, says that where you draw it depends on the questions you want to ask.<sup>3</sup> So it can move when the question changes.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, touches almost everything a company makes. That makes it hard to say where it stops. The system boundary is the answer to "is this part of the design system, or not?"

Think of the slides that people use for presentations. They have the logo, the colours and the type in them. Does the design system team make the slide templates, or does somebody else? Either answer is fine. The trouble starts when nobody has decided. One person waits for a template that nobody is making, and another makes one that doesn't match.

With a boundary, a team knows what it has to look after, and other people know what they can expect from it. A system boundary also shows a team who it needs to talk to. Say the marketing team chooses the brand's colours. That choice is made outside the boundary, and it still changes every button, because the buttons use those colours. The design system team doesn't make the decision, so it has to ask to hear about it early.

### How teams do it

These published design systems all have a way to decide whether something new belongs inside. They put the line in different places.

| Design system | What helps something get in | What stays out |
| --- | --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/community/contribution-criteria), by the UK government | Evidence that it would be useful for many teams or services<sup>4</sup> | Something that repeats what is already there<sup>5</sup> |
| [CMS Design System](https://design.cms.gov/getting-started/contribution-guidance), with themes for Medicare.gov and HealthCare.gov | Many product teams need it again and again<sup>6</sup> | Something too specific to one product<sup>7</sup> |
| [SBB](https://digital.sbb.ch/en/design-system/organisation/contributing/), the Swiss railway | It can be used on many occasions<sup>8</sup> | Components that contain business logic,<sup>9</sup> the rules of one particular service |
| [GitLab](https://design.gitlab.com/get-started/contribute) | It fits one of two layers. The design system team owns the core layer,<sup>10</sup> and the teams who make extended parts own those<sup>11</sup> | Anything the team classifies as out of scope<sup>12</sup> |

Brad Frost sets the boundary by subject. In his work, a design system handles common interface patterns that can be used across an organization.<sup>13</sup> Brand, content and voice have a close [relationship](relationship.md) with it, and are looked after somewhere else.

A system boundary is not the same as governance. A boundary says what is inside. [Governance](../design-systems/governance.md) says who decides that, and how someone asks for a change.

### Future friendly approach to system boundaries

**Say what it is not.** People can often tell you what something isn't long before they can tell you what it is. Take a request apart, put each idea on its own sticky note, and sort the notes into four groups. This example is made up. A team has been asked for a dark mode.

| Group | What goes here | Example |
| --- | --- | --- |
| Is | What we are working on now | Dark colours for every component |
| Is not | What we have decided to leave out | New typefaces |
| Could be | What we can already see coming | A high contrast mode |
| Unknown | What we have to ask about | Do the charts change too? |

The "is" and "is not" groups ask one question: what is it, and what is it not? That question is called distinctions in DSRP, a framework by Derek Cabrera and Laura Cabrera. The [systems thinking](systems-thinking.md) page explains it. The "could be" group is for the future. You are not building those things today, and knowing about them can change how you build the ones you are.

* **Fill in "unknown" honestly.** Each note there is a question, and somebody in the company probably knows the answer.
* **Do it with more than one group.** Designers, developers and stakeholders often draw the line in different places, so look at where their answers overlap.
* **Look again when something big changes.** A new brand, a new product or a mobile app can move the line. Move it on purpose, and write down why in an [architecture decision record](../architecture-decision-record.md), a note that keeps the reason for a decision.

***

## References

**Parent:** [System](system.md)

**Also called:**

* Scope: the usual word in projects, as in "out of scope" in [GitLab's guide to contributing](https://design.gitlab.com/get-started/contribute)

### Related terms and mentions

<details>

<summary>To decide where the boundary goes: what is inside, and who says so? (4)</summary>

* [Architecture decision record](../architecture-decision-record.md): keeps the reason for a decision. When you move the line for a new product, write down why
* [Design system](../design-system.md): touches almost everything a company makes. If nobody decides who makes the slide templates, two people can make them, or nobody does
* [Governance](../design-systems/governance.md): how a team decides who can change the design system. The boundary says what is inside, and governance says how something new gets in
* [Systems thinking](systems-thinking.md): a way of looking at how parts are connected. One of its frameworks asks "What is it, and what is it not?"

</details>

<details>

<summary>To see what crosses the boundary: who do you have to talk to? (2)</summary>

* [Relationship](relationship.md): how a change to one part influences another. If the marketing team chooses the brand's colours, that choice can change every button inside the boundary
* [Systems map](systems-map.md): a picture of the parts and how they are related. Some kinds draw the boundary as well, so people can see what is outside

</details>

<details>

<summary>To say "scope" in Figma: do people hear something else? (1)</summary>

* [Scoping](../design-systems/scoping.md): a setting that limits where a variable shows up in Figma. It is not about what belongs to the design system

</details>

<details>

<summary>Backlinks: 7 pages that link to System boundary</summary>

**Systems thinking (4):** [Relationship](relationship.md) · [System](system.md) · [Systems map](systems-map.md) · [Systems thinking](systems-thinking.md)

**Design systems (3):** [Architecture decision record](../architecture-decision-record.md) · [Design system](../design-system.md) · [Governance](../design-systems/governance.md)

</details>

### Further learning

* Foundations: [Design Systems are for user interfaces (Brad Frost)](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/)
* Resource library: [(Re)drawing System Boundaries (Jorge Arango)](https://jarango.com/2021/04/21/redrawing-system-boundaries/)

## Cited sources

1. "The environment of a system is made up of those things that are not part of the system, but can affect the system or be affected by the system." - Systems maps, OpenLearn, The Open University [https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps](https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps)
2. "The boundary is a notional line, a subjective idea, that doesn’t have to correspond to any real life barrier (e.g. the limits of an organisation)." - Systems maps, OpenLearn, The Open University [https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps](https://www.open.edu/openlearn/science-maths-technology/engineering-technology/systems-maps)
3. "Where to draw a boundary around a system depends on the purpose of the discussion—the questions we want to ask." - Donella Meadows, Thinking in Systems, quoted by Jorge Arango [https://jarango.com/2021/04/21/redrawing-system-boundaries/](https://jarango.com/2021/04/21/redrawing-system-boundaries/)
4. "There is evidence that this component or pattern would be useful for many teams or services." - Contribution criteria, GOV.UK Design System [https://design-system.service.gov.uk/community/contribution-criteria](https://design-system.service.gov.uk/community/contribution-criteria)
5. "It does not replicate something already in the Design System." - Contribution criteria, GOV.UK Design System [https://design-system.service.gov.uk/community/contribution-criteria](https://design-system.service.gov.uk/community/contribution-criteria)
6. "The design is repeatedly needed across multiple product teams." - Contribution guidance, CMS Design System [https://design.cms.gov/getting-started/contribution-guidance](https://design.cms.gov/getting-started/contribution-guidance)
7. "The use case is too niche or specific to a single product or workflow and lacks broader applicability." - Contribution guidance, CMS Design System [https://design.cms.gov/getting-started/contribution-guidance](https://design.cms.gov/getting-started/contribution-guidance)
8. "Can be used on multiple occasions" - Contributing, SBB Design System [https://digital.sbb.ch/en/design-system/organisation/contributing/](https://digital.sbb.ch/en/design-system/organisation/contributing/)
9. "Components with business logic or attached services/APIs have no chance to be included." - Contributing, SBB Design System [https://digital.sbb.ch/en/design-system/organisation/contributing/](https://digital.sbb.ch/en/design-system/organisation/contributing/)
10. "It includes widely used foundational elements, components, patterns, and guidelines that the Design System team directly owns." - Contributing, GitLab Pajamas [https://design.gitlab.com/get-started/contribute](https://design.gitlab.com/get-started/contribute)
11. "The teams who create extended contributions own them." - Contributing, GitLab Pajamas [https://design.gitlab.com/get-started/contribute](https://design.gitlab.com/get-started/contribute)
12. "the Design System team will classify the contribution as core, extended, or out of scope for the design system." - Contributing, GitLab Pajamas [https://design.gitlab.com/get-started/contribute](https://design.gitlab.com/get-started/contribute)
13. "design systems handle everything related to common interface patterns that can be used across the organization." - Brad Frost, Design Systems are for user interfaces [https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/](https://bradfrost.com/blog/post/design-systems-are-for-user-interfaces/)
