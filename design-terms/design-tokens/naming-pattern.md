---
term: Naming pattern
slug: naming-pattern
aliases:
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
  - naming-convention
  - syntax
  - token-name
  - token-structure
status: voice-passed
version_added: 0.1
updated: 2026-12-25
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

A template is a shape you fill in, and here each place in it is for one kind of information, such as the [component](../component.md) or its [state](../design-systems/interaction-state.md). A pattern works with two other sets of rules to make a complete name, such as a [token name](token-name.md). The [naming convention](naming-convention.md) defines which words to use and what they mean, and the [syntax](syntax.md) defines how it's formatted.

A pattern is often written with each part in curly brackets, to show that a word goes there. The pattern `{component}.{element}` could give you `button.label`. Curly brackets have another job inside a token file, where they refer to another token. [Syntax](syntax.md) shows that one.

### Why it matters in design systems

When every name follows the same order, you know where to look. You can find the state in a name you have never seen before, because it always comes at the same point in the order. When you need a new name, you fill in the template and you don't have to invent one.

The order also decides what ends up together in a list. If the component comes first, everything for the button is in one place. If the state comes first, you get every hover [token](../design-token.md) from every component, mixed together.

There is no single order that everyone uses.<sup>1</sup> What matters is that your team agrees on one and keeps to it.

### Example

In Future Friendly UI, Sam Gordashko's [design system](../design-system.md), [component-specific tokens](component-specific-token.md) follow this pattern. They are the tokens that say where and when a decision is used in a component.

`{category}.{component}.{variation}.{condition}.{child-element}.{property}`

Here it is filled in: `action.button.neutral.strong.hover.root.background-color`

| Part of the pattern | The question it answers | In this name |
| --- | --- | --- |
| `category` | Which kind of component is this? | `action` |
| `component` | Which component? | `button` |
| `variation` | Which version of it? | `neutral.strong` |
| `condition` | In which state? | `hover` |
| `child-element` | Which part of the component, in its [anatomy](../design-systems/component-anatomy.md)? | `root` |
| `property` | Which CSS property? CSS is the language that styles web pages | `background-color` |

A part can take more than one word, the way `variation` does here, with a period between them. A part can also be left out when it does not apply. `action.button.root.border-radius` has no variation and no condition, because every button in the system has the same rounded corners. If your team would rather fill every place in every name, that works too. Write down which one you chose, and do it the same way each time.

Now move one word: `action.button.hover.neutral.strong.root.background-color`. The words are the right words, and the name is still written the right way. Only the pattern is broken.

### Also called

Naming template, or token naming template,<sup>2</sup> means the same thing. So do name pattern and name template. Nathan Curtis describes naming patterns made of levels,<sup>3</sup> so you may hear "level" for what this page calls a part.

The word "pattern" alone usually means something else in a design system. It is a way of putting components together to solve a problem.

### Common mistake

Keeping one pattern for every kind of token as the system grows. While a system is small, one pattern is fine, and starting every colour with `color` is easy to follow. Later, having the same name format for every part of your [token structure](token-structure.md), which is how your design decisions are organized, adds to the confusion.<sup>4</sup> Each tier, or level, of the structure holds different decisions for different people, so each one can have a pattern of its own. [Option tokens](option-token.md), the values you have to choose from, can start with the property,<sup>5</sup> such as `colors.light.gray.12`. The names of component-specific tokens can start with the component or its group,<sup>6</sup> such as `action.button`. Then the first word tells you which tier you are in.

### In practice

* **Ask who the name is for.** A pattern for developers can follow the order they build in: which component, which version, when, where and then what changes.
* **Make the template first, then try examples.** Fill it in for something simple and something complicated. If you can't tell where a word belongs, the template needs another look.
* **Leave room to grow.** The pattern should work with ten names or a thousand, and adding a new one shouldn't change the ones you have.

***

### Related terms and mentions

[Component](../component.md) · [Component anatomy](../design-systems/component-anatomy.md) · [Component-specific token](component-specific-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming convention](naming-convention.md) · [Option token](option-token.md) · [Syntax](syntax.md) · [Token flattening](token-flattening.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Design tokens](./)

### Further reading

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "As evidenced in reviewing tokens across my projects and other public collections, there’s no prevailing token level order." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
2. "come up with their own token naming template" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "Even simple design tokens exhibit naming patterns via levels." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
4. "having the same token name format for every part of our token structure adds to our confusion." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
5. "Primitive options can start with the property." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
6. "Components can have names that start with the name of the component or group of components." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
