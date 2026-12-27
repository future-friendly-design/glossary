---
term: Architecture decision record
slug: architecture-decision-record
aliases:
  - ADR
  - architectural decision record
  - decision record
  - decision log
keywords:
  - ADR
  - architectural decision record
  - decision record
  - decision log
tags:
  - design-system
level: foundational
depth: deep
summary: "An architecture decision record (ADR) is a living decision log (basically a \"why we did this\" diary) and template you (or an LLM) can complete each time you make a decision about a part of your design system."
related:
  - design-system
  - design-token
  - source-of-truth
  - breaking-change
  - governance
child_of: design-system
contrasts_with:
  - governance
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Documenting Architecture Decisions (Michael Nygard)"
    url: https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
    type: authority
  - title: "Design Tokens aren't enough (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture
    type: resource
license: CC-BY-4.0
---

# Architecture decision record

## Definition

An architecture decision record (ADR) is a living decision log (basically a "why we did this" diary) and template you (or an LLM) can complete each time you make a decision about a part of your design system.

An LLM, or large language model, is the kind of AI that writes and answers in ordinary language. Architecture here means how the parts of your [design system](design-system.md) are organized and connected, and a design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. Three things in a design system work together. [Design tokens](design-token.md) show what you decided, the [documentation](design-systems/documentation.md) for a [component](component.md), a reusable piece of an interface, shows how to use it, and the record shows why.<sup>1</sup>

Some teams keep one log that grows, as described here. Others write a separate, short record for each decision.

### Why it matters in design systems

You have probably looked at something you made a few months ago and asked, "Why did I do this?" The decision was made for a good reason at the time, but nobody wrote the reason down.

A [design system](design-system.md), the set of related systems that manage a team's design decisions, is full of decisions like that. A design token, a decision written down with a name and a value, captures what was decided: this colour, this amount of space. It cannot tell you that the team tried two other options first, or that an engineer explained why one of them would not work. An architecture decision record keeps the why. Without it, the next person may undo a good decision by accident, or spend an afternoon working out something you already knew.

With an architecture decision record, a team can look up the reason and move on, or see that the reason is no longer true and change its mind on purpose. A record helps new team members, people who work at a different time of day from you, AI agents (software that does tasks for you), and your future self.

### How teams do it

These examples come from software teams, where the practice started. They mostly write one record for each decision, and they don't rewrite a record once it is agreed.

| Who | What happens when a decision changes |
| --- | --- |
| [Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), who described the practice in 2011 | Number each record, keep the old one and mark it as superseded, which means replaced by a newer one<sup>2</sup> |
| [Microsoft Azure](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record) | Don't edit the old record. Write a new one and link the two together<sup>3</sup> |
| [AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html), by Amazon | A record can't be changed after the team accepts it. A new one replaces it<sup>4</sup> |

The community at [adr.github.io](https://adr.github.io/) calls the whole collection of a project's records its decision log.<sup>5</sup>

Developers have used architecture decision records for years.<sup>6</sup> Michael Nygard described the practice for software teams in 2011, as a short text file for each decision.<sup>7</sup> It is not so common on the design side yet, and design systems need it just as much.

### Common mistake

Planning to write it down later. While you are deciding, the reasons feel obvious, and a few weeks later they are gone. The moment you are discussing "should this be X or Y?" is the moment to document it.<sup>8</sup> A few plain lines written that day are worth more than a perfect page you never get to.

### Future friendly approach to architecture decision records

**Keep one living log, and write in it while you decide.** When something changes, update the date and add notes about what evolved, and remove something only when it is truly obsolete or would confuse people.<sup>9</sup> If your team would rather keep every old record, as Michael Nygard does, that works too. Choose one and tell your team.

This is a shortened record from Future Friendly UI, Sam Gordashko's design system.<sup>10</sup> It uses five headings. It is shown as written in 2024, and some token names have changed since.

| Heading | What it says |
| --- | --- |
| Decision name and date | No [hierarchy](design-tokens/hierarchy.md) words in design tokens or components. Last updated 2024-11-15 |
| What we learned | Avoid `primary`, `secondary`, `tertiary` and `quaternary` as names for tokens or components. They describe importance, and importance changes with context |
| Why it matters | A "tertiary" button that is alone on a page becomes the main action, so its name is no longer true. `strong`, `standard` and `subtle` describe how much something stands out, and that does not change |
| Implementation notes | Use `action.button.brand.strong`, not `action.button.primary`. Exception: if a team already calls its logo colour "brand primary", that is fine |
| Documented in | The naming guide, and the list of component tokens |

Look at what a token alone would tell you. You could see the name `strong`, but not that `primary` was considered, or why it was turned down. The last heading points to where the decision is used, so the record and the system stay connected.

To start your own, try this.

* **Start with a note.** Write what you did, why you did it and, ideally, who helped you decide. A sticky note on the page of a design file counts. When you have a few, move them into one document.
* **Keep it where people can find it.** Either a shared document or a Markdown file (plain text with simple formatting) in the code repository, the shared folder where the code is kept, works. Make sure you can search it quickly.
* **Point your AI tools to it.** Ask an agent to read the records before it starts. You don't have to keep repeating yourself, and it can tell you what you decided and why.

***

## References

**Parent:** [Design system](design-system.md)

**Also called:**

* ADR: the short form, used by [adr.github.io](https://adr.github.io/), a community that collects templates and tools
* Decision log: here it is one document that you keep adding to. For [the same community](https://adr.github.io/), it is the whole collection of a project's records

### Related terms and mentions

<details>

<summary>To decide whether to write a record: what will people ask later? (5)</summary>

* [Component](component.md): a reusable piece of an interface. Somebody may ask why a component was split or renamed, and the finished component does not say
* [Design token](design-token.md): a design decision written down with a name. It shows which grey you chose, and not the greys you turned down
* [Hierarchy](design-tokens/hierarchy.md): the order of importance, as in `primary` and `secondary`. The example on this page records why one team keeps those words out of its names
* [Naming convention](design-tokens/naming-convention.md): a team's rules for names. When the record says why a word was chosen, nobody has to argue about it again
* [System boundary](systems-thinking/system-boundary.md): the line between what is inside your system and what is outside it. When the line moves, the record can say why

</details>

<details>

<summary>To keep the record beside other documents: what goes in the record, and what goes somewhere else? (4)</summary>

* [Controlled vocabulary](design-tokens/controlled-vocabulary.md): a list of words a team has agreed on. The list holds the words, and the record can hold the reasons for them
* [Documentation](design-systems/documentation.md): shows people how to use a part. The record shows why the part is the way it is
* [Governance](design-systems/governance.md): how a team decides who can change the design system. The record keeps what they decided, and why
* [Source of truth](source-of-truth.md): the place a team trusts for the current version of a decision. The record can say which place that is, and why

</details>

<details>

<summary>When a decision changes: who needs the reason? (3)</summary>

* [Breaking change](breaking-change.md): an update that makes an engineer change the code by hand. When it was a new name, the written reason helps to stop somebody from changing the name back
* [Handoff](design-systems/handoff.md): when a design goes to the people who build it. "Why is it not blue?" already has an answer when the developer asks
* [Versioning](design-systems/versioning.md): giving each release a number. A list of changes says what is new, and a link from it to the record says why

</details>

<details>

<summary>Backlinks: 14 pages that link to Architecture decision record</summary>

**Design systems (8):** [Breaking change](breaking-change.md) · [Component](component.md) · [Design system](design-system.md) · [Documentation](design-systems/documentation.md) · [Governance](design-systems/governance.md) · [Handoff](design-systems/handoff.md) · [Source of truth](source-of-truth.md) · [Versioning](design-systems/versioning.md)

**Language & linguistic terms (1):** [Dialect](../language-terms/linguistics/dialect.md)

**Design tokens (4):** [Controlled vocabulary](design-tokens/controlled-vocabulary.md) · [Design token](design-token.md) · [Hierarchy](design-tokens/hierarchy.md) · [Naming convention](design-tokens/naming-convention.md)

**Systems thinking (1):** [System boundary](systems-thinking/system-boundary.md)

</details>

### Further learning

* Foundations: [Documenting Architecture Decisions (Michael Nygard)](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
* Resource library: [Design Tokens aren't enough (Sam Gordashko)](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)

## Cited sources

1. "Your design tokens (that shows the what) Your component documentation (that shows the how)" and "So for design systems, the ADR captures the reasoning behind your decisions" - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
2. "ADRs will be numbered sequentially and monotonically. Numbers will not be reused. If a decision is reversed, we will keep the old one around, but mark it as superseded." - Michael Nygard, Documenting Architecture Decisions [https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
3. "The ADR serves as an append-only log. Don't go back and edit accepted records. If a decision changes, write a new record that supersedes the original and link the two together." - Architecture decision record, Azure Well-Architected Framework, Microsoft Learn [https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record)
4. "When the team accepts an ADR, it becomes immutable. If new insights require a different decision, the team proposes a new ADR." - ADR process, AWS Prescriptive Guidance [https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html)
5. "The collection of ADRs created and maintained in a project constitute its decision log" - Architectural Decision Records, adr.github.io [https://adr.github.io/](https://adr.github.io/)
6. "One of the best tools to prevent it is something developers have been using for years: Architecture Decision Records (ADR)." - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
7. "An architecture decision record is a short text file in a format similar to an Alexandrian pattern." and "Each record describes a set of forces and a single decision in response to those forces." - Michael Nygard, Documenting Architecture Decisions [https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
8. "The moment you're discussing "should this be X or Y?" - that's when you document it." - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
9. "When a pattern changes, update the date and add notes about what evolved." and "But if something is truly obsolete or conflicting information that could cause more confusion than clarity, go ahead and remove it." - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
10. "Let me show you an example from my Future Friendly UI system to make this concrete:" - Sam Gordashko, Design Tokens aren't enough. Architecture Decisions need a place in your Design System. [https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture](https://samiamdesigns.substack.com/p/design-tokens-arent-enough-architecture)
