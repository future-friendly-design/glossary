---
term: Scaling
slug: scaling
aliases:
  - scaling a design system
  - growth versus scaling
  - growth and scaling
  - scalability
keywords:
  - scaling a design system
  - growth versus scaling
  - growth and scaling
  - scalability
tags:
  - systems-thinking
  - design-system
level: foundational
depth: core
summary: "Scaling is a rapid expansion of scope, size, or complexity that increases the output, reach, or impact, delivering more value without a proportional increase in resources."
related:
  - design-system
  - theme
  - design-token
  - scale
  - systems-thinking
  - governance
child_of: design-system
contrasts_with:
  - scale
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Team Models for Scaling a Design System (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0
    type: authority
license: CC-BY-4.0
---

# Scaling

## Definition

Scaling is a rapid expansion of scope, size, or complexity that increases the output, reach, or impact, delivering more value without a proportional increase in resources.

Resources are what you put in, such as time, people or money. "Without a proportional increase" means that you don't have to double what you put in to double what you get out. In plain words, it is doing more with the same resources, or even fewer.

Growth is different. Growth happens when the output, reach, impact, or value increases proportionally to the additional resources invested. You put twice as much in, and you get about twice as much out. Growth is a straight line, and scaling is a curve that bends upward.

### Why it matters in design systems

Scaling means doing more without needing the same amount of extra people, time or money. It matters because an organization can grow faster than the team that looks after its [design system](../design-system.md), the set of related systems that manage a team's design decisions.

As a company grows, it has more products, more brands, more kinds of screens and more teams. All of them need buttons, colours and guidance. The design system team is asked to support all of that, and it is often not given more people to do it.

Say a company has one brand and buys a second one. The team can build a second set of [components](../component.md), the reusable pieces of an interface. Now every fix has to be made twice, and a third brand would make it three times. That is growth: each new brand costs as much as the last one. If the team can keep one set of components and change only the colours, the type and the corners for each brand, the third brand costs much less. That is scaling.

### How teams do it

These published examples all serve more people without making everything again. They reuse different things.

| Who | What stays the same | What changes |
| --- | --- | --- |
| [Infinum](https://infinum.com/blog/multibrand-design-system-tokens/), an agency that built one design system for four brands | The components | The values of the [design tokens](../design-token.md), which are design decisions with a name<sup>1</sup> |
| [Carbon](https://carbondesignsystem.com/elements/themes/overview/), by IBM | The tokens and the components | The values, in one [theme](../theme.md) or another.<sup>2</sup> A theme is a set of styling decisions for one context |
| [GitLab](https://design.gitlab.com/get-started/contribute) | A core that the design system team looks after | Extra parts, made and owned by other teams.<sup>3</sup> This shares the work, too |

### Future friendly approach to scaling

**Theming unlocks scaling, and design tokens help you scale theming.** Think of planting. With growth, you plant one seed and get one stem, so more stems need more seeds. With scaling, you plant one seed and get four.

This is one seed from Future Friendly UI, Sam Gordashko's design system. The components ask for one token, and each brand gives it a value.

| Brand | Value of `dimension.radius.button` | What the button looks like |
| --- | --- | --- |
| `future-friendly-ui` | `9999px` | Fully rounded ends, like a pill |
| `white-label` | `6px` | Slightly soft corners |

The button, the split button, the toggle button and the toggle group all use this token. A new brand sets one value, and four components change shape. Nobody builds a second button.

Scaling a design system means ensuring it remains consistent, efficient, and adaptable as it supports the growth of multiple products, platforms, and teams. To try that with yours, start here.

* **Ask which one you are being asked for.** A business may say it has to "grow and scale", with no extra people to do it. That is a request for scaling. Growth comes with more people, time or money, and scaling has to work with what is already there.
* **Look for work you do again for each new thing.** If every new brand, product or screen size means copying components, that is the place to look first.
* **Ask who will use it.** A clever setup that works for 5 designers may be too hard for 500, and somebody has to teach it to them.
* **Draw it before you build it.** A [systems map](systems-map.md), a picture of the parts and how they are connected, shows what a new brand would reach.
* **Add layers when you need them.** More tokens can make a system more flexible, and each one has to be looked after. Wait until something real asks for them.

***

### Also called

In business, "growing" and "scaling" are often used as if they meant the same thing, so ask which one people mean. Scalability is how well something can scale. In computing, it often means handling more work by adding resources, such as more servers,<sup>4</sup> which is closer to what we call growth here.

A [scale](../design-tokens/scale.md) is something else. It is a range of design decisions in order, such as small, medium and large.

### Related terms and mentions

[Component](../component.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Governance](../design-systems/governance.md) · [Scale](../design-tokens/scale.md) · [System](system.md) · [Systems map](systems-map.md) · [Systems thinking](systems-thinking.md) · [Theme](../theme.md) · [Token structure](../design-tokens/token-structure.md) · [Systems thinking terms](./)

### Further reading

* Foundations: [Team Models for Scaling a Design System (Nathan Curtis)](https://nathanacurtis.substack.com/p/team-models-for-scaling-a-design-system-2cf9d03be6a0)

### Sources

1. "The components themselves stayed the same, but the token values changed across brands." - Davor Naumoski, How Design Tokens Helped Us Build Four Different Brand Experiences From One Design System, Infinum [https://infinum.com/blog/multibrand-design-system-tokens/](https://infinum.com/blog/multibrand-design-system-tokens/)
2. "Tokens are universal and never change across themes" and "The actual style (such as a hex code) assigned to a token" - Themes, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/themes/overview/](https://carbondesignsystem.com/elements/themes/overview/)
3. "The teams who create extended contributions own them." - Contributing, GitLab Pajamas [https://design.gitlab.com/get-started/contribute](https://design.gitlab.com/get-started/contribute)
4. "capability to increase throughput under an increased load when resources (such as CPU, RAM, bandwidth) are added." - What Is Scalability?, phoenixNAP IT Glossary [https://phoenixnap.com/glossary/scalability](https://phoenixnap.com/glossary/scalability)
