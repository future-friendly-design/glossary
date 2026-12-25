---
term: Versioning
slug: versioning
aliases:
  - version number
  - version numbering
  - release versioning
tags:
  - design-system
level: foundational
depth: deep
summary: "Versioning is giving each release of a design system its own number, so people know which snapshot in time they are using."
related:
  - breaking-change
  - deprecation
  - governance
  - documentation
  - design-system
child_of: design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

A release is the moment when changes are sent out to everyone who uses the system, and a version is what the system looked like at that moment. A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, keeps changing, and not every team can take each change on the same day. The number tells them what they have, and how big a step it is to the next one. Two related words describe what can happen between versions. A [breaking change](../breaking-change.md) is an update that requires an engineer to manually update the code. [Deprecation](deprecation.md) marks a part that is on its way out.

### Why it matters in design systems

You tell a developer that the button looks wrong. They open it, and it looks fine to them. Half an hour later you find out that you are looking at different versions.

A design system has many people using it at once, and each of them may be on a different version. Without a number, "the new button" can mean three things. With one, a developer can say "we are on 1.4.0, and that button came in 1.5.0", and everyone knows what to do next.

### Example

Semantic Versioning, often shortened to SemVer, is a widely used set of rules for numbering releases of software. A version has three numbers, such as `1.4.2`. The rules say which one goes up. The changes in this table are made up.

| What changed | Which number goes up | From 1.4.2 to |
| --- | --- | --- |
| A mistake is fixed, such as an icon that was slightly off centre | The last one, called patch<sup>1</sup> | `1.4.3` |
| Something is added, such as a new size of button, or marked as deprecated, and everything that worked before still works | The middle one, called minor<sup>2</sup> | `1.5.0` |
| Something stops working until people change their code, such as a new name for a token | The first one, called major<sup>3</sup> | `2.0.0` |

These are requirements for anyone who says that they follow Semantic Versioning. So is the rule that a released version is never changed.<sup>4</sup> If you find a mistake in 1.4.3, you release 1.4.4.

A jump to 2.0.0 does not have to be exciting. In product news, a big number means big new features. Here it means that something will break, and one renamed token is enough. Nathan Curtis writes that a major version is neither a marketing ploy nor a guarantee that a lot of work is waiting.<sup>5</sup> Not every team uses these rules, so ask what the numbers mean before you rely on them.

### One number, or many

Nathan Curtis describes two ways to number a design system. Versioning by library, the whole [set of shared components](component-library.md), gives everything in it the same number.<sup>6</sup> It is easy to talk about, and a big change to one component moves the number for all of them. Versioning by component gives each [component](../component.md), a reusable piece of the interface, a number of its own, so a team can mix versions on the same page.<sup>7</sup> Teams can update a little at a time, and there are more numbers to keep track of.

### Also called

People often just say version or version number. SemVer is the short name for one set of rules, the one in the example. Two others sound close and are different:

* **Version history** is the record a tool keeps of a file. Figma has one for the changes you make to a file.<sup>8</sup> It helps you go back to an earlier one. When you publish a library, Figma also lets you describe the changes for the people who use it.<sup>9</sup> A changelog can hold the full story.
* **Calendar Versioning**, or CalVer, bases the number on the release calendar and not on the kind of change.<sup>10</sup>

"Version" is also not a good word for a small or a red button. Those are variations of one component, and they exist at the same time. The [Variant](variant.md) page explains how a design tool names them. Keep "version" for releases.

### In practice

* **Write a changelog that people can read.** A changelog is a list of the notable changes in each version.<sup>11</sup> Say what changed and why, and link to the [architecture decision record](../architecture-decision-record.md), the note that holds the reasons. When a change means work for someone, the reason helps them decide whether it is worth the effort.
* **Use the same number in design and code.** If the design library and the code library are released together, show the number in both places.
* **Agree on what counts.** Decide with your developers whether a new colour value is a patch or something bigger, and write the answer in your [documentation](documentation.md).

***

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Breaking change](../breaking-change.md) · [Component](../component.md) · [Component library](component-library.md) · [Deprecation](deprecation.md) · [Design system](../design-system.md) · [Documentation](documentation.md) · [Governance](governance.md) · [Variant](variant.md) · [Design systems](./)

### Further reading

* Code & specs: [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)
* Design tools: [View a file's version history (Figma Learn)](https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history)
* Foundations: [Versioning Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)

### Sources

1. "Patch version Z (x.y.Z | x > 0) MUST be incremented if only backward compatible bug fixes are introduced." - Semantic Versioning 2.0.0, rule 6 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
2. "Minor version Y (x.Y.z | x > 0) MUST be incremented if new, backward compatible functionality is introduced to the public API." - Semantic Versioning 2.0.0, rule 7 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
3. "Major version X (X.y.z | X > 0) MUST be incremented if any backward incompatible changes are introduced to the public API." - Semantic Versioning 2.0.0, rule 8 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
4. "Once a versioned package has been released, the contents of that version MUST NOT be modified." - Semantic Versioning 2.0.0, rule 3 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
5. "A major version is neither a marketing ploy nor a guarantee that major effort awaits." - Nathan Curtis, Versioning Design Systems [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
6. "A design system versioning by library applies the same version number to all system assets simultaneously" - Nathan Curtis, Versioning Design Systems [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
7. "enables adopting teams to mix and match button version 5.3.1 with form checkbox 3.1.0 and radio 1.1.0 in the same page." - Nathan Curtis, Versioning Design Systems, on versioning by component [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
8. "Keep track of changes you've made to your files with version history." - View a file's version history, Figma Learn [https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history](https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history)
9. "This allows you to communicate decisions and changes to the people who use your library." - Publish a library, Figma Learn [https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library](https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library)
10. "CalVer is a versioning convention based on your project's release calendar." - Calendar Versioning [https://calver.org/](https://calver.org/)
11. "A changelog is a file which contains a curated, chronologically ordered list of notable changes for each version of a project." - Keep a Changelog 1.1.0 [https://keepachangelog.com/en/1.1.0/](https://keepachangelog.com/en/1.1.0/)
