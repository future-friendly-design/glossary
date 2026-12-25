---
term: Hierarchy
slug: hierarchy
aliases:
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
  - naming-convention
  - component
  - token-group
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

A component doesn't know what it will be placed beside. The people who build a [design system](../design-system.md), the set of related systems that manage a team's design decisions, can decide how strong each button looks. They can't decide which button is the most important one on a page that nobody has designed yet. The designer of that page decides.

Trouble starts when the order of importance goes into the name of the component. When you see a name with `secondary` in it, you have to ask: secondary to what?

### Example

A system has three buttons, named `primary`, `secondary` and `tertiary`. A designer needs two quieter buttons on a page, so they put the secondary one beside the tertiary one.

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

Some systems keep the ranked names and add rules to protect them. Carbon, IBM's design system, says that a secondary button can only be used together with a primary one.<sup>1</sup> That can work, as long as everyone knows the rule.

### Also called

Visual hierarchy is a common name in design. Nielsen Norman Group uses it for organizing the elements on a page so that the eye takes in each one in the order of intended importance.<sup>2</sup> People also use it for how much a single thing draws the eye. In this glossary, that is emphasis.

Headings have ranks. On a web page, the most important heading has rank 1 and the least important has rank 6.<sup>3</sup>

Hierarchy can also mean things that sit inside other things, like folders. The [Design Tokens Community Group](design-tokens-community-group.md), which publishes a format for token files, says that groups give a file a hierarchical structure.<sup>4</sup> That kind is covered in [token group](token-group.md).

### Common mistake

Choosing a heading level for how it looks. H1 and H2 say where a heading comes in the order of the page, and screen readers, software that reads a page aloud, use that order to help people get around. Say you are designing a page that is only a small sign-up form, and the biggest heading style is too big for it. You can use a smaller one. The title is still the first heading on the page, so it is still the H1. Tell the developer, because the design alone won't show it. [Text style](../design-systems/text-style.md) explains how to name styles so that the look and the order stay apart.

### In practice

* **Decide the order on the page.** Mark which action is the main one in the design itself, with a note if you need to, so the developer doesn't have to guess from how the button looks.
* **Tell an agent which component you mean.** Ask an AI agent (software that does tasks for you) for "the secondary action" in a system that has a secondary button, and you may get that button when you wanted something else. `button strong` and `button subtle` leave a lot less to guess.
* **Keep hierarchy words out of new names.** Put that in your [naming convention](naming-convention.md), with the words to use instead. If your team already calls a [brand](brand.md) colour "primary", that can stay, because there it is a name and not a rank.

***

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Brand](brand.md) · [Component](../component.md) · [Design system](../design-system.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Emphasis](emphasis.md) · [Naming convention](naming-convention.md) · [Text style](../design-systems/text-style.md) · [Token group](token-group.md) · [Design tokens](./)

### Further reading

* Foundations: [Visual Hierarchy in UX: Definition (Nielsen Norman Group)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

### Sources

1. "Secondary buttons can only be used in conjunction with a primary button." - Button usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/button/usage/](https://carbondesignsystem.com/components/button/usage/)
2. "Refers to the organization of the design elements on the page so that the eye is guided to consume each design element in the order of intended importance." - Visual Hierarchy in UX: Definition, Nielsen Norman Group [https://www.nngroup.com/articles/visual-hierarchy-ux-definition/](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)
3. "The most important heading has the rank 1 (<h1>), the least important heading rank 6 (<h6>)." - Headings, Web Accessibility Tutorials (advice), W3C WAI [https://www.w3.org/WAI/tutorials/page-structure/headings/](https://www.w3.org/WAI/tutorials/page-structure/headings/)
4. "Groups organize design tokens into logical collections and provide a hierarchical structure for token files." - Design Tokens Format Module 2025.10, 6. Groups [https://www.designtokens.org/tr/2025.10/format/#x6-groups](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
