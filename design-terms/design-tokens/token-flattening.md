---
term: Token flattening
slug: token-flattening
aliases:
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
status: voice-passed
version_added: 0.1
updated: 2026-12-24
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

To transform a [design token](../design-token.md), which is a design decision written in a common language, is to turn it into the code that a certain platform or programming language understands. Flattening is one of the changes made to the [name](token-name.md) on the way: the [token groups](token-group.md) in it, the levels that keep related tokens together, are joined into one long name.<sup>1</sup>

### Why it matters in design systems

The name you agreed on in a design file is often not quite the name a developer types. All token names are modified during the transformation stage, according to what the engineers prefer.<sup>2</sup> That is normal, and these changes are easy for engineers to make with a few lines of code. Token flattening is one of them. When you know about it, you can usually still match the name in the code to the one in your design file.

Common changes are to the [casing](casing.md) and punctuation, and flattening to remove groups.<sup>3</sup> Casing means the use of capital and small letters in scripts that have both. Differences between kebab case (`font-size`), camel case (`fontSize`) and lowercase (`fontsize`) may not survive, and neither may a difference between capitals and small letters. A name part that is only a single letter can get lost too.

In the [Design Tokens Community Group](design-tokens-community-group.md)'s format, a W3C community group's specification for token files, [translation tools](style-dictionary.md) (the programs that turn tokens into code) are advised to build names from each token's path, because a path is unique within a file.<sup>4</sup> A path is all the group names and then the token's name. The format does not give a rule for how to join those parts into a name for code.

### Examples

These come from Future Friendly UI, Sam Gordashko's [design system](../design-system.md). They show each path in the token file beside the name in the stylesheet, the file that tells a web page how to look.

| Path in the token file | CSS custom property |
| --- | --- |
| `action.button.sm.root.padding-inline` | `--toko-action-button-sm-root-padding-inline` |
| `spacing.dynamic.1-50` | `--toko-spacing-dynamic-1-50` |

A CSS custom property is a named value in a web page's styles. Its name starts with two dashes.<sup>5</sup> `toko` is a prefix, added in front by the tool that builds this system's code. The rest is the path, with each period turned into a hyphen.

Look at the hyphen. It now does two jobs. It joins the levels of the path, and it also sits inside single parts, such as `padding-inline` and `1-50`. From `--toko-spacing-dynamic-1-50` alone, you cannot tell whether `1-50` was one name, or a group called `1` with a token called `50` inside it. You cannot always read the groups back.

### Also called

People also say flattening names, or call the result flat names.

The same word means other things, so ask which one is meant. The format uses it when talking about lists of values placed inside other lists,<sup>6</sup> and its Resolver module, which covers combining token files, uses it for merging them into one structure.<sup>7</sup>

Flattening changes names. Replacing a [reference](alias-token.md) with the [value](token-value.md) it comes to is a different step, called resolving.

### Common mistake

Trusting that names which are different in your file will stay different in code after token flattening. Names have to be unique after flattening. In CSS, the language that styles web pages, that means across every kind of token, so [naming patterns](naming-pattern.md) must prevent collisions, meaning two tokens ending up with one name. Say one token on a [scale](scale.md) is called `15` and another is called `1-5`. If the transformation drops the hyphen, both are `15`.

Capital letters can do the same. Token names that differ only in casing are likely to produce identical, unwanted duplicates.<sup>8</sup> The format allows tools to warn you about this, but does not require it.<sup>9</sup>

### In practice

* **Ask your developers what their tool changes.** Find out which [separators](separator.md) and casing it keeps, so you know what your names will look like in code.
* **Check for collisions after transformation.** Look at the list of names that comes out, not only the one that went in, because that is where two names become one.
* **Don't rely on one small difference.** If only a capital letter, a hyphen or a period tells two names apart, change one of them.

***

### Related terms and mentions

[Alias token](alias-token.md) · [Casing](casing.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Naming pattern](naming-pattern.md) · [Scale](scale.md) · [Separator](separator.md) · [Style Dictionary](style-dictionary.md) · [Syntax](syntax.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token value](token-value.md) · [Design tokens](./)

### Further reading

* Code & specs: [Translation tools, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Flatten them to remove groups" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "All token names are modified during the transformation stage according to the engineering preferences." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
3. "Change casing and punctuation Flatten them to remove groups" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
4. "Translation tools SHOULD therefore use design tokens' paths as these are unique within a file." - Design Tokens Format Module 2025.10, 6.10.3 Translation tools (a recommendation) [https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools](https://www.designtokens.org/tr/2025.10/format/#x6-10-3-translation-tools)
5. "A custom property is any property whose name starts with two dashes (U+002D HYPHEN-MINUS), like --foo." - CSS Custom Properties for Cascading Variables Module Level 1, W3C [https://www.w3.org/TR/css-variables-1/#defining-variables](https://www.w3.org/TR/css-variables-1/#defining-variables)
6. "No flattening: When referencing an array, the entire referenced array is treated as a single element in the referencing array." - Design Tokens Format Module 2025.10, 9.1 Array aliasing in composite types [https://www.designtokens.org/tr/2025.10/format/#x9-1-array-aliasing-in-composite-types](https://www.designtokens.org/tr/2025.10/format/#x9-1-array-aliasing-in-composite-types)
7. "After the ordering has been flattened into a single tokens structure, the only remaining step is resolving aliases." - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/#x6-3-aliases](https://www.designtokens.org/tr/2025.10/resolver/#x6-3-aliases)
8. "having token names that differ only in case is likely to cause identical and undesirable duplicates in the output." - Design Tokens Format Module 2025.10, 5.1 Name and value [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
9. "Tools MAY display a warning when token names differ only by case." - Design Tokens Format Module 2025.10, 5.1 Name and value (optional) [https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value](https://www.designtokens.org/tr/2025.10/format/#x5-1-name-and-value)
