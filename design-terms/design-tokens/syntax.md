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
updated: 2026-12-26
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

## References

**Parent:** [Naming convention](naming-convention.md)

**Also called:**

* Formatting rules: the words in [a draft specification for Spectrum's design data](https://raw.githubusercontent.com/adobe/spectrum-design-data/main/packages/design-data-spec/spec/taxonomy.md), by Adobe. There, they include the order of the parts too

### Related terms and mentions

<details>

<summary>To decide how names are written: which rules are yours to set? (4)</summary>

* [Casing](casing.md): how capital and small letters are used. Published design systems choose different styles, so pick one for each kind of thing
* [Controlled vocabulary](controlled-vocabulary.md): which words to use and what each one means. `hovered` and `hover` are a question about words, and `Hover` and `hover` are a question about syntax
* [Naming pattern](naming-pattern.md): which part of a name goes where. A name can follow every formatting rule and still have a word in the wrong place
* [Separator](separator.md): the character between words and parts, such as a hyphen or a period. If one character has two jobs, people or tools may read a name the wrong way

</details>

<details>

<summary>To avoid names that break: which rules are set for you? (4)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the basic unit of text in software. Some are not allowed in names, and emojis often break code, so ask which ones are restricted before you name hundreds of tokens
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. A full name in curly brackets means "use the value of this token", so a name cannot contain a curly bracket
* [Token group](token-group.md): holds related tokens together, like a folder. In the shared format a period marks a group, so a single name cannot contain a period
* [Token name](token-name.md): how people and code ask for a token. In a token file it is case-sensitive, so `font-size` and `FONT-SIZE` are two names

</details>

<details>

<summary>To send names to code: what changes on the way? (4)</summary>

* [Design system](../design-system.md): can be used in several codebases. Agree on one format for the design file, and let developers change it into what each codebase needs
* [Design token](../design-token.md): a design decision with a name. Code can need another way of writing it, and a tool can change that on the way
* [Figma variable](../figma-variable.md): Figma's own stored value. It has a setting called code syntax, which shows developers a name and does not create that name in the code
* [Token flattening](token-flattening.md): joins the groups and the name into one long name. Two names that differ only in a hyphen or a capital letter can come out the same

</details>

<details>

<summary>Backlinks: 9 pages that link to Syntax</summary>

**Design tokens (6):** [Casing](casing.md) · [Controlled vocabulary](controlled-vocabulary.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Naming convention](naming-convention.md) · [Naming pattern](naming-pattern.md) · [Separator](separator.md)

**Design systems (2):** [Design system](../design-system.md) · [Figma variable](../figma-variable.md)

**Text encoding & character terms (1):** [Character](../../programming-terms/text-in-software/character.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)

## Cited sources

1. "use the - dash character for CSS variables and . dot character for JavaScript" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
2. "control-danger-borderColor-rest" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
3. "color.background.selected" - Color, Atlassian Design System [https://atlassian.design/foundations/color](https://atlassian.design/foundations/color)
4. "colorBrandBackgroundHover" - Fluent UI tokens 1.0.0-alpha.25, published package (Microsoft) [https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js)
5. "Design tokens support two distinct syntaxes for referencing content within token files" - Design Tokens Format Module 2025.10, 7.1 Reference Syntax [https://www.designtokens.org/tr/2025.10/format/#x7-1-reference-syntax](https://www.designtokens.org/tr/2025.10/format/#x7-1-reference-syntax)
6. "The curly brace syntax is specifically designed for referencing complete token values and always resolves to the $value property of the target token." - Design Tokens Format Module 2025.10, 7.1.1 Curly Brace Syntax [https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references](https://www.designtokens.org/tr/2025.10/format/#x7-1-1-curly-brace-syntax-token-references)
