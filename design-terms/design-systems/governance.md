---
term: Governance
slug: governance
aliases:
  - design system governance
  - governance model
  - governance process
keywords:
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
updated: 2026-12-26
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

A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, often belongs to many people, and sooner or later two of them will want different things from it. Governance is the agreement about what happens then. It can cover the whole life of a part: how a new one gets in, how changes to it are numbered ([versioning](versioning.md)), and how it is retired ([deprecation](deprecation.md)). It can be a page of rules at a large company, or three sentences that a small team agreed on.

### Why it matters in design systems

Governance is how a team decides what goes into its design system, and who decides. It answers the question "who do we ask?" before anyone is in a hurry. Say a team needs a date picker by Friday, and the design system, the shared set of parts they build with, does not have one. Can they make their own? Can they add it for everyone? Who do they ask? If nobody knows, they will build something, because they still have to finish by Friday. Then the next team does the same, and now there are two date pickers that don't match.

Brad Frost makes the same point. Product teams care most about getting their work out, and without a clear way forward they may work around the system or leave it.<sup>1</sup> He suggests that a team answers questions like these before they come up:<sup>2</sup>

* How do we handle a request for something new?
* How do we retire something old?
* Who approves a change?
* How will people find out about it?

With governance, a team knows what to do next, and the people who look after the system hear about what is missing. The answers do not need to be complicated. They help most when they are written down where people can find them.

### How teams do it

These published design systems all let other people suggest or make changes. They differ in who decides.

| Design system | How a change gets in |
| --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/community/develop-a-component-or-pattern/), for UK government services | Anyone can choose to work on a part that is being discussed. The Design System team checks the work against published criteria and votes<sup>3</sup> |
| [USWDS](https://designsystem.digital.gov/about/contribute/), the U.S. government's design system | Anyone can suggest a component.<sup>4</sup> The community has 45 days to comment on the full proposal, and then the core team evaluates it<sup>5</sup> |
| [GitLab](https://design.gitlab.com/get-started/contributing) | It depends on the part. A change to the core layer, the shared building blocks, needs approval from the Design System team.<sup>6</sup> In the extended layer, the teams who made a part own it<sup>7</sup> |

Nathan Curtis has names for three ways that the work and the deciding can be set up.

| Model | Who decides | What to watch for |
| --- | --- | --- |
| Solitary | One team makes the system for its own needs, and others may use it<sup>8</sup> | Other teams' needs come second |
| Centralized | A dedicated group makes decisions and parts for everyone else<sup>9</sup> | The group may not design any products itself, so it can be far from the daily work |
| Federated | A chosen group of designers and leaders from different teams decides together<sup>10</sup> | Everyone in it also has another job |

These are not the only ones. Figma's guide to governance also describes a hybrid model, where a core team owns the foundations and product teams contribute within agreed limits.<sup>11</sup>

### Common mistake

Letting the HIPPO decide. That is the highest paid person's opinion. You finally get everybody into one room, and it is meant to feel collaborative. Then someone senior speaks, and everyone agrees with them, even if they are wrong. Something to try is giving people quiet time to write down their own ideas first. Then look for what repeats, talk about it, and vote.

### Future friendly approach to governance

**Ask who touches the part, and decide it with them.** The full list of colour options is mostly for the people who work on the system and their developers, though someone who draws illustrations may want a say in it. Colours chosen for a use, such as a page background, concern many more people. Someone who never touches a part does not have to be in the meeting, and can still send their thoughts another way.

A team can also build on top of a shared system without changing it. This example is made up. One team looks after the design system for a whole company. A second team uses it, and its tables need shorter rows than the system has.

1. The second team keeps using what works. Its colours and buttons still come from the shared system, which stays the [source of truth](../source-of-truth.md), the place everyone trusts for the current version.
2. Where it needs something different, it adds a row height of its own, using a size from the shared [scale](../design-tokens/scale.md), the range of sizes the system already has. Nothing in the shared system changes.
3. It tries the shorter rows out in real work.
4. Later, both teams look at it together. If others need it, it moves into the shared system. If it only makes sense for this one product, it stays where it is. Brad Frost calls a one-off component like that a snowflake.<sup>12</sup>

Each team can keep moving, and they both know when they will talk. If the shorter rows do move in, they are documented, released with a new version number and announced.

To set up your own way of deciding, try this.

* **Start from what you have.** Make a list of how things are today, what is working and what is not. It is easier to agree on a change when everyone is looking at the same thing.
* **Try it small, and set a date to look again.** Everybody is guessing until they start. Agree on something small to test, and on when you will come back to it. Expect to get only part of it right.
* **Have a way to settle a tie.** One that you can try: when two answers are equally good, choose the one that is closer to the code.
* **Put a check before the release.** Let someone else see what was added and what was removed before it reaches everyone. You can limit who edits and publishes the shared [component library](component-library.md) to the people who look after it, and tell everyone else how to ask.
* **Make it your own.** There is no single right way to do this. Brad Frost says the same of his process: it has to fit your organization.<sup>13</sup>

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Governance model: the name for one way of setting it up, in [a guide by Figma](https://www.figma.com/resource-library/design-system-governance/)

### Related terms and mentions

<details>

<summary>To agree on a change: who decides, and about what? (5)</summary>

* [Component library](component-library.md): the collection of components a team publishes. You can let only a few people publish it, and tell everybody else how to ask
* [Scale](../design-tokens/scale.md): a range of sizes in order. A team can pick a size from the shared scale for its own shorter rows. The shared system does not change, so there is no shared change to agree on yet
* [Scaling](../systems-thinking/scaling.md): doing more without the same amount of extra work. When more teams use one system, more people can ask for changes, so agree on how to handle a request before they ask
* [Source of truth](../source-of-truth.md): the place a team trusts for the current version of a decision. Other teams can use it and add what they need in their own files, without changing it
* [System boundary](../systems-thinking/system-boundary.md): the line between what is inside the design system and what is outside it. The boundary says what is inside, and governance says who may move that line

</details>

<details>

<summary>To let people know: what happens after a change is agreed? (4)</summary>

* [Architecture decision record](../architecture-decision-record.md): keeps the reason for a decision. Governance says who decides, and the record says what they decided and why
* [Deprecation](deprecation.md): marks a part as no longer recommended while it still works. Somebody has to decide when the old part goes, and check that nobody uses it
* [Documentation](documentation.md): shows people how to use the design system. When a new part moves into the shared system, it can get a page that says how to use it
* [Versioning](versioning.md): giving each release a number. People can see which release has the change, and choose when to update

</details>

<details>

<summary>Backlinks: 9 pages that link to Governance</summary>

**Design systems (7):** [Architecture decision record](../architecture-decision-record.md) · [Component library](component-library.md) · [Deprecation](deprecation.md) · [Design system](../design-system.md) · [Handoff](handoff.md) · [Source of truth](../source-of-truth.md) · [Versioning](versioning.md)

**Systems thinking (2):** [Scaling](../systems-thinking/scaling.md) · [System boundary](../systems-thinking/system-boundary.md)

</details>

### Further learning

* Foundations: [A Design System Governance Process (Brad Frost)](https://bradfrost.com/blog/post/a-design-system-governance-process/)

## Cited sources

1. "Product teams' primary concern is getting work out the door, not to uphold the integrity of the design system." and "which may involve hacking styles, creating a slew of one-off components, or abandoning the design system altogether." - Brad Frost, A Design System Governance Process [https://bradfrost.com/blog/post/a-design-system-governance-process/](https://bradfrost.com/blog/post/a-design-system-governance-process/)
2. "How are new pattern requests handled?" and "How are old patterns retired?" and "Who approves changes to the design system?" and "How will people find out about changes?" - Brad Frost, Atomic Design, chapter 5 [https://atomicdesign.bradfrost.com/chapter-5/](https://atomicdesign.bradfrost.com/chapter-5/)
3. "anyone can choose to work on something from the discussions on GitHub" and "The Design System team will use the criteria to review your contribution." and "The team will check your work and will vote" - Develop a component or pattern, GOV.UK Design System [https://design-system.service.gov.uk/community/develop-a-component-or-pattern/](https://design-system.service.gov.uk/community/develop-a-component-or-pattern/)
4. "Anyone can suggest a new U.S. Web Design System (USWDS) component." - Contribute to USWDS, U.S. Web Design System [https://designsystem.digital.gov/about/contribute/](https://designsystem.digital.gov/about/contribute/)
5. "there'll be a 45-day comment period where the community has an opportunity to provide feedback on the proposal. Finally, the USWDS core team will evaluate the proposal" - Contribute to USWDS, U.S. Web Design System [https://designsystem.digital.gov/about/contribute/](https://designsystem.digital.gov/about/contribute/)
6. "Any changes to the core layer require review and approval from members of the Design System team." - Contributing, GitLab Pajamas [https://design.gitlab.com/get-started/contributing](https://design.gitlab.com/get-started/contributing)
7. "The teams who create extended contributions own them." - Contributing, GitLab Pajamas [https://design.gitlab.com/get-started/contributing](https://design.gitlab.com/get-started/contributing)
8. "A solitary model sees a one team make a system available, but with efforts focused primarily on that team's needs" - Nathan Curtis, Team Models for Scaling a Design System [https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)
9. "A centralized team supports the system with a dedicated group that makes and spreads decisions and parts for other teams to use but may not design any actual products." - Nathan Curtis, Team Models for Scaling a Design System [https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)
10. "Such a committee federates a system's design direction to a representative, empowered subset of designers and leaders designated to collaborate on the system for a period of time." - Nathan Curtis, Team Models for Scaling a Design System [https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)
11. "a core team owns the foundations, while product teams contribute within agreed guardrails" - Design system governance, Figma [https://www.figma.com/resource-library/design-system-governance/](https://www.figma.com/resource-library/design-system-governance/)
12. "A "snowflake", which is a one-off component that only really pertains to one specific product or use case" - Brad Frost, A Design System Governance Process [https://bradfrost.com/blog/post/a-design-system-governance-process/](https://bradfrost.com/blog/post/a-design-system-governance-process/)
13. "it's absolutely essential to establish a governance process that best fits your organization." - Brad Frost, A Design System Governance Process [https://bradfrost.com/blog/post/a-design-system-governance-process/](https://bradfrost.com/blog/post/a-design-system-governance-process/)
