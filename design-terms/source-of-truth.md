---
term: Source of truth
slug: source-of-truth
aliases:
  - single source of truth
  - shared source of truth
  - SSOT
tags:
  - design-system
level: foundational
depth: core
summary: "A source of truth is the one place a team trusts for the current version of its design decisions, shared across all the touch points for the team."
related:
  - design-token
  - design-system
  - architecture-decision-record
  - figma-variable
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors:
  - sam-gordashko
further_reading:
  - title: "The Design System Ecosystem (Brad Frost)"
    url: https://bradfrost.com/blog/post/the-design-system-ecosystem/
    type: authority
license: CC-BY-4.0
---

# Source of truth

## Definition

A source of truth is the one place a team trusts for the current version of its design decisions, shared across all the touch points for the team.

Touch points are the places where people meet those decisions, such as design files, code and documentation. If two of them disagree, the source of truth is the one to follow. In a [design system](design-system.md), which is a set of related systems that manage design decisions shared across teams, tools and technologies, [design tokens](design-token.md) become a source of truth that lives in code. A design token expresses one design decision, such as a colour, in a language that many tools can use.

### Why it matters in design systems

Most people have opened a folder with three copies of the same file and wondered which one is the latest. Design decisions have the same problem. The grey for your text can be in a design file, in the code of a website, in an app and in a guide for new team members. When each place keeps its own copy, someone has to update all of them by hand, and it is easy to miss one.

With one source of truth, the decision is changed once and the other places get it from there. When that source is a set of design tokens in code, designers don't have to write code to produce engineer-ready code, and engineers can build [components](component.md), the reusable pieces of an interface, with the same tokens. Plugins or automations bring the tokens into design tools. Think of the design file as the place where the tokens are applied. The tokens themselves live in code and can do a whole lot more.

Working only with [Figma variables](figma-variable.md), the values that Figma stores for reuse, is valid too. What matters is that everyone knows which place to trust.

A source of truth is not a promise that nothing will change. Brad Frost calls it a misconception that a design system, once established, becomes an unchangeable source of truth.<sup>1</sup> It is where a change starts.

### Example

In Future Friendly UI, Sam Gordashko's design system, one token file holds the token `colors.light.gray.12` with the value `#202020`, a very dark grey. No other colour token has to repeat that value. In the light [theme](theme.md), which is one set of styling decisions, the background of a strong neutral button, when the pointer is over it, gets its colour by following references from one token to the next until it reaches `colors.light.gray.12`. A reference is a token pointing to another token by name.

If the team chooses a slightly different grey, they change it in that one token. The button follows, and so does everything else that references it.

A shared component library can be a source of truth in the same way. One team looks after the button, and other teams use it and build their own special pieces around it.

### Also called

You will often read single source of truth, sometimes shortened to SSOT. Atlassian describes it as a central place where team members find the most accurate and up-to-date information about a project.<sup>2</sup>

People also disagree about which thing deserves the name:

* The Design Tokens Community Group, which publishes a format for token files, uses it in its glossary for the design token itself, as the single source of truth to name and store a design decision.<sup>3</sup>
* Brad Frost gives it to the library of coded components, and says that a design library is helpful but is not the true source.<sup>4</sup>

These can all be true for one team, because they answer different questions. Tokens answer "what is the value?" and coded components answer "how does it work?" Write down which place is the source for each kind of information, for example in an [architecture decision record](architecture-decision-record.md), a note of a decision and why it was made. One warning from Nathan Curtis: be careful with anything called a single source of truth that then keeps the same decisions in several locations.<sup>5</sup>

***

### Related terms and mentions

[Architecture decision record](architecture-decision-record.md) · [Component](component.md) · [Design system](design-system.md) · [Design token](design-token.md) · [Figma variable](figma-variable.md) · [Theme](theme.md) · [Design systems](design-systems/)

### Further reading

* Foundations: [The Design System Ecosystem (Brad Frost)](https://bradfrost.com/blog/post/the-design-system-ecosystem/)

### Sources

1. "A misconception about design systems is that once they're established, they become an omnipotent and unchangeable source of truth." - Brad Frost, Atomic Design, chapter 5 [https://atomicdesign.bradfrost.com/chapter-5/](https://atomicdesign.bradfrost.com/chapter-5/)
2. "A single source of truth is a central repository where all team members can find the most accurate and up-to-date information about a project or process." - Building a true Single Source of Truth (SSoT) for your team, Atlassian [https://www.atlassian.com/work-management/knowledge-sharing/documentation/building-a-single-source-of-truth-ssot-for-your-team](https://www.atlassian.com/work-management/knowledge-sharing/documentation/building-a-single-source-of-truth-ssot-for-your-team)
3. "The single source of truth to name and store a design decision, distributed so teams can use it across design tools and coding languages." - Glossary, Design Tokens Community Group [https://www.designtokens.org/glossary/](https://www.designtokens.org/glossary/)
4. "While a Figma library is super helpful for designer efficiency, the true source of truth for a design system is a library of coded components that build real digital products." - Brad Frost, The Design System Ecosystem [https://bradfrost.com/blog/post/the-design-system-ecosystem/](https://bradfrost.com/blog/post/the-design-system-ecosystem/)
5. "Be wary of contracts positioned as a "single source of truth" that then encode decisions in multiple locations." - Nathan Curtis, Component contracts and schemas [https://nathanacurtis.substack.com/p/component-contracts-and-schemas](https://nathanacurtis.substack.com/p/component-contracts-and-schemas)
