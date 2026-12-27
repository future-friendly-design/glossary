---
term: Scoping
slug: scoping
aliases:
  - variable scoping
  - scope
  - scopes
keywords:
  - variable scoping
  - scope
  - scopes
tags:
  - design-system
level: intermediate
depth: core
summary: "Scoping is a setting on a Figma variable that limits where it shows up, so that people don't see it when they don't need it."
tool_names:
  figma: Scope
related:
  - figma-variable
  - variable-collection
  - option-token
  - component-specific-token
child_of: figma-variable
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Variable scopes (Figma developer docs)"
    url: https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/
    type: code
  - title: "Create and manage variables and collections (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections
    type: design-tool
license: CC-BY-4.0
---

# Scoping

## Definition

Scoping is a setting on a Figma variable that limits where it shows up, so that people don't see it when they don't need it.

A [Figma variable](../figma-variable.md) is a named and reusable value in Figma. A variable can be scoped to certain properties, such as corner radius or text colour, and it then appears as a choice for those properties only.<sup>1</sup> You can scope number, colour and string variables, where a string is a piece of text.<sup>2</sup>

Scoping is not a lock. It only limits what the picker, the list you choose from, shows. A variable can still be applied outside its scopes in other ways, such as by a plugin.<sup>3</sup>

### Why it matters in design systems

Say you are building a card in Figma, a design tool, and you need a background colour. You type "blue" and get a long list of [variables](../figma-variable.md), the values your team has saved under a name. Most of the list is there for the people who maintain the design system, the set of related systems that manage a team's design decisions. Only a few of the choices are meant for you.

Scoping keeps the rest out of the way. It is a setting on each variable that lets the team say that it is only for text, or only for corners, and Figma then offers it only there. Without scoping, a colour that was made for text also shows up when you choose a background, and people can pick it by mistake.

With scoping, what is left in the list are the choices the team wants people to make. The help arrives at the moment someone is choosing, so they don't have to look up a rule first.

### How teams do it

There are a few ways to keep a list short in Figma.

* **Scope each colour by its job.** [Primer](https://primer.style/product/getting-started/figma/), by GitHub, scopes its colour variables. If you want a border in one of its border colours, you have to use a stroke, Figma's word for an outline.<sup>4</sup>
* **Write the scopes in the token file.** [Primer Primitives](https://github.com/primer/primitives/blob/main/README.md), the files that hold GitHub's design tokens, can list the Figma scopes beside each token.<sup>5</sup>
* **Hide a whole collection.** [Figma](https://www.figma.com/resource-library/how-to-use-design-tokens-in-figma/) suggests leaving the raw values out when you publish, so that other people never see them.<sup>6</sup> This hides a whole [variable collection](variable-collection.md), a group of related variables. Scoping works on one variable at a time, or on a few you select.

### Future friendly approach to scoping

**Show people the choices you want them to make, and hide the rest.** Two kinds of variable are worth scoping first. One is the full set of raw choices, the variables that hold your [option tokens](../design-tokens/option-token.md), such as every blue on the scale. The other holds [component-specific tokens](../design-tokens/component-specific-token.md), which are made for one [component](../component.md), a part you reuse such as a button. Someone who wants to use your button should not have to scroll past the variables inside it.

What is left in the list are the choices you want people to make. This can work better than a page of rules, because it helps at the moment someone is choosing.

Here is how four made-up number and colour variables could be scoped.

| Variable | Scope | What a designer sees |
| --- | --- | --- |
| `radius/md` | Corner radius | It is offered for corners, and not for padding or width. |
| `text/subtle` | Text fill | It is offered for text, and not for the background of a frame. |
| `blue/9` | Nothing checked | It is not offered for any property. |
| `space/sm` | Gap and padding | It is offered for the space inside and between things. |

To set it, right-click the variable, select Edit variable, and open the Scope tab.<sup>7</sup> Each checkbox is a property, and "Show in all" offers the variable everywhere it can be used.<sup>8</sup>

When you try this, keep two things in mind.

* **Still check the finished file.** Use scoping to guide people, because a variable can be applied outside its scopes.
* **Write the guidance down too.** A scope only changes what Figma shows. It says nothing about where a [design token](../design-token.md) may be used in code, so write that guidance in the token's description or your [documentation](documentation.md).

***

## References

**Parent:** [Figma variable](../figma-variable.md)

**Also called:**

* Scope: in [Figma's documentation for developers](https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/), each place where a variable is shown

### Related terms and mentions

<details>

<summary>To shorten the list: which variables can people do without? (4)</summary>

* [Component](../component.md): a reusable piece of an interface. Its variables can be hidden from the list, and the component keeps using them
* [Component-specific token](../design-tokens/component-specific-token.md): a token made for one component. Somebody who uses the button does not need to see the variables inside it
* [Option token](../design-tokens/option-token.md): a value you can choose from, such as every blue on the scale. In a list of colours, these are often the ones to hide first
* [Variable collection](variable-collection.md): a group of related variables. When you publish, you can hide a whole one. Scoping is set on one variable, or on several you select

</details>

<details>

<summary>To be sure people choose well: what does scoping not do? (5)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. There, the "scope" of a variable is the part of the page where its value can be used, and scoping in Figma does not set that
* [Design token](../design-token.md): a design decision written down with a name. Hiding a variable in Figma does not limit where the token is used in code
* [Documentation](documentation.md): shows people how to use the design system. Write down where a value may be used, because a plugin can still apply it outside its scopes
* [Extended collection](extended-collection.md): a collection that follows a parent. The scoping cannot be different there, so set it in the parent
* [Style](style.md): a set of settings saved in Figma. Styles cannot be scoped, so a colour style is offered for text, backgrounds and borders alike

</details>

<details>

<summary>Backlinks: 7 pages that link to Scoping</summary>

**Design systems (5):** [Component](../component.md) · [Documentation](documentation.md) · [Extended collection](extended-collection.md) · [Figma variable](../figma-variable.md) · [Style](style.md)

**Design tokens (1):** [Option token](../design-tokens/option-token.md)

**Systems thinking (1):** [System boundary](../systems-thinking/system-boundary.md)

</details>

### Further learning

* Code & specs: [Variable scopes (Figma developer docs)](https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/)
* Design tools: [Create and manage variables and collections (Figma Learn)](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)

## Cited sources

1. "if you scope a number variable to corner radius, the variable can only be applied to corner radius and won't appear as an option for any other supported properties" - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
2. "Scoping is available for number, color, and string variables." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
3. "Setting scopes for a variable does not prevent that variable from being bound in other scopes (for example, via the Plugin API). This only limits the variables that are shown in pickers within the Figma UI." - Variable scopes, Figma developer docs [https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/](https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/)
4. "This means that if you want to create a border using a borderColor you need to use a stroke" - Primer in Figma, Primer (GitHub) [https://primer.style/product/getting-started/figma/](https://primer.style/product/getting-started/figma/)
5. "scopes the scopes that are assigned to the token in Figma" - Primer Primitives README, Primer (GitHub) [https://github.com/primer/primitives/blob/main/README.md](https://github.com/primer/primitives/blob/main/README.md)
6. "Hiding primitives from publishing does something similar at the collection level." - How to use design tokens in Figma, Figma [https://www.figma.com/resource-library/how-to-use-design-tokens-in-figma/](https://www.figma.com/resource-library/how-to-use-design-tokens-in-figma/)
7. "Right-click on a variable, or multiple variables, and select Edit variable." and "Open the Scope tab." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
8. "Use the checkboxes to toggle the variable's availability in that property. Check Show in all to make the variable available for all supported properties." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
