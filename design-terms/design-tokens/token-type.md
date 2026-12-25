---
term: Token type
slug: token-type
aliases:
  - design token type
  - "$type"
tags:
  - design-token
level: foundational
depth: deep
summary: "The token type is the part of a design token that tells the system what design property the decision can be applied to."
related:
  - design-token
  - token-name
  - token-value
  - token-description
  - composite-token
child_of: design-token
status: voice-passed
version_added: 0.1
updated: 2026-12-24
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

# Token type

## Definition

The token type is the part of a design token that tells the system what design property the decision can be applied to.

A [design token](../design-token.md) has four main parts, and its [name](token-name.md), [value](token-value.md) and [description](token-description.md) are the other three. A design property is something you can set on a design, such as colour or [spacing](spacing.md). The system means your [design system](../design-system.md), a set of related systems that manage shared design decisions, and the tools that read it.

### Why it matters in design systems

One hex code, a short code for a colour, could end up in many places. If the token type is `color`, then regardless of what the name is, the type tells the system that it can be used for anything that colour can be applied to, such as a background, some text or a border.

Many early tokens had only a name and a value,<sup>1</sup> which is very similar to a CSS variable, a named value in the language that styles web pages. In some tools the type was there early. In 2015, Theo, a tool from Salesforce that turned tokens into code, already required one.<sup>2</sup> For many teams the type came later, along with the description, which is optional.

Back then, the name had to say something about the type of thing you were using it for. When you have hundreds or thousands of tokens sitting in front of a developer, they need a way to organize them. So the best practice was to put `color` at the beginning of the name, so people and tools could sort and group all the colour tokens together.<sup>3</sup> That is why, in older systems, all the colours start with the word `color`, and you can't really tell from the name where any of them live.

Now that the token type is its own part, you don't have to put it at the beginning of every name, because engineers can group, sort or filter by token type.<sup>4</sup> The name can still allude to it (hint at it).

The type also changes how a token is written in the shared language. A [typography](../../terms/typography.md) token is written very differently from a duration for an animation. [Tools that turn tokens into code](style-dictionary.md) may convert them differently depending on their type.<sup>5</sup>

The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group, has a format for token files that writes the type as `$type`. As requirements, every token must use one of the format's types,<sup>6</sup> and tools must not guess the type by looking at the value.<sup>7</sup> Writing `$type` on each token is optional,<sup>8</sup> and [Design token](../design-token.md) explains where the type comes from when it is left off.

### Examples

This is a selection of types from Future Friendly UI, Sam Gordashko's design system, not the full list.

| Type | Example token | What it can be applied to |
| --- | --- | --- |
| `color` | `colors.light.gray.12` | anything that takes a colour |
| `dimension` | `dimension.stroke-width.standard`, `1px` | a size or distance, here the thickness of a border |
| `number` | `brand-calculated.line-heights.label-md-comfortable`, `1.2858` | a plain number, here a [line height](../typography/line-height.md) |
| `fontFamily` | `typeface.font-families.inter` | which [typeface](../../programming-terms/fonts/typeface.md) is used |
| `fontWeight` | `typeface.font-weights.inter-600-semibold` | the [font weight](../../programming-terms/fonts/font-weight.md), how thick the strokes of a font are |
| `shadow` | `elevation.small-container.on-theme.standard` | the shadow that lifts a small panel off the page |

Look at `dimension` and `number`. A `dimension` token is a numeric value that also has a unit attached to it, such as `px` for pixels.<sup>9</sup> A `number` token has no unit,<sup>10</sup> so this line height of `1.2858` means about 1.29 times the size of the text.

Types such as `shadow` bundle several values into one decision. These make a [composite token](composite-token.md).<sup>11</sup>

### Also called

In a token file the type is labelled `$type`. The format describes a type as a predefined categorization of the token's value,<sup>12</sup> so you can think of it as the token's category, picked from a set list.

Watch the word category, though. The format also uses it for a [group](token-group.md), the folder-like set that tokens are sorted into.<sup>13</sup> A group is named by your team, and a type comes from the format.

### Common mistake

Still putting the token type at the front of every name because older systems had to. It costs you the start of the name, the most useful space. Let the type do the sorting, and use the start of the name for where the decision sits in your system. [Option tokens](option-token.md) can still start with the property, such as `colors` or `dimension`.

### In practice

* **Set the type on purpose.** A wrong type gets a token offered in the wrong places.
* **Choose `dimension` or `number` by the unit.** If the value needs `px` or `rem` to make sense, it is a `dimension`. If it is a bare number, such as a line height multiplier, it is a `number`.
* **Plan a rename before dropping old prefixes.** Taking `color` off the front of names that are already in use renames them, so agree on it with your developers first.

***

### Related terms and mentions

[Composite token](composite-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Line height](../typography/line-height.md) · [Option token](option-token.md) · [Spacing](spacing.md) · [Style Dictionary](style-dictionary.md) · [Theme dimension](theme-dimension.md) · [Token description](token-description.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token value](token-value.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

### Sources

1. "Did you know when design tokens were first making their way into the world, they only consisted of their name and value?" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
2. "Required", "Describe the type of value" - Theo 4.0.1, README, Salesforce (published 2 September 2015) [https://unpkg.com/theo@4.0.1/README.md](https://unpkg.com/theo@4.0.1/README.md)
3. "When all the tokens are in a long list, keeping things consistent really helped the engineers and the system stay organized, all color tokens could be grouped together by their name." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
4. "Now with the new addition of token type as a property, having the property at the beginning of the name in a very consistent place for all tokens is not a requirement. Engineers can group, sort, or filter by token type!" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
5. "Translation tools MAY need to convert or format tokens differently depending on their type." - Design Tokens Format Module 2025.10, 8. Types [https://www.designtokens.org/tr/2025.10/format/#x8-types](https://www.designtokens.org/tr/2025.10/format/#x8-types)
6. "every design token MUST use one of these types." - Design Tokens Format Module 2025.10, 8. Types (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-types](https://www.designtokens.org/tr/2025.10/format/#x8-types)
7. "Tools MUST NOT attempt to guess the type of a token by inspecting the contents of its value." - Design Tokens Format Module 2025.10, 5.2.2 Type (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
8. "A token's type can be specified by the optional $type property." - Design Tokens Format Module 2025.10, 5.2.2 Type [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
9. "The value MUST be an object containing a numeric value (integer or floating-point) and unit of measurement ("px" or "rem")." - Design Tokens Format Module 2025.10, 8.2 Dimension (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension](https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension)
10. "Example uses for number tokens are gradient stop positions or unitless line heights." - Design Tokens Format Module 2025.10, 8.7 Number [https://www.designtokens.org/tr/2025.10/format/#x8-7-number](https://www.designtokens.org/tr/2025.10/format/#x8-7-number)
11. "Shadow styles are therefore combinations of values that follow a pre-defined structure. In other words, shadow styles are themselves a type. Types like this are called composite types." - Design Tokens Format Module 2025.10, 9. Composite types [https://www.designtokens.org/tr/2025.10/format/#x9-composite-types](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
12. "A token's type is a predefined categorization applied to the token's value." - Design Tokens Format Module 2025.10, 3.6 Type [https://www.designtokens.org/tr/2025.10/format/#x3-6-type](https://www.designtokens.org/tr/2025.10/format/#x3-6-type)
13. "A group is a set of tokens belonging to a specific category." - Design Tokens Format Module 2025.10, 3.7 Group [https://www.designtokens.org/tr/2025.10/format/#x3-7-group](https://www.designtokens.org/tr/2025.10/format/#x3-7-group)
