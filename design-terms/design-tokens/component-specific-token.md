---
term: Component-specific token
slug: component-specific-token
aliases: [component token]
keywords:
  - component token
tags: [design-token]
level: intermediate
depth: deep
summary: "When it comes to describing token structure (also known as token architecture), component-specific tokens are the last tier, the tokens that tell the system where and when to use your decision tokens."
related: [token-structure, option-token, decision-token, alias-token, design-token, component, breaking-change, theme]
child_of: token-structure
status: voice-passed
updated: 2026-12-26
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

They come after [option tokens](option-token.md) and [decision tokens](decision-token.md) in a [token structure](token-structure.md), which is how the design decisions in a [design system](../design-system.md) are organized and named. This tier is optional.

A [design token](../design-token.md) expresses a design decision in a common language that can be shared across disciplines, tools and technologies. A design system is a set of related systems that manage the design decisions shared across teams, tools and technologies. A [component](../component.md) is a reusable part of an interface, such as a button or a card. Component-specific tokens usually get their [values](token-value.md) from the tiers above, by [referencing](alias-token.md) them.

### Why it matters in design systems

A button looks simple, but it has a background, a text colour, padding (the space inside its edges) and corners, and several of these change when someone hovers over it with a mouse. In code, each of those has to be written down somewhere. A component-specific token is a name for one of those places. For example, `button-background-hover` could be the token for a button's background while a pointer is over it. (This name is made up.) A component-specific token is a [design token](../design-token.md), a design decision written down with a name, that is usually made for one part of a [component](../component.md), a reusable piece such as a button.

Without component-specific tokens, a [design system](../design-system.md), the set of related systems that manage a team's design decisions, can say which colours the team has chosen, but not which one goes on which part of the button. Each developer has to work that out. If a designer later wants to change the background of buttons and nothing else, someone has to find every place in the code that sets it. With component-specific tokens, the answer is already written down, so everyone builds the same button, and a team can change one component without changing the others.

They also take work. Every one is another token to write and look after, so a team can decide to have only a few, or none at all.

### How teams do it

These published design systems have tokens for single components. They use them for different amounts of the work.

| Design system | Its name for them | An example | How it uses them |
| --- | --- | --- | --- |
| [Spectrum](https://spectrum.adobe.com/page/design-tokens/), by Adobe | component-specific | `tooltip-maximum-width`<sup>1</sup> | Only a few. It prefers tokens that can be reused<sup>2</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens/) | contextual | `avatar.fallback.background.purple`<sup>3</sup> | For components, and also for patterns and experiments<sup>4</sup> |
| [Anvil](https://anvil.servicetitan.com/blog/posts/2026-04-13-introducing-tier-3-tokens.md), by ServiceTitan | component, or tier 3 | `--a2-button-primary-background-color`<sup>5</sup> | So a team can change one component and nothing else<sup>6</sup> |
| [Material Web](https://github.com/material-components/material-web/blob/main/docs/theming/README.md), by Google | component | `--md-filled-button-container-shape`<sup>7</sup> | Each one can take its value from another token, or hold a value typed straight in<sup>8</sup> |

### Common mistake

Starting with them, or assuming every system needs them. This tier does add a lot of tokens that you have to write and maintain. Not every system needs them, and neither does every component or every property. If you are not going into automation, such as a pipeline that moves changes from the design file to the code on its own, you can probably get away with just the top and the middle tiers. Don't start with component-specific tokens.

A good signal that you do want some is when your team keeps asking where to use one decision instead of another.

### Future friendly approach to component-specific tokens

**Add them last, and only where they save work.** Once you build components styled with tokens from the decisions you've made, you can create component-specific tokens to be shared with engineers in code.<sup>9</sup> They are written for developers, and for machines such as build tools and AI models, so each one says exactly where a decision goes. They can also help designers stay consistent.

People say you don't need component-specific tokens. Technically you don't, but you have to write code for each of those specific properties anyway. With a component-specific token, what you write there is a [token name](token-name.md).

The big benefit is that the name does not change. The name tells the system which component, [interaction state](../design-systems/interaction-state.md) and attribute, without describing the value of the decision, so once the component is built the name should never have to change.<sup>10</sup> A [brand](brand.md) or another [theme](../theme.md) can change what happens above it. The developer doesn't have to go in, remove a token and replace it with another one. Removing and replacing is a [breaking change](../breaking-change.md), an update to a design system that requires an engineer to change the code by hand. A theme defines the styling decisions for a specific context, such as a brand, platform or user preference.

[Token structure](token-structure.md) compares the three tiers to painting a room. In that story, component-specific tokens are the heart drawn on the wall and on the paint can, so the people doing the painting know exactly what goes where.

These come from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

It references `{mode-color.neutral.on-theme.solid-standard-styling.container}`, a decision token. The curly brackets mean "take the value of the token with this name". Read the name from left to right. `action` is the group of components that make something happen. `button` is the component. `neutral` and `strong` are the [variation](../design-systems/variation.md). `neutral` is the grey family of colours, and `strong` is its [emphasis](emphasis.md), how much it stands out. `hover` is the state, when a pointer is over it. `root` is the outer part of the button, and `background-color` is the property being set.

A second one is about space. `action.button.sm.root.padding-inline` references `{dimension.space.dynamic.sm}`. It sets the space before and after the content of a small (`sm`) button, which is left and right whether the text reads left to right or right to left.

A component-specific token doesn't have to belong to only one component. If you decide every form input has the same corner radius, whether it is a select menu or a number field, and big or really small, one token for that radius can serve all of them. That is totally okay.

To try this in your own system, start here.

* **Look for variation before you add any.** Pick one component, such as a button, and look across the top navigation of your website. How many differences do you see? If the answer is none, you probably don't need a component-specific token. If you see a lot of variation, component-specific tokens can act as a playbook, for example by setting how round an outlined button always is.
* **Use them for what repeats or changes.** As a quick rule, they help with things that are repeated a lot, like cards, where you want fewer inconsistencies, and anywhere the styling changes between brands, products, platforms or tools.
* **Agree on the names with your developers.** Start the name with the component group and component, then follow one [naming pattern](naming-pattern.md). Ask your developers what they would like to have, and begin with the few pieces that are important now.

***

## References

**Parent:** [Token structure](token-structure.md)

**Also called:**

* Component token: the shorter name in [an article on martinfowler.com](https://martinfowler.com/articles/design-token-based-ui-architecture.html#ComponentTokensDefiningWhereStylesAreApplied). The article warns that this "component" is not always what a developer calls a component
* Contextual token: the name in [GitLab](https://design.gitlab.com/product-foundations/design-tokens/), whose tokens of this kind are also for patterns and experiments

### Related terms and mentions

<details>

<summary>To decide if you need them: is the work worth it? (4)</summary>

* [Component](../component.md): a part you reuse, such as a button. One token can serve several components, such as one corner radius for every form input
* [Decision token](decision-token.md): named for how a value is meant to be used. If your team keeps asking which one goes where, that is a sign that component-specific tokens can help
* [Design system](../design-system.md): every token in this tier is one more to write and look after, so not every system needs them
* [Variation](../design-systems/variation.md): an alternate setup of a component, such as a delete button. If your buttons hardly differ, you probably do not need these tokens

</details>

<details>

<summary>To write one: what does the name have to say? (5)</summary>

* [Design token](../design-token.md): a design decision with a name. This kind is written for developers and tools, so its name can be longer than one that designers pick from a list
* [Emphasis](emphasis.md): how much something stands out. The word for it, such as `strong`, can be one part of the token's name
* [Interaction state](../design-systems/interaction-state.md): a temporary change, such as when a pointer is over a button. A button can need a token for each state, so the number of tokens grows quickly
* [Naming pattern](naming-pattern.md): the order of the parts in a name. Agree on one with your developers, because they are the people who will use these names most
* [Token name](token-name.md): how people and code ask for a token. This one can say the component, the part and the state, and leave the colour out so that the name can stay

</details>

<details>

<summary>To change the look later: what stays the same for the developer? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token. A component-specific token usually does that, so a new decision can reach the button through it
* [Brand](brand.md): one kind of theme. If the styling of a component changes between brands, these tokens can help there
* [Breaking change](../breaking-change.md): an update that makes an engineer change the code by hand. Putting a different token on a button can be one, and changing what the button's token references usually is not
* [Option token](option-token.md): a value you can choose from. A component that uses one directly skips the decision, so nobody can see why the value was chosen
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. A theme can change the value of the decision token behind this one, and the name in the component's code stays the same
* [Token value](token-value.md): the answer a token holds. Here it is usually a reference, and a colour code typed in would not change with the theme

</details>

<details>

<summary>Backlinks: 17 pages that link to Component-specific token</summary>

**Design tokens (10):** [Alias token](alias-token.md) · [Brand](brand.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design token](../design-token.md) · [Naming pattern](naming-pattern.md) · [Option token](option-token.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [White-label](white-label.md)

**Design systems (7):** [Breaking change](../breaking-change.md) · [Component](../component.md) · [Design system](../design-system.md) · [Interaction state](../design-systems/interaction-state.md) · [Scoping](../design-systems/scoping.md) · [Theme](../theme.md) · [Variation](../design-systems/variation.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10 (Design Tokens Community Group)](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "Examples: tooltip-maximum-width divider-thickness-small" - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
2. "Spectrum prioritizes reusable semantic decisions whenever possible, which reduces the need for component-specific tokens." - Design tokens, Adobe Spectrum [https://spectrum.adobe.com/page/design-tokens/](https://spectrum.adobe.com/page/design-tokens/)
3. "the contextual design token avatar.fallback.background.purple references the constant design token color.purple.50" - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
4. "These design tokens are useful for capturing specific design intent for components, patterns, and experiments." - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
5. "Change `--a2-button-primary-background-color` and only Button is affected." - Introducing Tier 3 Design Tokens, Anvil (ServiceTitan) [https://anvil.servicetitan.com/blog/posts/2026-04-13-introducing-tier-3-tokens.md](https://anvil.servicetitan.com/blog/posts/2026-04-13-introducing-tier-3-tokens.md)
6. "target a single component without affecting anything else" - Introducing Tier 3 Design Tokens, Anvil (ServiceTitan) [https://anvil.servicetitan.com/blog/posts/2026-04-13-introducing-tier-3-tokens.md](https://anvil.servicetitan.com/blog/posts/2026-04-13-introducing-tier-3-tokens.md)
7. "--md-filled-button-container-shape: 0px;" - Theming, Material Web (Google) [https://github.com/material-components/material-web/blob/main/docs/theming/README.md](https://github.com/material-components/material-web/blob/main/docs/theming/README.md)
8. "They can be system tokens or concrete values." - Theming, Material Web (Google) [https://github.com/material-components/material-web/blob/main/docs/theming/README.md](https://github.com/material-components/material-web/blob/main/docs/theming/README.md)
9. "Once I build components styled with tokens from the decisions I've made, I can create component specific tokens to be shared with engineers in code." - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
10. "writing a token name that tells the system which component, interaction state, and attribute without describing the value of the decision means once the component is built, the token name should never have to change" - A new approach to naming design tokens, Sam Gordashko [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
