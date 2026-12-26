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

### Also called

Teams also say naming rules. Some people say taxonomy, a word that some standards keep for agreed words arranged from wider to narrower. The [controlled vocabulary](controlled-vocabulary.md) page explains both meanings. Some people use "naming convention" for only one of the three parts. In programming, it can mean how the letters are written. MDN, a reference for web developers, says that kebab casing (words joined by hyphens) is often used as a naming convention for variables, the named values in code.<sup>6</sup> In this glossary, that part is [casing](casing.md), and it belongs to syntax. When a conversation about names goes in circles, ask whether you are talking about the words, the order or the formatting.

The wide meaning is also the one in ISO/IEC 11179-5, an international standard for naming data. It calls a naming convention a set of rules for creating names.<sup>7</sup> If you know that standard, watch two of its words. Its "syntactic" rules are about the order of the words, which this glossary calls the naming pattern. Its "lexical" rules cover the list of words and the characters you can use.<sup>8</sup>

### Related terms and mentions

[Architecture decision record](../architecture-decision-record.md) · [Brand](brand.md) · [Casing](casing.md) · [Component](../component.md) · [Component property](../design-systems/component-property.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Hierarchy](hierarchy.md) · [Interaction state](../design-systems/interaction-state.md) · [Naming pattern](naming-pattern.md) · [Syntax](syntax.md) · [Token name](token-name.md) · [Design tokens](./)

### Further reading

* Foundations: [Naming Tokens in Design Systems (Nathan Curtis)](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "The secondary color variant for a given token." and "The opposite of "muted", emphasis is a stronger color variant." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "use the - dash character for CSS variables and . dot character for JavaScript" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
4. "Example ordinal scale are default, subtle, strong and sm, md, lg." - Reading design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-reading](https://design.gitlab.com/product-foundations/design-tokens-reading)
5. "The full naming pattern includes: [group].[component].[variant/category].[element].[position].[relationship].[property].[type].[scale].[state]" - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
6. "Kebab casing is often used as a variable naming convention." - Kebab case, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case](https://developer.mozilla.org/en-US/docs/Glossary/Kebab_case)
7. "set of rules for creating names and their associations" - ISO/IEC 11179-5:2005, 3.6 naming convention (a standard for naming data; a 2015 edition replaces it, and only the 2005 edition was read) [https://cdn.standards.iteh.ai/samples/35347/775e430277b149ba8fe4c5b823cc8967/ISO-IEC-11179-5-2005.pdf](https://cdn.standards.iteh.ai/samples/35347/775e430277b149ba8fe4c5b823cc8967/ISO-IEC-11179-5-2005.pdf)
8. "syntactic rules covering required term order" and "lexical rules covering controlled term lists, name length, character set, language" - ISO/IEC 11179-5:2005, 6.2 Naming conventions [https://cdn.standards.iteh.ai/samples/35347/775e430277b149ba8fe4c5b823cc8967/ISO-IEC-11179-5-2005.pdf](https://cdn.standards.iteh.ai/samples/35347/775e430277b149ba8fe4c5b823cc8967/ISO-IEC-11179-5-2005.pdf)
