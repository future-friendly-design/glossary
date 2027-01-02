---
term: Theme dimension
slug: theme-dimension
aliases:
  - theme switch
  - theme modifier
keywords:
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
updated: 2027-01-02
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

Think about the phone in your hand. You can turn on dark mode, and you can change the [language](../../language-terms/linguistics/language.md). Neither one cancels the other. Those are two switches, and both are on at the same time. In a [design system](../design-system.md), the set of related systems that manage a team's design decisions, each switch like that is a theme dimension.

Products often need more of these as a business grows. You want to flip a switch for which [brand](brand.md) is active, see that brand in light or dark mode, and then see a high contrast version of it. Each of those is a separate question with its own list of answers. If you put all the answers in one long list, and any of them can go together, you have to make a new theme, a full set of styling decisions, for every mix.

The mixes add up quickly, because you multiply them. The [Design Tokens Community Group](design-tokens-community-group.md), a W3C community group that writes a shared file format for [design tokens](../design-token.md), which are named design decisions, gives this example: three switches with 4, 3 and 2 options can produce 24 results.<sup>1</sup> Kept as separate switches, that is only 9 sets of decisions to look after. A new brand is then one more set, and it can mix with the modes you already have.

Many of these switches are never seen by the person using the product. Dark mode is often theirs to choose. The brand, the [platform](../design-systems/platform.md) (such as iOS or Android) and the [screen size](breakpoint.md) are usually set by the team or the code.

### How teams do it

These published design systems split their theming into different switches. None of these pages uses the words "theme dimension", so the table shows what each one has.

| Design system | Its switches |
| --- | --- |
| [Dialtone](https://dialtone.dialpad.com/guides/theme-and-mode/), by Dialpad | Four, which it calls theming tiers: mode, brand, material and contrast.<sup>2</sup> Mode is light or dark, and material changes the tint of the greys |
| [Spectrum Web Components](https://opensource.adobe.com/spectrum-web-components/tools/theme/), by Adobe | Three: system, which chooses between versions such as `spectrum` and `express`, colour, which is light or dark, and scale, which is medium or large<sup>3</sup> |
| [Mística](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md), by Telefónica | Skin, which is the brand's look, colour scheme, which is light, dark or automatic, and density, which is `cozy` or `compact`<sup>4</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/overview/), by IBM | One list of four ready-made themes. Two are light, White and Gray 10, and two are dark, Gray 90 and Gray 100<sup>5</sup> |

One list, as in Carbon, is simple when there are only a few themes. Separate switches help when the choices have to mix.

### Common mistake

Thinking of themes as rows and columns in a spreadsheet. Variables in Figma sit in a grid, so it is natural to ask, "Is that just an extra column or an extra row?" The grid works for light and dark. Then you add a second brand, a compact version and another platform, and you can no longer tell where anything goes. The problem has many sides and the grid has two. Draw it as a map first, with one box for each switch and lines to the decisions it changes. Decide where it lives in your tool after that.

### Future friendly approach to theme dimensions

**Give each question its own switch.** Which brand? Light or dark? How big is the screen? Future Friendly UI, Sam Gordashko's design system, has five theme dimensions.

| Theme dimension | Its options | What it changes |
| --- | --- | --- |
| Brand | `future-friendly-ui`, `white-label` | Colours, [typefaces](../../programming-terms/fonts/typeface.md) and shape. Here `white-label` is the name of a brand theme, and [White-label](white-label.md) explains the wider term |
| Colour mode | `light-mode`, `dark-mode` | Which colours are used for each job |
| Screen size | `mobile`, `desktop` | The size of headings, among other things |
| [Density](density.md) | `classic` | [Spacing](spacing.md). There is one option so far, so there is nothing to switch yet |
| Language | `en`, `fr`, `de`, `nl`, `uk` | The typeface and the [weights](../../programming-terms/fonts/font-weight.md) a language needs, among other things. These are the codes for English, French, German, Dutch and Ukrainian |

Multiply the options, 2 × 2 × 2 × 1 × 5, and you get 40 combinations. Nobody designed 40 versions. The design system holds the 12 options, and the software puts them together.

When you plan your own switches, try this.

* **Write down what each switch is, and what it is not.** Take density. Is it only spacing, or does it change [line height](../typography/line-height.md) too? Two people on the same team will often give different answers. It is cheaper to find that out on a sticky note than in a finished file.
* **Try to give each decision to one switch.** The Design Tokens Community Group advises this too, because overlap is harder to think about and leads to mistakes.<sup>6</sup> If the brand and the colour mode both set the same button colour, whichever one is applied last wins. A brand can still have its own light and dark colours, as long as only one switch chooses between them.
* **Think about who is flipping the switches.** A designer with a deadline wants to turn on their brand and have the colour, typeface and shape all follow. Put the decisions that always change together behind one switch, even if that is more work for the people who maintain it.

***

## References

**Parent:** [Theme](../theme.md)

**Also called:**

* Modifier: the word in the [Design Tokens Community Group's document about theming](https://www.designtokens.org/tr/2025.10/resolver/#contexts). It calls each option a context
* Theming tier: the name in [Dialtone](https://dialtone.dialpad.com/guides/theme-and-mode/), a design system by Dialpad

### Related terms and mentions

<details>

<summary>To list your switches: what can change on its own? (6)</summary>

* [Brand](brand.md): one kind of theme. As a switch of its own, it lets a new brand mix with the light and dark modes you already have
* [Breakpoint](breakpoint.md): the width at which a design changes. The person using the product does not choose it, because the code switches when the width changes
* [Density](density.md): how tight or roomy the spacing in an interface is. Teams disagree on what it covers, so write down whether text and icons change too
* [Language](../../language-terms/linguistics/language.md): when somebody chooses Ukrainian, the typeface can change too. The same person may want dark mode, so language and colour mode need separate switches
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between. Light and dark are the options, and colour mode is the switch
* [Platform](../design-systems/platform.md): an environment that apps are built for, such as Android or iOS. It is usually set by the team or the code, and not by the person using the product

</details>

<details>

<summary>To give each decision to one switch: what does each one change? (5)</summary>

* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. In this example the language decides it, together with the typeface
* [Line height](../typography/line-height.md): how much space each line of text takes up. Before you build a density switch, ask if it changes with density, because people on one team can disagree
* [Spacing](spacing.md): the empty space between things and inside them. Density and screen size can both change it, so decide which switch controls which spaces
* [Typeface](../../programming-terms/fonts/typeface.md): the design of symbols and marks. A team can choose one for a brand and another for a language, so decide which switch has the last word
* [White-label](white-label.md): a design system that could work for any brand. The word can also be the name of one brand theme, as in Future Friendly UI, so check which one people mean

</details>

<details>

<summary>To build the switches: how are they stored? (6)</summary>

* [Design system](../design-system.md): separate switches help its team when the choices have to mix. With only a few themes, one list can be simpler
* [Design token](../design-token.md): a design decision with a name. The name stays the same, and the option that is on supplies the value
* [Design Tokens Community Group](design-tokens-community-group.md): writes the shared format for token files. Its example has switches with 4, 3 and 2 options: 24 results, from only 9 sets of decisions
* [Systems map](../systems-thinking/systems-map.md): a drawing of the parts and how they are connected. Draw the switches and the decisions they change before you put them in the rows and columns of a tool
* [Token type](token-type.md): says what kind of value a token holds. One type is called `dimension`, and it is a size or a distance, and not a switch
* [Variable collection](../design-systems/variable-collection.md): a group of related variables in Figma. One collection can be the switch, and its modes are the options

</details>

<details>

<summary>Backlinks: 13 pages that link to Theme dimension</summary>

**Design tokens (7):** [Brand](brand.md) · [Breakpoint](breakpoint.md) · [Density](density.md) · [Design token](../design-token.md) · [Design Tokens Community Group](design-tokens-community-group.md) · [Token type](token-type.md) · [White-label](white-label.md)

**Design systems (4):** [Mode](../design-systems/mode.md) · [Platform](../design-systems/platform.md) · [Theme](../theme.md) · [Variable collection](../design-systems/variable-collection.md)

**Systems thinking (2):** [Systems map](../systems-thinking/systems-map.md) · [Systems thinking](../systems-thinking/systems-thinking.md)

</details>

### Further learning

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)

## Cited sources

1. "If a document had 3 modifiers with 4, 3, and 2 contexts respectively, that resolver may produce 24 resolutions, or 4 × 3 × 2." - Design Tokens Resolver Module 2025.10, Resolution count [https://www.designtokens.org/tr/2025.10/resolver/#resolution-count](https://www.designtokens.org/tr/2025.10/resolver/#resolution-count)
2. "Dialtone has four theming tiers (mode, brand, material, and contrast) overlaid on a core token bundle that loads once." and "Retints the neutral" - Theme and mode, Dialtone (Dialpad) [https://dialtone.dialpad.com/guides/theme-and-mode/](https://dialtone.dialpad.com/guides/theme-and-mode/)
3. "System: spectrum, express, spectrum-two" and "Color: light, dark" and "Scale: medium, large" - Theme, Spectrum Web Components (Adobe) [https://opensource.adobe.com/spectrum-web-components/tools/theme/](https://opensource.adobe.com/spectrum-web-components/tools/theme/)
4. "determines the look and feel used by the lib (colors, font weight, etc)." and "used to enable/disable the dark mode support." and "The compact density uses smaller spacing, text presets and border radii." - Theme config, Mística (Telefónica) [https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md)
5. "There are two default light themes and two default dark themes. The light themes are based on White and Gray 10 backgrounds, and the dark themes use Gray 100 and Gray 90 backgrounds." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
6. "Making modifiers orthogonal as much as possible reduces cognitive load and reduces user error." - Design Tokens Resolver Module 2025.10, Orthogonality [https://www.designtokens.org/tr/2025.10/resolver/#orthogonality](https://www.designtokens.org/tr/2025.10/resolver/#orthogonality)
