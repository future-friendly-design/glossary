---
term: Scoping
slug: scoping
aliases:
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
version_added: 0.1
updated: 2026-12-24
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

### Why it matters in design systems

Say you are building a card and you need a background colour. You type "blue" and get a long list. Most of it is there for the people who maintain the system, and only a few of the choices are meant for you.

Scoping keeps the rest out of the way. Two kinds of variable are worth scoping first. One is the full set of raw choices, the variables that hold your [option tokens](../design-tokens/option-token.md), such as every blue on the scale. The other holds [component-specific tokens](../design-tokens/component-specific-token.md), which are made for one [component](../component.md), a part you reuse such as a button. Someone who wants to use your button should not have to scroll past the variables inside it.

What is left in the list are the choices you want people to make. This can work better than a page of rules, because it helps at the moment someone is choosing.

Scoping is not a lock. It only limits what the picker shows, and a variable can still be applied outside its scopes in other ways, such as by a plugin.<sup>3</sup> Use it to guide people, and still check the finished file.

A scope only changes what Figma shows. It says nothing about where a [design token](../design-token.md) may be used in code, so write that guidance in the token's description or your [documentation](documentation.md).

### Example

Here is how four made-up number and colour variables could be scoped.

| Variable | Scope | What a designer sees |
| --- | --- | --- |
| `radius/md` | Corner radius | It is offered for corners, and not for padding or width. |
| `text/subtle` | Text fill | It is offered for text, and not for the background of a frame. |
| `blue/9` | Nothing checked | It is not offered for any property. |
| `space/sm` | Gap and padding | It is offered for the space inside and between things. |

To set it, right-click the variable, select Edit variable, and open the Scope tab.<sup>4</sup> Each checkbox is a property, and "Show in all" offers the variable everywhere it can be used.<sup>5</sup>

### Also called

Figma: scope a variable, or scopes. In code, "scope" means something else. For a CSS variable, a value set in the code that styles web pages, it is the part of the page where that value can be used.<sup>6</sup> People also say "scope" for how much work a project includes.

[Styles](style.md), the sets of properties you save in Figma, cannot be scoped.<sup>7</sup> Putting variables in their own [variable collection](variable-collection.md), a group of related variables, is a separate step. It keeps them organized, and you still set their scopes.

***

### Related terms and mentions

[Component](../component.md) · [Component-specific token](../design-tokens/component-specific-token.md) · [Design token](../design-token.md) · [Documentation](documentation.md) · [Extended collection](extended-collection.md) · [Figma variable](../figma-variable.md) · [Option token](../design-tokens/option-token.md) · [Style](style.md) · [Variable collection](variable-collection.md) · [Design systems](./)

### Further reading

* Code & specs: [Variable scopes (Figma developer docs)](https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/)
* Design tools: [Create and manage variables and collections (Figma Learn)](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)

### Sources

1. "if you scope a number variable to corner radius, the variable can only be applied to corner radius and won't appear as an option for any other supported properties" - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
2. "Scoping is available for number, color, and string variables." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
3. "Setting scopes for a variable does not prevent that variable from being bound in other scopes (for example, via the Plugin API). This only limits the variables that are shown in pickers within the Figma UI." - Variable scopes, Figma developer docs [https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/](https://developers.figma.com/docs/plugins/api/properties/Variable-scopes/)
4. "Right-click on a variable, or multiple variables, and select Edit variable." and "Open the Scope tab." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
5. "Use the checkboxes to toggle the variable's availability in that property. Check Show in all to make the variable available for all supported properties." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
6. "defines the scope in which the custom property can be used" - Using CSS custom properties (variables), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties)
7. "Since scoping is available to variables but not styles, use variables if you want to take advantage of scoping capabilities" - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
