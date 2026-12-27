---
term: Mode
slug: mode
aliases:
  - variable mode
  - color mode
keywords:
  - variable mode
  - color mode
  - prefers-color-scheme
tags:
  - design-system
level: foundational
depth: deep
summary: "A mode is one of the sets of values you can switch between, where the names stay the same and the values change."
tool_names:
  figma: Mode
  css: prefers-color-scheme
related:
  - theme
  - variable-collection
  - figma-variable
  - design-token
  - variant
child_of: variable-collection
contrasts_with:
  - theme
  - variant
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "prefers-color-scheme (MDN Web Docs)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme
    type: code
  - title: "Modes for variables (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables
    type: design-tool
license: CC-BY-4.0
---

# Mode

## Definition

A mode is one of the sets of values you can switch between, where the names stay the same and the values change.

Light mode and dark mode are the ones most people know. The word is close to [theme](../theme.md), which means the styling decisions for one context, and some teams use the two words for the same thing. In Figma, a mode is part of a [variable collection](variable-collection.md), a group of related variables, and it holds one value for each [variable](../figma-variable.md) in that collection.<sup>1</sup>

### Why it matters in design systems

Phones and computers have a setting for light or dark. Turn it on and every app that supports it changes, while the buttons and the words stay where they are. Each of those two looks is a mode. To design for them, each colour needs a name that stays put and two values behind it, one for each mode.

Without modes, you would draw every screen twice, once for light and once for dark, and every later change would have to be made in both. With modes, you draw the screen once and switch it. The names on the screen stay the same, and the values behind them change.

For a design system, the set of related systems that manage a team's design decisions, that means one button can work in light mode and in dark mode. A mode still takes work. Someone on the team has to choose the value for each name in each mode, such as which grey the text uses on a dark page.

### How teams do it

These published design systems all offer light and dark. They describe it in different ways.

| Design system | How it describes light and dark |
| --- | --- |
| [Primer](https://primer.style/product/getting-started/figma/), by GitHub | As a light mode and a dark mode<sup>2</sup> |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | As modes that are examples of theming, along with high contrast<sup>3</sup> |
| [Dialtone](https://dialtone.dialpad.com/guides/theme-and-mode/), by Dialpad | Mode is one of four kinds of theming,<sup>4</sup> and it is the one for light and dark<sup>5</sup> |
| [Carbon](https://carbondesignsystem.com/elements/themes/overview/), by IBM | As four themes with names of their own: White, Gray 10, Gray 90 and Gray 100<sup>6</sup> |

The word also means something slightly different at each level.

| Level | What a mode is there |
| --- | --- |
| Everyday talk | A look you can turn on, such as dark mode. |
| Token files | One set of values for the same [design token](../design-token.md) names. The [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md), a W3C community group, calls this a context and gives light mode and dark mode as examples.<sup>7</sup> |
| Figma | A column of values in a variable collection. |
| CSS, the code that styles web pages | The reader's own preference for light or dark, which a website can detect with `prefers-color-scheme`.<sup>8</sup> |

### Common mistake

Thinking that modes are only for light and dark. The same switch works for anything where the names stay the same and the values change. Figma's own suggestions include [high contrast colours](accessibility.md),<sup>9</sup> text in different [languages](../../language-terms/linguistics/language.md),<sup>10</sup> and [spacing](../design-tokens/spacing.md) for different device sizes.<sup>11</sup> If you only plan for light and dark, you may put every value in one collection. Then each new language or [screen size](../design-tokens/breakpoint.md) has to be multiplied by light and dark. Keep things that switch separately in separate collections.

### Future friendly approach to modes

**Think of a mode as how you switch, and a [theme](../theme.md) as the styling decisions you switch to.** Styling decisions still count as a theme for us when there is only one set and nothing to switch. If your team uses one word for both, that can work too, as long as everyone knows which one you mean.

Here is a made-up collection in Figma with two modes. Each row is a variable and each mode is a column.

| Variable | `light-mode` | `dark-mode` |
| --- | --- | --- |
| `page/background` | `#ffffff`, white | `#111111`, almost black |
| `page/text` | `#202020`, a very dark grey | `#eeeeee`, a very light grey |

A frame that uses both variables is white with dark text. Switch the frame to `dark-mode` and it is almost black with light text. The names `page/background` and `page/text` did not change, so nothing in the frame had to be edited.

A new mode does not arrive ready, though. Figma copies the values from the first column into it,<sup>12</sup> so someone on the team has to choose what changes.

To try this in your own file, start here.

* **Put the usual one first.** In Figma the left-most column is the default mode.<sup>13</sup> A design uses it until someone chooses another, so moving the columns around can change designs that nobody touched.
* **Check your Figma plan.** You need a Professional, Education, Organization, Government or Enterprise plan to use modes in Figma.<sup>14</sup>
* **Know what a layer is following.** In Figma a layer is set to Auto at first, which means it takes the mode of the container it sits in.<sup>15</sup> If one card stays light on a dark page, check whether a mode was set on the card itself.
* **Name each mode for what people are choosing.** `light-mode` and `dark-mode` tell you which one is active. `Mode 1` and `Mode 2` do not.

***

## References

**Parent:** [Variable collection](variable-collection.md)

**Also called:**

* Variable mode: another name for it in Figma, as in [its overview of variables](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
* Context: the word in [the shared format for token files](https://www.designtokens.org/tr/2025.10/resolver/), for one set of values

### Related terms and mentions

<details>

<summary>To say what you are switching: a mode, a theme or a variant? (4)</summary>

* [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md): writes a shared format for token files. It calls a set of values a context, so look for that word in the files
* [Theme](../theme.md): the styling decisions for one context. Some teams use "theme" and "mode" for the same thing, and here a mode is how you switch to those decisions
* [Theme dimension](../design-tokens/theme-dimension.md): one switch, such as light and dark, or brand. Each option in the switch can be a mode in Figma
* [Variant](variant.md): one version of a component, such as the small button. You pick a variant for one copy of the component, and a mode switches the values of variables

</details>

<details>

<summary>To set up a mode in Figma: what holds the values? (3)</summary>

* [Design token](../design-token.md): a design decision written down with a name. The name is the same in every mode, and only the value is different
* [Extended collection](extended-collection.md): a collection that follows a parent. It gets its modes from the parent, and you cannot add one there
* [Figma variable](../figma-variable.md): a value saved under a name. It holds one value for each mode in its collection

</details>

<details>

<summary>To use modes for more than light and dark: what else can switch? (5)</summary>

* [Accessibility](accessibility.md): whether people with disabilities can use what you make. High contrast colours can be a mode
* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes. If sizes and colours are in one collection, every screen size needs a mode for light and a mode for dark
* [Language](../../language-terms/linguistics/language.md): the words on a screen can be values too, so one design can be checked in English and in French
* [Line height](../typography/line-height.md): how much space each line of text takes up. It changes with the mode only when it comes from a variable, and a value such as 1.5 can arrive in Figma as 1.5 pixels, so check it. A percentage typed into a text style stays the same in every mode, so if Thai text needs a higher one than English text, make another text style for it
* [Spacing](../design-tokens/spacing.md): the empty space around things and between them. It can have one value for a phone and another for a desktop

</details>

<details>

<summary>To switch a screen: what changes, and what does not? (2)</summary>

* [Component](../component.md): a reusable piece of an interface. One button can work in light mode and in dark mode when its colours are variables with a value for each
* [CSS](../../programming-terms/css.md): the code that styles web pages. A website can check whether a reader's device is set to light or dark, with `prefers-color-scheme`. The mode in your design file does not decide that

</details>

<details>

<summary>Backlinks: 21 pages that link to Mode</summary>

**Design systems (7):** [Extended collection](extended-collection.md) · [Figma variable](../figma-variable.md) · [Parent component](parent-component.md) · [Style](style.md) · [Theme](../theme.md) · [Variable collection](variable-collection.md) · [Variant](variant.md)

**Design tokens (13):** [Alias token](../design-tokens/alias-token.md) · [Brand](../design-tokens/brand.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Colour ramp](../design-tokens/colour-ramp.md) · [Decision token](../design-tokens/decision-token.md) · [Density](../design-tokens/density.md) · [Design token](../design-token.md) · [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md) · [Elevation](../design-tokens/elevation.md) · [Scale](../design-tokens/scale.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Token description](../design-tokens/token-description.md) · [Token value](../design-tokens/token-value.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

</details>

### Further learning

* Code & specs: [prefers-color-scheme (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)

## Cited sources

1. "A mode is a list of values for a variable in a collection, storing one value per variable." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
2. "Primer Web provides light mode and dark mode using figma variables." - Primer in Figma, Primer (GitHub) [https://primer.style/product/getting-started/figma/](https://primer.style/product/getting-started/figma/)
3. "Light mode, dark mode, and high-contrast mode are all examples of theming." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
4. "Dialtone has four theming tiers (mode, brand, material, and contrast)" - Theme and mode, Dialtone (Dialpad) [https://dialtone.dialpad.com/guides/theme-and-mode/](https://dialtone.dialpad.com/guides/theme-and-mode/)
5. "Controls the light/dark appearance of your interface" - Theme and mode, Dialtone (Dialpad) [https://dialtone.dialpad.com/guides/theme-and-mode/](https://dialtone.dialpad.com/guides/theme-and-mode/)
6. "To use the Gray 10, Gray 90, or Gray 100 theme as your default instead of White" - Themes, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/themes/overview/](https://carbondesignsystem.com/elements/themes/overview/)
7. "describes a method to work with design tokens in multiple contexts (such as “light mode” and “dark mode” color themes)" - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
8. "The prefers-color-scheme CSS media feature is used to detect if a user has requested light or dark color themes." - prefers-color-scheme, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme)
9. "Create accessible color themes, like high contrast mode or different themes for color blindness, using color variables" - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
10. "Different languages to see how copy flows in designs" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
11. "Account for multiple device sizes, like watch, mobile, and desktop, to see how elements respond to varying spacing and padding sizes using number variables" - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
12. "Figma duplicates values from the first column to the new one." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
13. "From the variables view, the default mode of a variable collection is the left-most column." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
14. "Professional, Education, Organization, Government, and Enterprise plans" - Modes for variables, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
15. "Objects with variables have their modes set to Auto by default. This means they take on the mode of their parent container." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
