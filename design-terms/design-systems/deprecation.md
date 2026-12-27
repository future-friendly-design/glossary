---
term: Deprecation
slug: deprecation
aliases:
  - deprecated
  - deprecate
  - sunsetting
keywords:
  - deprecated
  - deprecate
  - sunsetting
tags:
  - design-system
level: foundational
depth: core
summary: "Deprecation is marking a part of a design system as no longer recommended while it still works, so people have time to move to its replacement."
related:
  - breaking-change
  - versioning
  - governance
  - component
  - design-token
  - design-system
child_of: design-system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10 (Design Tokens Community Group)"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
  - title: "Release phases (Atlassian Design System)"
    url: https://atlassian.design/release-phases
    type: authority
license: CC-BY-4.0
---

# Deprecation

## Definition

Deprecation is marking a part of a design system as no longer recommended while it still works, so people have time to move to its replacement.

The part can be a [component](../component.md), a reusable piece of the interface, a [design token](../design-token.md), a design decision written down with a name, or a whole [component library](component-library.md), which is where a team shares its components. In a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, other people have built things with that part, so taking it away without warning can break their work. Deprecated does not mean deleted. MDN Web Docs, a reference for web developers, uses the word for a technology that is no longer recommended and may still work.<sup>1</sup> Removing it later is a [breaking change](../breaking-change.md), an update that requires an engineer to manually update the code.

### Why it matters in design systems

The corner shop puts up a sign: "We are moving on March 1. Find us at number 40." For a few weeks both addresses work, and nobody arrives at a locked door. Deprecation is that sign, for a part of a design system.

A design system, the shared set of parts and decisions behind a team's products, collects old things. There may be two buttons because one replaced the other, and new people cannot tell which is which. If the old one simply disappears, every page that uses it can break. If it stays with no mark, people keep building with it.

Deprecation avoids both. A clear mark helps people choose the right button today, and gives everyone else time to plan the move. Brad Frost lists several reasons for retiring a part. One is simply that nobody has used it for ages.<sup>2</sup>

### How teams do it

Teams draw the line in different places. These published design systems differ in what "deprecated" promises, and in how long the old part stays.

| Design system | What happens to a deprecated part |
| --- | --- |
| [Atlassian](https://atlassian.design/release-phases) | It has two phases. In the first, a feature is being considered for deprecation.<sup>3</sup> In the second, it is no longer supported and will be removed after a set period, with a recommended replacement<sup>4</sup> |
| [USWDS](https://designsystem.digital.gov/components/lifecycle/), the U.S. government's design system | It stays in the code and gets no more updates.<sup>5</sup> When it is taken out of the code, it is called retired |
| [Forma 36](https://github.com/contentful/forma-36/blob/HEAD/DEPRECATION.md), by Contentful | It keeps working for at least one major version or six months, whichever is longer<sup>6</sup> |
| [GitLab](https://design.gitlab.com/get-started/uik-breaking-changes), for its design files | It stays for at least one milestone, a set period of work.<sup>7</sup> Its page gets "DEPRECATED" in the name and a red background<sup>8</sup> |

Design tokens can carry the mark in the file itself. The [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md)'s format, a community group's specification for token files, has an optional `$deprecated` property, and it can hold the reason.<sup>9</sup> The token in this example is made up.

```json
{
  "border-subtle": {
    "$type": "color",
    "$value": "{colors.light.gray.6}",
    "$deprecated": "Use border-quiet instead."
  }
}
```

### Future friendly approach to deprecation

**Keep the old one working, put the new one beside it, and make the old one easy to spot.** People can finish what they are working on, and use the new one from now on.

Say a team has a new date picker to replace an old one. Changing the old one would break the pages that use it, so the team leaves it alone and adds the new one beside it. The example is made up.

| Step | The old date picker | The new date picker |
| --- | --- | --- |
| Before | In use | Being built |
| Deprecated | Still works, and is marked "Deprecated. Use the new one." | Ready to use |
| Removed | Gone, in a release that everyone was told about | In use |

To try this in your own system, start here. If another way suits your team, use it.

* **Give old components a place of their own.** In the design file, move them into a frame, a box that holds other things, or a page with "deprecated" in the name. You can even call it the graveyard. Everyone can see what is old, and the rest of the file stays tidy.
* **Add a light red background.** It helps you to notice them, and the word helps everyone, including people who do not see the red.
* **Answer three questions in the same place.** "Deprecated" tells people what not to use. They also need to know what replaces it, why, and when it will be removed. The component's description is a good place for the answers, because people can see them when they are about to use it.
* **Leave time.** Semantic Versioning, a widely used set of rules for numbering releases, advises that at least one minor release contains the deprecation before the part is removed.<sup>10</sup> The removal is a [breaking change](../breaking-change.md), so in Semantic Versioning the first number goes up. [Versioning](versioning.md) explains the numbers.
* **Finish the job.** Decide who checks that nothing uses the old part, and then remove it. A library full of things that were deprecated years ago is as confusing as one with no marks at all.

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Retired: the word in [the U.S. Web Design System](https://designsystem.digital.gov/components/lifecycle/) for the next step, when the old part is taken out of the code

### Related terms and mentions

<details>

<summary>To mark something as old: where will people see it? (4)</summary>

* [Component](../component.md): a reusable piece of an interface. Its description can say what replaces it, why, and when it will be removed
* [Component library](component-library.md): the collection of components a team publishes. The old and the new part can both be there for a while, with the old one in a place of its own
* [Design token](../design-token.md): a design decision written down with a name. The mark can go in the token file itself, so tools can read it
* [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md): writes a shared format for token files. The format has an optional `$deprecated` property, which can hold the reason

</details>

<details>

<summary>Before you remove the old part: what do you owe the people who still use it? (3)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. Removing the old part is one, and marking it is not
* [Governance](governance.md): how a team decides who can change the design system. It can say who checks that nobody uses the old part, and who removes it
* [Versioning](versioning.md): giving each release a number. In Semantic Versioning, from 1.0.0 on, the middle number goes up when you mark a part as deprecated, and the first number goes up when you remove it

</details>

<details>

<summary>Backlinks: 8 pages that link to Deprecation</summary>

**Design systems (6):** [Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Governance](governance.md) · [Versioning](versioning.md)

**Design tokens (2):** [Design token](../design-token.md) · [Token name](../design-tokens/token-name.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Foundations: [Release phases (Atlassian Design System)](https://atlassian.design/release-phases)

## Cited sources

1. "The term deprecated on MDN Web Docs is used to mark an API or technology that is no longer recommended." and "may still work" - Experimental, deprecated, and obsolete, MDN Web Docs [https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Experimental_deprecated_obsolete](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Experimental_deprecated_obsolete)
2. "Patterns can be deprecated for a number of reasons." and "Perhaps a pattern sat there unused by any application for ages." - Brad Frost, Atomic Design, chapter 5 [https://atomicdesign.bradfrost.com/chapter-5/](https://atomicdesign.bradfrost.com/chapter-5/)
3. "This feature is being considered for deprecation." - Release phases, Atlassian Design System [https://atlassian.design/release-phases](https://atlassian.design/release-phases)
4. "This feature is no longer supported and will be removed after the deprecation period ends. We have provided a recommended solution to replace it and communicated how to move to it." - Release phases, Atlassian Design System [https://atlassian.design/release-phases](https://atlassian.design/release-phases)
5. "The component is still available in the code base, but it will not receive any updates." and "Retired The component is removed from the code base." - USWDS component lifecycle, U.S. Web Design System [https://designsystem.digital.gov/components/lifecycle/](https://designsystem.digital.gov/components/lifecycle/)
6. "Feature remains fully functional" and "At least one major version cycle or 6 months, whichever is longer" - Deprecation Process, Forma 36 (Contentful) [https://github.com/contentful/forma-36/blob/HEAD/DEPRECATION.md](https://github.com/contentful/forma-36/blob/HEAD/DEPRECATION.md)
7. "When a component or style is deprecated it should remain available for at least one milestone before fully being removed from the UI kit." - Breaking changes, GitLab Pajamas [https://design.gitlab.com/get-started/uik-breaking-changes](https://design.gitlab.com/get-started/uik-breaking-changes)
8. "Append (⚠️ DEPRECATED) to the page name." and "Deprecated pages have a color.red.100 background color" - Breaking changes, GitLab Pajamas [https://design.gitlab.com/get-started/uik-breaking-changes](https://design.gitlab.com/get-started/uik-breaking-changes)
9. "The $deprecated property MAY be used to mark a token as deprecated, and optionally explain the reason." - Design Tokens Format Module 2025.10, Deprecated (optional) [https://www.designtokens.org/tr/2025.10/format/](https://www.designtokens.org/tr/2025.10/format/)
10. "there should be at least one minor release that contains the deprecation so that users can smoothly transition to the new API." - Semantic Versioning 2.0.0, How should I handle deprecating functionality? (advice) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
