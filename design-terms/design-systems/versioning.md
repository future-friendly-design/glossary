---
term: Versioning
slug: versioning
aliases:
  - version number
  - version numbering
  - release versioning
keywords:
  - version number
  - version numbering
  - release versioning
tags:
  - design-system
level: foundational
depth: core
summary: "Versioning is giving each release of a design system its own number, so people know which snapshot in time they are using."
related:
  - breaking-change
  - deprecation
  - governance
  - documentation
  - design-system
child_of: design-system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Semantic Versioning 2.0.0"
    url: https://semver.org/spec/v2.0.0.html
    type: code
  - title: "View a file's version history (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history
    type: design-tool
  - title: "Versioning Design Systems (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d
    type: authority
license: CC-BY-4.0
---

# Versioning

## Definition

Versioning is giving each release of a design system its own number, so people know which snapshot in time they are using.

A release is the moment when changes are sent out to everyone who uses the system, and a version is what the system looked like at that moment. A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, keeps changing, and not every team can take each change on the same day. The number tells them what they have, and it can also tell them how big a step it is to the next one. Some teams use one number for the whole system, and others number each part. Two related words describe what can happen between versions. A [breaking change](../breaking-change.md) is an update that requires an engineer to manually update the code. [Deprecation](deprecation.md) marks a part that is on its way out.

### Why it matters in design systems

Versioning tells people whether they are looking at the same thing. Say you tell a developer that the button looks wrong. They open it, and it looks fine to them. Half an hour later you find out that each of you has a different version of the design system.

A design system, the shared set of parts and decisions behind a team's products, has many people using it at once. Each of them may have updated on a different day. Without version numbers, "the new button" can mean three things. With them, a developer can say "we are on 1.4.0, and that button came in 1.5.0", and everyone knows what to do next.

Versioning also lets each team choose when to update. They can stay on the version that works for them, read what is in the next one, and move when they have time.

### How teams do it

These published design systems all number their releases. What gets a number, and what the number means, is different.

| Design system | How its numbers work |
| --- | --- |
| [GOV.UK Frontend](https://frontend.design-system.service.gov.uk/staying-up-to-date/), the code behind the UK government's design system | The whole library has one number, in three parts<sup>1</sup> |
| [Carbon](https://github.com/carbon-design-system/carbon/blob/main/docs/guides/versioning.md), by IBM | Each package has its own number. A package is a bundle of code that a team can install<sup>2</sup> |
| [Atlassian](https://atlassian.design/release-phases) | A number that starts with 0, such as `0.3.0`, belongs to something new and experimental, where a smaller release can still break things<sup>3</sup> |
| [GitLab](https://design.gitlab.com/get-started/uik-release-process), for its design files | A new version at the end of each milestone, which is a set period of work. It takes the number of the milestone<sup>4</sup> |

**What the three numbers mean.** GOV.UK Frontend and Carbon both aim to follow Semantic Versioning, often shortened to SemVer, a widely used set of rules for numbering releases of software. A version has three numbers, such as `1.4.2`. The rules say which one goes up. The changes in this table are made up.

| What changed | Which number goes up | From 1.4.2 to |
| --- | --- | --- |
| A mistake is fixed, such as an icon that was slightly off centre | The last one, called patch<sup>5</sup> | `1.4.3` |
| Something is added, such as a new size of button, or marked as deprecated, and everything that worked before still works | The middle one, called minor<sup>6</sup> | `1.5.0` |
| Something stops working until people change their code, such as a new name for a token | The first one, called major<sup>7</sup> | `2.0.0` |

These are requirements for anyone who says that they follow Semantic Versioning. So is the rule that a released version is never changed.<sup>8</sup> If you find a mistake in 1.4.3, you release 1.4.4. Before 1.0.0 the rules are looser, and anything may change at any time.<sup>9</sup>

A jump to 2.0.0 does not have to be exciting. In product news, a big number means big new features. Here it means that something will break, and one renamed token is enough. Nathan Curtis writes that a major version is neither a marketing ploy nor a guarantee that a lot of work is waiting.<sup>10</sup> Not every team uses these rules, so ask what the numbers mean before you rely on them.

**One number, or many.** Nathan Curtis describes two ways to number a design system. Versioning by library, the whole [set of shared components](component-library.md), gives everything in it the same number.<sup>11</sup> It is easy to talk about, and a big change to one component moves the number for all of them. Versioning by component gives each [component](../component.md), a reusable piece of the interface, a number of its own, so a team can mix versions on the same page.<sup>12</sup> Teams can update a little at a time, and there are more numbers to keep track of.

### Future friendly approach to versioning

**Think of a version as a snapshot in time, and write down what changed since the last one.** The number says that something is different. A changelog, a list of the notable changes in each version,<sup>13</sup> says what.

In Future Friendly UI, Sam Gordashko's design system, each changelog entry for the design tokens lists the names that were added, the names that were removed and the values that changed. Here is a made-up entry in that style.

| List | Token |
| --- | --- |
| Added | `action.button.neutral.subtle.rest.root.background-color` |
| Removed | `action.button.neutral.quiet.rest.root.background-color` |

Read together, the two lines show that `quiet` became `subtle`. A developer can see which name to look for and which one to use now. Code that asks for the old name has to change, so this is a [breaking change](../breaking-change.md), and in Semantic Versioning the first number goes up.

When you write your own, try to make it easy for a person to read. Say what changed and why, and link to the [architecture decision record](../architecture-decision-record.md), the note that holds the reasons. When a change means work for someone, the reason helps them decide whether it is worth the effort. If another way suits your team, use it.

Two more things to try:

* **Use the same number in design and code, if you can.** When the design library and the code library are released together, showing the number in both places helps people compare them. If each package has its own number, say which one the design library matches.
* **Agree on what counts.** Decide with your developers whether a new colour value is a patch or something bigger, and write the answer in your [documentation](documentation.md).

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Semantic Versioning, or SemVer: the name of [one set of rules](https://semver.org/) for the three numbers, and not another word for versioning
* Calendar Versioning, or CalVer: [another set of rules](https://calver.org/), where a part of the number usually comes from the date of the release

### Related terms and mentions

<details>

<summary>To choose the next number: what changed, and what has a number of its own? (5)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. In Semantic Versioning, from 1.0.0 on, the first number goes up, even for one renamed token
* [Component](../component.md): a reusable piece of an interface. Each one can have a number of its own, so a team can update the button and leave the rest
* [Component library](component-library.md): the collection of components a team publishes. With one number for all of it, a big change to one component moves the number for every component
* [Deprecation](deprecation.md): marks a part as no longer recommended while it still works. In Semantic Versioning, the middle number goes up when you add the mark, because nothing stops working yet
* [Governance](governance.md): how a team decides who can change the design system. Somebody can check what was added and removed before the release goes out, and whether the number fits

</details>

<details>

<summary>To say what is in a release: where do people read about it? (2)</summary>

* [Architecture decision record](../architecture-decision-record.md): keeps the reason for a decision. A list of changes can link to it, so people can judge whether an update is worth the work
* [Documentation](documentation.md): shows people how to use the design system. It can say what your three numbers mean, because not every team uses the same rules

</details>

<details>

<summary>To say "version": do people hear a release or a look? (2)</summary>

* [Variant](variant.md): one item in a set of versions in a design tool. Two designers can both have variant "small" and still be on different releases
* [Variation](variation.md): one way of setting up a component, such as the red button. The red one and the blue one exist at the same time, so neither is a newer version

</details>

<details>

<summary>Backlinks: 11 pages that link to Versioning</summary>

**Design systems (10):** [Architecture decision record](../architecture-decision-record.md) · [Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Deprecation](deprecation.md) · [Design system](../design-system.md) · [Documentation](documentation.md) · [Governance](governance.md) · [Variant](variant.md) · [Variation](variation.md)

**Systems thinking (1):** [Relationship](../systems-thinking/relationship.md)

</details>

### Further learning

* Code & specs: [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)
* Design tools: [View a file's version history (Figma Learn)](https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history)
* Foundations: [Versioning Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)

## Cited sources

1. "GOV.UK Frontend's version number follows the format MAJOR.MINOR.PATCH" and "We aim to follow semantic versioning" - Staying up to date, GOV.UK Frontend [https://frontend.design-system.service.gov.uk/staying-up-to-date/](https://frontend.design-system.service.gov.uk/staying-up-to-date/)
2. "The Carbon Design System team aims to follow Semantic Versioning (semver) for each of the packages that we ship." - Versioning, Carbon Design System (IBM) [https://github.com/carbon-design-system/carbon/blob/main/docs/guides/versioning.md](https://github.com/carbon-design-system/carbon/blob/main/docs/guides/versioning.md)
3. "New experimental feature. There may be breaking changes in minor releases at versions 0.x" - Release phases, Atlassian Design System [https://atlassian.design/release-phases](https://atlassian.design/release-phases)
4. "The Pajamas UI Kit will have a new release (version) published at the end of each milestone. At the moment there's no formal version numbering other than the milestone number." - Release process, GitLab Pajamas [https://design.gitlab.com/get-started/uik-release-process](https://design.gitlab.com/get-started/uik-release-process)
5. "Patch version Z (x.y.Z | x > 0) MUST be incremented if only backward compatible bug fixes are introduced." - Semantic Versioning 2.0.0, rule 6 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
6. "Minor version Y (x.Y.z | x > 0) MUST be incremented if new, backward compatible functionality is introduced to the public API." - Semantic Versioning 2.0.0, rule 7 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
7. "Major version X (X.y.z | X > 0) MUST be incremented if any backward incompatible changes are introduced to the public API." - Semantic Versioning 2.0.0, rule 8 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
8. "Once a versioned package has been released, the contents of that version MUST NOT be modified." - Semantic Versioning 2.0.0, rule 3 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
9. "Major version zero (0.y.z) is for initial development. Anything MAY change at any time." - Semantic Versioning 2.0.0, rule 4 [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
10. "A major version is neither a marketing ploy nor a guarantee that major effort awaits." - Nathan Curtis, Versioning Design Systems [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
11. "A design system versioning by library applies the same version number to all system assets simultaneously" - Nathan Curtis, Versioning Design Systems [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
12. "enables adopting teams to mix and match button version 5.3.1 with form checkbox 3.1.0 and radio 1.1.0 in the same page." - Nathan Curtis, Versioning Design Systems, on versioning by component [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
13. "A changelog is a file which contains a curated, chronologically ordered list of notable changes for each version of a project." - Keep a Changelog 1.1.0 [https://keepachangelog.com/en/1.1.0/](https://keepachangelog.com/en/1.1.0/)
