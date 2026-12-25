---
term: Documentation
slug: documentation
aliases:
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
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

A [design system](../design-system.md) is a set of related systems that manage design decisions shared across teams, tools and technologies. It is not just the design, or the code, or the documentation. It is all of those things working together. The decisions in it are written down in different places, and each one answers a different question. A [design token](../design-token.md), a design decision written down with a name, shows what was decided. The documentation for a [component](../component.md), a reusable piece of an interface, shows how to use it.<sup>1</sup> An [architecture decision record](../architecture-decision-record.md) keeps the reasons, so it shows why.

### Why it matters in design systems

You find a button in the library, and there are twelve versions of it. Which one do you need? If the answer is only in one person's head, you have to find that person, and so does everyone after you.

Documentation answers the question when that person is busy, asleep or working somewhere else. It also serves more people than the design team. The users of a design system are anyone who touches it, or who touches what goes into it or comes out of it. That can be a designer, a developer, a researcher, a vendor, or someone making a slide presentation who needs the right logo colour.

Some of those readers are not people. AI agents, which are software that does tasks for you, read the same pages, and clear writing helps them for the same reasons it helps everyone else.

### Example

Someone wants to delete a file, and they are looking at the button in a design system. This is where each answer could live.

| The question | Where the answer lives |
| --- | --- |
| Which button do I use to delete something? | The page for the button, under "When to use it" |
| What does this colour token mean? | The [token description](../design-tokens/token-description.md), the note stored with the token itself |
| How do I add it to my code? | The developers' documentation, often in a tool such as Storybook, which shows components working and can hold guidelines beside them<sup>2</sup> |
| Why is it called `danger` and not `red`? | The architecture decision record |
| What changed since last month? | The changelog, a list of the changes in each [version](versioning.md) |

One person does not have to write all of it. Developers usually look after the documentation for the code. What helps is a page that says which place holds which answer.

### Also called

Most people say docs. Some teams say guidelines, or call the whole website "the design system", which leaves out the parts that are not on the website.

### Common mistake

Starting documentation and never keeping it up. Most of us have done it.<sup>3</sup> It begins with energy and good intentions, then the system changes, and one day a page says something that is no longer true. After that happens a few times, people stop looking and go back to asking each other. A short page that is right is worth more than a long one that used to be.

### In practice

* **Write each value once.** If a page repeats the colour codes, it goes out of date the next time someone changes a colour. Take values from the [source of truth](../source-of-truth.md), the place your team trusts for the current version, where you can. Use the page for what the source cannot say, such as when to choose one option over another.
* **Meet people where they work.** Ask where your users touch the system: the design file, the code, the content tool, the website. Put a short answer there, with a link to the full one.
* **Keep one full version outside the design file.** Notes in a design tool are helpful. As a team grows, information gets harder to find, and one place to search matters more.
* **Say what is not covered.** [Accessibility](accessibility.md), which is about whether people with disabilities can use what you make, is a good place to start. Nielsen Norman Group suggests that the documentation of each component shows clearly where the system's responsibility ends and the team's begins.<sup>4</sup>
* **Write down the other names.** People search for the word they know, and it may not be yours. Put the other names in the component's description, with an example of what you mean by it. [Component library](component-library.md) shows how.
* **Know which kind of page you are writing.** Diátaxis, a method for organizing documentation, separates tutorials, how-to guides, technical reference and explanation.<sup>5</sup> A page that tries to be all four is hard to use for any of them.
* **Date it, and give it an owner.** A date tells the reader whether the page is older than the change they are asking about. An owner is someone to tell when it is wrong.

***

### Related terms and mentions

[Accessibility](accessibility.md) · [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Component library](component-library.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Handoff](handoff.md) · [Ideographic](../../language-terms/writing-systems-and-scripts/ideographic.md) · [Scoping](scoping.md) · [Source of truth](../source-of-truth.md) · [Token description](../design-tokens/token-description.md) · [Versioning](versioning.md) · [Design systems](./)

### Further reading

* Foundations: [Documenting Components (Nathan Curtis)](https://nathanacurtis.substack.com/p/documenting-components-9fe59b80c015)
* Resource library: [Design Tokens aren't enough (Sam Gordashko)](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)

### Sources

1. "Your component documentation (that shows the how)" - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
2. "That allows you to create UI library usage guidelines, design system sites, and more." - How to document components, Storybook [https://storybook.js.org/docs/writing-docs](https://storybook.js.org/docs/writing-docs)
3. "we've all started documentation that we never kept up with." - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
4. "Each component's documentation should draw that line explicitly" - Design Systems 101, Nielsen Norman Group [https://www.nngroup.com/articles/design-systems-101/](https://www.nngroup.com/articles/design-systems-101/)
5. "Diátaxis identifies four distinct needs, and four corresponding forms of documentation - tutorials, how-to guides, technical reference and explanation." - Diátaxis [https://diataxis.fr/](https://diataxis.fr/)
