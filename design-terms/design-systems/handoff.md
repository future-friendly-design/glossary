---
term: Handoff
slug: handoff
aliases:
  - design handoff
  - developer handoff
  - handover
  - hand-off
tags:
  - design-system
level: foundational
depth: deep
summary: "Handoff is when a design goes from the people who designed it to the people who will build it."
related:
  - documentation
  - design-token
  - component
  - source-of-truth
  - governance
  - design-system
child_of: design-system
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Guide to Dev Mode (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode
    type: design-tool
  - title: "The Best Handoff Is No Handoff (Smashing Magazine)"
    url: https://www.smashingmagazine.com/2023/03/best-handoff-is-no-handoff/
    type: authority
license: CC-BY-4.0
---

# Handoff

## Definition

Handoff is when a design goes from the people who designed it to the people who will build it.

What goes across is more than a picture. The Interaction Design Foundation describes it as passing on the designer's intent, knowledge and specifications.<sup>1</sup> A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, does part of this work before anyone starts. [Design tokens](../design-token.md) are design decisions written down with names that design and code can share, and [components](../component.md) are pieces of the interface that both sides already know. The more they have in common, the less there is to explain each time.

### Why it matters in design systems

Ask a developer if you can sit with them for an hour while they build a screen from a design file. You may see them click through layer after layer to find one colour code. It is not very fun, and each code they copy by hand can go wrong.

Now picture the same hour with shared names. The design says which component it is and which token it uses, and the code has the same component and the same token. Nobody has to translate. That is one of the biggest things a design system gives a team, and it works only when the names on both sides match.

Those names are an agreement, like a contract that everyone follows. The names of a component, its layers and its settings are all part of it, because developers see them and use them in code. If you change one without telling anyone, you have broken the agreement.

### Example

This is one button, handed over in two ways. The token name comes from Future Friendly UI, Sam Gordashko's design system.

| What the developer needs | Without a shared system | With one |
| --- | --- | --- |
| The background when the pointer is over it | "It's `#202020`, I think" | `action.button.neutral.strong.hover.root.background-color` |
| What it looks like while it is loading | A question, asked two weeks later | The `loading` [state](interaction-state.md), one of the looks the button has as it is used, already drawn |
| Which button it is | A screenshot | The component's name, the same in the design file and the code |
| Why it is not blue | Nobody remembers | An [architecture decision record](../architecture-decision-record.md), a note that keeps the reason |

### Also called

Handover means the same thing. You may see design handoff or developer handoff, depending on who is speaking. Dev Mode is Figma's workspace for developers, and managing handoff is one of the things it is for.<sup>2</sup>

Some people argue for no handoff at all, with designers and developers working at the same time. In the Hot Potato Process, from Dan Mall and Brad Frost, ideas are passed quickly back and forth between designer and developer for the whole project.<sup>3</sup>

### Common mistake

Saving the conversation for the end. A new typeface is chosen. The page is designed and approved, and every zero on it has a slash through it. Then the developer opens the font files and finds that this font does not have that zero. A design tool can show many things that the code cannot do, or not without a lot of extra work. Figma's own handbook says that it is never too early to bring a developer in.<sup>4</sup> If you are not sure, ask, and ask early.

### In practice

* **Ask what would make their work easier.** Say that you want to learn from them, and ask about the parts that slow them down. Then write down what they tell you.
* **Look at what they see.** Open your file the way a developer opens it, and check that the names and values make sense from there. Not everyone has the same access that you do.
* **Agree on the names first.** If a name already exists in the code, using it is usually the simplest choice.
* **Decide who carries the extra work.** Splitting one component into two [siblings](sibling-component.md), which are separate components of the same family, can mean more upkeep for the design system and quicker checking for the people who build. Both are real costs, so choose together.
* **Write down what the design cannot show.** A still picture does not say what happens when the text is long, when something fails, or what a screen reader, software that reads the screen aloud, should say. [Documentation](documentation.md) and [accessibility](accessibility.md) notes fill that gap.

***

### Related terms and mentions

[Accessibility](accessibility.md) · [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Documentation](documentation.md) · [Interaction state](interaction-state.md) · [Joining](../../language-terms/writing-systems-and-scripts/joining.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Sibling component](sibling-component.md) · [Vertical trim](../typography/vertical-trim.md) · [Design systems](./)

### Further reading

* Design tools: [Guide to Dev Mode (Figma Learn)](https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode)
* Foundations: [The Best Handoff Is No Handoff (Smashing Magazine)](https://www.smashingmagazine.com/2023/03/best-handoff-is-no-handoff/)

### Sources

1. "It involves transferring a designer's intent, knowledge and specifications for a design" - Design Handoffs, Interaction Design Foundation [https://ixdf.org/literature/topics/design-handoffs](https://ixdf.org/literature/topics/design-handoffs)
2. "Figma's Dev Mode is a developer-focused workspace for inspecting designs, viewing properties and generated code, downloading assets, comparing changes, and managing design handoff." - Guide to Dev Mode, Figma Learn [https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode](https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode)
3. "ideas are passed quickly back and forth from designer to developer and back to designer then back to developer for the entirety of a product creation cycle" - Vitaly Friedman, The Best Handoff Is No Handoff, Smashing Magazine [https://www.smashingmagazine.com/2023/03/best-handoff-is-no-handoff/](https://www.smashingmagazine.com/2023/03/best-handoff-is-no-handoff/)
4. "It's never too early to bring a developer in." - The designer's handbook for developer handoff, Figma [https://www.figma.com/blog/the-designers-handbook-for-developer-handoff/](https://www.figma.com/blog/the-designers-handbook-for-developer-handoff/)
