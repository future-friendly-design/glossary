---
term: Controlled vocabulary
slug: controlled-vocabulary
aliases:
  - controlled vocabularies
  - semantic naming
  - terminology standards
keywords:
  - controlled vocabularies
  - semantic naming
  - terminology standards
tags:
  - design-token
level: foundational
depth: deep
summary: "A controlled vocabulary defines the semantic rules and vocabulary choices that ensure names are meaningful, consistent, and aligned with design intent across the system."
related:
  - naming-convention
  - naming-pattern
  - syntax
  - emphasis
  - hierarchy
child_of: naming-convention
contrasts_with:
  - naming-pattern
  - syntax
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Naming Tokens in Design Systems (Nathan Curtis)"
    url: https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676
    type: authority
license: CC-BY-4.0
---

# Controlled vocabulary

## Definition

A controlled vocabulary defines the semantic rules and vocabulary choices that ensure names are meaningful, consistent, and aligned with design intent across the system.

Semantic means to do with meaning. So a controlled vocabulary is about the words: which ones to use, what each one means, and which ones to avoid. It is one of the three sets of rules in a [naming convention](naming-convention.md). The other two are the [naming pattern](naming-pattern.md), which defines what goes where, and the [syntax](syntax.md), which defines how it's formatted.

### Why it matters in design systems

Everything in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, has a name. That includes each [design token](../design-token.md), which is a design decision written down, and each [component](../component.md), such as a button. The names are made of words, and people read those words to find what they need. A controlled vocabulary is the list of words a team has agreed to use in its names, with what each word means.

Take the word `primary`. It could be the main [brand](brand.md) colour. It could be the button for the most important action, which is a matter of [hierarchy](hierarchy.md), the order of importance on a page. It could be how much something stands out from what is around it. Without a controlled vocabulary, all three can be true in one design system. A designer picks `primary` because they want the brand colour, and a developer builds the most important button. Both of them followed the name, and the result still doesn't match.

With a controlled vocabulary, the team can pick one meaning for `primary` and find other words for the other two. Then designers, developers and AI tools all read the word the same way, and new names made by different people still fit together.

If the words don't match the way people think, they can't find what they need. That is a naming problem, even when it looks like people are ignoring the design system.

### How teams do it

There is no single right set of words. These published design systems use different words for the same two ideas.

| Design system | When nobody is touching a button | Words for how much something stands out |
| --- | --- | --- |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | `rest`<sup>1</sup> | `muted`, `emphasis`<sup>2</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-reading) | `default`<sup>3</sup> | `subtle`, `strong`<sup>4</sup> |
| [Atlassian](https://atlassian.design/foundations/color) | No word. The name stops before the state<sup>5</sup> | From `subtlest` to `boldest`<sup>6</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/tokens/), by IBM | No word. `button-primary` becomes `button-primary-hover` when a pointer is over it<sup>7</sup> | `subtle` and `strong`, for borders.<sup>8</sup> Its buttons are ranked `primary`, `secondary` and `tertiary` |

### Common mistake

Using one word for several ideas. You can have a button called `button-primary`, in its default state, at the default size. Another one is in the primary state. The words keep repeating across different properties, and it ends up very confusing. `default` is the usual culprit, because you end up with defaults of defaults.

### Future friendly approach to controlled vocabularies

**Give each word one job.** Look a word up, and you get one answer, wherever it is used. This token comes from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

| Word in the name | What the controlled vocabulary says |
| --- | --- |
| `strong` | How much the button stands out, which is called [emphasis](emphasis.md). The main words are `strong`, `standard` and `subtle`, and never `primary` |
| `hover` | A pointer is over the button, which is an [interaction state](../design-systems/interaction-state.md). When nobody is touching it, the word is `rest`. It isn't `default`, because some components start out in another state, such as inactive |
| `root` | The outer part of the component. Other components, such as the switch, use the same word for theirs |
| `background-color` | The name CSS uses for this property. CSS is the language that styles web pages |

Now change one word: `action.button.neutral.primary.hover.root.background-color`. The parts are still in the right order, and the name is still written the right way. Only the vocabulary is broken.

Your words can be different from these. To find yours, try this.

* **Collect the words you already use.** Write down every name for the same idea, including the ones that are only spelled differently, such as `hover` and `hovered`. That shows you where the names have drifted apart.
* **Test the short words.** Does everyone who touches the system know what `bg` means? Ask a developer, a product designer, someone making slides and an AI agent, which is software that does tasks for you. If one of them doesn't know, try the full word, `background`.
* **Let the code break a tie.** If two words are equally good, the one that is closer to the code is one less thing to translate.
* **Write down what each word means.** Keep the word, its meaning and the words to avoid in one list that people and agents can both read. Put the reasons in an [architecture decision record](../architecture-decision-record.md), a log of why you decided something.

***

## References

**Parent:** [Naming convention](naming-convention.md)

### Related terms and mentions

<details>

<summary>To check a word before you use it: what else could it mean? (5)</summary>

* [Brand](brand.md): one kind of theme. A team that already calls its main colour `primary` can keep it, if the word means nothing else in its names
* [Decision token](decision-token.md): some teams call it a semantic token, and then "semantic" is the name of a tier. In a controlled vocabulary, "semantic" means "to do with meaning", for any name
* [Emphasis](emphasis.md): how much something stands out. Teams use different words for its levels, such as `strong` or `boldest`, so write down which ones are yours
* [Hierarchy](hierarchy.md): the order of importance on a page. `primary` can mean this, the main brand colour, or the strongest look
* [Interaction state](../design-systems/interaction-state.md): a temporary change, such as when a pointer is over a button. The word for "nobody is touching it" is `rest` in some systems and `default` in others

</details>

<details>

<summary>To keep the words apart from the other rules: what is not about words? (2)</summary>

* [Naming pattern](naming-pattern.md): the order of the parts. A name can have the right words in the wrong order, and then the vocabulary is not the problem
* [Syntax](syntax.md): how a name is written. `hover` and `Hover` are the same word, written in two ways

</details>

<details>

<summary>To agree on the words: why write them down? (5)</summary>

* [Architecture decision record](../architecture-decision-record.md): a note of a decision and its reasons. The list says what a word means, and this says why the other words were left out
* [Component](../component.md): a part you reuse, such as a button. A button called `primary`, in a primary state, repeats one word for two ideas
* [CSS](../../programming-terms/css.md): the code that styles web pages. If two words are equally good, the word that CSS uses saves web developers from translating
* [Design system](../design-system.md): many people add names to it, so each word needs one meaning in a list that people and AI tools can read
* [Design token](../design-token.md): a design decision with a name. An unclear word in the name, such as `bg`, can stop somebody from finding the token

</details>

<details>

<summary>Backlinks: 11 pages that link to Controlled vocabulary</summary>

**Design tokens (7):** [Decision token](decision-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Naming convention](naming-convention.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Token name](token-name.md)

**Design systems (4):** [Architecture decision record](../architecture-decision-record.md) · [Component](../component.md) · [Design system](../design-system.md) · [Interaction state](../design-systems/interaction-state.md)

</details>

### Further learning

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)

## Cited sources

1. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "The secondary color variant for a given token." and "The opposite of "muted", emphasis is a stronger color variant." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "Examples include default, hover, and checked." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
4. "Example ordinal scale are default, subtle, strong and sm, md, lg." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
5. "Not every token has a modifier. For example, color.text is our default body text color." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
6. "Emphasis can range from subtlest to boldest." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
7. "$button-primary", "$button-primary-hover", "$button-secondary" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
8. "$border-subtle-01", "$border-strong-01" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
