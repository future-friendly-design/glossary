---
term: Deprecation
slug: deprecation
aliases:
  - deprecated
  - deprecate
  - sunsetting
tags:
  - design-system
level: foundational
depth: deep
summary: "Deprecation is marking a part of a design system as no longer recommended while it still works, so people have time to move to its replacement."
related:
  - breaking-change
  - versioning
  - governance
  - component
  - design-token
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

The part can be a [component](../component.md), a reusable piece of the interface, a [design token](../design-token.md), a design decision written down with a name, or a whole [component library](component-library.md), which is where a team shares its components. In a [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, other people have built things with that part, so taking it away without warning breaks their work. Deprecated does not mean deleted. MDN Web Docs, a reference for web developers, uses the word for a technology that is no longer recommended and may still work.<sup>1</sup> Removing it later is a [breaking change](../breaking-change.md), an update that requires an engineer to manually update the code.

### Why it matters in design systems

The corner shop puts up a sign: "We are moving on March 1. Find us at number 40." For a few weeks both addresses work, and nobody arrives at a locked door. Deprecation is that sign.

Design systems collect old things. There may be two buttons because one replaced the other, and new people cannot tell which is which. A clear mark helps them choose the right one today, and gives everyone else a plan. Brad Frost lists several reasons for retiring a part. One is simply that nobody has used it for ages.<sup>2</sup>

### Example

A team replaces a set of icons. Changing the layers inside the old ones would break the designs that use them, so the team leaves them alone and adds the new set beside them.

| Step | The old icons | The new icons |
| --- | --- | --- |
| Before | In use | Being drawn |
| Deprecated | Still work, and are marked "Deprecated. Use the new set." | Ready to use |
| Removed | Gone, in a release that everyone was told about | In use |

Design tokens can carry the mark in the file itself. The [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md)'s format, a community group's specification for token files, has an optional `$deprecated` property, and it can hold the reason.<sup>3</sup> The token in this example is made up.

```json
"border-subtle": {
  "$type": "color",
  "$value": "{colors.light.gray.6}",
  "$deprecated": "Use border-quiet instead."
}
```

### Also called

Sunsetting and retiring are used for the same idea, and often for the whole path to removal. Obsolete is an older word that some people use for a thing that is already gone. MDN stopped using it, because the difference was not very helpful.<sup>4</sup>

Some teams add a step before. Atlassian's design system has a phase for features that are being considered for deprecation,<sup>5</sup> and one for features that will be removed after a set period, with a recommended replacement.<sup>6</sup>

### Common mistake

Adding the label and stopping there. "Deprecated" tells people what not to use. It does not tell them what to use, or how long they have. A mark with no replacement leaves people with a warning and no way to act on it, so they carry on as before.

### In practice

* **Answer three questions in the same place.** What replaces it, why, and when will it be removed? Put the answers in the component's description, where people will see them when they are about to use it.
* **Make it easy to see in the library.** Move the old components into a frame or a page of their own with "deprecated" in the name. A light red background helps you to notice them, and the word helps everyone, including people who do not see the red.
* **Leave time.** Semantic Versioning, a widely used set of rules for numbering releases, advises that at least one minor release contains the deprecation before the part is removed.<sup>7</sup> [Versioning](versioning.md) explains the numbers.
* **Finish the job.** Decide who checks that nothing uses the old part, and then remove it. A library full of things that were deprecated years ago is as confusing as one with no marks at all.

***

### Related terms and mentions

[Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md) · [Governance](governance.md) · [Versioning](versioning.md) · [Design systems](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Foundations: [Release phases (Atlassian Design System)](https://atlassian.design/release-phases)

### Sources

1. "The term deprecated on MDN Web Docs is used to mark an API or technology that is no longer recommended." and "may still work" - Experimental, deprecated, and obsolete, MDN Web Docs [https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Experimental_deprecated_obsolete](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Experimental_deprecated_obsolete)
2. "Patterns can be deprecated for a number of reasons." and "Perhaps a pattern sat there unused by any application for ages." - Brad Frost, Atomic Design, chapter 5 [https://atomicdesign.bradfrost.com/chapter-5/](https://atomicdesign.bradfrost.com/chapter-5/)
3. "The $deprecated property MAY be used to mark a token as deprecated, and optionally explain the reason." - Design Tokens Format Module 2025.10, Deprecated (optional) [https://www.designtokens.org/tr/2025.10/format/](https://www.designtokens.org/tr/2025.10/format/)
4. "Because the distinction between obsolete and deprecated is not very helpful, we do not use the term obsolete on MDN Web Docs anymore." - Experimental, deprecated, and obsolete, MDN Web Docs [https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Experimental_deprecated_obsolete](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Experimental_deprecated_obsolete)
5. "This feature is being considered for deprecation." - Release phases, Atlassian Design System [https://atlassian.design/release-phases](https://atlassian.design/release-phases)
6. "This feature is no longer supported and will be removed after the deprecation period ends. We have provided a recommended solution to replace it and communicated how to move to it." - Release phases, Atlassian Design System [https://atlassian.design/release-phases](https://atlassian.design/release-phases)
7. "there should be at least one minor release that contains the deprecation so that users can smoothly transition to the new API." - Semantic Versioning 2.0.0, How should I handle deprecating functionality? (advice) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
