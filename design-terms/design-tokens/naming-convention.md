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

Semantic means to do with meaning. So a naming convention is about the words: which ones to use, what they mean and which ones to avoid. It works with two other sets of rules to make a complete name, such as a [token name](token-name.md). The [naming pattern](naming-pattern.md) defines what goes where, and the [syntax](syntax.md) defines how it's formatted.

### Why it matters in design systems

A name in a [design system](../design-system.md), the set of related systems that manage a team's design decisions, is a few words put together, and each word brings its meaning with it. If the words don't match the way people think, they can't find what they need. That is a naming problem, even when it looks like people are ignoring the system.

Take the word `primary`. It could be the main [brand](brand.md) colour. It could be the button for the most important action, which is a matter of [hierarchy](hierarchy.md). It could be how much something stands out. All three can be true in one system, and then nobody can tell which one a name is talking about.

A naming convention gives each word one job. Then a designer, a developer and an agent (software that does tasks for you) can all look up a word and get the same answer. This is true for every name in the system, from a [design token](../design-token.md), which writes down a design decision, to a [component](../component.md), a reusable piece of the interface, and its [properties](../design-systems/component-property.md).

### Example

This token comes from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

These are some of the choices about words behind it.

| Word in the name | What the convention says |
| --- | --- |
| `strong` | The [emphasis](emphasis.md), or how much the button stands out. The words are `strong`, `standard` and `subtle`, and never `primary` |
| `hover` | A pointer is over the button. When nobody is touching it, the word is `rest`. It isn't `default`, because some components start out in another [state](../design-systems/interaction-state.md), such as inactive |
| `root` | The outer part of the component. Other components, such as the switch, use the same word for theirs |
| `background-color` | The name CSS uses for this property. CSS is the language that styles web pages |

Now change one word: `action.button.neutral.primary.hover.root.background-color`. The parts are still in the right order, and the name is still written the right way. Only the naming convention is broken.

### Also called

Teams also say naming rules, terminology standards or semantic naming. Nathan Curtis writes about a team forming a controlled vocabulary,<sup>1</sup> which is the list of agreed words.

Many people use "naming convention" for everything about a name. Primer, GitHub's design system, uses it for the whole system behind its token names.<sup>2</sup> In programming, it can mean how the letters are written. MDN, a reference for web developers, says that kebab casing (words joined by hyphens) is often used as a naming convention for variables, the named values in code.<sup>3</sup> In this glossary, that part is [casing](casing.md), and it belongs to syntax. You may also hear taxonomy, a fancy word for all the guidelines, patterns and decisions a team makes about names. When a conversation about names goes in circles, ask whether you are talking about the words, the order or the formatting.

### Common mistake

Using one word for several ideas. You can have a button called `button-primary`, in its default state, at the default size. Another one is in the primary state. The words keep repeating across different properties, and it ends up very confusing. `default` is the usual culprit, because you end up with defaults of defaults.

### In practice

* **Collect the words you already use.** Write down every name for the same idea, including the ones that are only spelled differently, such as `hover` and `hovered`. That shows you where the names have drifted apart.
* **Test the short words.** Does everyone who touches the system know what `bg` means? Ask a developer, a product designer, someone making slides and an agent. If one of them doesn't know, write `background`.
* **Let the code break a tie.** If two words are equally good, choose the one that is closer to the code.
* **Write down what each word means.** Keep the word, its meaning and the words to avoid in one list that people and agents can both read. Put the reasons in an [architecture decision record](../architecture-decision-record.md), a log of why you decided something.

***

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Brand](brand.md) · [Casing](casing.md) · [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Token name](token-name.md) · [Design tokens](./)

### Further reading

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "These equivalent terms are provided for inspiration as your team forms a controlled vocabulary." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
2. "This naming convention is broken down into three categories: base, component/pattern, functional." - Token names, Primer (GitHub) [https://primer.style/foundations/primitives/token-names](https://primer.style/foundations/primitives/token-names)
3. "Kebab casing is often used as a variable naming convention." - Kebab case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case](https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case)
