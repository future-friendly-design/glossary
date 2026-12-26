---
term: Breaking change
slug: breaking-change
aliases:
  - breaking changes
  - incompatible change
  - backward incompatible change
keywords:
  - breaking changes
  - incompatible change
  - backward incompatible change
tags:
  - design-system
level: foundational
depth: deep
summary: "A breaking change is an update to a design system that requires an engineer to manually update the code."
related:
  - design-token
  - component
  - component-specific-token
  - design-system
  - token-name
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
  - title: "Visual Breaking Change in Design Systems (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4
    type: authority
license: CC-BY-4.0
---

# Breaking change

## Definition

A breaking change is an update to a design system that requires an engineer to manually update the code.

Often, a [design token](design-token.md) touching a [component](component.md) has been replaced or had its name changed. A design token is a design decision written down with a name, and a component is a reusable piece of an interface, such as a button. Renaming a component, or the layers inside it (its named pieces in a design file), can be a breaking change too. It can affect designers as well as engineers, because when layers are renamed, changes they have made to their own copies of that component may be lost. In a [design system](design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, one update can reach everyone who uses that part.

Teams draw the line in different places, so what counts as a breaking change in one design system may not count in another.

### Why it matters in design systems

If a friend changes their phone number and doesn't tell you, your next call doesn't reach them. Nothing is wrong with your phone. The number you saved no longer leads anywhere. A breaking change does the same thing to code. It is an update that a person has to do some work for, or something stops working as it should.

Say a [design system](design-system.md), the set of related systems that manage a team's design decisions, has a colour called `sky`, and somebody renames it `ocean`. The website still asks for `sky`. That name no longer leads anywhere, so the colour is gone from every page that used it, and a developer has to change the code on each one. That is a breaking change, and the connection between the name and everything that uses it is a [relationship](systems-thinking/relationship.md). If the name had stayed the same and only the shade had changed, the new shade could have arrived on its own.

One design system can be used by many teams, so one breaking change can make work for all of them, often at a bad time. When a team knows what counts as a breaking change, it can avoid one that isn't needed. When one is worth it, the team can warn people first and plan the work with them.

### How teams do it

These published design systems all have a written rule for what is breaking. The rules are not the same.

| Design system | What it counts as a breaking change |
| --- | --- |
| [GitLab](https://design.gitlab.com/get-started/uik-breaking-changes), for its design files | Anything that means a designer has to do something after updating<sup>1</sup> |
| [GOV.UK Frontend](https://frontend.design-system.service.gov.uk/staying-up-to-date/), the code behind the UK government's design system | A change that might mean you have to do something to keep your service working.<sup>2</sup> It says the answer can depend on how you use the code<sup>3</sup> |
| [USWDS](https://github.com/uswds/uswds/wiki/Release-process), the U.S. government's design system | Changes to the parts of its code that other people build on. Examples are how the HTML of a component is arranged,<sup>4</sup> and certain names, even ones its guides never mention<sup>5</sup> |
| [Primer](https://github.com/primer/react/blob/main/contributor-docs/versioning.md), by GitHub | Using a different shared token inside a component usually doesn't count. It does when that token exists only in a new major version<sup>6</sup> |

### Common mistake

Making a breaking change by accident, when you tidy up names because you found a better way. It is easy to do. You read a good article about naming, rename every token in one afternoon and send the update to the code. The names really are better, and everything that used the old ones is now broken. The same thing can happen when you rename a few layers and publish the library, which sends the update to everyone who uses it. The new names may still be worth it, but they are a release to plan with your developers, not a clean-up.

### Future friendly approach to breaking changes

**Treat every shared name as a promise.** Names in a design system work like a phone number that other people have saved. Code uses the name of a token to find the design decision, so the name is a pathway between design and code. If the name stays the same and only the value changes, the new value flows through and developers can accept a quick update. If the name changes, the pathway is broken, and someone has to go into the code and connect it again.

Shared names like these are part of what programmers call an agreement, or contract. When you share a component, you are promising that its names will keep working for the people who build with it.

These token names come from Future Friendly UI, Sam Gordashko's design system. The changes are made up to show the difference, and the answers follow our approach. Your team's rule may be different, as Primer's is.

| The change | Breaking? | Why |
| --- | --- | --- |
| `colors.light.gray.12` goes from `#202020` to a slightly lighter grey | No | The name is the same, so the new value flows through |
| `action.button.neutral.strong.hover.root.background-color` references a different [decision token](design-tokens/decision-token.md) | No | The button still uses the same name. Developers should know about it, but have nothing to fix |
| `subtle` is renamed to `quiet` in every button token | Yes | Code that asks for the old name finds nothing |
| One token is taken off a button and a different one is put on, and the button looks the same | Yes | The code has to be changed to use the other name |
| A layer inside a published button is renamed | Yes | The name was part of the agreement with code |

The second row shows the benefit of [component-specific tokens](design-tokens/component-specific-token.md), which tell the system where and when to use your decision tokens. Whatever changes above them, such as a [brand](design-tokens/brand.md) or another [theme](theme.md) (the styling decisions for a context), the name the developer uses stays the same.

When you have to make a breaking change, try this.

* **Plan it as a team.** A breaking change is okay when there is a good reason for it. Agree on the new names, decide when they go out, and line up design and code so they change together.
* **Say that it is breaking.** Tell people before the update reaches them, and say which names have changed.
* **Keep the old one for a while.** Mark the old library or token as [deprecated](design-systems/deprecation.md), which means it still works but should not be used for new work. Then introduce the new one and give people time to move. Semantic Versioning requires the second number, called the minor version, to go up when something is marked as deprecated.<sup>7</sup>
* **Write down why.** Record the reason in an [architecture decision record](architecture-decision-record.md), so nobody changes the names back later.

***

### Also called

In software you will also read incompatible change, or backward incompatible change. Backward compatible means that work made with the old version still runs with the new one.

The signal for one is often in a [version number](design-systems/versioning.md). Semantic Versioning, a widely used set of rules for numbering releases, requires the first number, called the major version, to go up when a change is not backward compatible.<sup>8</sup> If a team gives its whole library one version number, say `1.4.0`, and any component has a breaking change, the next version is `2.0.0`.<sup>9</sup>

Some people use the term more widely. Nathan Curtis proposes that certain changes to colour, [typography](../terms/typography.md) and space should count as breaking even when the names stay the same,<sup>10</sup> because new typography can make text wrap or be cut off. If your team agrees, write down which ones.

### Related terms and mentions

[Architecture decision record](architecture-decision-record.md) · [Brand](design-tokens/brand.md) · [Component](component.md) · [Component library](design-systems/component-library.md) · [Component property](design-systems/component-property.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Decision token](design-tokens/decision-token.md) · [Deprecation](design-systems/deprecation.md) · [Design system](design-system.md) · [Design token](design-token.md) · [Handoff](design-systems/handoff.md) · [Main component](design-systems/main-component.md) · [Relationship](systems-thinking/relationship.md) · [Theme](theme.md) · [Token name](design-tokens/token-name.md) · [Token value](design-tokens/token-value.md) · [Typography](../terms/typography.md) · [Versioning](design-systems/versioning.md) · [Design systems](design-systems/)

### Further reading

* Code & specs: [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)
* Foundations: [Visual Breaking Change in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4)

### Sources

1. "A breaking change is anything that would require a designer to take any action after updating." - Breaking changes, GitLab Pajamas [https://design.gitlab.com/get-started/uik-breaking-changes](https://design.gitlab.com/get-started/uik-breaking-changes)
2. "Breaking changes might require you to take some action so your service continues to work." - Staying up to date, GOV.UK Frontend [https://frontend.design-system.service.gov.uk/staying-up-to-date/](https://frontend.design-system.service.gov.uk/staying-up-to-date/)
3. "what you consider a breaking change can depend on how" - Staying up to date, GOV.UK Frontend [https://frontend.design-system.service.gov.uk/staying-up-to-date/](https://frontend.design-system.service.gov.uk/staying-up-to-date/)
4. "Changing the way in which elements with .usa- class names are structured in HTML" - Release process, U.S. Web Design System [https://github.com/uswds/uswds/wiki/Release-process](https://github.com/uswds/uswds/wiki/Release-process)
5. "Changing the name of any .usa- class name (documented or not)" - Release process, U.S. Web Design System [https://github.com/uswds/uswds/wiki/Release-process](https://github.com/uswds/uswds/wiki/Release-process)
6. "changes to CSS Custom Properties that use values from Primer Primitives are not a breaking change unless the token only exists in a new major version of Primer." - Versioning, Primer (GitHub) [https://github.com/primer/react/blob/main/contributor-docs/versioning.md](https://github.com/primer/react/blob/main/contributor-docs/versioning.md)
7. "It MUST be incremented if any public API functionality is marked as deprecated." - Semantic Versioning 2.0.0, rule 7, on the minor version (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
8. "Major version X (X.y.z | X > 0) MUST be incremented if any backward incompatible changes are introduced to the public API." - Semantic Versioning 2.0.0, rule 8 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
9. "if any component has a breaking change, the entire library increments the major number from 1.4.0 to 2.0.0." - Nathan Curtis, Versioning Design Systems [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
10. "In this article, I propose that at least Color, Typography, and Space warrant criteria that constitute breaking change." and "If you adjust system typography, their elements may wrap or crop in unexpected ways." - Nathan Curtis, Visual Breaking Change in Design Systems [https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4](https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4)
