---
term: Naming convention
slug: naming-convention
aliases:
  - naming conventions
  - naming rules
keywords:
  - naming conventions
  - naming rules
tags:
  - design-token
level: foundational
depth: core
summary: "A naming convention is the full set of rules a team uses to create names: which words to use, what order they go in, and how they are written."
related:
  - controlled-vocabulary
  - naming-pattern
  - syntax
  - token-name
  - design-token
child_of: token-name
status: voice-passed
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

# Naming convention

## Definition

A naming convention is the full set of rules a team uses to create names: which words to use, what order they go in, and how they are written.

Each of those three has a page of its own. The [controlled vocabulary](controlled-vocabulary.md) defines which words to use and what they mean. The [naming pattern](naming-pattern.md) defines what goes where. The [syntax](syntax.md) defines how it's formatted. A complete name, such as a [token name](token-name.md), needs all three.

### Why it matters in design systems

Everything in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, has a name. That includes each [design token](../design-token.md), which is a design decision written down, each [component](../component.md), such as a button, and each [property](../design-systems/component-property.md), a setting you can change on a component. Designers, developers and AI tools all find and use those parts by name. A naming convention is the set of rules that decides which words go into those names, in what order, and how they are written.

Without a naming convention, everyone names things in their own way. One person calls a colour `button-background-hover`, another calls it `hoverBtnBg`, and a third makes a new one because they found neither. All three mean the same thing, and the design system now has three names to look after.

With a naming convention, a name can be worked out. People who know the rules can guess a name they have never seen, read one that somebody else wrote, and add a new one that fits. Tools can use the names too, because a tool can only follow a rule that is the same every time.

### How teams do it

Both of these published design systems write down their rules for names. They cover the same three things in different ways.

| Design system | The words | The order | How it is written |
| --- | --- | --- | --- |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | A short list for colour, such as `default`, `muted` and `emphasis`<sup>1</sup> | In names for components, the component comes before the property, and the state comes last, as in `control-danger-borderColor-rest`<sup>2</sup> | One character between the parts, which is a dash in CSS and a dot in JavaScript<sup>3</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-authoring) | Words such as `default`, `subtle` and `strong`, in [its guide to reading tokens](https://design.gitlab.com/product-foundations/design-tokens-reading)<sup>4</sup> | Ten possible parts, from the group to the state<sup>5</sup> | Periods in the design token's name, such as `text.color.heading` |

### Future friendly approach to naming conventions

**Keep the three sets of rules apart, so you can tell which one is broken.** This token comes from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

Here it is with one thing changed each time.

| The name | What went wrong | Which rule to look at |
| --- | --- | --- |
| `action.button.neutral.primary.hover.root.background-color` | `primary` is not one of our words for how much something stands out | [Controlled vocabulary](controlled-vocabulary.md) |
| `action.button.hover.neutral.strong.root.background-color` | The words are right, and `hover` is in the wrong place | [Naming pattern](naming-pattern.md) |
| `action.button.neutral.strong.hover.root.backgroundColor` | The words and the order are right, and the last part is written another way | [Syntax](syntax.md) |

To write your own naming convention, try this.

* **Start from the names you already have.** Collect them first. You will see which of the three rules your team already agrees on, and which one causes the trouble.
* **Decide the three things one at a time.** Talking about words, order and formatting all at once is tiring, and it is easy to disagree about two different things without noticing.
* **Write it down where people and agents can both read it.** An agent is AI software that does tasks for you. Put the reasons in an [architecture decision record](../architecture-decision-record.md), a log of why you decided something.

***

## References

**Parent:** [Token name](token-name.md)

### Related terms and mentions

<details>

<summary>To find out which rule is broken: is it the word, the order or the way it is written? (4)</summary>

* [Casing](casing.md): how capital and small letters are used. Look here when the same kind of thing is called `Label` in one place and `label` in another
* [Controlled vocabulary](controlled-vocabulary.md): which words to use and what each one means. Look here when a name has a word that nobody else uses
* [Naming pattern](naming-pattern.md): which part of a name goes where. Look here when the words are right and one of them is in the wrong place
* [Syntax](syntax.md): how a name is written. Look here when the words and the order are right, and one part has a hyphen where your other names have a period

</details>

<details>

<summary>To write the rules down: what do they have to cover? (5)</summary>

* [Architecture decision record](../architecture-decision-record.md): a note of a decision and its reasons. It tells the next person why a word or an order was chosen, before they change it
* [Component](../component.md): a part you reuse, such as a button. Its name can appear inside the names of its tokens, so the rules have to fit both
* [Component property](../design-systems/component-property.md): a setting on a component, such as its size. When it has the same name in the design file and the code, nobody has to translate
* [Design system](../design-system.md): tokens, components and settings are all found by name, so rules that cover only tokens leave out the rest
* [Design token](../design-token.md): a design decision with a name. With shared rules, people can guess the name of a token, and are less likely to make the same token twice

</details>

<details>

<summary>Backlinks: 13 pages that link to Naming convention</summary>

**Design tokens (8):** [Casing](casing.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Token name](token-name.md)

**Design systems (5):** [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Design system](../design-system.md) · [Interaction state](../design-systems/interaction-state.md)

</details>

### Further learning

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "The secondary color variant for a given token." and "The opposite of "muted", emphasis is a stronger color variant." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "use the - dash character for CSS variables and . dot character for JavaScript" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
4. "Example ordinal scale are default, subtle, strong and sm, md, lg." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
5. "The full naming pattern includes: [group].[component].[variant/category].[element].[position].[relationship].[property].[type].[scale].[state]" - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
