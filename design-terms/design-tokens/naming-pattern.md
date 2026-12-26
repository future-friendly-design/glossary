---
term: Naming pattern
slug: naming-pattern
aliases:
  - naming patterns
  - naming template
  - name pattern
  - name template
  - token naming template
keywords:
  - naming patterns
  - naming template
  - name pattern
  - name template
  - token naming template
tags:
  - design-token
level: foundational
depth: deep
summary: "A naming pattern is the structural template that defines how different parts combine to create a complete name in a consistent, repeatable order."
related:
  - controlled-vocabulary
  - naming-convention
  - syntax
  - token-name
  - token-structure
child_of: naming-convention
contrasts_with:
  - controlled-vocabulary
  - syntax
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Naming Tokens in Design Systems (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676
    type: authority
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Naming pattern

## Definition

A naming pattern is the structural template that defines how different parts combine to create a complete name in a consistent, repeatable order.

A template is a shape you fill in, and here each place in it is for one kind of information, such as the [component](../component.md) or its state. It is one of the three sets of rules in a [naming convention](naming-convention.md), and a complete name, such as a [token name](token-name.md), needs all three. The [controlled vocabulary](controlled-vocabulary.md) defines which words to use and what they mean, and the [syntax](syntax.md) defines how it's formatted.

A naming pattern is often written with each part in curly brackets, to show that a word goes there. The pattern `{component}.{element}` could give you `button.label`. Curly brackets have another job inside a token file, where they refer to another token. [Syntax](syntax.md) shows that one.

Two words help you talk about a name and its pattern. Position is where a word sits in the naming pattern, such as first or last. A segment is the section of a token name we are referring to, between the dots. In `button.label`, `button` is the segment in the first position and `label` is the one in the last. One part of a pattern can fill more than one segment, as in `neutral.strong`, where two words describe one version of a button. Some teams use another [separator](separator.md), such as a hyphen, in place of the dots.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, can have hundreds of names in it. Many of them are the names of [design tokens](../design-token.md), which are design decisions written down. A naming pattern puts the parts of every name in the same order, so people know where to look.

Say your naming pattern is component, then part, then state, as in `button.label.hover`. Hover means a pointer is over the button. Now you see `checkbox.icon.hover` for the first time. You can already read it: it is the icon in a checkbox, when a pointer is over it. And if you need a name for the border of a checkbox, you fill in the pattern and you don't have to invent one.

The order also decides what ends up together in a list. If the component comes first, everything for the button is in one place. If the state comes first, you get every `hover` name from every component, mixed together.

Without a naming pattern, one person writes `button.hover.label` and another writes `label-button-hover`. They mean the same thing, and nobody can guess the next name.

### How teams do it

There is no single order that everyone uses.<sup>1</sup> What matters is that your team writes down the order it uses and follows it. These published design systems each have a naming pattern of their own.

| Design system | The order of the parts | An example |
| --- | --- | --- |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-authoring) | Ten parts, from the group and the component to the state,<sup>2</sup> and you use only the ones you need<sup>3</sup> | `text.color.heading` |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | The component comes before the property, and the state comes last | `control-danger-borderColor-rest`<sup>4</sup> |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | Three parts: the foundation, such as colour, then the property, then a modifier for anything else, such as the state<sup>5</sup> | `color.background.selected`<sup>6</sup> |

### Common mistake

Keeping one pattern for every kind of token as the system grows. While a system is small, one pattern is fine, and starting every colour with `color` is easy to follow. Later, having the same name format for every part of your [token structure](token-structure.md), which is how your design decisions are organized, adds to the confusion.<sup>7</sup>

### Future friendly approach to naming patterns

**Let each tier have its own naming pattern.** Each tier, or level, of the token structure holds different decisions for different people. [Option tokens](option-token.md), the values you have to choose from, can start with the property,<sup>8</sup> such as `colors.light.gray.12`. The names of [component-specific tokens](component-specific-token.md), which say where and when a decision is used in a component, can start with the component or its group,<sup>9</sup> such as `action.button`. Then the first word tells you which tier you are in.

In Future Friendly UI, Sam Gordashko's design system, component-specific tokens follow this pattern.

`{category}.{component}.{variation}.{condition}.{child-element}.{property}`

Here it is filled in: `action.button.neutral.strong.hover.root.background-color`

| Part of the pattern | The question it answers | In this name |
| --- | --- | --- |
| `category` | Which group of components is it in? | `action` |
| `component` | Which component? | `button` |
| `variation` | Which [variation](../design-systems/variation.md) of it? | `neutral.strong` |
| `condition` | In which [condition](../design-systems/condition.md), such as an [interaction state](../design-systems/interaction-state.md)? | `hover` |
| `child-element` | Which part of the component, in its [anatomy](../design-systems/component-anatomy.md)? | `root` |
| `property` | Which CSS property? CSS is the language that styles web pages | `background-color` |

A part can take more than one word, the way `variation` does here, with a period between them. A part can also be left out when it does not apply. `action.button.root.border-radius` has no variation and no condition, because every button in the system has the same rounded corners. If your team would rather fill every place in every name, that works too. Write down which one you chose, and do it the same way each time.

Now move one word: `action.button.hover.neutral.strong.root.background-color`. The words are the right words, and the name is still written the right way. Only the pattern is broken.

To make your own, try this.

* **Ask who the name is for.** A pattern for developers can follow the order they build in: which component, which version, when, where and then what changes.
* **Make the template first, then try examples.** Fill it in for something simple and something complicated. If you can't tell where a word belongs, the template needs another look.
* **Leave room to grow.** The pattern should work with ten names or a thousand, and adding a new one shouldn't change the ones you have.

***

### Also called

Naming template, or token naming template,<sup>10</sup> means the same thing. So do name pattern and name template. Nathan Curtis describes naming patterns made of levels,<sup>11</sup> so you may hear "level" for what this page calls a part.

The word "pattern" alone usually means something else in a design system. It is a way of putting components together to solve a problem.

### Related terms and mentions

[Component](../component.md) · [Component anatomy](../design-systems/component-anatomy.md) · [Component-specific token](component-specific-token.md) · [Condition](../design-systems/condition.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming convention](naming-convention.md) · [Option token](option-token.md) · [Separator](separator.md) · [Syntax](syntax.md) · [Token flattening](token-flattening.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Variation](../design-systems/variation.md) · [Design tokens](./)

### Further reading

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "As evidenced in reviewing tokens across my projects and other public collections, there’s no prevailing token level order." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
2. "The full naming pattern includes: [group].[component].[variant/category].[element].[position].[relationship].[property].[type].[scale].[state]" - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
3. "only including necessary parts of the pattern" - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
4. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
5. "Additional details about the token’s purpose, such as its color role, emphasis, or interaction state." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
6. "color.background.selected" - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
7. "having the same token name format for every part of our token structure adds to our confusion." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
8. "Primitive options can start with the property." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
9. "Components can have names that start with the name of the component or group of components." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
10. "come up with their own token naming template" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
11. "Even simple design tokens exhibit naming patterns via levels." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
