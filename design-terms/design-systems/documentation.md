---
term: Documentation
slug: documentation
aliases:
  - docs
  - design system documentation
  - component documentation
keywords:
  - docs
  - design system documentation
  - component documentation
tags:
  - design-system
level: foundational
depth: deep
summary: "Documentation is the part of a design system that shows people how to use it."
related:
  - design-system
  - source-of-truth
  - architecture-decision-record
  - versioning
  - handoff
child_of: design-system
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Documenting Components (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/documenting-components-9fe59b80c015
    type: authority
  - title: "Design Tokens aren't enough (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture
    type: resource
license: CC-BY-4.0
---

# Documentation

## Definition

Documentation is the part of a design system that shows people how to use it.

A [design system](../design-system.md) is a set of related systems that manage design decisions shared across teams, tools and technologies. It is not just the design, or the code, or the documentation. It is all of those things working together. Documentation can explain what a part is for, when to choose it, how to add it to a product, what changed and why. It can cover a [component](../component.md), a reusable piece of an interface such as a button, or a [design token](../design-token.md), a design decision written down with a name. It can live on a website, beside the code, inside a design file, or in several of those places.

### Why it matters in design systems

Documentation is where a design system answers questions when nobody is there to ask. Say you find a button in the library, and there are twelve versions of it. Which one do you need? If the answer is only in one person's head, you have to find that person, and so does everyone after you.

With documentation, you can look up the answer when that person is busy, asleep or working somewhere else. Two teams who read the same page can make the same choice, so their products match.

Documentation also serves more people than the design team. The users of a design system are anyone who touches it, or who touches what goes into it or comes out of it. That can be a designer, a developer, a researcher, a vendor, or someone making a slide presentation who needs the right logo colour.

Some of those readers are not people. AI agents, which are software that does tasks for you, can read the same pages, and clear writing helps them for the same reasons it helps everyone else.

### How teams do it

These published design systems all have documentation for their button. They divide it up in different ways.

| Design system | How the documentation is arranged |
| --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/components/button/), for UK government services | One long page. It has the code, when to use the button, how it works, research and a list of recent changes<sup>1</sup> |
| [Carbon](https://carbondesignsystem.com/components/button/usage/), by IBM | Separate tabs for guidelines, specifications, code and accessibility<sup>2</sup> |
| [Primer](https://primer.style/product/components/button/), by GitHub | An overview, guidelines and accessibility, with links to the code and to the design file<sup>3</sup> |
| [GitLab](https://design.gitlab.com/get-started/uik-annotation) | A website, and notes inside the design tool too. Each component there can have a description of its purpose and how it is meant to be used<sup>4</sup> |

Teams also use tools made for this. Storybook shows coded components working, and can hold guidelines beside them.<sup>5</sup>

### Common mistake

Starting documentation and never keeping it up. Most of us have done it.<sup>6</sup> It begins with energy and good intentions, then the system changes, and one day a page says something that is no longer true. After that happens a few times, people stop looking and go back to asking each other. A short page that is right is worth more than a long one that used to be.

### Future friendly approach to documentation

**Decide which place answers which question, and tell people where to look.** Three kinds of record work together. A design token shows what was decided. The documentation for a component shows how to use it.<sup>7</sup> An [architecture decision record](../architecture-decision-record.md), a note that keeps the reasons, shows why.

Someone wants to delete a file, and they are looking at the button in a design system. This is where each answer could live.

| The question | Where the answer could live |
| --- | --- |
| Which button do I use to delete something? | The page for the button, under "When to use it" |
| What does this colour token mean? | The [token description](../design-tokens/token-description.md), the note stored with the token itself |
| How do I add it to my code? | The developers' documentation, often in a tool such as Storybook |
| Why is it called `danger` and not `red`? | The architecture decision record |
| What changed since last month? | The changelog, a list of the changes in each [version](versioning.md) |

One person does not have to write all of it. Developers usually look after the documentation for the code. What helps is a page that says which place holds which answer.

To keep it useful, try this. If another way suits your team, use it.

* **Write each value once.** If a page repeats the colour codes, it goes out of date the next time someone changes a colour. Take values from the [source of truth](../source-of-truth.md), the place your team trusts for the current version, where you can. Use the page for what the source cannot say, such as when to choose one option over another.
* **Meet people where they work.** Ask where your users touch the system: the design file, the code, the content tool, the website. Put a short answer there, with a link to the full one.
* **Keep one full version outside the design file.** Notes in a design tool are helpful. As a team grows, information gets harder to find, and one place to search matters more.
* **Say what is not covered.** [Accessibility](accessibility.md), which is about whether people with disabilities can use what you make, is a good place to start. Nielsen Norman Group suggests that the documentation of each component shows clearly where the system's responsibility ends and the team's begins.<sup>8</sup>
* **Write down the other names.** People search for the word they know, and it may not be yours. Put the other names in the component's description, with an example of what you mean by it. [Component library](component-library.md) shows how.
* **Know which kind of page you are writing.** Diátaxis, a method for organizing documentation, separates tutorials, how-to guides, technical reference and explanation.<sup>9</sup> A page that tries to be all four is hard to use for any of them.
* **Date it, and give it an owner.** A date tells the reader whether the page is older than the change they are asking about. An owner is someone to tell when it is wrong.

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Docs: the short word, as in the address of [Storybook's documentation](https://storybook.js.org/docs), a tool that shows coded components

### Related terms and mentions

<details>

<summary>To decide where an answer goes: which place holds what? (5)</summary>

* [Architecture decision record](../architecture-decision-record.md): keeps the reason for a decision. The page for a button says how to use it, and the record can say why its colour is called `danger` and not `red`
* [Component](../component.md): a reusable piece of an interface. Its page can say when to use it and when to choose something else
* [Design token](../design-token.md): a design decision written down with a name. The token shows what was decided, and the page for a component shows how to use that component
* [Scoping](scoping.md): a Figma setting that limits where a variable shows up. It guides people while they choose, but it does not say how to use a token in code, so write that down too
* [Token description](../design-tokens/token-description.md): a note stored with a design token. It can say what the token is for, right where somebody chooses it

</details>

<details>

<summary>To keep documentation right: what goes out of date, and how can people tell? (2)</summary>

* [Source of truth](../source-of-truth.md): the place a team trusts for the current version of a decision. When a page loads its values from there automatically, nobody has to correct those values by hand
* [Versioning](versioning.md): giving each release a number. With the number or the date on a page, people can see whether it is older than the change they ask about

</details>

<details>

<summary>To help people when nobody is there to ask: what do they need to find? (3)</summary>

* [Accessibility](accessibility.md): whether people with disabilities can use what you make. Say what was tested, and what each team still has to check for itself
* [Component library](component-library.md): the collection of components a team publishes. The other names for a component can go in its description there, so that a search for "pill" can find the component your team calls a chip
* [Handoff](handoff.md): when a design goes to the people who build it. A picture does not show what happens when the text is long, so write it down

</details>

<details>

<summary>Backlinks: 21 pages that link to Documentation</summary>

**Design systems (10):** [Accessibility](accessibility.md) · [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Governance](governance.md) · [Handoff](handoff.md) · [Scoping](scoping.md) · [Source of truth](../source-of-truth.md) · [Versioning](versioning.md)

**Language & linguistic terms (7):** [Dialect](../../language-terms/linguistics/dialect.md) · [Ethnologue](../../language-terms/linguistics/ethnologue.md) · [Exonym](../../language-terms/linguistics/exonym.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [L1 speakers (first language)](../../language-terms/linguistics/l1-speakers.md) · [UNESCO Atlas of the World's Languages in Danger](../../language-terms/linguistics/unesco-atlas-of-the-worlds-languages-in-danger.md) · [UNESCO endangerment scale](../../language-terms/linguistics/unesco-endangerment-scale.md)

**Design tokens (2):** [Style Dictionary](../design-tokens/style-dictionary.md) · [Token description](../design-tokens/token-description.md)

**Systems thinking (1):** [System](../systems-thinking/system.md)

**Font terms (1):** [Font weight](../../programming-terms/fonts/font-weight.md)

</details>

### Further learning

* Foundations: [Documenting Components (Nathan Curtis)](https://nathanacurtis.substack.com/p/documenting-components-9fe59b80c015)
* Resource library: [Design Tokens aren't enough (Sam Gordashko)](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)

## Cited sources

1. "When to use this component" and "How it works" and "Research on this component" and "Recent changes" - headings on the Button page, GOV.UK Design System [https://design-system.service.gov.uk/components/button/](https://design-system.service.gov.uk/components/button/)
2. "Guidelines Specifications Code Accessibility" - tabs on the Button page, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
3. "Overview Guidelines Accessibility" - tabs on the Button page, Primer (GitHub) [https://primer.style/product/components/button/](https://primer.style/product/components/button/)
4. "Use descriptions to identify the purpose and intended use of the component." - Annotation, GitLab Pajamas [https://design.gitlab.com/get-started/uik-annotation](https://design.gitlab.com/get-started/uik-annotation)
5. "That allows you to create UI library usage guidelines, design system sites, and more." - How to document components, Storybook [https://storybook.js.org/docs/writing-docs](https://storybook.js.org/docs/writing-docs)
6. "we've all started documentation that we never kept up with." - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
7. "Your component documentation (that shows the how)" - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
8. "Each component's documentation should draw that line explicitly" - Design Systems 101, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-101/](https://www.nngroup.com/articles/design-systems-101/)
9. "Diátaxis identifies four distinct needs, and four corresponding forms of documentation - tutorials, how-to guides, technical reference and explanation." - Diátaxis [https://diataxis.fr/](https://diataxis.fr/)
