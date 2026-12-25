---
term: Breaking change
slug: breaking-change
aliases:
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
updated: 2026-12-24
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

Most often, a [design token](design-token.md) touching a [component](component.md) has been replaced or had its name changed. A design token is a design decision written down with a name, and a component is a reusable piece of an interface, such as a button. Renaming a component, or the layers inside it (its named pieces in a design file), is a breaking change too. It can affect designers as well as engineers, because when layers are renamed, changes they have made to their own copies of that component may be lost. In a [design system](design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, one update can reach everyone who uses that part.

### Why it matters in design systems

If a friend changes their phone number and doesn't tell you, your next call doesn't reach them. Nothing is wrong with your phone. The number you saved no longer leads anywhere.

Names in a design system work like that number. Code uses the name of a token to find the design decision, so the name is a pathway between design and code. If the name stays the same and only the value changes, the new value flows through and developers can accept a quick update. If the name changes, the pathway is broken. That is a breaking change, and someone has to go into the code and connect it again.

Shared names like these are part of what programmers call an agreement, or contract. When you share a component, you are promising that its names will keep working for the people who build with it. When you know what counts as a breaking change, you can avoid one, or plan the work with the people it affects.

### Example

These token names come from Future Friendly UI, Sam Gordashko's design system. The changes are made up to show the difference.

| The change | Breaking? | Why |
| --- | --- | --- |
| `colors.light.gray.12` goes from `#202020` to a slightly lighter grey | No | The name is the same, so the new value flows through |
| `action.button.neutral.strong.hover.root.background-color` references a different [decision token](design-tokens/decision-token.md) | No | The button still uses the same name. Developers should know about it, but have nothing to fix |
| `subtle` is renamed to `quiet` in every button token | Yes | Code that asks for the old name finds nothing |
| One token is taken off a button and a different one is put on, and the button looks the same | Yes | The code has to be changed to use the other name |
| A layer inside a published button is renamed | Yes | The name was part of the agreement with code |

The second row shows the benefit of [component-specific tokens](design-tokens/component-specific-token.md), which tell the system where and when to use your decision tokens. Whatever changes above them, such as a [brand](design-tokens/brand.md) or another [theme](theme.md) (the styling decisions for a context), the name the developer uses stays the same.

### Also called

In software you will also read incompatible change, or backward incompatible change. Backward compatible means that work made with the old version still runs with the new one.

The signal for one is often in a [version number](design-systems/versioning.md). Semantic Versioning, a widely used set of rules for numbering releases, requires the first number, called the major version, to go up when a change is not backward compatible.<sup>1</sup> If a team gives its whole library one version number, say `1.4.0`, and any component has a breaking change, the next version is `2.0.0`.<sup>2</sup>

Some people use the term more widely. Nathan Curtis proposes that certain changes to colour, [typography](../terms/typography.md) and space should count as breaking even when the names stay the same,<sup>3</sup> because new typography can make text wrap or be cut off. If your team agrees, write down which ones.

### Common mistake

Making a breaking change by accident, when you tidy up names because you found a better way. It is easy to do. You read a good article about naming, rename every token in one afternoon and send the update to the code. The names really are better, and everything that used the old ones is now broken. The same thing can happen when you rename a few layers and publish the library, which sends the update to everyone who uses it. The new names may still be worth it, but they are a release to plan with your developers, not a clean-up.

### In practice

* **Plan it as a team.** A breaking change is okay when there is a good reason for it. Agree on the new names, decide when they go out, and line up design and code so they change together.
* **Say that it is breaking.** Tell people before the update reaches them, and say which names have changed.
* **Keep the old one for a while.** Mark the old library or token as [deprecated](design-systems/deprecation.md), which means it still works but should not be used for new work. Then introduce the new one and give people time to move. Semantic Versioning requires the second number, called the minor version, to go up when something is marked as deprecated.<sup>4</sup>
* **Write down why.** Record the reason in an [architecture decision record](architecture-decision-record.md), so nobody changes the names back later.

***

### Related terms and mentions

[Architecture decision record](architecture-decision-record.md) · [Brand](design-tokens/brand.md) · [Component library](design-systems/component-library.md) · [Component property](design-systems/component-property.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Component](component.md) · [Decision token](design-tokens/decision-token.md) · [Deprecation](design-systems/deprecation.md) · [Design system](design-system.md) · [Design token](design-token.md) · [Main component](design-systems/main-component.md) · [Theme](theme.md) · [Token name](design-tokens/token-name.md) · [Token value](design-tokens/token-value.md) · [Typography](../terms/typography.md) · [Versioning](design-systems/versioning.md) · [Design systems](design-systems/)

### Further reading

* Code & specs: [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html)
* Foundations: [Visual Breaking Change in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4)

### Sources

1. "Major version X (X.y.z | X > 0) MUST be incremented if any backward incompatible changes are introduced to the public API." - Semantic Versioning 2.0.0, rule 8 (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
2. "if any component has a breaking change, the entire library increments the major number from 1.4.0 to 2.0.0." - Nathan Curtis, Versioning Design Systems [https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d](https://nathanacurtis.substack.com/p/versioning-design-systems-48cceb5ace4d)
3. "In this article, I propose that at least Color, Typography, and Space warrant criteria that constitute breaking change." and "If you adjust system typography, their elements may wrap or crop in unexpected ways." - Nathan Curtis, Visual Breaking Change in Design Systems [https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4](https://nathanacurtis.substack.com/p/visual-breaking-change-in-design-systems-1e9109fac9c4)
4. "It MUST be incremented if any public API functionality is marked as deprecated." - Semantic Versioning 2.0.0, rule 7, on the minor version (a requirement) [https://semver.org/spec/v2.0.0.html](https://semver.org/spec/v2.0.0.html)
