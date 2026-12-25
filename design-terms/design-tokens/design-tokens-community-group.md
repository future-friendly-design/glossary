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
version_added: 0.1
updated: 2026-12-25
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

If every design tool saved a colour in its own way, moving your decisions from one tool to another would mean starting over. A shared format lets one tool save a token and another tool read it.

It also helps to know what people mean. When someone says "DTCG tokens" or "spec tokens", they are talking about tokens written in this format. A [Figma variable](../figma-variable.md) is not quite the same thing, although Figma is one of the tools that has started to support the format.<sup>2</sup>

The first stable version came out on 28 October 2025 and is called 2025.10.<sup>3</sup> It has three parts, and you can read the one you need.

| Part | What it covers |
| --- | --- |
| Format | How to write a token, a [group](token-group.md) of tokens, and a reference from one token to another |
| Color | How to write colour values and opacity<sup>4</sup> |
| Resolver | How to work with tokens that change by context, such as light and dark [mode](../design-systems/mode.md)<sup>5</sup> |

### Example

A token file is written in JSON, a plain text format that many programs can read.<sup>6</sup> This is one token from Future Friendly UI, Sam Gordashko's [design system](../design-system.md), with its groups left out.

```json
"sm": {
  "$type": "dimension",
  "$value": "{spacing.dynamic.2}",
  "$description": "Space in rem; grows with the user's text size and is the same in every density."
}
```

`sm` is the token's own name. `$value` is what was decided, and here it [references](alias-token.md) another token, so its name is inside curly braces. `$type` is the [kind of value](token-type.md), and `$description` is a note for people. Every token needs a name and a value.<sup>7</sup> It also needs a type, but the type doesn't have to be written on the token itself. It can come from the token it references, or from its group.<sup>8</sup> The description is optional.<sup>9</sup> The dollar signs keep the format's own words apart from the names you choose.

### Also called

People say DTCG, the spec, or the DTCG format. You may also hear "the W3C spec", because the W3C, an organization that publishes standards for the web, hosts the group. The document itself says that it is not a W3C Standard.<sup>10</sup> The finished documents are community group reports.

### Common mistake

Expecting the format to tell you how to organize or name your tokens. It says how a token is written, and it leaves the strategy to you.<sup>11</sup> You won't find a rule that says you need three tiers, or that a colour should be called `primary`. Those are decisions about your [token structure](token-structure.md), how your design decisions are organized and named.

### In practice

* **Link to the dated version.** The group also publishes drafts that are still changing. The address with `2025.10` in it stays the same, so the person who follows your link sees what you saw.
* **Notice which words are rules.** In the format, MUST marks a requirement and SHOULD marks strong advice. The examples, diagrams, notes and writing guidelines are there to help and are not rules, and neither is any section marked non-normative.<sup>12</sup>
* **Ask each tool what it supports.** "Supports DTCG" can mean an older draft or only some kinds of token. Try a real file with a shadow, a text style and a reference in it, and look at what comes out.
* **Take part if you want to.** The group is open to everyone, and there is no fee to join a W3C community group.<sup>13</sup>

***

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Composite token](composite-token.md) · [Deprecation](../design-systems/deprecation.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Figma variable](../figma-variable.md) · [Hierarchy](hierarchy.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Scale](scale.md) · [Source of truth](../source-of-truth.md) · [Style Dictionary](style-dictionary.md) · [Syntax](syntax.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)
* Foundations: [Design Tokens Community Group](https://www.designtokens.org/)

### Sources

1. "The Design Tokens W3C Community Group (DTCG) is a community of designers, developers, and tooling vendors standardizing how design tokens are defined and exchanged." - Design Tokens Community Group [https://www.designtokens.org/](https://www.designtokens.org/)
2. "Industry-leading tools such as Figma, Penpot, Sketch," and "support the spec, and every week or so we discover a new open source token tool that uses the spec as a foundation." - Design Tokens Community Group blog, W3C, 17 June 2026 (list shortened) [https://www.w3.org/community/design-tokens/](https://www.w3.org/community/design-tokens/)
3. "October 28, 2025" and "The Design Tokens Community Group today announced the first stable version of the Design Tokens Specification (2025.10)" - Design Tokens specification reaches first stable version, W3C Community Groups [https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/)
4. "This document describes the technical specification for design token color values and opacity." - Design Tokens Color Module 2025.10 [https://www.designtokens.org/tr/2025.10/color/](https://www.designtokens.org/tr/2025.10/color/)
5. "This specification extends the format and describes a method to work with design tokens in multiple contexts (such as “light mode” and “dark mode” color themes)." - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
6. "Design token files are JSON (https://www.json.org/) files that adhere to the structure described in this specification." and "Broad support in many programming languages' standard libraries." - Design Tokens Format Module 2025.10, 4. File format [https://www.designtokens.org/tr/2025.10/format/#x4-file-format](https://www.designtokens.org/tr/2025.10/format/#x4-file-format)
7. "A (Design) Token is information associated with a human readable name, at minimum a name/value pair." - Design Tokens Format Module 2025.10, 3.1 (Design) Token [https://www.designtokens.org/tr/2025.10/format/#x3-1-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-1-design-token)
8. "the token's type cannot be determined and the token MUST be considered invalid." - Design Tokens Format Module 2025.10, 5.2.2 Type [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
9. "A plain text description explaining the token's purpose can be provided via the optional $description property." - Design Tokens Format Module 2025.10, 5.2.1 Description [https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description](https://www.designtokens.org/tr/2025.10/format/#x5-2-1-description)
10. "It is not a W3C Standard nor is it on the W3C Standards Track." - Design Tokens Format Module 2025.10, Status of This Document [https://www.designtokens.org/tr/2025.10/format/#sotd](https://www.designtokens.org/tr/2025.10/format/#sotd)
11. "It defines the format for token exchange while leaving organizational strategy to design system teams." - FAQ, Design Tokens Community Group [https://www.designtokens.org/faq/](https://www.designtokens.org/faq/)
12. "As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative." and "The key words MAY, MUST, MUST NOT, SHOULD, and SHOULD NOT in this document are to be interpreted as described in BCP 14" - Design Tokens Format Module 2025.10, 1. Conformance [https://www.designtokens.org/tr/2025.10/format/#x1-conformance](https://www.designtokens.org/tr/2025.10/format/#x1-conformance)
13. "Anyone may participate." and "No Membership is required." - About W3C Community and Business Groups, W3C [https://www.w3.org/community/about/](https://www.w3.org/community/about/)
