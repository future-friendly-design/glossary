---
term: Governance
slug: governance
aliases:
  - design system governance
  - governance model
  - governance process
tags:
  - design-system
level: intermediate
depth: deep
summary: "Governance is how a team decides who can change a design system, and how each change is asked for, approved and shared."
related:
  - design-system
  - versioning
  - deprecation
  - documentation
  - architecture-decision-record
  - source-of-truth
child_of: design-system
contrasts_with:
  - architecture-decision-record
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "A Design System Governance Process (Brad Frost)"
    url: https://bradfrost.com/blog/post/a-design-system-governance-process/
    type: authority
license: CC-BY-4.0
---

# Governance

## Definition

Governance is how a team decides who can change a design system, and how each change is asked for, approved and shared.

A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, belongs to many people, and sooner or later two of them will want different things from it. Governance is the agreement about what happens then. It covers the whole life of a part: how a new one gets in, how changes to it are numbered ([versioning](versioning.md)), and how it is retired ([deprecation](deprecation.md)). It can be a page of rules at a large company, or three sentences that a small team agreed on.

### Why it matters in design systems

A team needs a date picker by Friday, and the design system does not have one. Can they make their own? Can they add it for everyone? Who do they ask? If nobody knows, they will build something, because they still have to finish by Friday.

Brad Frost makes the same point. Product teams care most about getting their work out, and without a clear way forward they may work around the system or leave it.<sup>1</sup> He suggests that a team answers questions like these before they come up:<sup>2</sup>

* How do we handle a request for something new?
* How do we retire something old?
* Who approves a change?
* How will people find out about it?

The answers do not need to be complicated. They need to be written down where people can find them.

### Example

This example is made up. One team looks after the design system for a whole company. A second team builds on top of it, and its tables need shorter rows than the system has.

1. The second team keeps using what works. Its colours and buttons still come from the shared system, which stays the [source of truth](../source-of-truth.md), the place everyone trusts for the current version.
2. Where it needs something different, it adds a row height of its own, using a size from the shared [scale](../design-tokens/scale.md), the range of sizes the system already has. Nothing in the shared system changes.
3. It tries the shorter rows out in real work.
4. Later, both teams look at it together. If others need it, it moves into the shared system. If it only makes sense for this one product, it stays where it is. Brad Frost calls a one-off component like that a snowflake.<sup>3</sup>

Each team can keep moving, and they both know when they will talk. If the shorter rows do move in, they are documented, released with a new version number and announced.

### Who decides

It depends on which part of the system you are talking about. Ask who touches that part. The full list of colour options is mostly for the people who work on the system and their developers, though someone who draws illustrations may want a say in it. Colours chosen for a use, such as a page background, concern many more people. Someone who never touches a part does not have to be in the meeting, and can still send their thoughts another way.

Nathan Curtis has names for three ways that a company can share the deciding.

| Model | Who decides | What to watch for |
| --- | --- | --- |
| Solitary | One team makes the system for its own needs, and others may use it<sup>4</sup> | Other teams' needs come second |
| Centralized | A dedicated group makes decisions and parts for everyone else<sup>5</sup> | The group may not design any products itself, so it can be far from the daily work |
| Federated | A chosen group of designers and leaders from different teams decides together<sup>6</sup> | Everyone in it also has another job |

### Also called

You may also read governance model or governance process. A contribution model is one part of it. It says how people outside the team that looks after the system can add or fix something, and a contribution is a step of that work that you can point to when it is done.<sup>7</sup>

Governance is not the same as recording decisions. An [architecture decision record](../architecture-decision-record.md) keeps what was decided and why. Governance is about who gets to decide, and how. You will want both.

### Common mistake

Letting the HIPPO decide. That is the highest paid person's opinion. You finally get everybody into one room, and it is meant to feel collaborative. Then someone senior speaks, and everyone agrees with them, even if they are wrong. Something to try is giving people quiet time to write down their own ideas first. Then look for what repeats, talk about it, and vote.

### In practice

* **Start from what you have.** Make a list of how things are today, what is working and what is not. It is easier to agree on a change when everyone is looking at the same thing.
* **Try it small, and set a date to look again.** Everybody is guessing until they start. Agree on something small to test, and on when you will come back to it. Expect to get only part of it right.
* **Have a way to settle a tie.** One that you can try: when two answers are equally good, choose the one that is closer to the code.
* **Put a check before the release.** Let someone else see what was added and what was removed before it reaches everyone. Limit who can edit and publish the shared [component library](component-library.md) to the people who look after it, and tell everyone else how to ask.
* **Make it your own.** There is no single right way to do this. Brad Frost says the same of his process: it has to fit your organization.<sup>8</sup>

***

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Component library](component-library.md) · [Deprecation](deprecation.md) · [Design system](../design-system.md) · [Scale](../design-tokens/scale.md) · [Source of truth](../source-of-truth.md) · [Versioning](versioning.md) · [Design systems](./)

### Further reading

* Foundations: [A Design System Governance Process (Brad Frost)](https://bradfrost.com/blog/post/a-design-system-governance-process/)

### Sources

1. "Product teams' primary concern is getting work out the door, not to uphold the integrity of the design system." and "which may involve hacking styles, creating a slew of one-off components, or abandoning the design system altogether." - Brad Frost, A Design System Governance Process [https://bradfrost.com/blog/post/a-design-system-governance-process/](https://bradfrost.com/blog/post/a-design-system-governance-process/)
2. "How are new pattern requests handled?" and "How are old patterns retired?" and "Who approves changes to the design system?" and "How will people find out about changes?" - Brad Frost, Atomic Design, chapter 5 [https://atomicdesign.bradfrost.com/chapter-5/](https://atomicdesign.bradfrost.com/chapter-5/)
3. "A "snowflake", which is a one-off component that only really pertains to one specific product or use case" - Brad Frost, A Design System Governance Process [https://bradfrost.com/blog/post/a-design-system-governance-process/](https://bradfrost.com/blog/post/a-design-system-governance-process/)
4. "A solitary model sees a one team make a system available, but with efforts focused primarily on that team's needs" - Nathan Curtis, Team Models for Scaling a Design System [https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)
5. "A centralized team supports the system with a dedicated group that makes and spreads decisions and parts for other teams to use but may not design any actual products." - Nathan Curtis, Team Models for Scaling a Design System [https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)
6. "Such a committee federates a system's design direction to a representative, empowered subset of designers and leaders designated to collaborate on the system for a period of time." - Nathan Curtis, Team Models for Scaling a Design System [https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)
7. "a contribution is a measurable completion of a step in a process used to deliver a system output." - Nathan Curtis, Defining Design System Contributions [https://nathanacurtis.substack.com/p/defining-design-system-contributions-eb48e00e8898](https://nathanacurtis.substack.com/p/defining-design-system-contributions-eb48e00e8898)
8. "it's absolutely essential to establish a governance process that best fits your organization." - Brad Frost, A Design System Governance Process [https://bradfrost.com/blog/post/a-design-system-governance-process/](https://bradfrost.com/blog/post/a-design-system-governance-process/)
