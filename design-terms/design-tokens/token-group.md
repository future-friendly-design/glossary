---
term: Token group
slug: token-group
aliases:
  - group
  - grouping
tags:
  - design-token
level: foundational
depth: core
summary: "A token group holds related design tokens together, and the periods or dots in a token's name are the notation for it."
related:
  - design-token
  - token-name
  - token-flattening
  - composite-token
  - variable-collection
child_of: design-token
contrasts_with:
  - composite-token
  - variable-collection
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors:
  - sam-gordashko
further_reading:
  - title: "Groups, Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/#x6-groups
    type: code
  - title: "Create and manage variables and collections (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections
    type: design-tool
license: CC-BY-4.0
---

# Token group

## Definition

A token group holds related design tokens together, and the periods or dots in a token's name are the notation for it.

Notation means the written marks that show something. A [design token](../design-token.md) is a design decision written in a common language that can be shared across disciplines, tools and technologies, and a group is where you keep the ones that belong together. Groups can sit inside other groups. A token's full [name](token-name.md) is its path: every group it sits in, and then its own name.<sup>1</sup>

### Why it matters in design systems

A [design system](../design-system.md) can hold hundreds of decisions, and one long list of them is hard to read. Periods between the parts of a name create token groups, so you get a sort of expand and collapse. You open the part you need and leave the rest closed.

Figma does it with slashes. When you import a token file, the name `color.accent.light` becomes `color/accent/light`.<sup>2</sup> In a narrow panel, you might think a deeply nested [variable](../figma-variable.md) is just called `2`, when its full name is `spacing/dynamic/2`.

If you change the dots to dashes, you have flat names with no groups. What happens to groups when names change for code is covered in [token flattening](token-flattening.md).

A token group is not a token. Think of groups as containers that exist outside of design tokens.<sup>3</sup> That means another token cannot [reference](alias-token.md) a group to get a [value](token-value.md) from it, the way it can reference a token. A [composite token](composite-token.md) is different from a group. It has several parts, and it can be referenced.<sup>4</sup>

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, publishes a format for token files. In it, a group can carry a default [type](token-type.md), or kind of value, for the tokens inside it that do not declare their own.<sup>5</sup> It can also carry a description of the group's purpose.<sup>6</sup>

Apart from a default type written on the group, tools must not guess a special meaning or type for a token just because of the group it happens to be in.<sup>7</sup> A group named `color` is only a name. What a tool can rely on is the type that is written down.

### Example

This is a shortened piece of a token file from Future Friendly UI, Sam Gordashko's design system.

```json
{
  "spacing": {
    "dynamic": {
      "1": { "$type": "dimension", "$value": { "value": 0.25, "unit": "rem" } },
      "2": { "$type": "dimension", "$value": { "value": 0.5, "unit": "rem" } }
    }
  }
}
```

In a token file, each pair of curly braces holds what is inside one thing. These are not the braces around a token name, which make a reference. `spacing` is a group. `dynamic` is a group inside it, for the [spacing](spacing.md) that grows with the text size a reader has set. `1` and `2` are tokens, because they have a `$value`. A group does not.<sup>8</sup> `$type` says each value is a `dimension`, a size, and `rem` is a unit based on the reader's text size.

The two full names are `spacing.dynamic.1` and `spacing.dynamic.2`.

### Also called

| Name | What to know |
| --- | --- |
| Group | The short form, and the format's own word.<sup>9</sup> |
| Collection | The format describes groups as logical collections.<sup>10</sup> In Figma it is a different thing: a [variable collection](../design-systems/variable-collection.md) contains groups.<sup>11</sup> |
| Category | Also used for one level of a token name, such as color, [font](../../programming-terms/fonts/font.md) or space.<sup>12</sup> |
| Namespace | Also used for a prefix that marks which system, [theme](../theme.md) or domain a name belongs to.<sup>13</sup> |
| Set | The format's Resolver module, which covers combining token files, uses set for a collection of design tokens,<sup>14</sup> which is not the same as a group. |

***

### Related terms and mentions

[Alias token](alias-token.md) · [Composite token](composite-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Hierarchy](hierarchy.md) · [Separator](separator.md) · [Spacing](spacing.md) · [Syntax](syntax.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Variable collection](../design-systems/variable-collection.md) · [Design tokens](./)

### Further reading

* Code & specs: [Groups, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
* Design tools: [Create and manage variables and collections (Figma Learn)](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)

### Sources

1. "Token paths are constructed by concatenating group names and token names with periods (.)." - Design Tokens Format Module 2025.10, 6.7.2 Path Construction [https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction](https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction)
2. "When importing tokens, Figma will normalize the names of tokens in nested groups using forward slashes. For example, color.accent.light becomes color/accent/light." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
3. "You can think of groups as containers that exist "outside" of design tokens." - Design Tokens Format Module 2025.10, 9.2 Groups versus composite tokens [https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens](https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens)
4. "Since they are design tokens, they can be referenced by other design tokens. This is not true for groups." - Design Tokens Format Module 2025.10, 9.2 Groups versus composite tokens [https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens](https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens)
5. "Acts as a default type for tokens within the group that do not explicitly declare their own type." - Design Tokens Format Module 2025.10, 6.3 Group Properties [https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties](https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties)
6. "A plain JSON string describing the group's purpose" - Design Tokens Format Module 2025.10, 6.3 Group Properties [https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties](https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties)
7. "tools MUST NOT try to infer any special meaning or typing of tokens based on a group they happen to be in." - Design Tokens Format Module 2025.10, 9.2 Groups versus composite tokens (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens](https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens)
8. "A group is identified as a JSON object that does NOT contain a $value property." - Design Tokens Format Module 2025.10, 6.1 Group Structure [https://www.designtokens.org/tr/2025.10/format/#x6-1-group-structure](https://www.designtokens.org/tr/2025.10/format/#x6-1-group-structure)
9. "Related tokens can be nested into groups to align with the team's naming conventions and/or mental model." - Design Tokens Format Module 2025.10, 6.10.1 File Authoring & Organization [https://www.designtokens.org/tr/2025.10/format/#x6-10-1-file-authoring-organization](https://www.designtokens.org/tr/2025.10/format/#x6-10-1-file-authoring-organization)
10. "Groups organize design tokens into logical collections and provide a hierarchical structure for token files." - Design Tokens Format Module 2025.10, 6. Groups [https://www.designtokens.org/tr/2025.10/format/#x6-groups](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
11. "You can further organize variables by adding them to groups within a collection." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
12. "Tokens exist within a prototypical category like color, font, or space." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
13. "prepending namespace(s) to scope variables to a system, theme or domain can be essential." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
14. "A set is a collection of design tokens in DTCG format." - Design Tokens Resolver Module 2025.10, 4.1.4 Sets [https://www.designtokens.org/tr/2025.10/resolver/#x4-1-4-sets](https://www.designtokens.org/tr/2025.10/resolver/#x4-1-4-sets)
