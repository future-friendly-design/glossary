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
version_added: 0.1
updated: 2026-12-25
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

### Also called

Teams also say semantic naming, terminology standards, or just "our words". Semantic naming is about the words in any name. It is different from semantic tokens, another name for [decision tokens](decision-token.md), which are one tier of tokens. Design systems writer Nathan Curtis writes about a team forming a controlled vocabulary.<sup>9</sup> The term comes from libraries and data work, where a standard describes it as a list of terms written out one by one<sup>10</sup> and asks for each one to have a clear definition.<sup>11</sup>

You may also hear **taxonomy**. Many people, us included, use it for all the guidelines, patterns and decisions a team makes about names, which makes it another word for a naming convention. In that same standard it is narrower, a controlled vocabulary arranged as a hierarchy,<sup>12</sup> with wider terms above narrower ones. `action` above `button` is a small example.

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Brand](brand.md) · [Component](../component.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming convention](naming-convention.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Design tokens](./)

### Further reading

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)

### Sources

1. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "The secondary color variant for a given token." and "The opposite of "muted", emphasis is a stronger color variant." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "Examples include default, hover, and checked." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
4. "Example ordinal scale are default, subtle, strong and sm, md, lg." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
5. "Not every token has a modifier. For example, color.text is our default body text color." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
6. "Emphasis can range from subtlest to boldest." - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
7. "$button-primary", "$button-primary-hover", "$button-secondary" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
8. "$border-subtle-01", "$border-strong-01" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
9. "These equivalent terms are provided for inspiration as your team forms a controlled vocabulary." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
10. "A list of terms that have been enumerated explicitly." - ANSI/NISO Z39.19-2005, controlled vocabulary [https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf](https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf)
11. "All terms in a controlled vocabulary must have an unambiguous, non-redundant definition." - ANSI/NISO Z39.19-2005, controlled vocabulary (the standard's note calls this a design goal) [https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf](https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf)
12. "A collection of controlled vocabulary terms organized into a hierarchical structure." - ANSI/NISO Z39.19-2005, taxonomy [https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf](https://groups.niso.org/higherlogic/ws/public/download/6484/Guidelines%20for%20the%20Construction,%20Format,%20and%20Management%20of%20Monolingual%20Controlled%20Vocabularies.pdf)
