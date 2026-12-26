---
term: Token name
slug: token-name
aliases:
  - design token name
  - token path
keywords:
  - design token name
  - token path
tags:
  - design-token
level: foundational
depth: deep
summary: "The token name is the most important part of a design token, because it is the ID of the design decision."
related:
  - design-token
  - token-value
  - token-type
  - token-description
  - token-structure
  - breaking-change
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
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Token name

## Definition

The token name is the most important part of a design token, because it is the ID of the design decision.

A [design token](../design-token.md) has four main parts, and the [value](token-value.md), the [type](token-type.md) and the [description](token-description.md) are the other three. An ID is the label that picks out one thing and nothing else. People, design tools and code all use the token name to ask for the decision.

### Why it matters in design systems

A [design system](../design-system.md), the set of related systems that manage a team's design decisions, can hold hundreds of design tokens. A [design token](../design-token.md) is one design decision written down, such as a colour. Its token name is what everyone uses to find that decision and to ask for it: designers in a design tool, developers in code, and AI tools too.

Say a token is called `blue-3`. The token name tells you it is a blue, and nothing about where to use it, so two people can use it for two different things. If the token name is `button-background` instead, everyone can tell what it is for without asking. (Both names are made up.) When everyone uses the same token names, the design and the code stay connected, and anyone can check a decision by looking up its name.

A token name is also hard to change later. The code asks for the token by its name, so if the name changes and the code doesn't, the code can't find it any more. A name that is still true after the design changes doesn't need to be replaced. A name such as `purple-button` stops being true when the button turns green. The page about [decision tokens](decision-token.md) has more on that.

### How teams do it

These published design systems all build a token name from parts in a set order, called a [naming pattern](naming-pattern.md). It is one part of a [naming convention](naming-convention.md), a team's full set of rules for names. These systems put different things first.

| Design system | What comes first | An example |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | The kind of decision, such as colour or space<sup>1</sup> | `color.icon.success`<sup>2</sup> |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/design-tokens/), by Amazon Web Services | The category, and then it gets more specific | `color > background > input > disabled`<sup>3</sup> |
| [GitLab](https://design.gitlab.com/product-foundations/design-tokens-authoring) | The group or the component<sup>4</sup> | `avatar.fallback.background.purple`<sup>5</sup> |
| [Primer](https://primer.style/product/primitives/token-names/), by GitHub | For a component's token, the component or pattern | `button-primary-bgColor-hover`<sup>6</sup> |

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a format for token files. It does not choose an order, but it has some rules for names. Token names are case-sensitive, so `font-size` and `FONT-SIZE` are two different names.<sup>7</sup> Names that differ only in capital letters are still likely to end up as duplicates once a tool turns them into code.<sup>8</sup> As requirements, a name must not start with `$`,<sup>9</sup> and it must not contain `{`, `}` or a period.<sup>10</sup> The periods you see in a long token name join several names together.

### Common mistake

Treating a change to a token name as tidying up. Anything that asks for the old name can't find it any more, which makes a rename a [breaking change](../breaking-change.md), an update to your design tokens that requires an engineer to manually update the code. Renaming a token that is used in the automated steps between design and development can break a live website. Ask the people who look after that code first.

### Future friendly approach to token names

**Write the name so that people can tell where the token lives and what it is for.** Token names are the coordinates of where each part of your design system lives. Being able to tell just from a name where the token lives ends up being super helpful. You can follow the flow of information, figure out where things come from and know how to use them.

It's very important that names make sense to whoever has to share the design decision. You would write a [component-specific token](component-specific-token.md) for a developer a little differently from a decision shared with your marketing team or product designers. A [component](../component.md) is a part you reuse, such as a button. Choose clarity over brevity, because a long name is better than one full of jargon.

A future-friendly name remains technically accurate when the design decision changes.

This token comes from Future Friendly UI, Sam Gordashko's design system.

`form.switch.checked.rest.root.background-color`

| Part of the name | What it tells you |
| --- | --- |
| `form` | it belongs to the form components |
| `switch` | the component is a switch |
| `checked` | the switch is turned on |
| `rest` | nobody is hovering over it or pressing it |
| `root` | it is for the outer part of the switch |
| `background-color` | the thing being coloured is the background |

You can tell who, what, where, when, why and how just by looking at the name and nothing else.

The name can look different in code, because a [translation tool](style-dictionary.md), which turns token data from one format into another,<sup>11</sup> rewrites it. All token names are modified on the way, according to the engineering preferences.<sup>12</sup> The most common changes are to change capital letters and punctuation, to [flatten](token-flattening.md) the names (squash the [group](token-group.md) names and the token's name into one piece of text), to add or remove prefixes (extra words at the front), and to remove designer-specific words.<sup>13</sup> For CSS, the language that styles web pages, the switch token could become `--form-switch-checked-rest-root-background-color`.

To try this in your own system, start here.

* **Put where it lives first.** Token names are long, and that is a real estate problem.<sup>14</sup> Design tools cut long names off,<sup>15</sup> so start with the part that shows where in your system the decision is meant to be applied.<sup>16</sup>
* **Ask ten people.** If you don't know whether everyone who could be sharing a name understands it, ask them what they think it is used for. If the humans don't know and the agents (software that does tasks for you) don't know, then maybe the name needs to change.
* **Check that names stay different once flattened.** If a tool takes the punctuation out, `1-5` and `15` both come out as `15`, and one could overwrite the other.

***

### Also called

Token path, or just path, is what the format calls the group names and the token's name joined by periods.<sup>17</sup> The two uses of "name" collide here. When most people say "token name", they mean the whole thing, like `color.icon.success`. In the format, the name is only the label on the token itself,<sup>18</sup> which there is `success`. The same name can be used in different groups.<sup>19</sup>

### Related terms and mentions

[Alias token](alias-token.md) · [Brand](brand.md) · [Breaking change](../breaking-change.md) · [Casing](casing.md) · [Component](../component.md) · [Component-specific token](component-specific-token.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Density](density.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Naming convention](naming-convention.md) · [Naming pattern](naming-pattern.md) · [Orthography](../../language-terms/writing-systems-and-scripts/orthography.md) · [Relationship](../systems-thinking/relationship.md) · [Scale](scale.md) · [Selection state](../design-systems/selection-state.md) · [Separator](separator.md) · [Style Dictionary](style-dictionary.md) · [Syntax](syntax.md) · [Theme](../theme.md) · [Token description](token-description.md) · [Token flattening](token-flattening.md) · [Token group](token-group.md) · [Token structure](token-structure.md) · [Token type](token-type.md) · [Token value](token-value.md) · [Validation state](../design-systems/validation-state.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Foundation : The type of visual design attribute or foundational style, such as color, elevation, or space." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
2. "color.icon.success" - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
3. "Our tokens follow the CTI ( Category > Type > Item > State ) naming convention (e.g. color > background > input > disabled)." - Design tokens, Cloudscape Design System (AWS) [https://cloudscape.design/foundation/visual-foundation/design-tokens/](https://cloudscape.design/foundation/visual-foundation/design-tokens/)
4. "Start with context (group or component) to establish scope." - Authoring design tokens, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens-authoring](https://design.gitlab.com/product-foundations/design-tokens-authoring)
5. "avatar.fallback.background.purple" - Design tokens overview, GitLab Pajamas [https://design.gitlab.com/product-foundations/design-tokens/](https://design.gitlab.com/product-foundations/design-tokens/)
6. "Example component / pattern tokens control-danger-borderColor-rest button-primary-bgColor-hover" - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
7. "Token names are case-sensitive, so the following example with 2 tokens in the same group whose names only differ in case is valid" - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
8. "having token names that differ only in case is likely to cause identical and undesirable duplicates in the output" - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
9. "token and group names MUST NOT begin with the $ character." - Design Tokens Format Module 2025.10, 5.1.1 Character restrictions (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions](https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions)
10. "the following characters MUST NOT be used anywhere in a token or group name: { (left curly bracket) } (right curly bracket) . (period)" - Design Tokens Format Module 2025.10, 5.1.1 Character restrictions (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions](https://www.designtokens.org/tr/2025.10/format/#x5-1-1-character-restrictions)
11. "Design token translation tools translate token data from one format to another." - Design Tokens Format Module 2025.10, 3.4 Translation tool [https://www.designtokens.org/tr/2025.10/format/#x3-4-translation-tool](https://www.designtokens.org/tr/2025.10/format/#x3-4-translation-tool)
12. "All token names are modified during the transformation stage according to the engineering preferences." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
13. The list "Change casing and punctuation", "Flatten them to remove groups", "Add or remove front matter/prefixes", "Remove designer-specific words" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
14. "Token names are long, and we have a real estate problem." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
15. "In our design tools, when names are long, they get truncated." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
16. "Even if these names are truncated, I can tell by the first part of the token name where, in my system, each decision is intended to be applied." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
17. "Token paths are constructed by concatenating group names and token names with periods (.)." - Design Tokens Format Module 2025.10, 6.7.2 Path Construction [https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction](https://www.designtokens.org/tr/2025.10/format/#x6-7-2-path-construction)
18. "The parent object's key is the token name." - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
19. "The same name can be used in different groups." - Design Tokens Format Module 2025.10, 6.10.3 Translation tools [https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools](https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools)
