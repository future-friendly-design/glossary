---
term: Handoff
slug: handoff
aliases:
  - design handoff
  - developer handoff
  - handover
  - hand-off
keywords:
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
updated: 2027-01-02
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

What goes across is more than a picture. The Interaction Design Foundation describes it as passing on the designer's intent, knowledge and specifications.<sup>1</sup> It can happen once, near the end, or in small steps through the whole project. A [design system](../design-system.md), a set of related systems that manage design decisions shared across teams, tools and technologies, can do part of this work before anyone starts. [Design tokens](../design-token.md) are design decisions written down with names that design and code can share, and [components](../component.md) are pieces of the interface that both sides already know. The more they have in common, the less there is to explain each time.

### Why it matters in design systems

Handoff is the point where a design leaves the design file and somebody has to build it. Ask a developer if you can sit with them for an hour while they build a screen from a design file. You may see them click through layer after layer to find one colour code. It is not very fun, and each code they copy by hand can go wrong.

Now picture the same handoff with a design system, the shared set of parts and decisions that both sides use. The design says which component it is, such as a button, and which design token it uses, which is a decision with a name. The code has the same component and the same token. Nobody has to translate.

That can make handoff faster, and bring what gets built closer to what was designed. It works when the names on both sides match. If the design says one name and the code says another, the developer is back to guessing.

### How teams do it

These published design systems help with handoff in different ways.

| Design system | What it offers |
| --- | --- |
| [Primer](https://primer.style/accessibility/tools-and-resources/annotation-toolkit/), by GitHub | A kit of ready-made notes to put on a design. They show what a picture cannot, such as heading levels and the order things get focus. GitHub made it because important details often get lost on the way to development<sup>2</sup> |
| [GitLab](https://design.gitlab.com/get-started/uik-annotation) | Advice to leave comments in the design file. The descriptions of its components can only be seen by people who can edit, so a comment is more useful for handoff<sup>3</sup> |
| [Carbon](https://carbondesignsystem.com/designing/kits/figma/), by IBM | A visual tool for putting a page together from its components. The page can be exported as code<sup>4</sup> |
| [GOV.UK Prototype Kit](https://prototype-kit.service.gov.uk/docs/), for UK government services | Prototypes, which are working models for testing an idea, made with code copied from the GOV.UK Design System<sup>5</sup> |

The GOV.UK guidance adds a warning: do not just copy the code of a prototype into the finished product.<sup>6</sup>

### Common mistake

Saving the conversation for the end. A new [typeface](../../programming-terms/fonts/typeface.md) is chosen. The page is designed and approved, and every zero on it has a slash through it. Then the developer opens the [font files](../../programming-terms/fonts/font.md) and finds that this font does not have that zero. A design tool can show many things that the code cannot do, or not without a lot of extra work. Figma's own handbook says that it is never too early to bring a developer in.<sup>7</sup> If you are not sure, ask, and ask early.

### Future friendly approach to handoff

**Treat the names as an agreement, and start talking early.** The names of a component, its layers and its settings are like a contract that both sides follow, because developers see them and use them in code. If you change one without telling anyone, you have broken the agreement. A change like that can be a [breaking change](../breaking-change.md), an update that requires an engineer to manually update the code.

This is one button, handed over in two ways. The token name comes from Future Friendly UI, Sam Gordashko's design system.

| What the developer needs | Without a shared system | With one |
| --- | --- | --- |
| The background when the pointer is over it | "It's `#202020`, I think" | `action.button.neutral.strong.hover.root.background-color` |
| What it looks like while it is loading | A question, asked two weeks later | The `loading` [state](interaction-state.md), one of the looks the button has as it is used, already drawn |
| Which button it is | A screenshot | The component's name, the same in the design file and the code |
| Why it is not blue | Nobody remembers | An [architecture decision record](../architecture-decision-record.md), a note that keeps the reason |

To make the next handoff easier, try this. If another way suits your team, use it.

* **Ask what would make their work easier.** Say that you want to learn from them, and ask about the parts that slow them down. Then write down what they tell you.
* **Look at what they see.** Open your file the way a developer opens it, and check that the names and values make sense from there. Not everyone has the same access that you do.
* **Agree on the names first.** If a name already exists in the code, using it is usually the simplest choice.
* **Decide who carries the extra work.** Splitting one component into two [siblings](sibling-component.md), which are separate components of the same family, can mean more upkeep for the design system and quicker checking for the people who build. Both are real costs, so choose together.
* **Write down what the design cannot show.** A still picture does not say what happens when the text is long, when something fails, or what a screen reader, software that reads the screen aloud, should say. [Documentation](documentation.md) and [accessibility](accessibility.md) notes fill that gap.

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Design handoff: the name in [Figma's guide to Dev Mode](https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode), the part of Figma made for developers

### Related terms and mentions

<details>

<summary>To give a developer names in place of measurements: what do both sides already share? (3)</summary>

* [Component](../component.md): a reusable piece of an interface. If it has the same name in the design file and in code, nobody has to work out which button is meant
* [Design token](../design-token.md): a design decision written down with a name. The developer can use that name, and does not have to copy a colour code
* [Source of truth](../source-of-truth.md): the place a team trusts for the current version of a decision. When the design and the code show two different greys, the developer knows which one to use

</details>

<details>

<summary>To show what a still picture cannot: what will the developer have to ask? (7)</summary>

* [Accessibility](accessibility.md): whether people with disabilities can use what you make. Notes can say what a screen reader should read aloud, because the picture does not
* [Architecture decision record](../architecture-decision-record.md): keeps the reason for a decision, so "why is it not blue?" has an answer after the meeting is forgotten
* [Documentation](documentation.md): shows people how to use a part. It can say what happens when the text is long or when something fails
* [Font](../../programming-terms/fonts/font.md): the file that carries a typeface into software. It can lack a shape that the design shows, such as a zero with a slash, so open it before the design is approved
* [Interaction state](interaction-state.md): how a component looks while somebody uses it. If the loading button is not drawn, the question can come two weeks later
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code for the language of a text, such as `ar` for Arabic. A developer may not recognize the language of a text, so write its tag beside it, and "right to left" if it runs that way
* [Typeface](../../programming-terms/fonts/typeface.md): the design. What the developer gets is its font files, which can hold less than the design tool shows

</details>

<details>

<summary>To avoid work that has to be done twice: what do you agree on early? (3)</summary>

* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. A new name in the design file can turn into one, so tell the developer before you change it
* [Governance](governance.md): how a team decides who can change the design system. If the design needs a part that the system does not have, both sides should know who to ask
* [Sibling component](sibling-component.md): a separate component of the same family. Splitting a component into siblings can mean more upkeep for the design system and quicker checking for the developer, so it helps to decide together

</details>

<details>

<summary>Backlinks: 13 pages that link to Handoff</summary>

**Design systems (7):** [Accessibility](accessibility.md) · [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Design system](../design-system.md) · [Documentation](documentation.md) · [Interaction state](interaction-state.md) · [Sibling component](sibling-component.md)

**Writing systems & script terms (1):** [Joining](../../language-terms/writing-systems-and-scripts/joining.md)

**Typography (2):** [Leading](../typography/leading.md) · [Vertical trim](../typography/vertical-trim.md)

**Design tokens (1):** [Design token](../design-token.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Internationalization & localization terms (1):** [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md)

</details>

### Further learning

* Design tools: [Guide to Dev Mode (Figma Learn)](https://help.figma.com/hc/en-us/articles/15023124644247-Guide-to-Dev-Mode)
* Foundations: [The Best Handoff Is No Handoff (Smashing Magazine)](https://www.smashingmagazine.com/2023/03/best-handoff-is-no-handoff/)

## Cited sources

1. "It involves transferring a designer's intent, knowledge and specifications for a design" - Design Handoffs, Interaction Design Foundation [https://ixdf.org/literature/topics/design-handoffs](https://ixdf.org/literature/topics/design-handoffs)
2. "this toolkit fills a critical gap in the design-to-development workflow where important details often get lost." and "make semantic heading levels and landmark regions clear" and "Outline the focus order" - Annotation Toolkit, Primer (GitHub) [https://primer.style/accessibility/tools-and-resources/annotation-toolkit/](https://primer.style/accessibility/tools-and-resources/annotation-toolkit/)
3. "Use comments when the intended audience may not have edit permissions, since component descriptions are limited to editors at the point of use. This would be beneficial for developer handoff." - Annotation, GitLab Pajamas [https://design.gitlab.com/get-started/uik-annotation](https://design.gitlab.com/get-started/uik-annotation)
4. "Carbon UI Builder is a visual tool that allows users to assemble product pages and layout modules using Carbon Components" and "Production-quality code that can be easily incorporated in an existing product's frontend" - Figma kits, Carbon Design System (IBM) [https://carbondesignsystem.com/designing/kits/figma/](https://carbondesignsystem.com/designing/kits/figma/)
5. "You can also copy example code from the GOV.UK Design System to add styles, components and patterns into your prototype." - GOV.UK Prototype Kit [https://prototype-kit.service.gov.uk/docs/](https://prototype-kit.service.gov.uk/docs/)
6. "Do not just copy prototype code into production." - Making prototypes, GOV.UK Service Manual [https://www.gov.uk/service-manual/design/making-prototypes](https://www.gov.uk/service-manual/design/making-prototypes)
7. "It's never too early to bring a developer in." - The designer's handbook for developer handoff, Figma [https://www.figma.com/blog/the-designers-handbook-for-developer-handoff/](https://www.figma.com/blog/the-designers-handbook-for-developer-handoff/)
