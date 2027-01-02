---
term: Design Tokens Community Group
slug: design-tokens-community-group
aliases:
  - DTCG
  - DTCG format
  - DTCG spec
  - design tokens specification
  - design tokens format
  - Design Tokens Format Module
keywords:
  - DTCG
  - DTCG format
  - DTCG spec
  - design tokens specification
  - design tokens format
  - Design Tokens Format Module
tags:
  - design-token
level: intermediate
depth: deep
summary: "The Design Tokens Community Group (DTCG) is the group that writes and looks after the common language for design tokens, which people call the spec."
related:
  - design-token
  - token-type
  - token-group
  - composite-token
  - style-dictionary
child_of: design-token
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/
    type: code
  - title: "Design Tokens Community Group"
    url: https://www.designtokens.org/
    type: authority
license: CC-BY-4.0
---

# Design Tokens Community Group

## Definition

The Design Tokens Community Group (DTCG) is the group that writes and looks after the common language for design tokens, which people call the spec.

[Design tokens](../design-token.md) express design decisions, and tools can only share them if everyone writes them in the same way. Spec is short for specification, a document that says exactly how something has to be written. The group is made up of designers, developers and people who make tools.<sup>1</sup>

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, is often used in more than one tool. [Design tokens](../design-token.md), which are design decisions written down with names, have to travel between them. If every design tool saved a colour in its own way, moving your decisions from one tool to another would mean starting over.

The Design Tokens Community Group writes a shared format, so that one tool can save a token and another tool can read it. Say a designer saves a blue in a design tool. If that tool and the developer's tool both support the format, nobody has to type the blue in again.

It also helps to know what people mean. When someone says "DTCG tokens" or "spec tokens", they are talking about tokens written in this format. A [Figma variable](../figma-variable.md), a named value saved in the design tool Figma, is not quite the same thing, although Figma is one of the tools that has started to support the format.<sup>2</sup>

The first stable version came out on 28 October 2025 and is called 2025.10.<sup>3</sup> It has three parts, and you can read the one you need.

| Part | What it covers |
| --- | --- |
| Format | How to write a token, a [group](token-group.md) of tokens, and a reference from one token to another |
| Color | How to write colour values and opacity<sup>4</sup> |
| Resolver | How to work with tokens that change by context, such as light and dark [mode](../design-systems/mode.md).<sup>5</sup> This glossary calls a switch between contexts a [theme dimension](theme-dimension.md), and the format calls it a modifier |

### How teams do it

Nobody has to use the format, and these published design systems are at different places with it. The links were read on 25 December 2026.

| Design system | How it uses the format |
| --- | --- |
| [Carbon](https://github.com/carbon-design-system/carbon/blob/main/packages/themes/tokens/README.md), by IBM | Its theme tokens are written in version 2025.10<sup>6</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-authoring) | Its tokens are written with the group's specification. GitLab asks for a type on each token as well as a name and a value<sup>7</sup> |
| [Fluent](https://github.com/microsoft/fluentui-token-pipeline), by Microsoft | It had a format of its own first, and moved its token files to a draft of the shared one<sup>8</sup> |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/design-tokens/), by Amazon Web Services | The file it shares is inspired by the format and is not the same.<sup>9</sup> One colour token there holds a light value and a dark value together<sup>10</sup> |

### Common mistake

Expecting the format to tell you how to organize or name your tokens. It says how a token is written, and it leaves the strategy to you.<sup>11</sup> You won't find a rule that says you need three tiers, or that a colour should be called `primary`. Those are decisions about your [token structure](token-structure.md), how your design decisions are organized and named.

### Future friendly approach to the Design Tokens Community Group format

**Learn to read one token, and leave the long document for when you have a question.** A token file is written in JSON, a plain text format that many programs can read.<sup>12</sup> This is one token from Future Friendly UI, Sam Gordashko's design system, with its groups left out. With its groups, its name is `dimension.space.dynamic.sm`.

```json
"sm": {
  "$type": "dimension",
  "$value": "{spacing.dynamic.2}",
  "$description": "Space in rem; grows with the user's text size and is the same in every density."
}
```

`sm` is the token's own name. `$value` is what was decided, and here it [references](alias-token.md) another token, so its name is inside curly braces. `$type` is the [kind of value](token-type.md), and `$description` is a note for people.

In this format, every token needs a name and a value.<sup>13</sup> It also needs a type, but the type doesn't have to be written on the token itself. It can come from the token it references, or from its group.<sup>14</sup> The description is optional.<sup>15</sup> The dollar signs keep the format's own words apart from the names you choose, so a name must not start with one. It must not have a curly brace or a period in it either.<sup>16</sup>

When you start working with the format, try this.

* **Link to the dated version.** The group also publishes drafts that are still changing. The address with `2025.10` in it stays the same, so the person who follows your link sees what you saw.
* **Notice which words are rules.** In the format, MUST marks a requirement and SHOULD marks strong advice. The examples, diagrams, notes and writing guidelines are there to help and are not rules, and neither is any section marked non-normative.<sup>17</sup>
* **Ask each tool what it supports.** "Supports DTCG" can mean an older draft or only some kinds of token. On 25 December 2026, Figma's help page said that it only imports sizes written in pixels,<sup>18</sup> so a size written in `rem`, a unit that grows with the reader's [text size](../typography/font-size.md), would not come in. Try a real file with a shadow, a text style and a reference in it, and look at what comes out.
* **Take part if you want to.** The group is open to everyone, and there is no fee to join a W3C community group.<sup>19</sup>

***

## References

**Parent:** [Design token](../design-token.md)

**Also called:**

* DTCG: the short form on [the group's own site](https://www.designtokens.org/). People also say "the spec" for the format the group writes. The format itself says that it is not a W3C Standard<sup>20</sup>

### Related terms and mentions

<details>

<summary>To write a token file: what does the format decide? (7)</summary>

* [Alias token](alias-token.md): takes its value from another token. The format writes the other token's full name in curly braces
* [Composite token](composite-token.md): one token with several values that belong together. The format has types for these, such as border and shadow. A border holds a colour, a width and a style, and not how round the corners are
* [Theme dimension](theme-dimension.md): one switch, such as brand, or light and dark. The format calls it a modifier, and describes it in a separate document
* [Token group](token-group.md): holds related tokens together, like a folder. A group can carry a type for the tokens inside it, so a token with no type of its own can still have one
* [Token name](token-name.md): how people and code ask for a token. The format refuses a few characters, such as a period or a curly brace, so check your names before you move them
* [Token type](token-type.md): says what kind of value a token holds. The format has a fixed list of types, and tools must not guess one from the value
* [Token value](token-value.md): the answer a token holds. A size is written as a number and a unit apart from each other, and not as text such as `8px`

</details>

<details>

<summary>To know what the format leaves to you: what do you still have to decide? (3)</summary>

* [Design system](../design-system.md): its team can use tokens and not this format. Some teams use an older draft, or a format of their own that looks like it
* [Source of truth](../source-of-truth.md): the place a team trusts for the current answer. The format lets files move between tools, and does not say which copy is the right one
* [Token structure](token-structure.md): how tokens are organized and named, often in tiers. The format has no rule about tiers, so a file can be correct and still hard to use

</details>

<details>

<summary>To move tokens between tools: does everything arrive? (4)</summary>

* [Figma variable](../figma-variable.md): Figma's own stored value. In December 2026 Figma imported sizes only if they were in pixels, so a size in `rem` would not come in
* [Font size](../typography/font-size.md): the number that sets how large text is. If it is saved in `rem`, check that it arrives in Figma, because an import may take only pixels
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as light and dark. Tools can store these in different ways, so test a token with two values
* [Style Dictionary](style-dictionary.md): a tool engineers use to turn tokens into code. "Supports DTCG" can mean an older draft, so ask which version it reads

</details>

<details>

<summary>Backlinks: 23 pages that link to Design Tokens Community Group</summary>

**Design tokens (17):** [Alias token](alias-token.md) · [Brand](brand.md) · [Composite token](composite-token.md) · [Design token](../design-token.md) · [Hierarchy](hierarchy.md) · [Option token](option-token.md) · [Scale](scale.md) · [Style Dictionary](style-dictionary.md) · [Syntax](syntax.md) · [Theme dimension](theme-dimension.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md)

**Typography (1):** [Letter spacing](../typography/letter-spacing.md)

**Design systems (5):** [Deprecation](../design-systems/deprecation.md) · [Mode](../design-systems/mode.md) · [Source of truth](../source-of-truth.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)
* Foundations: [Design Tokens Community Group](https://www.designtokens.org/)

## Cited sources

1. "The Design Tokens W3C Community Group (DTCG) is a community of designers, developers, and tooling vendors standardizing how design tokens are defined and exchanged." - Design Tokens Community Group [https://www.designtokens.org/](https://www.designtokens.org/)
2. "Industry-leading tools such as Figma, Penpot, Sketch," and "support the spec, and every week or so we discover a new open source token tool that uses the spec as a foundation." - Design Tokens Community Group blog, W3C, 17 June 2026 (list shortened) [https://www.w3.org/community/design-tokens/](https://www.w3.org/community/design-tokens/)
3. "October 28, 2025" and "The Design Tokens Community Group today announced the first stable version of the Design Tokens Specification (2025.10)" - Design Tokens specification reaches first stable version, W3C Community Groups [https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)
4. "This document describes the technical specification for design token color values and opacity." - Design Tokens Color Module 2025.10 [https://www.designtokens.org/tr/2025.10/color/](https://www.designtokens.org/tr/2025.10/color/)
5. "This specification extends the format and describes a method to work with design tokens in multiple contexts (such as “light mode” and “dark mode” color themes)." - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
6. "This directory contains the @carbon/themes design tokens in the Design Tokens Community Group (DTCG) 2025.10 format" - Theme Tokens README, Carbon Design System (IBM) [https://github.com/carbon-design-system/carbon/blob/main/packages/themes/tokens/README.md](https://github.com/carbon-design-system/carbon/blob/main/packages/themes/tokens/README.md)
7. "Design tokens are authored using the Design Tokens W3C Community Group (DTCG) specification." and "must include a: name and $value $type" - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
8. "This tool was originally designed to process files in Microsoft's proprietary design token format. Our design token files are now in the W3C Design Token Community Group draft standard format" - Fluent UI token pipeline README, Microsoft [https://github.com/microsoft/fluentui-token-pipeline](https://github.com/microsoft/fluentui-token-pipeline)
9. "The JSON format is inspired by the Design Tokens Format Module by the Design Tokens Community Group" - Design tokens, Cloudscape Design System (Amazon Web Services) [https://cloudscape.design/foundation/visual-foundation/design-tokens/](https://cloudscape.design/foundation/visual-foundation/design-tokens/)
10. "color- tokens have the following format: { light: string, dark: string }" - Design tokens, Cloudscape Design System (Amazon Web Services) [https://cloudscape.design/foundation/visual-foundation/design-tokens/](https://cloudscape.design/foundation/visual-foundation/design-tokens/)
11. "It defines the format for token exchange while leaving organizational strategy to design system teams." - FAQ, Design Tokens Community Group [https://www.designtokens.org/faq/](https://www.designtokens.org/faq/)
12. "Design token files are JSON (https://www.json.org/) files that adhere to the structure described in this specification." and "Broad support in many programming languages' standard libraries." - Design Tokens Format Module 2025.10, 4. File format [https://www.designtokens.org/tr/2025.10/format/#x4-file-format](https://www.designtokens.org/tr/2025.10/format/#x4-file-format)
13. "A (Design) Token is information associated with a human readable name, at minimum a name/value pair." - Design Tokens Format Module 2025.10, 3.1 (Design) Token [https://www.designtokens.org/tr/2025.10/format/#x3-1-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-1-design-token)
14. "the token's type cannot be determined and the token MUST be considered invalid." - Design Tokens Format Module 2025.10, 5.2.2 Type [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
15. "A plain text description explaining the token's purpose can be provided via the optional $description property." - Design Tokens Format Module 2025.10, 5.2.1 Description [https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
16. "token and group names MUST NOT begin with the $ character" and "the following characters MUST NOT be used anywhere in a token or group name" - Design Tokens Format Module 2025.10, 5.1.1 Character restrictions [https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions](https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions)
17. "As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative." and "The key words MAY, MUST, MUST NOT, SHOULD, and SHOULD NOT in this document are to be interpreted as described in BCP 14" - Design Tokens Format Module 2025.10, 1. Conformance [https://www.designtokens.org/tr/2025.10/format/#x1-conformance](https://www.designtokens.org/tr/2025.10/format/#x1-conformance)
18. "The token’s unit value must be set to px. Other values are not supported." - Modes for variables, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
19. "Anyone may participate." and "No Membership is required." - About W3C Community and Business Groups, W3C [https://www.w3.org/community/about/](https://www.w3.org/community/about/)
20. "It is not a W3C Standard nor is it on the W3C Standards Track." - Design Tokens Format Module 2025.10, Status of This Document [https://www.designtokens.org/tr/2025.10/format/#sotd](https://www.designtokens.org/tr/2025.10/format/#sotd)
