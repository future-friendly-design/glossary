---
term: Syntax
slug: syntax
aliases:
  - naming syntax
  - syntax rules
  - formatting rules
tags:
  - design-token
level: foundational
depth: deep
summary: "Syntax defines the technical formatting rules for how names are written and structured in a system."
related:
  - naming-convention
  - naming-pattern
  - separator
  - casing
  - token-name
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

Syntax covers which [characters](../../programming-terms/text-in-software/character.md) you can use, the [casing](casing.md) (capital and small letters, and how words are joined), the [separators](separator.md) between words and parts, and how one name refers to another. It works with two other sets of rules to make a complete name, such as a [token name](token-name.md). The [naming pattern](naming-pattern.md) defines what goes where, and the [naming convention](naming-convention.md) defines which words to use and what they mean.

### Why it matters in design systems

How you write a name is just as important as what the name means. You can think of syntax as the grammar of your [design system](../design-system.md), the set of related systems that manage your team's design decisions. It lets people, machines and AI read the same name the same way.

A person sees `icon-start` and `iconStart` and knows they are the same thing. A computer sees two different names. It can also go the other way. Two names that look different to you can turn into the same name when a tool rewrites them for code, and then one can overwrite the other. [Token flattening](token-flattening.md) explains how that happens.

Some of these rules are not yours to choose. The file format, the design tool and the programming language each allow some characters and refuse others. Emojis are the biggest offenders for breaking code. Brackets, slashes and colons can cause trouble too, because code uses them for other jobs. [Token name](token-name.md) lists the few that a token file refuses.

### Example

This token comes from Future Friendly UI, Sam Gordashko's design system.

`action.button.neutral.strong.hover.root.background-color`

| Syntax rule | In this name |
| --- | --- |
| Small letters only | `action`, not `Action` |
| A period between the parts, which marks the [groups](token-group.md) | `action.button` |
| A hyphen between words that belong together | `background-color` is one part |
| No spaces, emojis or other symbols | Only letters, periods and hyphens here |

There is a rule for referring to a [design token](../design-token.md) too. You put its whole name in curly brackets. This button token has the value `{mode-color.neutral.on-theme.solid-standard-styling.container}`, which means "use the value of the token with this name".<sup>1</sup>

Now write one part another way: `action.button.neutral.strong.hover.root.backgroundColor`. The words are the right words, and they are in the right order. Only the syntax is broken.

### Also called

People also say syntax rules, formatting rules or naming syntax.

In programming, syntax is a wider idea. It is the set of rules for writing the code itself,<sup>2</sup> and breaking them causes a syntax error.<sup>3</sup> The [Design Tokens Community Group](design-tokens-community-group.md), which publishes a format for token files, uses the word for the way a reference is written, as in "curly brace syntax".<sup>4</sup> In Figma, code syntax is a setting on a [variable](../figma-variable.md), where you type the name a developer will use.<sup>5</sup>

### Common mistake

Choosing the rules in the design file and finding out later that the code can't use them. You may not know which characters are restricted, and that is okay. Someone on the technical side does, so ask before you name a few hundred things.

### In practice

* **Ask about restricted characters first.** Find out which characters and which casing the code, the build tools and the design tool can handle.
* **Use as few rules as you can.** One syntax for everything is the easiest to remember. If you do need a second one, give it a reason, such as marking the properties the code requires.
* **Let something else do the checking.** Not everyone notices a stray capital letter, and that is okay. Ask a tool, an agent or a teammate who enjoys it to look for names that break the rules.
* **Agree on what happens in the design file.** Three developers may want three different formats, and all of them can be valid in code. Settle on one for the design file, and let each codebase change it into what it needs.

***

### Related terms and mentions

[Casing](casing.md) · [Character](../../programming-terms/text-in-software/character.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Figma variable](../figma-variable.md) · [Naming convention](naming-convention.md) · [Naming pattern](naming-pattern.md) · [Separator](separator.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

### Sources

1. "The curly brace syntax is specifically designed for referencing complete token values and always resolves to the $value property of the target token." - Design Tokens Format Module 2025.10, 7.1.1 Curly Brace Syntax [https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references](https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references)
2. "Syntax specifies the required combination and sequence of characters making up correctly structured code." - Syntax, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Syntax](https://developer.mozilla.org/en-US/docs/Glossary/Syntax)
3. "An exception caused by the incorrect use of a pre-defined syntax." - Syntax error, MDN [https://developer.mozilla.org/en-US/docs/Glossary/Syntax_error](https://developer.mozilla.org/en-US/docs/Glossary/Syntax_error)
4. "The curly brace syntax is specifically designed for referencing complete token values" - Design Tokens Format Module 2025.10, 7.1.1 Curly Brace Syntax [https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references](https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references)
5. "Code syntax allows you to represent variables in code using valid variable names to support a seamless handoff experience." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
