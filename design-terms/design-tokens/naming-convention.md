---
term: Naming convention
slug: naming-convention
aliases:
  - naming conventions
  - naming rules
  - semantic naming
  - terminology standards
tags:
  - design-token
level: foundational
depth: deep
summary: "Naming convention defines the semantic rules and vocabulary choices that ensure names are meaningful, consistent, and aligned with design intent across the system."
related:
  - naming-pattern
  - syntax
  - token-name
  - design-token
child_of: token-name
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
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Naming convention

## Definition

Naming convention defines the semantic rules and vocabulary choices that ensure names are meaningful, consistent, and aligned with design intent across the system.

Semantic means to do with meaning. So a naming convention is about the words: which ones to use, what they mean and which ones to avoid. It works with two other sets of rules to make a complete name, such as a [token name](token-name.md). The [naming pattern](naming-pattern.md) defines what goes where, and the [syntax](syntax.md) defines how it's formatted. Some teams use "naming convention" for all three together.

### Why it matters in design systems

Everything in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, has a name. That includes each [design token](../design-token.md), which is a design decision written down, each [component](../component.md), such as a button, and each [property](../design-systems/component-property.md), a setting you can change on a component. Designers, developers and AI tools all find and use those parts by name. A naming convention is the list of words a team has agreed to use in those names, and what each word means.

Take the word `primary`. It could be the main [brand](brand.md) colour. It could be the button for the most important action, which is a matter of [hierarchy](hierarchy.md), the order of importance on a page. It could be how much something stands out from what is around it. Without a naming convention, all three can be true in one design system. A designer picks `primary` because they want the brand colour, and a developer builds the most important button. Both of them followed the name, and the result still doesn't match.

With a naming convention, the team can pick one meaning for `primary` and find other words for the other two. Then everyone reads a name the same way, people can find what they need, and new names made by different people still fit together.

If the words don't match the way people think, they can't find what they need. That is a naming problem, even when it looks like people are ignoring the design system.

### How teams do it

There is no single right set of words. These published design systems have naming conventions with different words for the same two ideas.

| Design system | When nobody is touching a button | Words for how much something stands out |
| --- | --- | --- |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | `rest`<sup>1</sup> | `muted`, `emphasis`<sup>2</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-reading) | `default`<sup>3</sup> | `subtle`, `strong`<sup>4</sup> |
| [Atlassian](https://atlassian.design/foundations/color) | No word. The name stops before the state<sup>5</sup> | From `subtlest` to `boldest`<sup>6</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/tokens/), by IBM | No word. `button-primary` becomes `button-primary-hover` when a pointer is over it<sup>7</sup> | `subtle` and `strong`, for borders<sup>8</sup>. Its buttons are ranked `primary`, `secondary` and `tertiary` |

### Also called

Teams also say naming rules, terminology standards or semantic naming. Nathan Curtis writes about a team forming a controlled vocabulary,<sup>9</sup> which is the list of agreed words. You may also hear taxonomy, a fancy word for all the guidelines, patterns and decisions a team makes about names.

Many people use "naming convention" for everything about a name. [Primer](https://primer.style/product/primitives/token-names/) uses it for the whole system behind its token names.<sup>10</sup> In programming, it can mean how the letters are written. MDN, a reference for web developers, says that kebab casing (words joined by hyphens) is often used as a naming convention for variables, the named values in code.<sup>11</sup> In this glossary, that part is [casing](casing.md), and it belongs to syntax. When a conversation about names goes in circles, ask whether you are talking about the words, the order or the formatting.

### Common mistake

Using one word for several ideas. You can have a button called `button-primary`, in its default state, at the default size. Another one is in the primary state. The words keep repeating across different properties, and it ends up very confusing. `default` is the usual culprit, because you end up with defaults of defaults.

### Future friendly approach to naming conventions

**Give each word one job.** Look a word up, and you get one answer, wherever it is used. This token comes from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

| Word in the name | What the naming convention says |
| --- | --- |
| `strong` | How much the button stands out, which is called [emphasis](emphasis.md). The words are `strong`, `standard` and `subtle`, and never `primary` |
| `hover` | A pointer is over the button, which is an [interaction state](../design-systems/interaction-state.md). When nobody is touching it, the word is `rest`. It isn't `default`, because some components start out in another state, such as inactive |
| `root` | The outer part of the component. Other components, such as the switch, use the same word for theirs |
| `background-color` | The name CSS uses for this property. CSS is the language that styles web pages |

Now change one word: `action.button.neutral.primary.hover.root.background-color`. The parts are still in the right order, and the name is still written the right way. Only the naming convention is broken.

Your words can be different from these. To find yours, try this.

* **Collect the words you already use.** Write down every name for the same idea, including the ones that are only spelled differently, such as `hover` and `hovered`. That shows you where the names have drifted apart.
* **Test the short words.** Does everyone who touches the system know what `bg` means? Ask a developer, a product designer, someone making slides and an AI agent, which is software that does tasks for you. If one of them doesn't know, try the full word, `background`.
* **Let the code break a tie.** If two words are equally good, the one that is closer to the code is one less thing to translate.
* **Write down what each word means.** Keep the word, its meaning and the words to avoid in one list that people and agents can both read. Put the reasons in an [architecture decision record](../architecture-decision-record.md), a log of why you decided something.

***

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Brand](brand.md) · [Casing](casing.md) · [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Token name](token-name.md) · [Design tokens](./)

### Further reading

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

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
10. "This naming convention is broken down into three categories: base, component/pattern, functional." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
11. "Kebab casing is often used as a variable naming convention." - Kebab case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case](https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case)
