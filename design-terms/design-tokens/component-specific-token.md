---
term: Component-specific token
slug: component-specific-token
aliases: [component token]
tags: [design-token]
level: intermediate
depth: deep
summary: "When it comes to describing token structure (also known as token architecture), component-specific tokens are the last tier, the tokens that tell the system where and when to use your decision tokens."
related: [token-structure, option-token, decision-token, alias-token, design-token, component, breaking-change, theme]
child_of: token-structure
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors: [sam-gordashko]
further_reading:
  - title: Design Tokens Format Module 2025.10 (Design Tokens Community Group)
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
  - title: A new approach to naming design tokens (Sam Gordashko)
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Component-specific token

## Definition

When it comes to describing token structure (also known as token architecture), component-specific tokens are the last tier, the tokens that tell the system where and when to use your decision tokens.

They come after [option tokens](option-token.md) and [decision tokens](decision-token.md) in a [token structure](token-structure.md), which is how the design decisions in a [design system](../design-system.md) are organized and named. You create them once components are built, to be shared with engineers in code.

A [design token](../design-token.md) expresses a design decision in a common language that can be shared across disciplines, tools and technologies. A design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. A [component](../component.md) is a reusable part of an interface, such as a button or a card. This tier is optional. Its tokens get their [values](token-value.md) from the tiers above, because they [reference](alias-token.md) them.

### Why it matters in design systems

A button looks simple, but it has a background, a text colour, padding (the space inside its edges) and corners, and several of these change when someone hovers over it with a mouse. In code, each of those has to be written down somewhere. People say you don't need component-specific tokens. Technically you don't, but you have to write code for each of those specific properties anyway. With a component-specific token, what you write there is a [token name](token-name.md).

Once you build components styled with tokens from the decisions you've made, you can create component-specific tokens to be shared with engineers in code.<sup>1</sup> They are written for developers, and for machines such as build tools and AI models, so each one says exactly where a decision goes. They can also help designers stay consistent.

The big benefit is that the name does not change. The name tells the system which component, [interaction state](../design-systems/interaction-state.md) and attribute, without describing the value of the decision, so once the component is built the name should never have to change.<sup>2</sup> A [brand](brand.md) or another [theme](../theme.md) can change what happens above it. The developer doesn't have to go in, remove a token and replace it with another one. Removing and replacing is a [breaking change](../breaking-change.md), an update to design tokens that requires an engineer to change the code by hand. A theme defines the styling decisions for a specific context, such as a brand, platform or user preference.

[Token structure](token-structure.md) compares the three tiers to painting a room. In that story, component-specific tokens are the heart drawn on the wall and on the paint can, so the people doing the painting know exactly what goes where.

### Examples

These come from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

It references `{mode-color.neutral.on-theme.solid-standard-styling.container}`, a decision token. The curly brackets mean "take the value of the token with this name". Read the name from left to right. `action` is the group of components that make something happen. `button` is the component. `neutral` is the grey colour family. `strong` is how much it stands out. `hover` is the state, when a pointer is over it. `root` is the outer part of the button, and `background-color` is the property being set.

A second one is about space. `action.button.sm.root.padding-inline` references `{dimension.space.dynamic.sm}`. It sets the space before and after the content of a small (`sm`) button, which is left and right whether the text reads left to right or right to left.

A component-specific token doesn't have to belong to only one component. If you decide every form input has the same corner radius, whether it is a select menu or a number field, and big or really small, one token for that radius can serve all of them. That is totally okay.

### Also called

You may also see component token.<sup>3</sup> Adobe's design system, [Spectrum](https://spectrum.adobe.com/page/design-tokens/), says component-specific tokens.<sup>4</sup>

"Component" can also be confusing here. In the context of design tokens, it does not always mean what a developer means by a component.<sup>5</sup>

### Common mistake

Starting with them, or assuming every system needs them. This tier does add a lot of tokens that you have to write and maintain. Not every system needs them, and neither does every component or every property. If you are not going into automation, such as a pipeline that moves changes from the design file to the code on its own, you can probably get away with just the top and the middle tiers. Don't start with component-specific tokens.

A good signal that you do want some is when your team keeps asking where to use one decision instead of another.

### In practice

* **Look for variation before you add any.** Pick one component, such as a button, and look across the top navigation of your website. How many differences do you see? If the answer is none, you probably don't need a component-specific token. If you see a lot of variation, component-specific tokens can act as a playbook, for example by setting how round an outlined button always is.
* **Use them for what repeats or changes.** As a quick rule, they help with things that are repeated a lot, like cards, where you want fewer inconsistencies, and anywhere the styling changes between brands, products, platforms or tools.
* **Agree on the names with your developers.** Start the name with the component group and component, then follow one pattern. Ask your developers what they would like to have, and begin with the few pieces that are important now.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Breaking change](../breaking-change.md) · [Component](../component.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming pattern](naming-pattern.md) · [Option token](option-token.md) · [Scoping](../design-systems/scoping.md) · [Theme](../theme.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token value](token-value.md) · [White-label](white-label.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Once I build components styled with tokens from the decisions I've made, I can create component specific tokens to be shared with engineers in code." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "writing a token name that tells the system which component, interaction state, and attribute without describing the value of the decision means once the component is built, the token name should never have to change" - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "Component tokens (or component-specific tokens) map the decision tokens to specific parts of the UI." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#ComponentTokensDefiningWhereStylesAreApplied](https://martinfowler.com/articles/design-token-based-ui-architecture.html#ComponentTokensDefiningWhereStylesAreApplied)
4. "Component-specific tokens represent design decisions that apply to a specific component or implementation." - Design tokens, Spectrum, Adobe [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
5. "The term component in the context of design tokens does not always map to the technical term component." - Design Token-Based UI Architecture, martinfowler.com [https://martinfowler.com/articles/design-token-based-ui-architecture.html#ComponentTokensDefiningWhereStylesAreApplied](https://martinfowler.com/articles/design-token-based-ui-architecture.html#ComponentTokensDefiningWhereStylesAreApplied)
