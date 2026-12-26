---
term: Syntax
slug: syntax
aliases:
  - naming syntax
  - syntax rules
  - formatting rules
keywords:
  - naming syntax
  - syntax rules
  - formatting rules
tags:
  - design-token
level: foundational
depth: deep
summary: "Syntax defines the technical formatting rules for how names are written and structured in a system."
related:
  - controlled-vocabulary
  - naming-convention
  - naming-pattern
  - separator
  - casing
  - token-name
child_of: naming-convention
contrasts_with:
  - controlled-vocabulary
  - naming-pattern
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
license: CC-BY-4.0
---

# Syntax

## Definition

Syntax defines the technical formatting rules for how names are written and structured in a system.

Syntax covers which [characters](../../programming-terms/text-in-software/character.md) you can use, the [casing](casing.md) (capital and small letters, and how words are joined), the [separators](separator.md) between words and parts, and how one name refers to another. It is one of the three sets of rules in a [naming convention](naming-convention.md), and a complete name, such as a [token name](token-name.md), needs all three. The [controlled vocabulary](controlled-vocabulary.md) defines which words to use and what they mean, and the [naming pattern](naming-pattern.md) defines what goes where.

### Why it matters in design systems

How you write a name is just as important as what the name means. You can think of syntax as the grammar of your [design system](../design-system.md), the set of related systems that manage your team's design decisions. It lets people, machines and AI read the same name the same way.

A person sees `icon-start` and `iconStart` and knows they are the same thing. A computer sees two different names. If the design file says one and the code says the other, the link between them breaks. With one syntax, everyone writes it one way, and the two match.

It can also go the other way. Two names that look different to you can turn into the same name when a tool rewrites them for code, and then one can overwrite the other. [Token flattening](token-flattening.md) explains how that happens.

Some syntax rules are not yours to choose. The file format, the design tool and the programming language each allow some characters and refuse others. Emojis are the biggest offenders for breaking code. Brackets, slashes and colons can cause trouble too, because code uses them for other jobs. [Token name](token-name.md) lists the few that a file of design tokens, the design decisions a team writes down, refuses.

### How teams do it

Each of these published design systems writes its names in a different syntax, and all of them work.

| Design system | Its syntax | An example |
| --- | --- | --- |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | Hyphens between the parts in CSS, the language that styles web pages, and periods in JavaScript<sup>1</sup> | `control-danger-borderColor-rest`<sup>2</sup> |
| [Atlassian](https://atlassian.design/foundations/color) | Small letters, with periods between the parts | `color.background.selected`<sup>3</sup> |
| [Fluent](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js), by Microsoft | No separators. A capital letter starts each new word | `colorBrandBackgroundHover`<sup>4</sup> |

There are rules for referring to a [design token](../design-token.md) too. The [Design Tokens Community Group](design-tokens-community-group.md), which publishes a format for token files, has two syntaxes for that.<sup>5</sup> The one for a whole token is its full name in curly brackets.<sup>6</sup> So `{colors.light.gray.12}` means "use the value of the token with this name".

### Common mistake

Choosing the rules in the design file and finding out later that the code can't use them. You may not know which characters are restricted, and that is okay. Someone on the technical side does, so ask before you name a few hundred things.

### Future friendly approach to syntax

**Use as few rules as you can.** One syntax for everything is the easiest to remember. If you do need a second one, give it a reason, such as marking the properties the code requires.

This token comes from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

| Syntax rule | In this name |
| --- | --- |
| Small letters only | `action`, not `Action` |
| A period between the parts, which marks the [groups](token-group.md) | `action.button` |
| A hyphen between words that belong together | `background-color` is one part |
| No spaces, emojis or other symbols | Only letters, periods and hyphens here |

Now write one part another way: `action.button.neutral.strong.hover.root.backgroundColor`. The words are the right words, and they are in the right order. Only the syntax is broken.

To set your own rules, try this.

* **Ask about restricted characters first.** Find out which characters and which casing the code, the build tools and the design tool can handle.
* **Let something else do the checking.** Not everyone notices a stray capital letter, and that is okay. Ask a tool, an AI agent or a teammate who enjoys it to look for names that break the rules.
* **Agree on what happens in the design file.** Three developers may want three different formats, and all of them can be valid in code. Settle on one for the design file, and let each codebase change it into what it needs.

***

### Also called

People also say syntax rules, formatting rules or naming syntax.

In programming, syntax is a wider idea. It is the set of rules for writing the code itself,<sup>7</sup> and breaking them causes a syntax error.<sup>8</sup> In Figma, code syntax is a setting on a [variable](../figma-variable.md), where you type the name a developer will use.<sup>9</sup>

### Related terms and mentions

[Casing](casing.md) · [Character](../../programming-terms/text-in-software/character.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Figma variable](../figma-variable.md) · [Naming convention](naming-convention.md) · [Naming pattern](naming-pattern.md) · [Separator](separator.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

### Sources

1. "use the - dash character for CSS variables and . dot character for JavaScript" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "color.background.selected" - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
4. "colorBrandBackgroundHover" - Fluent UI tokens 1.0.0-alpha.25, published package (Microsoft) [https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js)
5. "Design tokens support two distinct syntaxes for referencing content within token files" - Design Tokens Format Module 2025.10, 7.1 Reference Syntax [https://www.designtokens.org/tr/2025.10/format/#x7-1-reference-syntax](https://www.designtokens.org/tr/2025.10/format/#x7-1-reference-syntax)
6. "The curly brace syntax is specifically designed for referencing complete token values and always resolves to the $value property of the target token." - Design Tokens Format Module 2025.10, 7.1.1 Curly Brace Syntax [https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references](https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references)
7. "Syntax specifies the required combination and sequence of characters making up correctly structured code." - Syntax, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Syntax](https://developer.mozilla.org/en-US/docs/Glossary/Syntax)
8. "An exception caused by the incorrect use of a pre-defined syntax." - Syntax error, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Syntax_error](https://developer.mozilla.org/en-US/docs/Glossary/Syntax_error)
9. "Code syntax allows you to represent variables in code using valid variable names to support a seamless handoff experience." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
