---
term: Hierarchy
slug: hierarchy
aliases:
  - visual hierarchy
  - rank
  - order of importance
keywords:
  - visual hierarchy
  - rank
  - order of importance
tags:
  - design-token
level: foundational
depth: deep
summary: "In design systems, hierarchy defines the order of importance of each element, guiding users through related content in a meaningful order."
related:
  - emphasis
  - controlled-vocabulary
  - component
  - token-group
  - design-system
child_of: design-system
contrasts_with:
  - emphasis
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Visual Hierarchy in UX: Definition (Nielsen Norman Group)"
    url: https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
    type: authority
license: CC-BY-4.0
---

# Hierarchy

## Definition

In design systems, hierarchy defines the order of importance of each element, guiding users through related content in a meaningful order.

An element here is anything on the page, such as a heading, a picture or a button. Hierarchy is what you define when you are designing a whole section or page, because that is when you know what someone needs to do there. This is different from [emphasis](emphasis.md), which is how much one [component](../component.md) stands out.

### Why it matters in design systems

Hierarchy is the rules of order. Think of a king, a queen and a prince. You only know who comes second because you know who comes first.

On a page, hierarchy tells people what to read first and which button is the main one. A [design system](../design-system.md), the set of related systems that manage a team's design decisions, gives teams the buttons and headings to show that order with. It can't set the order itself, because a component, a reusable piece such as a button, doesn't know what it will be placed beside. The people who build the design system can decide how strong each button looks. The designer of the page decides which one is the most important.

So it helps to know what a button's name is describing: the order on the page, or how much the button stands out. Hierarchy is the order, and it is decided on the page. When the order is built into the button's name instead, you may see `secondary` and have to ask: secondary to what? A page can end up with a button called secondary as its main action. Some teams add a rule to prevent that. Others name the button for how much it stands out.

### How teams do it

These published design systems put the order of importance in the names of their buttons. Each one adds a rule to keep it true.

| Design system | Its name for the main button | The rule that goes with it |
| --- | --- | --- |
| [Carbon](https://carbondesignsystem.com/components/button/usage/), by IBM | `primary` | A secondary button can only be used together with a primary one<sup>1</sup> |
| [Atlassian](https://atlassian.design/components/button/usage) | `primary` | A primary button is for the most important action in a group or area<sup>2</sup> |
| [GOV.UK](https://design-system.service.gov.uk/components/button/), by the UK government | Default, and the next one is `secondary` | The default button is for the main call to action on a page<sup>3</sup> |

This works as long as everyone knows the rule.

### Common mistake

Choosing a heading level for how it looks. H1 and H2 say where a heading comes in the order of the page, and screen readers, software that reads a page aloud, use that order to help people get around. Say you are designing a page that is only a small sign-up form, and the biggest heading style is too big for it. You can use a smaller one. The title is still the first heading on the page, so it is still the H1. Tell the developer, because the design alone won't show it. [Text style](../design-systems/text-style.md) explains how to name styles so that the look and the order stay apart.

### Future friendly approach to hierarchy

**Name the component for how much it stands out, and set the order on the page.** Here is why. A system has three buttons, named `primary`, `secondary` and `tertiary`. A designer needs two quieter buttons on a page, so they put the secondary one beside the tertiary one.

| Button | Its name says | What it does on this page |
| --- | --- | --- |
| `secondary` | Second | The primary action |
| `tertiary` | Third | The secondary action |

Both names are now wrong, and nobody made a mistake. Here is the same page with names that describe emphasis.

| Button | Its name says | What it does on this page |
| --- | --- | --- |
| `standard` | Stands out a medium amount | The primary action |
| `subtle` | Stands out the least | The secondary action |

The names are still true, and the page can say which action comes first.

To try this in your own system, start here.

* **Decide the order on the page.** Mark which action is the main one in the design itself, with a note if you need to, so the developer doesn't have to guess from how the button looks.
* **Tell an agent which component you mean.** Ask an AI agent (software that does tasks for you) for "the secondary action" in a system that has a secondary button, and you may get that button when you wanted something else. `button strong` and `button subtle` leave a lot less to guess.
* **Look for hierarchy words before you add a new name.** If you find one, try a word for emphasis, and add it to your [controlled vocabulary](controlled-vocabulary.md), the list of words your team has agreed on. If your team already calls a [brand](brand.md) colour "primary", that can stay, because there it is a name and not a rank.

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Visual hierarchy: the name used by the [Nielsen Norman Group](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/), who research how people use products. Some people also say it for how much one thing stands out, which this glossary calls [emphasis](emphasis.md)

### Related terms and mentions

<details>

<summary>To set the order on a page: how do you show what comes first? (3)</summary>

* [Component](../component.md): a part you reuse, such as a button. It does not know which page it is on, so the designer of the page decides if it is the main action
* [Emphasis](emphasis.md): how much something stands out. Choose a stronger button for the main action, because the button cannot know what it is beside
* [Text style](../design-systems/text-style.md): a saved set of choices for text. A small heading can still be the first one on the page, so tell the developer the level as well as the style

</details>

<details>

<summary>To choose names: is the word about order, or about something else? (3)</summary>

* [Architecture decision record](../architecture-decision-record.md): a note of a decision and its reasons. "No hierarchy words in names" is the kind of rule people undo when they cannot find out why it was made
* [Brand](brand.md): one kind of theme. If your team calls a brand colour `primary`, the word is a name there and not a rank
* [Controlled vocabulary](controlled-vocabulary.md): the words a team has agreed on, with what each one means. `primary` can mean a colour, an order or how much something stands out, so the list can say which

</details>

<details>

<summary>To avoid a mix-up: what if somebody means levels inside levels? (2)</summary>

* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. It uses "hierarchical" for groups inside a file
* [Token group](token-group.md): holds related tokens together, like a folder. Groups inside groups are also called a hierarchy, and that one is not about importance

</details>

<details>

<summary>Backlinks: 6 pages that link to Hierarchy</summary>

**Design tokens (2):** [Controlled vocabulary](controlled-vocabulary.md) · [Emphasis](emphasis.md)

**Design systems (4):** [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Design system](../design-system.md) · [Text style](../design-systems/text-style.md)

</details>

### Further learning

* Foundations: [Visual Hierarchy in UX: Definition (Nielsen Norman Group)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

## Cited sources

1. "Secondary buttons can only be used in conjunction with a primary button." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
2. "Primary buttons indicate the most important action in a group or area." - Button usage, Atlassian Design System [https://atlassian.design/components/button/usage](https://atlassian.design/components/button/usage)
3. "Use a default button for the main call to action on a page." - Button, GOV.UK Design System [https://design-system.service.gov.uk/components/button/](https://design-system.service.gov.uk/components/button/)
