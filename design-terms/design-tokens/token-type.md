---
term: Token type
slug: token-type
aliases:
  - design token type
  - "$type"
keywords:
  - design token type
  - $type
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
updated: 2027-01-02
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

One type can fit many properties. A token with the type `color` can be used for a background, some text or a border.

### Why it matters in design systems

A [design token](../design-token.md) is a design decision written down with a name and a value. Look at the value `16`. Is it 16 pixels of space, a [font size](../typography/font-size.md), or a plain number to multiply by? A person can guess. A tool can't, and it shouldn't. The token type answers the question. It is a label on the token that says what kind of value it holds, such as `color`, `dimension` (a size or a distance) or `duration` (a length of time).

Without a token type, a design tool can't tell which tokens belong in the colour picker, so it may offer you a size when you want a colour, or nothing at all. The tools that turn tokens into code may not know how to write the value either, because a colour and a length of time are written very differently.

With a token type, a [design system](../design-system.md), the set of related systems that manage a team's design decisions, can have hundreds of tokens and still be easy to sort. People and tools can ask for all the colours at once, whatever the tokens are called. And if the type is `color`, then regardless of what the name is, the token can be used for anything that takes a colour, such as a background, some text or a border.

### How teams do it

The Design Tokens Community Group's format, a shared way to write token files, records the kind of value in the type. Some teams also put it in the name, and some leave it out of the name.

| Who | Where the kind is recorded | An example |
| --- | --- | --- |
| [Design Tokens Community Group](https://www.designtokens.org/tr/2025.10/format/#x8-types), a W3C community group with a format for token files | In the type. Every token must use one of the format's types<sup>1</sup> | `$type`, such as `color` |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | At the start of the name<sup>2</sup> | `color.icon.success`<sup>3</sup> |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/design-tokens/), by Amazon Web Services | At the start of the name, as the category<sup>4</sup> | `color > background > input > disabled`<sup>5</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/tokens/), by IBM | Not in its colour names, which start with the part of the interface | `$layer-01`<sup>6</sup> |

The format of the [Design Tokens Community Group](design-tokens-community-group.md) writes the type as `$type`. As a requirement, tools must not guess the type by looking at the value.<sup>7</sup> Writing `$type` on each token is optional,<sup>8</sup> and [Design token](../design-token.md) explains where the type comes from when it is left off. [Tools that turn tokens into code](style-dictionary.md) may convert them differently depending on their type.<sup>9</sup>

Many early tokens had only a name and a value,<sup>10</sup> which is very similar to a CSS variable, a named value in the language that styles web pages. In some tools the type was there early. In 2015, Theo, a tool from Salesforce that turned tokens into code, already required one.<sup>11</sup> For many teams the type came later, along with the description, which is optional.

### Common mistake

Still putting the token type at the front of every name because older systems had to. It costs you the start of the name, the most useful space. Let the type do the sorting, and use the start of the name for where the decision sits in your system. [Option tokens](option-token.md) can still start with the property, such as `colors` or `spacing`.

### Future friendly approach to token types

**Let the type say what kind of value it is, so the name can say where it lives.** Back when a token had only a name and a value, the name had to say something about the type of thing you were using it for. When you have hundreds or thousands of tokens sitting in front of a developer, they need a way to organize them. So the best practice was to put `color` at the beginning of the name, so people and tools could sort and group all the colour tokens together.<sup>12</sup> In systems named that way, all the colours start with the word `color`, and you can't really tell from the start of the name where any of them live.

Now that the token type is its own part, you don't have to put it at the beginning of every name, because engineers can group, sort or filter by token type.<sup>13</sup> The name can still allude to it (hint at it). If your team chose to start its names with `color`, as Atlassian and Cloudscape do, that can work too.

This is a selection of types from Future Friendly UI, Sam Gordashko's design system, not the full list.

| Type | Example token | What it can be applied to |
| --- | --- | --- |
| `color` | `colors.light.gray.12` | anything that takes a colour |
| `dimension` | `dimension.stroke-width.standard`, `1px` | a size or distance, here the thickness of a border |
| `number` | `brand-calculated.line-heights.label-md-comfortable`, `1.2858` | a plain number, here a [line height](../typography/line-height.md) |
| `fontFamily` | `typeface.font-families.inter` | which [typeface](../../programming-terms/fonts/typeface.md) is used |
| `fontWeight` | `typeface.font-weights.inter-600-semibold` | the [font weight](../../programming-terms/fonts/font-weight.md), how thick the strokes of a [font](../../programming-terms/fonts/font.md) are |
| `shadow` | `elevation.small-container.on-theme.standard` | the shadow that lifts a small panel off the page |

Look at `dimension` and `number`. A `dimension` token is a numeric value that also has a unit attached to it, such as `px` for pixels.<sup>14</sup> A `number` token has no unit,<sup>15</sup> so this line height of `1.2858` means about 1.29 times the font size.

Types such as `shadow` bundle several values into one decision. These make a [composite token](composite-token.md).<sup>16</sup> A [typography](../../terms/typography.md) token is one too, so it is written very differently from a duration for an animation.

To try this in your own system, start here.

* **Set the type on purpose.** A wrong type gets a token offered in the wrong places.
* **Choose `dimension` or `number` by the unit.** If the value needs `px` or `rem` to make sense, it is a `dimension`. If it is a bare number, such as a line height multiplier, it is a `number`.
* **Plan a rename before dropping old prefixes.** Taking `color` off the front of names that are already in use renames them, so agree on it with your developers first.

***

## References

**Parent:** [Design token](../design-token.md)

**Also called:**

* `$type`: how the type is labelled in the [shared format for token files](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)

### Related terms and mentions

<details>

<summary>To write a token down: what does the type say, and what does it leave to the other parts? (5)</summary>

* [Option token](option-token.md): a value you can choose from. In some systems its name starts with the property, such as `colors`, even though the type says it too
* [Token description](token-description.md): an optional note on how to use the token. The type `color` fits a background, some text or a border, and a note can say which one is meant
* [Token group](token-group.md): holds related tokens together, like a folder. A type written on the group counts for the tokens inside that have none, but a group that is only called `color` gives them no type
* [Token name](token-name.md): how people and code ask for the token. When the type is stored with the token, a name does not have to begin with `color` for tools to sort it
* [Token value](token-value.md): the answer itself. The type says how to read it: `16` could be a size, or a plain number to multiply by

</details>

<details>

<summary>To choose the right type: which kind of value is it? (9)</summary>

* [Composite token](composite-token.md): one token with several values that belong together. Types such as `shadow` and `typography` are for these
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. The type `fontWeight` is about how thick its strokes are
* [Font size](../typography/font-size.md): how large text is. It is saved as a `dimension`, a number with its unit
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. It has a type of its own, `fontWeight`
* [Line height](../typography/line-height.md): a multiplier such as `1.5` has no unit, so its type is `number` and not `dimension`
* [Spacing](spacing.md): the empty space between things and inside them. An amount with a unit, such as `0.5rem`, has the type `dimension`
* [Theme dimension](theme-dimension.md): one switch, such as brand, or light and dark. The type `dimension` is something else, a size or a distance
* [Typeface](../../programming-terms/fonts/typeface.md): the design of symbols and marks. Its name, such as Inter, has the type `fontFamily`
* [Typography](../../terms/typography.md): also the name of a type in token files, for text settings that belong together: font, weight, size, line height and letter spacing

</details>

<details>

<summary>To send tokens to a tool or to code: what happens when the type is wrong or missing? (3)</summary>

* [Design system](../design-system.md): can hold hundreds of tokens. With types, people and tools can ask for all the colours at once, whatever the tokens are called
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files, with the list of types. In it, a token whose type cannot be worked out is not valid
* [Style Dictionary](style-dictionary.md): a tool engineers use to turn tokens into code. Tools like this may convert a value differently for each type, so a wrong type can change what comes out

</details>

<details>

<summary>Backlinks: 10 pages that link to Token type</summary>

**Design tokens (10):** [Composite token](composite-token.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Spacing](spacing.md) · [Style Dictionary](style-dictionary.md) · [Theme dimension](theme-dimension.md) · [Token description](token-description.md) · [Token group](token-group.md) · [Token name](token-name.md) · [Token value](token-value.md)

</details>

### Further learning

* Code & specs: [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/)
* Resource library: [A new approach to naming design tokens (Sam Gordashko)](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)

## Cited sources

1. "every design token MUST use one of these types." - Design Tokens Format Module 2025.10, 8. Types (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-types](https://www.designtokens.org/tr/2025.10/format/#x8-types)
2. "Foundation : The type of visual design attribute or foundational style, such as color, elevation, or space." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
3. "color.icon.success" - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
4. "Category - The category of the token's output. For example: "color" for hex values, "size" for pixels, or "duration" for seconds." - Design tokens, Cloudscape Design System (AWS) [https://cloudscape.design/foundation/visual-foundation/design-tokens/](https://cloudscape.design/foundation/visual-foundation/design-tokens/)
5. "color > background > input > disabled" - Design tokens, Cloudscape Design System (AWS) [https://cloudscape.design/foundation/visual-foundation/design-tokens/](https://cloudscape.design/foundation/visual-foundation/design-tokens/)
6. "$layer-01 Container color on $background" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
7. "Tools MUST NOT attempt to guess the type of a token by inspecting the contents of its value." - Design Tokens Format Module 2025.10, 5.2.2 Type (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
8. "A token's type can be specified by the optional $type property." - Design Tokens Format Module 2025.10, 5.2.2 Type [https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type](https://www.designtokens.org/tr/2025.10/format/#x5-2-2-type)
9. "Translation tools MAY need to convert or format tokens differently depending on their type." - Design Tokens Format Module 2025.10, 8. Types [https://www.designtokens.org/tr/2025.10/format/#x8-types](https://www.designtokens.org/tr/2025.10/format/#x8-types)
10. "Did you know when design tokens were first making their way into the world, they only consisted of their name and value?" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
11. "Required", "Describe the type of value" - Theo 4.0.1, README, Salesforce (published 2 September 2015) [https://unpkg.com/theo@4.0.1/README.md](https://unpkg.com/theo@4.0.1/README.md)
12. "When all the tokens are in a long list, keeping things consistent really helped the engineers and the system stay organized, all color tokens could be grouped together by their name." - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
13. "Now with the new addition of token type as a property, having the property at the beginning of the name in a very consistent place for all tokens is not a requirement. Engineers can group, sort, or filter by token type!" - Sam Gordashko, A new approach to naming design tokens [https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens](https://samiamdesigns.substack.com/p/a-new-approach-to-naming-design-tokens)
14. "The value MUST be an object containing a numeric value (integer or floating-point) and unit of measurement ("px" or "rem")." - Design Tokens Format Module 2025.10, 8.2 Dimension (a requirement) [https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension](https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension)
15. "Example uses for number tokens are gradient stop positions or unitless line heights." - Design Tokens Format Module 2025.10, 8.7 Number [https://www.designtokens.org/tr/2025.10/format/#x8-7-number](https://www.designtokens.org/tr/2025.10/format/#x8-7-number)
16. "Shadow styles are therefore combinations of values that follow a pre-defined structure. In other words, shadow styles are themselves a type. Types like this are called composite types." - Design Tokens Format Module 2025.10, 9. Composite types [https://www.designtokens.org/tr/2025.10/format/#x9-composite-types](https://www.designtokens.org/tr/2025.10/format/#x9-composite-types)
