---
term: Source of truth
slug: source-of-truth
aliases:
  - single source of truth
  - shared source of truth
  - SSOT
keywords:
  - single source of truth
  - shared source of truth
  - SSOT
tags:
  - design-system
level: foundational
depth: core
summary: "A source of truth is the place a team trusts for the current version of a design decision, shared across all the touch points for the team."
related:
  - design-token
  - design-system
  - architecture-decision-record
  - figma-variable
child_of: design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

A source of truth is the place a team trusts for the current version of a design decision, shared across all the touch points for the team.

Touch points are the places where people meet that decision, such as design files, code and [documentation](design-systems/documentation.md). If two of them disagree, the source of truth is the one to follow. A [design system](design-system.md) is a set of related systems that manage design decisions shared across teams, tools and technologies.

Teams choose different places. It can be the code, a set of [design tokens](design-token.md), a design file or a document. A design token expresses one design decision, such as a colour, in a language that many tools can use. A team can also have a different source of truth for each kind of information.

### Why it matters in design systems

Most people have opened a folder with three copies of the same file and wondered which one is the latest. Design decisions have the same problem. The grey for your text can be in a design file, in the code of a website, in an app and in a guide for new team members. When each place keeps its own copy, someone has to update all of them by hand, and it is easy to miss one.

A source of truth is the one place everyone agrees to trust. With one source of truth, the decision is changed once and the other places get it from there. If the grey in the app doesn't match the grey in the guide, nobody has to argue about which one is right. They look at the source of truth, and they fix the copy that is wrong.

That lets a team work in different tools and still share one answer. What matters is that everyone knows which place to trust.

A source of truth is not a promise that nothing will change. Brad Frost calls it a misconception that a [design system](design-system.md), once established, becomes an unchangeable source of truth.<sup>1</sup>

### How teams do it

People give the name to different things, and teams keep their decisions in different places.

| Who | What they trust |
| --- | --- |
| [Design Tokens Community Group](https://www.designtokens.org/glossary/), a group that publishes a format for token files | The design token itself. Its glossary calls it the single source of truth to name and store a design decision<sup>2</sup> |
| [Brad Frost](https://bradfrost.com/blog/post/the-design-system-ecosystem/), who writes about design systems | For a whole design system, the library of coded components. A [design library](design-systems/component-library.md) is helpful but is not the true source.<sup>3</sup> For the tokens, the files in the code<sup>4</sup> |
| [Primer](https://github.com/primer/primitives/blob/main/README.md), by GitHub | It keeps its design tokens in files with its code, and a tool builds the rest from those files.<sup>5</sup> The page doesn't use the words "source of truth" |

They can all be useful to one team. The [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) is talking about one decision, and Brad Frost's coded components are the answer for a whole system.

### Future friendly approach to sources of truth

**Keep the decisions as tokens in code, and apply them everywhere else.** When the source is a set of design tokens in code, designers don't have to write code to produce engineer-ready code, and engineers can build [components](component.md), the reusable pieces of an interface, with the same tokens. An import, a plugin or an automation brings the tokens into the design tool. Think of the design file as the place where the tokens are applied. The tokens themselves live in code and can do a whole lot more.

Working only with [Figma variables](figma-variable.md), the reusable values that Figma stores,<sup>6</sup> is valid too.

In Future Friendly UI, Sam Gordashko's design system, one token file holds the token `colors.light.gray.12` with the value `#202020`, a very dark grey. No other colour token has to repeat that value. In the light [theme](theme.md), which is one set of styling decisions, the background of a strong neutral button, when the pointer is over it, gets its colour by following references from one token to the next until it reaches `colors.light.gray.12`. A reference is a token's value pointing to another token by name.

If the team chooses a slightly different grey, they change it in that one token. The button's hover background follows, and so does everything else that references it.

A shared library can work the same way. One team looks after the [brand](design-tokens/brand.md) colour, and other teams reference it, then add their own values where they need something different. Which place to trust is one question. Who may change what is in it is another, and [governance](design-systems/governance.md), how a team decides who can change a design system, helps answer it.

Whatever you choose, write down which place is the source for each kind of information, for example in an [architecture decision record](architecture-decision-record.md), a note of a decision and why it was made.

***

### Also called

You may also read shared source of truth, or single source of truth, sometimes shortened to SSOT. Atlassian describes it as a central place where team members find the most accurate and up-to-date information about a project.<sup>7</sup>

Nathan Curtis gives a warning about component contracts, which are written descriptions of what a component is and does. Be careful with one that is called a single source of truth but keeps the same decisions in several places.<sup>8</sup>

### Related terms and mentions

[Architecture decision record](architecture-decision-record.md) · [Autonym](../language-terms/linguistics/autonym.md) · [Brand](design-tokens/brand.md) · [Component](component.md) · [Component library](design-systems/component-library.md) · [Design system](design-system.md) · [Design token](design-token.md) · [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) · [Documentation](design-systems/documentation.md) · [Figma variable](figma-variable.md) · [Governance](design-systems/governance.md) · [Main component](design-systems/main-component.md) · [Style Dictionary](design-tokens/style-dictionary.md) · [Theme](theme.md) · [UNESCO Atlas of the World's Languages in Danger](../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](../language-terms/linguistics/unesco-endangerment-scale.md) · [Design systems](design-systems/)

### Further reading

* Foundations: [The Design System Ecosystem (Brad Frost)](https://bradfrost.com/blog/post/the-design-system-ecosystem/)

### Sources

1. "A misconception about design systems is that once they're established, they become an omnipotent and unchangeable source of truth." - Brad Frost, Atomic Design, chapter 5 [https://atomicdesign.bradfrost.com/chapter-5/](https://atomicdesign.bradfrost.com/chapter-5/)
2. "The single source of truth to name and store a design decision, distributed so teams can use it across design tools and coding languages." - Glossary, Design Tokens Community Group [https://www.designtokens.org/glossary/](https://www.designtokens.org/glossary/)
3. "While a Figma library is super helpful for designer efficiency, the true source of truth for a design system is a library of coded components that build real digital products." - Brad Frost, The Design System Ecosystem [https://bradfrost.com/blog/post/the-design-system-ecosystem/](https://bradfrost.com/blog/post/the-design-system-ecosystem/)
4. "In code, the design token source of truth is a repository of JSON files that define all theme values." - Brad Frost, The Design System Ecosystem [https://bradfrost.com/blog/post/the-design-system-ecosystem/](https://bradfrost.com/blog/post/the-design-system-ecosystem/)
5. "Design token data is stored in the src/tokens directory. These tokens are compiled with style dictionary" - Primer Primitives README, Primer (GitHub) [https://github.com/primer/primitives/blob/main/README.md](https://github.com/primer/primitives/blob/main/README.md)
6. "Variables in Figma Design store reusable values" - Guide to variables in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/15339657135383](https://help.figma.com/hc/en-us/articles/15339657135383)
7. "A single source of truth is a central repository where all team members can find the most accurate and up-to-date information about a project or process." - Building a true Single Source of Truth (SSoT) for your team, Atlassian [https://www.atlassian.com/work-management/knowledge-sharing/documentation/building-a-single-source-of-truth-ssot-for-your-team](https://www.atlassian.com/work-management/knowledge-sharing/documentation/building-a-single-source-of-truth-ssot-for-your-team)
8. "Be wary of contracts positioned as a "single source of truth" that then encode decisions in multiple locations." - Nathan Curtis, Component contracts and schemas [https://nathanacurtis.substack.com/p/component-contracts-and-schemas](https://nathanacurtis.substack.com/p/component-contracts-and-schemas)
