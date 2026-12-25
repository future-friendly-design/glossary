---
term: Theme dimension
slug: theme-dimension
aliases:
  - theme switch
  - theme modifier
tags:
  - design-token
level: intermediate
depth: deep
summary: "A theme dimension is one of the switches in a design system's theming, such as which brand is active, light or dark mode, or density."
related:
  - theme
  - mode
  - density
  - brand
  - variable-collection
child_of: theme
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Design Tokens Resolver Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/resolver/
    type: code
  - title: "Modes for variables (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables
    type: design-tool
license: CC-BY-4.0
---

# Theme dimension

## Definition

A theme dimension is one of the switches in a design system's theming, such as which brand is active, light or dark mode, or density.

Each switch has a set of options, and one option is on at a time. A [theme](../theme.md) is the styling decisions for one context, such as brand A or dark mode, so each option is a theme, and the theme dimension is the switch they belong to. "Dimension" here means a side of the problem you can look at separately. When a [design system](../design-system.md), a set of related systems that manage design decisions, has several of these switches at once, that is called multidimensional theming. Multidimensional means having many different features, facets, elements or factors.

### Why it matters in design systems

Think about the phone in your hand. You can turn on dark mode, and you can change the [language](../../language-terms/linguistics/language.md). Neither one cancels the other. Those are two switches, and both are on at the same time.

Products need more of these as a business grows. You want to flip a switch for which [brand](brand.md) is active, see that brand in light or dark mode, and then see a high contrast version of it. Each of those is a separate question with its own list of answers. If you treat them as one long list of themes, you have to make a new theme for every mix.

The mixes add up quickly, because you multiply them. The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group that writes a shared file format for [design tokens](../design-token.md), gives this example: three switches with 4, 3 and 2 options can produce 24 results.<sup>1</sup> Kept as separate switches, that is only 9 sets of decisions to look after.

Many of these switches are never seen by the person using the product. Dark mode is often theirs to choose. The brand, the platform (such as iOS or Android) and the [screen size](breakpoint.md) are usually set by the team or the code.

### Examples

Future Friendly UI, Sam Gordashko's design system, has five theme dimensions.

| Theme dimension | Its options | What it changes |
| --- | --- | --- |
| Brand | `future-friendly-ui`, `white-label` | Colours, [typefaces](../../programming-terms/fonts/typeface.md) and shape. Here `white-label` is the name of a brand theme, and [White-label](white-label.md) explains the wider term |
| Colour mode | `light-mode`, `dark-mode` | Which colours are used for each job |
| Screen size | `mobile`, `desktop` | The size of headings, among other things |
| [Density](density.md) | `classic` | [Spacing](spacing.md). There is one option so far, so there is nothing to switch yet |
| Language | `en`, `fr`, `de`, `nl`, `uk` | The typeface a language needs, among other things. These are the codes for English, French, German, Dutch and Ukrainian |

Multiply the options, 2 × 2 × 2 × 1 × 5, and you get 40 combinations. Nobody designed 40 versions. The design system holds the 12 options, and the software puts them together.

### Also called

| Name | What to know |
| --- | --- |
| Theme switch | The plainest name, because it says what you do with it. |
| Layer of theming | Used when you add one switch on top of another, such as high contrast on top of light and dark. |
| Modifier | The word in the Design Tokens Community Group's document for theming. Each option is called a context.<sup>2</sup> |
| Variable collection with modes | How it is often set up in Figma. The [collection](../design-systems/variable-collection.md), a group of related variables, is the switch, and each [mode](../design-systems/mode.md) is one option. |

Watch out for the word dimension by itself. In a token file, where design tokens are written down, `dimension` is a [token type](token-type.md) for a distance, such as a width or a height.<sup>3</sup> A dimension token holds a measurement. A theme dimension holds a set of themes.

### Common mistake

Thinking of themes as rows and columns in a spreadsheet. Variables in Figma sit in a grid, so it is natural to ask, "Is that just an extra column or an extra row?" The grid works for light and dark. Then you add a second brand, a compact version and another platform, and you can no longer tell where anything goes. The problem has many sides and the grid has two. Draw it as a map first, with one box for each switch and lines to the decisions it changes. Decide where it lives in your tool after that.

### In practice

* **Write down what each switch is, and what it is not.** Take density. Is it only spacing, or does it change [line height](../typography/line-height.md) too? Two people on the same team will often give different answers. It is cheaper to find that out on a sticky note than in a finished file.
* **Try to give each decision to one switch.** The Design Tokens Community Group advises this too, because overlap is harder to think about and leads to mistakes.<sup>4</sup> If the brand and the colour mode both set the same button colour, whichever one is applied last wins. A brand can still have its own light and dark colours, as long as only one switch chooses between them.
* **Think about who is flipping the switches.** A designer with a deadline wants to turn on their brand and have the colour, typeface and shape all follow. Put the decisions that always change together behind one switch, even if that is more work for the people who maintain it.

***

### Related terms and mentions

[Brand](brand.md) · [Breakpoint](breakpoint.md) · [Density](density.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Language](../../language-terms/linguistics/language.md) · [Line height](../typography/line-height.md) · [Mode](../design-systems/mode.md) · [Spacing](spacing.md) · [Theme](../theme.md) · [Token type](token-type.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Variable collection](../design-systems/variable-collection.md) · [White-label](white-label.md) · [Design tokens](./)

### Further reading

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)

### Sources

1. "If a document had 3 modifiers with 4, 3, and 2 contexts respectively, that resolver may produce 24 resolutions, or 4 × 3 × 2." - Design Tokens Resolver Module 2025.10, Resolution count [https://www.designtokens.org/tr/2025.10/resolver/#resolution-count](https://www.designtokens.org/tr/2025.10/resolver/#resolution-count)
2. "A modifier MUST declare a contexts map of a string value to an array of token sources." - Design Tokens Resolver Module 2025.10, Contexts [https://www.designtokens.org/tr/2025.10/resolver/#contexts](https://www.designtokens.org/tr/2025.10/resolver/#contexts)
3. "Represents an amount of distance in a single dimension in the UI, such as a position, width, height, radius, or thickness." - Design Tokens Format Module 2025.10, Dimension [https://www.designtokens.org/tr/2025.10/format/#dimension](https://www.designtokens.org/tr/2025.10/format/#dimension)
4. "Making modifiers orthogonal as much as possible reduces cognitive load and reduces user error." - Design Tokens Resolver Module 2025.10, Orthogonality [https://www.designtokens.org/tr/2025.10/resolver/#orthogonality](https://www.designtokens.org/tr/2025.10/resolver/#orthogonality)
