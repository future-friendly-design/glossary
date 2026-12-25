---
term: Theme
slug: theme
aliases:
  - theming
tags:
  - design-system
level: foundational
depth: deep
summary: "A theme defines the styling decisions applied to the graphic elements of an interface that shape the look and feel of websites and software applications within a specific context, such as a brand, platform, or user preference."
related:
  - design-system
  - design-token
  - token-structure
  - mode
  - variable-collection
  - figma-variable
  - extended-collection
child_of: design-system
contrasts_with:
  - extended-collection
  - mode
status: voice-passed
version_added: 0.1
updated: 2026-12-24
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

# Theme

## Definition

A theme defines the styling decisions applied to the graphic elements of an interface that shape the look and feel of websites and software applications within a specific context, such as a brand, platform, or user preference.

A theme is part of a [design system](design-system.md), a set of related systems that manage the design decisions shared across teams, tools and technologies. In the system those decisions are written as [design tokens](design-token.md), and the theme decides which value each token has in one context. Some themes are controlled by the person using the product, such as dark mode. Others happen under the hood, such as the change of layout between a phone and a desktop. The decisions that are always there are still a theme, even if nobody can switch them.

### Why it matters in design systems

You have probably switched an app to dark mode. The buttons and the text stay where they were, and the colours change. That is one theme being swapped for another.

It is easy to stop there and think theming only means light and dark. It can be a lot more than that. A theme can carry the colours and corners of a [brand](design-tokens/brand.md), how tight or roomy the [spacing](design-tokens/spacing.md) is, the sizes used on a small screen, or the [typeface](../programming-terms/fonts/typeface.md) a [language](../language-terms/linguistics/language.md) needs.

This is how a design system grows. You want to have one button, and turn on the theme for brand A or brand B. Without themes you build and maintain a second button. Theming unlocks scaling in design systems, and design tokens help you scale theming.

It works because the [token names](design-tokens/token-name.md) stay the same and the values change. The button asks for the same [decision token](design-tokens/decision-token.md) every time, and the theme that is turned on supplies the value. That makes your [token structure](design-tokens/token-structure.md), how your design decisions are organized and named, the key to theming.

The word is used at three levels, so check which one people mean.

| Level | What a theme is there |
| --- | --- |
| Design decision | The styling decisions for one context, such as "dark mode" or "brand A". |
| Token files | A set of values for the same token names. The [Design Tokens Community Group](design-tokens/design-tokens-community-group.md), a W3C community group, has a separate document for this. It lists theming as one reason a token needs more than one value,<sup>1</sup> and it calls each alternative a context.<sup>2</sup> |
| Figma | Figma has [variables](figma-variable.md), the values it stores, and [modes](design-systems/mode.md), the sets of those values you can switch between. Its help pages name light and dark colour themes as one use for modes.<sup>3</sup> |

### Examples

These tokens come from Future Friendly UI, Sam Gordashko's design system. Each one has a single name and a different value in each theme. The typefaces shown are the ones in its brand named `white-label`.

| Token name | In one theme | In another theme |
| --- | --- | --- |
| `mode-color.neutral.on-theme.solid-standard-styling.container` | Light mode: `#202020`, a very dark grey | Dark mode: `#eeeeee`, a very light grey |
| `language.font-family.body` | English: Inter | Ukrainian: Noto Sans |

The first token is the background of a solid, neutral element, such as a dark button on a light page. In dark mode it turns light so that it still stands out. The second is the typeface for body text, the ordinary reading text on a page. The person reading chooses a language, and the typeface comes along with it.

Both themes can be on at once. Someone can read in Ukrainian in dark mode, so the [component](component.md), a part you reuse such as a button, takes its colour from one theme and its typeface from the other.

### Also called

| Name | What to know |
| --- | --- |
| Theming | The work of making themes and switching between them. |
| Mode | Often used for the same thing in "dark mode". In Figma a mode is a set of values inside a [variable collection](design-systems/variable-collection.md), a group of related variables. |
| Color scheme | The words CSS, the code that styles web pages, uses for light and dark only. A page can check `prefers-color-scheme` to find out which one a person has asked for.<sup>4</sup> |
| Context | The word in the community group's document for one alternative set of tokens.<sup>5</sup> |

### Common mistake

Putting a theme's own content in the token name. Each theme gives its own value to the same token names, so the names have to stay the same. If brand A's colour token is called `apple-color` and brand B's is called `berry-color`, theme switching no longer works, because the button would have to ask for a different name each time. Name the token for the job it does, and let each brand give that one name its own value.

### In practice

* **List what changes, then what changes it.** Write down everything that can change the look of your product, such as brand, light or dark, [screen size](design-tokens/breakpoint.md), [density](design-tokens/density.md) and language. Then note which decisions each one touches. That list tells you which themes you need before you build any of them.
* **Test themes together.** A label that fits in one language at a roomy density can be cut off in another language at a tight one. Check the combinations people will really use, not one theme at a time.
* **Look for where the theme is applied.** When one card on a screen has the wrong colours, a theme has often been set on that card, and it no longer follows the page around it. Remove the setting there before you change any values.

***

### Related terms and mentions

[Accessibility](design-systems/accessibility.md) · [Alias token](design-tokens/alias-token.md) · [Brand](design-tokens/brand.md) · [Breaking change](breaking-change.md) · [Breakpoint](design-tokens/breakpoint.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Component](component.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composite token](design-tokens/composite-token.md) · [Decision token](design-tokens/decision-token.md) · [Density](design-tokens/density.md) · [Design system](design-system.md) · [Design token](design-token.md) · [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) · [Emphasis](design-tokens/emphasis.md) · [Extended collection](design-systems/extended-collection.md) · [Figma variable](figma-variable.md) · [Interaction state](design-systems/interaction-state.md) · [Language](../language-terms/linguistics/language.md) · [Mode](design-systems/mode.md) · [Option token](design-tokens/option-token.md) · [Parent component](design-systems/parent-component.md) · [Scale](design-tokens/scale.md) · [Source of truth](source-of-truth.md) · [Spacing](design-tokens/spacing.md) · [Style](design-systems/style.md) · [Text style](design-systems/text-style.md) · [Theme dimension](design-tokens/theme-dimension.md) · [Token description](design-tokens/token-description.md) · [Token group](design-tokens/token-group.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [Token value](design-tokens/token-value.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Validation state](design-systems/validation-state.md) · [Variable collection](design-systems/variable-collection.md) · [White-label](design-tokens/white-label.md) · [Design systems](design-systems/)

### Further reading

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)

### Sources

1. "Theming, such as light mode, dark mode, and high contrast color modes" - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
2. "A modifier MUST declare a contexts map of a string value to an array of token sources." - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
3. "Different color themes, like light and dark modes" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
4. "The prefers-color-scheme CSS media feature is used to detect if a user has requested light or dark color themes." - prefers-color-scheme, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme)
5. "A modifier SHOULD have two or more contexts, since one is the equivalent of a set." - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
