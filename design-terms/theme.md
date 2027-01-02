---
term: Theme
slug: theme
aliases:
  - theming
keywords:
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

# Theme

## Definition

A theme defines the styling decisions applied to the graphic elements of an interface that shape the look and feel of websites and software applications within a specific context, such as a brand, platform, or user preference.

A [platform](design-systems/platform.md) is an environment that apps are built for, such as Android or iOS. A theme can be part of a [design system](design-system.md), a set of related systems that manage the design decisions shared across teams, tools and technologies. In a design system, those decisions are often written as [design tokens](design-token.md), and the theme decides which value each token has in one context. Some themes are controlled by the person using the product, such as dark mode. Others happen under the hood, such as the change of layout between a phone and a desktop. The width where that change happens is called a [breakpoint](design-tokens/breakpoint.md).

### Why it matters in design systems

You have probably switched an app to dark mode. The buttons and the text stay where they were, and the colours change. That is one theme being swapped for another. A theme is a set of styling decisions for one context, such as dark mode or a [brand](design-tokens/brand.md).

Say a company has two brands, and each one needs the same button in its own colour. Without themes, a team can end up building and maintaining a second button. Every fix then has to be made twice, and over time the two buttons stop behaving the same. With themes, there is one button. You turn on the theme for brand A or brand B, and the button takes that brand's colours.

It is easy to think theming only means light and dark. It can be a lot more than that. A theme can carry the colours and corners of a brand, how tight or roomy the [spacing](design-tokens/spacing.md) is, the sizes used on a small screen, or the [typeface](../programming-terms/fonts/typeface.md) a [language](../language-terms/linguistics/language.md) needs. That lets a [design system](design-system.md) serve more brands and more people without building each part again.

### How teams do it

These design systems and tools all have themes. They count different things as a theme.

| Who | What a theme is there | What can be a theme |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/foundations/tokens/design-tokens) | A collection of token values for a certain look or style<sup>1</sup> | Light, dark and high contrast,<sup>2</sup> and also spacing, less motion or type<sup>3</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/overview/), by IBM | A collection of colours<sup>4</sup> | Two light themes and two dark ones<sup>5</sup> |
| [Dialtone](https://dialtone.dialpad.com/guides/theme-and-mode/), by Dialpad | Layers placed over one core set of tokens | Mode, brand, material and contrast<sup>6</sup> |
| [Penpot](https://help.penpot.app/user-guide/design-systems/design-tokens/), a design tool | A way to set up tokens for one context | A brand or a mode, for example.<sup>7</sup> More than one can be on at the same time<sup>8</sup> |

The word is also used at three levels, so check which one people mean.

| Level | What a theme is there |
| --- | --- |
| Design decision | The styling decisions for one context, such as "dark mode" or "brand A". |
| Token files | A set of values for the same token names. The [Design Tokens Community Group](design-tokens/design-tokens-community-group.md), a W3C community group, has a separate document for this. It lists theming as one reason a token needs more than one value,<sup>9</sup> and it calls each alternative a context.<sup>10</sup> |
| Figma | Figma has [variables](figma-variable.md), the values it stores, and [modes](design-systems/mode.md), the sets of those values you can switch between. Its help pages name light and dark colour themes as one use for modes.<sup>11</sup> |

### Common mistake

Putting a theme's own content in the token name. Each theme gives its own value to the same token names, so the names have to stay the same. If brand A's colour token is called `apple-color` and brand B's is called `berry-color`, theme switching no longer works, because the button would have to ask for a different name each time. Name the token for the job it does, and let each brand give that one name its own value.

### Future friendly approach to themes

**Build one button, and turn on the theme for brand A or brand B.** This is how a design system supports growth. Theming unlocks [scaling](systems-thinking/scaling.md) in design systems, and design tokens help you scale theming.

It works because the [token names](design-tokens/token-name.md) stay the same and the values change. The button asks for the same [decision token](design-tokens/decision-token.md) every time, and the theme that is turned on supplies the value. That makes your [token structure](design-tokens/token-structure.md), how your design decisions are organized and named, the key to theming.

We also count the decisions that are always there as a theme, even if nobody can switch them.

These tokens come from Future Friendly UI, Sam Gordashko's design system. Each one has a single name and a different value in each theme. The typefaces shown are the ones in its brand named `white-label`. Here that is the name of one brand, which is not the same as a [white-label](design-tokens/white-label.md) design system, one that could work for any brand.

| Token name | In one theme | In another theme |
| --- | --- | --- |
| `mode-color.neutral.on-theme.solid-standard-styling.container` | Light mode: `#202020`, a very dark grey | Dark mode: `#eeeeee`, a very light grey |
| `language.font-family.body` | English: Inter | Ukrainian: Noto Sans |

The first token is the background of a solid, neutral element, such as a dark button on a light page. In dark mode it turns light so that it still stands out. The second is the typeface for body text, the ordinary reading text on a page. The person reading chooses a language, and the typeface comes along with it.

Both themes can be on at once. Someone can read in Ukrainian in dark mode, so the [component](component.md), a part you reuse such as a button, takes its colour from one theme and its typeface from the other. Colour mode and language are two separate switches, each called a [theme dimension](design-tokens/theme-dimension.md), and each of their options is a theme.

To try this in your own system, start here.

* **List what changes, then what changes it.** Write down everything that can change the look of your product, such as brand, light or dark, [screen size](design-tokens/breakpoint.md), [density](design-tokens/density.md) and language. Then note which decisions each one touches. That list tells you which themes you need before you build any of them.
* **Test themes together.** A label that fits in one language at a roomy density can be cut off in another language at a tight one. Check the combinations people will really use, not one theme at a time.
* **Look for where the theme is applied.** When one card on a screen has the wrong colours, a theme has often been set on that card, and it no longer follows the page around it. Remove the setting there before you change any values.

#### When one setting does not suit every language

When you learn that one [typography](../terms/typography.md) setting may not suit every language, that is a signal. The decision may need to live in the part of your design tokens that changes with the active language, the one that the product is showing. In Future Friendly UI, that part is called the language theme.

It sits between the brand and the [text styles](design-systems/text-style.md). A language keeps the decisions of the brand, and overrides one only where it needs something else. For example, English, French, German and Dutch keep the typefaces of the brand, and Ukrainian overrides them with typefaces from the [Noto](../programming-terms/fonts/noto-fonts.md) family.

Of the settings of a text style, the language theme of Future Friendly UI holds the typeface and the [weight](../programming-terms/fonts/font-weight.md) today. [Letter spacing](typography/letter-spacing.md) and [line height](typography/line-height.md) come from the brand there. When a language needs another value for one of them, that setting first gets a token in the language theme. For most languages, the token points to the value of the brand. For the language that needs something else, it holds a value of its own.

Which tokens belong in it is different for each project, because it depends on the languages. To find yours:

1. **List the settings of a text style:** typeface, weight, font size, line height, letter spacing and [vertical trim](typography/vertical-trim.md).
2. **Try each setting in each language,** with real text, together with somebody who reads the language.
3. **When a language needs another value, give that setting a token in the language theme.** For the other languages, the token can point to the value of the brand.

**In Figma, not every setting can switch.** The typeface, the weight and the size can come from variables, so they can change with the mode.<sup>12</sup> A percentage that you type into a text style, for line height or letter spacing, stays the same in every mode. A number variable can switch, but Figma reads its number for letter spacing as pixels,<sup>13</sup> so the space no longer follows the [font size](typography/font-size.md). The Figma text styles of Future Friendly UI save line height and letter spacing as percentages. So in Figma, a language that needs another percentage, or another trim, needs another text style. In the code, the theme can switch both.

***

## References

**Parent:** [Design system](design-system.md)

**Also called:**

* Color scheme: the words in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme), the code that styles web pages, for light and dark only
* Context: the word in [the shared format for token files](https://www.designtokens.org/tr/2025.10/resolver/) for one set of values

### Related terms and mentions

<details>

<summary>To list your themes: what can change the look of a product? (7)</summary>

* [Brand](design-tokens/brand.md): one kind of theme. Two brands can share one button, and each brings its own colours to it
* [Breakpoint](design-tokens/breakpoint.md): the width at which a design changes. The sizes for a small screen can be a theme that nobody has to turn on
* [Density](design-tokens/density.md): how tight or roomy the spacing is. It can be a theme that people choose for themselves
* [Language](../language-terms/linguistics/language.md): the words and grammar a community uses. Text in some of them needs another typeface, so there can be a theme for a language too
* [Platform](design-systems/platform.md): an environment that apps are built for, such as Android or iOS. The colour for "something went wrong" can be the usual one on each platform
* [Spacing](design-tokens/spacing.md): the empty space around things and between them. Some of it can change with the screen, the density or the brand, and some can stay
* [Typeface](../programming-terms/fonts/typeface.md): the design of the symbols and marks of a script. A theme can bring another one. Each is drawn for some scripts, so text in another script may need its own

</details>

<details>

<summary>To switch themes: what stays the same? (5)</summary>

* [Component](component.md): a reusable piece of an interface. You build one button, and it takes the colours of the theme that is on
* [Decision token](design-tokens/decision-token.md): named for how a value is meant to be used. The button asks for this name, and the theme that is turned on gives it a value
* [Design token](design-token.md): a design decision written down with a name. A theme changes its value and not its name
* [Token name](design-tokens/token-name.md): how design and code ask for a token. When a brand's own name is in it, the other brand needs a different name, and the switch no longer works
* [Token structure](design-tokens/token-structure.md): how tokens are organized and named, often in tiers. When a name says what a value is for, a theme can change the value and leave the name

</details>

<details>

<summary>To use several themes at once: what can be combined? (2)</summary>

* [Design Tokens Community Group](design-tokens/design-tokens-community-group.md): writes a shared format for token files. In its document about theming, a brand and a dark theme can both set one colour, and the one applied last wins
* [Theme dimension](design-tokens/theme-dimension.md): one switch, such as brand, or light and dark. Each option in it is a theme, and options from two switches can be on together

</details>

<details>

<summary>To set up a theme in Figma: where do the values go? (4)</summary>

* [Extended collection](design-systems/extended-collection.md): a collection that follows a parent. It can hold the few values that are different for one brand, on some Figma plans
* [Figma variable](figma-variable.md): a value saved under a name in Figma. Only the parts of a design that use variables with a value for each mode can switch
* [Mode](design-systems/mode.md): one of the sets of values you can switch between. A theme such as dark mode can be one mode, with a value for each variable
* [Variable collection](design-systems/variable-collection.md): a group of related variables that switch together. Colours and sizes in two collections can switch apart from each other

</details>

<details>

<summary>To support another language: which settings may need another value? (8)</summary>

* [Font size](typography/font-size.md): the number that sets how large text is. If one language needs larger text, its theme can hold another value
* [Font weight](../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. In Future Friendly UI, the language theme holds it beside the typeface
* [Letter spacing](typography/letter-spacing.md): the space between the characters in a piece of text. Arabic needs zero added space, so a small space that helps in English cannot be one setting for every language
* [Line height](typography/line-height.md): how much space each line takes up. Marks that reach far up or down need more of it, so a theme for a language can hold a higher value
* [Noto fonts](../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. A theme can switch to one of its families for a language, and the product has to load that family too
* [Text style](design-systems/text-style.md): one name for all the settings of a text. Where a setting cannot switch in Figma, the language needs a text style of its own
* [Typography](../terms/typography.md): the work of deciding how text looks. Some of its decisions hold for every language, and some have to be made again for one
* [Vertical trim](typography/vertical-trim.md): cuts the text box to the height of the capitals. A language without capitals, or with marks above them, may need it off

</details>

<details>

<summary>To support more brands: what do you build only once? (2)</summary>

* [Scaling](systems-thinking/scaling.md): doing more without the same amount of extra work. With themes, a new brand can bring values and no new components
* [White-label](design-tokens/white-label.md): a design system that could work for any brand. It has one set of components, and a new client can get a theme of its own

</details>

<details>

<summary>Backlinks: 95 pages that link to Theme</summary>

**Design systems (15):** [Accessibility](design-systems/accessibility.md) · [Breaking change](breaking-change.md) · [Component](component.md) · [Design system](design-system.md) · [Extended collection](design-systems/extended-collection.md) · [Figma variable](figma-variable.md) · [Interaction state](design-systems/interaction-state.md) · [Mode](design-systems/mode.md) · [Parent component](design-systems/parent-component.md) · [Platform](design-systems/platform.md) · [Source of truth](source-of-truth.md) · [Style](design-systems/style.md) · [Text style](design-systems/text-style.md) · [Validation state](design-systems/validation-state.md) · [Variable collection](design-systems/variable-collection.md)

**Writing systems & script terms (25):** [Arabic script](../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (2):** [ISO 639](../language-terms/linguistics/iso-639.md) · [Language](../language-terms/linguistics/language.md)

**Typography (13):** [Baseline](typography/baseline.md) · [Font size](typography/font-size.md) · [Kerning](typography/kerning.md) · [Legibility](typography/legibility.md) · [Letter spacing](typography/letter-spacing.md) · [Line height](typography/line-height.md) · [Line length](typography/line-length.md) · [Readability](typography/readability.md) · [Script (typeface)](typography/script-typeface.md) · [Small caps](typography/small-caps.md) · [Tracking](typography/tracking.md) · [Vertical trim](typography/vertical-trim.md) · [x-height](typography/x-height.md)

**Design tokens (18):** [Alias token](design-tokens/alias-token.md) · [Brand](design-tokens/brand.md) · [Breakpoint](design-tokens/breakpoint.md) · [Colour ramp](design-tokens/colour-ramp.md) · [Component-specific token](design-tokens/component-specific-token.md) · [Composite token](design-tokens/composite-token.md) · [Decision token](design-tokens/decision-token.md) · [Density](design-tokens/density.md) · [Design token](design-token.md) · [Emphasis](design-tokens/emphasis.md) · [Option token](design-tokens/option-token.md) · [Scale](design-tokens/scale.md) · [Theme dimension](design-tokens/theme-dimension.md) · [Token description](design-tokens/token-description.md) · [Token name](design-tokens/token-name.md) · [Token structure](design-tokens/token-structure.md) · [Token value](design-tokens/token-value.md) · [White-label](design-tokens/white-label.md)

**Systems thinking (1):** [Scaling](systems-thinking/scaling.md)

**Programming Terms (1):** [CSS](../programming-terms/css.md)

**Font terms (13):** [Ascent and descent](../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../programming-terms/fonts/fallback-font.md) · [Faux bold](../programming-terms/fonts/faux-bold.md) · [Faux italic](../programming-terms/fonts/faux-italic.md) · [Font](../programming-terms/fonts/font.md) · [Font weight](../programming-terms/fonts/font-weight.md) · [Glyph](../programming-terms/fonts/glyph.md) · [GPOS](../programming-terms/fonts/gpos.md) · [GSUB](../programming-terms/fonts/gsub.md) · [Noto fonts](../programming-terms/fonts/noto-fonts.md) · [OpenType features](../programming-terms/fonts/opentype-features.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Variable font](../programming-terms/fonts/variable-font.md)

**Internationalization & localization terms (3):** [Case mapping](../programming-terms/internationalization-and-localization/case-mapping.md) · [Internationalization (i18n)](../programming-terms/internationalization-and-localization/internationalization.md) · [Locale](../programming-terms/internationalization-and-localization/locale.md)

**Text shaping & layout terms (1):** [Complex text layout](../programming-terms/text-shaping-and-layout/complex-text-layout.md)

**Text encoding & character terms (2):** [Combining mark](../programming-terms/text-in-software/combining-mark.md) · [Plane / Basic Multilingual Plane](../programming-terms/text-in-software/plane-bmp.md)

**Browse by topic (1):** [Typography](../terms/typography.md)

</details>

### Further learning

* Code & specs: [Design Tokens Resolver Module 2025.10](https://www.designtokens.org/tr/2025.10/resolver/)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)

## Cited sources

1. "A theme is a collection of token values designed to achieve a certain look or style." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
2. "Light mode, dark mode, and high-contrast mode are all examples of theming." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
3. "Non-color themes are also possible: think cozy/comfortable/compact views, reduced motion, or custom typography styles." - Design tokens, Atlassian Design System [https://atlassian.design/foundations/tokens/design-tokens](https://atlassian.design/foundations/tokens/design-tokens)
4. "A theme is a collection of colors designed to create a specific aesthetic." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
5. "There are two default light themes and two default dark themes." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
6. "Dialtone has four theming tiers (mode, brand, material, and contrast) overlaid on a core token bundle that loads once." - Theme and mode, Dialtone (Dialpad) [https://dialtone.dialpad.com/guides/theme-and-mode/](https://dialtone.dialpad.com/guides/theme-and-mode/)
7. "Themes are a way to configure your sets to be applied in a specific context, such as a brand, a mode or a touchpoint." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
8. "you can have more than one theme active at the same time, combining the values of the active themes." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
9. "Theming, such as light mode, dark mode, and high contrast color modes" - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
10. "A modifier MUST declare a contexts map of a string value to an array of token sources." - Design Tokens Resolver Module 2025.10 [https://www.designtokens.org/tr/2025.10/resolver/](https://www.designtokens.org/tr/2025.10/resolver/)
11. "Different color themes, like light and dark modes" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
12. "Font family" and "Font style and weight (name only, e.g. regular, bold, black italic)", in the list of what a string variable can be applied to, "Font size", in the list for a number variable, and "the layer expresses the value based on the mode it's currently in" - Overview of variables, collections, and modes, Figma Learn (read 30 December 2026) [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
13. "Letter spacing (interpreted as Px, not %)" - Overview of variables, collections, and modes, Figma Learn (read 30 December 2026) [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
