---
term: Token group
slug: token-group
aliases:
  - group
  - grouping
keywords:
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
updated: 2026-12-25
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

Notation means the written marks that show something. Some tools use another mark, such as a slash. A [design token](../design-token.md) is a design decision written in a common language that can be shared across disciplines, tools and technologies, and a group is where you keep the ones that belong together. Groups can sit inside other groups. A token's full [name](token-name.md) is its path: every group it sits in, and then its own name.<sup>1</sup>

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, can hold hundreds of [design tokens](../design-token.md). Each one is a decision written down with a name, such as a colour or an amount of space. One long list of them is hard to read. A token group works like a folder: it holds the tokens that belong together, so you can open the part you need and leave the rest closed.

Say all the spaces are in a token group called `spacing`. Someone who needs a space opens that group and sees only those. Without token groups, they scroll past every colour and every shadow to find it, and they may add a new space because they didn't see that one was already there.

Token groups also keep names short where people read them. Inside `spacing`, a token can be called `2`. Its full name, with the group in it, is `spacing.2`, which keeps it apart from step 2 of something else.

### How teams do it

A token group has to be written down somehow, and the format and the tools in this table use different marks for it.

| Who | The mark between the parts of a name | An example |
| --- | --- | --- |
| [Design Tokens Community Group](https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction), a W3C community group with a format for token files | Period, when the full name is written out<sup>2</sup> | `color.accent.light` |
| [Penpot](https://help.penpot.app/user-guide/design-systems/design-tokens/), a design tool | Period. It makes the groups from the periods on its own<sup>3</sup> | `button.primary.default.background-color`<sup>4</sup> |
| [Figma](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables), a design tool | Slash. It changes the periods when you import a token file | `color/accent/light`<sup>5</sup> |

In a narrow panel in Figma, you might think a deeply nested [variable](../figma-variable.md) is just called `2`, when its full name is `spacing/dynamic/2`.

Hyphens don't make groups. For CSS, the language that styles web pages, [Primer](https://primer.style/product/primitives/token-names/), GitHub's design system, writes a hyphen between the parts of a name,<sup>6</sup> as in `button-primary-bgColor-hover`.<sup>7</sup> The result is one flat name.

A token group is not a token. In the format of the [Design Tokens Community Group](design-tokens-community-group.md), you can think of groups as containers that exist outside of design tokens.<sup>8</sup> That means another token cannot [reference](alias-token.md) a group to get a [value](token-value.md) from it, the way it can reference a token. A [composite token](composite-token.md) is different from a group. It has several parts, and it can be referenced.<sup>9</sup>

In the same format, a group can carry a default [type](token-type.md), or kind of value, for the tokens inside it that do not declare their own.<sup>10</sup> It can also carry a description of the group's purpose.<sup>11</sup> Apart from a default type written on the group, tools must not guess a special meaning or type for a token just because of the group it happens to be in.<sup>12</sup> A group named `color` is only a name. What a tool can rely on is the type that is written down.

### Future friendly approach to token groups

**Put a period wherever people will want to open and close the list.** Periods between the parts of a name create token groups, so you get a sort of expand and collapse. You open the part you need and leave the rest closed.

If you change the dots to dashes, you have flat names with no groups. What happens to groups when names change for code is covered in [token flattening](token-flattening.md).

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

In a token file, each pair of curly braces holds what is inside one thing. These are not the braces around a token name, which make a reference. `spacing` is a group. `dynamic` is a group inside it, for the [spacing](spacing.md) that grows with the text size a reader has set. `1` and `2` are tokens, because they have a `$value`. A group does not.<sup>13</sup> `$type` says each value is a `dimension`, a size, and `rem` is a unit based on the reader's text size.

The two full names are `spacing.dynamic.1` and `spacing.dynamic.2`.

Try it with one of your longest names. Read it one part at a time, and ask whether you would ever want to open that part and see everything in it. If you would, it can be a group.

***

### Also called

| Name | What to know |
| --- | --- |
| Group | The short form, and the format's own word.<sup>14</sup> |
| Collection | The format describes groups as logical collections.<sup>15</sup> In Figma it is a different thing: a [variable collection](../design-systems/variable-collection.md) contains groups.<sup>16</sup> |
| Category | Also used for one level of a token name, such as color, [font](../../programming-terms/fonts/font.md) or space.<sup>17</sup> |
| Namespace | Also used for a prefix that marks which system, [theme](../theme.md) or domain a name belongs to.<sup>18</sup> |
| Set | The format's Resolver module, which covers combining token files, uses set for a collection of design tokens,<sup>19</sup> which is not the same as a group. |

### Related terms and mentions

[Alias token](alias-token.md) · [Composite token](composite-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Hierarchy](hierarchy.md) · [Separator](separator.md) · [Spacing](spacing.md) · [Syntax](syntax.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token name](token-name.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Variable collection](../design-systems/variable-collection.md) · [Design tokens](./)

### Further reading

* Code & specs: [Groups, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
* Design tools: [Create and manage variables and collections (Figma Learn)](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)

### Sources

1. "Token paths are constructed by concatenating group names and token names with periods (.)." - Design Tokens Format Module 2025.10, 6.7.2 Path Construction [https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction](https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction)
2. "Token paths are constructed by concatenating group names and token names with periods (.)." - Design Tokens Format Module 2025.10, 6.7.2 Path Construction [https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction](https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction)
3. "When Penpot encounters a dot ( . ) in a token name, it breaks down the name and structures it as nested groups." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
4. "button.primary.default.background-color" - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
5. "When importing tokens, Figma will normalize the names of tokens in nested groups using forward slashes. For example, color.accent.light becomes color/accent/light." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
6. "use the - dash character for CSS variables and . dot character for JavaScript." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
7. "button-primary-bgColor-hover" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
8. "You can think of groups as containers that exist "outside" of design tokens." - Design Tokens Format Module 2025.10, 9.2 Groups versus composite tokens [https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens](https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens)
9. "Since they are design tokens, they can be referenced by other design tokens. This is not true for groups." - Design Tokens Format Module 2025.10, 9.2 Groups versus composite tokens [https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens](https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens)
10. "Acts as a default type for tokens within the group that do not explicitly declare their own type." - Design Tokens Format Module 2025.10, 6.3 Group Properties [https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties](https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties)
11. "A plain JSON string describing the group's purpose" - Design Tokens Format Module 2025.10, 6.3 Group Properties [https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties](https://www.designtokens.org/tr/2025.10/format/#x6-3-group-properties)
12. "tools MUST NOT try to infer any special meaning or typing of tokens based on a group they happen to be in." - Design Tokens Format Module 2025.10, 9.2 Groups versus composite tokens (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens](https://www.designtokens.org/tr/2025.10/format/#x9-2-groups-versus-composite-tokens)
13. "A group is identified as a JSON object that does NOT contain a $value property." - Design Tokens Format Module 2025.10, 6.1 Group Structure [https://www.designtokens.org/tr/2025.10/format/#x6-1-group-structure](https://www.designtokens.org/tr/2025.10/format/#x6-1-group-structure)
14. "Related tokens can be nested into groups to align with the team's naming conventions and/or mental model." - Design Tokens Format Module 2025.10, 6.10.1 File Authoring & Organization [https://www.designtokens.org/tr/2025.10/format/#x6-10-1-file-authoring-organization](https://www.designtokens.org/tr/2025.10/format/#x6-10-1-file-authoring-organization)
15. "Groups organize design tokens into logical collections and provide a hierarchical structure for token files." - Design Tokens Format Module 2025.10, 6. Groups [https://www.designtokens.org/tr/2025.10/format/#x6-groups](https://www.designtokens.org/tr/2025.10/format/#x6-groups)
16. "You can further organize variables by adding them to groups within a collection." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
17. "Tokens exist within a prototypical category like color, font, or space." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
18. "prepending namespace(s) to scope variables to a system, theme or domain can be essential." - Nathan Curtis, Naming Tokens in Design Systems [https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676](https://nathanacurtis.substack.com/p/naming-tokens-in-design-systems-9e86c7444676)
19. "A set is a collection of design tokens in DTCG format." - Design Tokens Resolver Module 2025.10, 4.1.4 Sets [https://www.designtokens.org/tr/2025.10/resolver/#x4-1-4-sets](https://www.designtokens.org/tr/2025.10/resolver/#x4-1-4-sets)
