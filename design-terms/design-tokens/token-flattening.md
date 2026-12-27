---
term: Token flattening
slug: token-flattening
aliases:
  - flattening token names
  - flat token names
keywords:
  - flattening token names
  - flat token names
tags:
  - design-token
level: intermediate
depth: deep
summary: "Token flattening is when developers remove the groups from token names as they transform tokens, based on their programming needs and preferences."
related:
  - token-group
  - token-name
  - design-token
child_of: token-name
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Translation tools, Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools
    type: code
  - title: "A new approach to naming design tokens (Sam Gordashko)"
    url: https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens
    type: resource
license: CC-BY-4.0
---

# Token flattening

## Definition

Token flattening is when developers remove the groups from token names as they transform tokens, based on their programming needs and preferences.

To transform a [design token](../design-token.md), which is a design decision written in a common language, is to turn it into the code that a certain [platform](../design-systems/platform.md) or programming language understands. The developers usually set up a tool that does it for them. Flattening is one of the changes made to the [name](token-name.md) on the way: the [token groups](token-group.md) in it, the levels that keep related tokens together, are joined into one long name.<sup>1</sup>

### Why it matters in design systems

Token flattening is why the name you agreed on in a design file is often not quite the name a developer types. A [design token](../design-token.md) is a design decision written down with a name, and in a token file that name can sit inside groups, a bit like folders: `spacing`, then `small`. Many kinds of code have no folders for names. So token flattening squashes the groups and the name into one long name, such as `spacing-small`. (This name is made up.)

If a team doesn't know that token flattening happens, two things can go wrong. A designer and a developer look at two different names and don't realize they are the same token. Or two tokens that had different names end up with the same one. Say `1-5` and `15` are two amounts of space. If the tool also takes out the hyphen, both of them become `15`, and one can overwrite the other without anyone noticing.

When a team knows how its token names will be flattened, people can match a name in the design to a name in the code. They can also choose names that will still be different at the end. That keeps a [design system](../design-system.md), the set of related systems that manage a team's design decisions, connected from the design file to the product.

### How teams do it

These published names are all one piece of text, and each team puts the parts together in its own way.

| Who | How the parts are joined | The name in code |
| --- | --- | --- |
| [Atlassian](https://unpkg.com/@atlaskit/tokens@20.17.0/dist/esm/artifacts/token-names.js) | Hyphens replace the periods. The word `color` is dropped, and `ds` is added to the front | `color.background.brand.bold.hovered` becomes `--ds-background-brand-bold-hovered`<sup>2</sup> |
| [Primer](https://unpkg.com/@primer/primitives@11.10.1/dist/css/functional/themes/light.css), by GitHub | A hyphen goes between the parts, and a capital letter starts a new word inside a part<sup>3</sup> | `--button-primary-bgColor-rest`<sup>4</sup> |
| [Fluent](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js), by Microsoft | Nothing goes between the parts. Capital letters show where each word starts | `colorBrandBackgroundHover`<sup>5</sup> |

Flattening is a choice. [Style Dictionary](https://styledictionary.com/reference/hooks/formats/predefined/), a tool that turns tokens into code, can keep the groups, as in `color`, then `base`, then `red`.<sup>6</sup> It can also write the same token flat, as `color-base-red`.<sup>7</sup>

In the [Design Tokens Community Group](design-tokens-community-group.md)'s format, a W3C community group's specification for token files, [translation tools](style-dictionary.md) (the programs that turn tokens into code) are advised to build names from each token's path, because a path is unique within a file.<sup>8</sup> A path is all the group names and then the token's name. The format does not give a rule for how to join those parts into a name for code.

### Common mistake

Trusting that names which are different in your file will stay different in code. Names have to be unique after flattening. In CSS, the language that styles web pages, that means across every kind of token, so [naming patterns](naming-pattern.md) must prevent collisions, meaning two tokens ending up with one name. Say one token on a [scale](scale.md) is called `15` and another is called `1-5`. If the transformation drops the hyphen, both are `15`.

Capital letters can do the same. Token names that differ only in casing are likely to produce identical, unwanted duplicates.<sup>9</sup> The format allows tools to warn you about this, but does not require it.<sup>10</sup>

### Future friendly approach to token flattening

**Expect your names to change, and plan for it before you name things.** All token names are modified during the transformation stage, according to what the engineers prefer.<sup>11</sup> That is normal, and these changes are easy for engineers to make with a few lines of code.

Common changes are to the [casing](casing.md) and punctuation, and flattening to remove groups.<sup>12</sup> Casing means the use of capital and small letters in scripts that have both. Differences between kebab case (`font-size`), camel case (`fontSize`) and lowercase (`fontsize`) may not survive, and neither may a difference between capitals and small letters. A name part that is only a single letter can get lost too.

These come from Future Friendly UI, Sam Gordashko's design system. They show each path in the token file beside the name in the stylesheet, the file that tells a web page how to look.

| Path in the token file | CSS custom property |
| --- | --- |
| `action.button.sm.root.padding-inline` | `--toko-action-button-sm-root-padding-inline` |
| `spacing.dynamic.1-50` | `--toko-spacing-dynamic-1-50` |

A CSS custom property is a named value in a web page's styles. Its name starts with two dashes.<sup>13</sup> `toko` is a prefix, added in front by the tool that builds this system's code. The rest is the path, with each period turned into a hyphen.

Look at the hyphen. It now does two jobs. It joins the levels of the path, and it also sits inside single parts, such as `padding-inline` and `1-50`. From `--toko-spacing-dynamic-1-50` alone, you cannot tell whether `1-50` was one name, or a group called `1` with a token called `50` inside it. You cannot always read the groups back.

To try this in your own system, start here.

* **Ask your developers what their tool changes.** Find out which [separators](separator.md) and casing it keeps, so you know what your names will look like in code.
* **Check for collisions after transformation.** Look at the list of names that comes out, not only the one that went in, because that is where two names become one.
* **Don't rely on one small difference.** If only a capital letter, a hyphen or a period tells two names apart, change one of them.

***

## References

**Parent:** [Token name](token-name.md)

### Related terms and mentions

<details>

<summary>To check names before they go to code: which ones can end up the same? (6)</summary>

* [Casing](casing.md): how capital and small letters are used. A difference that is only a capital letter can disappear on the way
* [CSS](../../programming-terms/css.md): the code that styles web pages. A colour and a space must not have the same flat name in CSS, because one can overwrite the other
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. A tool may warn you about names that differ only in capital letters, and the format does not require it to
* [Naming pattern](naming-pattern.md): the order of the parts in a name. A pattern can prevent two tokens from ending up with one name, so test it on the names that come out
* [Scale](scale.md): steps in an order. A half step needs a name that stays different from every other step after flattening
* [Separator](separator.md): the character between the parts. If a tool takes hyphens out, `1-5` and `15` both become `15`

</details>

<details>

<summary>To find a token in the code: why does the name look different there? (5)</summary>

* [Design system](../design-system.md): its team can write down how names change, so that people can match a name in the design to a name in the code
* [Design token](../design-token.md): a design decision with a name. The flat name in the code and the name in the design file are the same token
* [Platform](../design-systems/platform.md): an environment that apps are built for, such as Android or iOS. Each one can write the same token's name in its own way
* [Style Dictionary](style-dictionary.md): a tool engineers use to turn tokens into code. Developers can set it to keep the groups or to write a flat name, so ask which one yours does
* [Token group](token-group.md): holds related tokens together, like a folder. Many kinds of code have no folders for names, so the groups are joined into the name

</details>

<details>

<summary>To talk about it with developers: what is flattening not? (2)</summary>

* [Alias token](alias-token.md): takes its value from another token. A tool can swap that reference for the real value, and that does not change the name
* [Token value](token-value.md): the answer a token holds. Flattening changes the name and leaves the value alone

</details>

<details>

<summary>Backlinks: 14 pages that link to Token flattening</summary>

**Design tokens (11):** [Alias token](alias-token.md) · [Casing](casing.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Naming pattern](naming-pattern.md) · [Scale](scale.md) · [Separator](separator.md) · [Style Dictionary](style-dictionary.md) · [Syntax](syntax.md) · [Token group](token-group.md) · [Token name](token-name.md)

**Design systems (2):** [Design system](../design-system.md) · [Platform](../design-systems/platform.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

</details>

### Further learning

* Code & specs: [Translation tools, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "Flatten them to remove groups" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "'color.background.brand.bold.hovered': '--ds-background-brand-bold-hovered'" - Atlassian Design System tokens 20.17.0, published package [https://unpkg.com/@atlaskit/tokens@20.17.0/dist/esm/artifacts/token-names.js](https://unpkg.com/@atlaskit/tokens@20.17.0/dist/esm/artifacts/token-names.js)
3. "Use camelCase for multi-word properties." - Token names, Primer (GitHub) [https://primer.style/product/primitives/token-names/](https://primer.style/product/primitives/token-names/)
4. "--button-primary-bgColor-rest" - Primer Primitives 11.10.1, published package (GitHub) [https://unpkg.com/@primer/primitives@11.10.1/dist/css/functional/themes/light.css](https://unpkg.com/@primer/primitives@11.10.1/dist/css/functional/themes/light.css)
5. "colorBrandBackgroundHover" - Fluent UI tokens 1.0.0-alpha.25, published package (Microsoft) [https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js](https://unpkg.com/@fluentui/tokens@1.0.0-alpha.25/lib/alias/lightColor.js)
6. "Creates a JSON nested file of the style dictionary. Example: vars.json { "color" : { "base" : { "red" : " #ff0000 " } } }" - Built-in formats, Style Dictionary [https://styledictionary.com/reference/hooks/formats/predefined/](https://styledictionary.com/reference/hooks/formats/predefined/)
7. "Creates a JSON flat file of the style dictionary. Example: vars.json { "color-base-red" : " #ff0000 " }" - Built-in formats, Style Dictionary [https://styledictionary.com/reference/hooks/formats/predefined/](https://styledictionary.com/reference/hooks/formats/predefined/)
8. "Translation tools SHOULD therefore use design tokens' paths as these are unique within a file." - Design Tokens Format Module 2025.10, 6.10.3 Translation tools (a recommendation) [https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools](https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools)
9. "having token names that differ only in case is likely to cause identical and undesirable duplicates in the output." - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
10. "Tools MAY display a warning when token names differ only by case." - Design Tokens Format Module 2025.10, 5.1 Name and value (optional) [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
11. "All token names are modified during the transformation stage according to the engineering preferences." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
12. "Change casing and punctuation Flatten them to remove groups" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
13. "A custom property is any property whose name starts with two dashes (U+002D HYPHEN-MINUS), like --foo." - CSS Custom Properties for Cascading Variables Module Level 1, W3C [https://www.w3.org/TR/css-variables-1/#defining-variables](https://www.w3.org/TR/css-variables-1/#defining-variables)
