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
version_added: 0.1
updated: 2026-12-25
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

### Also called

Visual hierarchy is a common name in design. Nielsen Norman Group uses it for organizing the elements on a page so that the eye takes in each one in the order of intended importance.<sup>4</sup> People also use it for how much a single thing draws the eye. In this glossary, that is emphasis.

Headings have ranks. On a web page, the most important heading has rank 1 and the least important has rank 6.<sup>5</sup>

Hierarchy can also mean things that sit inside other things, like folders. The [Design Tokens Community Group](design-tokens-community-group.md), which publishes a format for token files, says that groups give a file a hierarchical structure.<sup>6</sup> That kind is covered in [token group](token-group.md).

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Brand](brand.md) · [Component](../component.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design system](../design-system.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Emphasis](emphasis.md) · [Naming convention](naming-convention.md) · [Text style](../design-systems/text-style.md) · [Token group](token-group.md) · [Design tokens](./)

### Further reading

* Foundations: [Visual Hierarchy in UX: Definition (Nielsen Norman Group)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### Sources

1. "Secondary buttons can only be used in conjunction with a primary button." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
2. "Primary buttons indicate the most important action in a group or area." - Button usage, Atlassian Design System [https://atlassian.design/components/button/usage](https://atlassian.design/components/button/usage)
3. "Use a default button for the main call to action on a page." - Button, GOV.UK Design System [https://design-system.service.gov.uk/components/button/](https://design-system.service.gov.uk/components/button/)
4. "Refers to the organization of the design elements on the page so that the eye is guided to consume each design element in the order of intended importance." - Visual Hierarchy in UX: Definition, Nielsen Norman Group [https://www.nngroup.com/articles/visual-hierarchy-ux-definition/](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)
5. "The most important heading has the rank 1 (<h1>), the least important heading rank 6 (<h6>)." - Headings, Web Accessibility Tutorials (advice), W3C WAI [https://www.w3.org/WAI/tutorials/page-structure/headings/](https://www.w3.org/WAI/tutorials/page-structure/headings/)
6. "Groups organize design tokens into logical collections and provide a hierarchical structure for token files." - Design Tokens Format Module 2025.10, 6. Groups [https://www.designtokens.org/tr/2025.10/format/#x6-groups](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
