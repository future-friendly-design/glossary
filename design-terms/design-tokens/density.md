---
term: Density
slug: density
aliases:
  - density theme
  - content density
keywords:
  - density theme
  - content density
tags:
  - design-token
level: foundational
depth: deep
summary: "Density is how tight or roomy the spacing in an interface is, which decides how much people can see at one time."
related:
  - theme-dimension
  - theme
  - mode
  - brand
  - breakpoint
child_of: theme-dimension
contrasts_with:
  - breakpoint
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Target Size (Minimum), WCAG 2.2 (W3C)"
    url: https://www.w3.org/TR/WCAG22/#target-size-minimum
    type: code
  - title: "Content density (Cloudscape Design System)"
    url: https://cloudscape.design/foundation/visual-foundation/content-density/
    type: authority
license: CC-BY-4.0
---

# Density

## Definition

Density is how tight or roomy the spacing in an interface is, which decides how much people can see at one time.

In a [design system](../design-system.md), a set of related systems that manage design decisions, density can be a [theme](../theme.md). A theme is the styling decisions for a specific context, such as a brand or a user preference. Turn on a dense theme and the spacing gets tighter. In some design systems, the text gets smaller too. When density is a theme, it is one [theme dimension](theme-dimension.md), a kind of switch, beside others such as light and dark [mode](../design-systems/mode.md).

### Why it matters in design systems

Open a spreadsheet, then open a page that sells one pair of shoes. The spreadsheet packs in as many rows as it can. The shoe page leaves space around everything. That difference is density, and neither one is wrong. They are made for different work.

The same product often needs both. In a dashboard that holds a lot of data, some people want everything very dense so that they can look at a lot of it at one time. Someone else using the same dashboard once a month may want more room around each thing. Density can be a setting that people choose for themselves, or the team can choose it for one part of the product.

If a [design system](../design-system.md), the set of related systems that manage a team's design decisions, has no plan for density, people may make their own. One team builds a smaller table, another builds a smaller button, and the two may not match. With a plan, there can be a single [component](../component.md), a part you reuse such as a button, and the [spacing](spacing.md) inside it changes. Density is also part of how a [brand](brand.md) feels. Some brands are square and formal, and others are round and playful with lots of spacing.

### How teams do it

These published design systems all let you make things tighter. They differ in how many steps there are, what changes, and how much of the product changes at once.

| Design system | The choices | What changes |
| --- | --- | --- |
| [Cloudscape](https://cloudscape.design/foundation/visual-foundation/content-density/), by Amazon Web Services | Comfortable and compact | The space between things on the screen. It is meant for the whole product, not for one page<sup>1</sup> |
| [Mística](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md), by Telefónica | `cozy` and `compact` | Spacing, text and how round the corners are, for a whole app or a part of it<sup>2</sup> |
| [Angular Material](https://github.com/angular/components/blob/main/guides/theming.md), Google's components for apps built with Angular | Whole numbers from `0`, the default, to `-5`, the tightest | The spacing inside components, such as the space around a button's text<sup>3</sup> |
| [Carbon](https://carbondesignsystem.com/components/data-table/usage/), by IBM | Five row heights for its data table, from extra small to extra large | The height of the rows in that table. This is a size you choose on one component<sup>4</sup> |

### Common mistake

Assuming that everyone means the same thing by density. You might think it is only the spacing inside containers. Then you look closer. If the rows of a table get shorter, maybe the [line height](../typography/line-height.md), the space each line of text takes up, has to change too. Then maybe the [letter spacing](../typography/letter-spacing.md), and then the icons, because an icon should match the text beside it. A client may tell you the [typography](../../terms/typography.md) is not changing and still expect smaller text in a compact table. Ask what density is, and what it is not, before you build the switch.

### Future friendly approach to density

**Agree on one word and one meaning.** Decide as a team what your density theme changes, and write it down. Then use the same words for the options everywhere, so `compact` means the same thing for a table and for a badge.

These names come from Future Friendly UI, Sam Gordashko's design system. It has one density so far, called `classic`, and its components do not use these names yet. The compact column is made up, to show what a second one could do.

| Token name | `classic` | A made-up `compact` |
| --- | --- | --- |
| `density.space.sm` | `{spacing.dynamic.2}`, which is `0.5rem` | `{spacing.dynamic.1-50}`, which is `0.375rem` |
| `density.space.md` | `{spacing.dynamic.3}`, which is `0.75rem` | `{spacing.dynamic.2-50}`, which is `0.625rem` |

The curly brackets mean "take the value of the token with this name". A `rem` is a unit based on the reader's base text size, which is often 16 pixels, so `0.5rem` is usually 8 pixels and `0.375rem` is 6. Picture a card that uses `density.space.md`. It asks for the same name in both densities. The [token name](token-name.md) stays the same, the value changes, and the card gets tighter.

The tokens in the table are not the same as `dimension.space.dynamic.sm` and `dimension.space.dynamic.md`. Those hold the same amounts in `classic`, but they stay the same in every density, and only the `density.space` tokens change.

When you plan your own, try this.

* **Leave enough room to tap.** Smaller spacing brings buttons closer together. WCAG 2.2, the web [accessibility](../design-systems/accessibility.md) standard, has a requirement at level AA for this. A target, meaning something you can tap or click, has to be at least 24 by 24 CSS pixels, or have enough space around it, with a few other exceptions.<sup>5</sup> A CSS pixel is the unit websites are measured in, not one dot on the screen. Check your tightest density against it first.
* **Let people choose.** This is advice, not a rule in a standard. Cloudscape warns that its compact mode can be harder to read, and says people should always be able to switch back to comfortable.<sup>6</sup>
* **Keep density apart from screen size.** They are easy to mix up, because both can change spacing. Density answers "how much do I want to see at once?" and screen size answers "how much room is there?" Someone on a very large screen may still want a compact table.

***

### Also called

| Name | What to know |
| --- | --- |
| Content density | The name in Cloudscape, a design system from Amazon Web Services. It means how much information you can see compared to the space available.<sup>7</sup> |
| Density theme | The set of decisions for one density. |
| Compact, cozy, classic, comfortable | Names for the options, not for density itself. Teams choose their own. Cloudscape has two, comfortable and compact.<sup>8</sup> |

Watch out for pixel density, which is a different thing. It describes a screen: how many pixels fit in the same amount of space.<sup>9</sup>

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Brand](brand.md) · [Component](../component.md) · [Design system](../design-system.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Mode](../design-systems/mode.md) · [Spacing](spacing.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Token name](token-name.md) · [Typography](../../terms/typography.md) · [Variation](../design-systems/variation.md) · [Design tokens](./)

### Further reading

* Code & specs: [Target Size (Minimum), WCAG 2.2 (W3C)](https://www.w3.org/TR/WCAG22/#target-size-minimum)
* Foundations: [Content density (Cloudscape Design System)](https://cloudscape.design/foundation/visual-foundation/content-density/)

### Sources

1. "Don't apply compact mode to individual pages or standalone components of your application, unless the component specifically offers that capability." and "It increases the visibility of large amounts of data by reducing the space between elements on the screen." - Content density, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/content-density/](https://cloudscape.design/foundation/visual-foundation/content-density/)
2. "The compact density uses smaller spacing, text presets and border radii." and "Use DensityProvider to change the density of a part of your app only" - Theme config, Mística (Telefónica) [https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md](https://github.com/Telefonica/mistica-web/blob/master/doc/theme-config.md)
3. "The density value accepts integers from 0 to -5, where 0 is the default spacing and -5 is the most dense and compact layout." - Theming Angular Material, Angular Components (Google) [https://github.com/angular/components/blob/main/guides/theming.md](https://github.com/angular/components/blob/main/guides/theming.md)
4. "Data table header and row heights are available in five sizes: extra small, small, medium, large, and extra large." - Data table usage, Carbon Design System (IBM) [https://carbondesignsystem.com/components/data-table/usage/](https://carbondesignsystem.com/components/data-table/usage/)
5. "The size of the target for pointer inputs is at least 24 by 24 CSS pixels, except when: Spacing Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the bounding box of each, the circles do not intersect another target or the circle for another undersized target" - Web Content Accessibility Guidelines (WCAG) 2.2, Success Criterion 2.5.8 Target Size (Minimum), Level AA [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
6. "Compact mode can hinder readability, overwhelm, and prolong content consumption. Ensure users can always switch between comfortable and compact mode." - Content density, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/content-density/](https://cloudscape.design/foundation/visual-foundation/content-density/)
7. "Content density is defined by the ratio of information visible compared to the space available in the interface." - Content density, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/content-density/](https://cloudscape.design/foundation/visual-foundation/content-density/)
8. "Cloudscape supports two density modes: comfortable and compact." - Content density, Cloudscape Design System [https://cloudscape.design/foundation/visual-foundation/content-density/](https://cloudscape.design/foundation/visual-foundation/content-density/)
9. "160 pixels per inch, while another device fits 480 pixels in the same space." - Support different pixel densities, Android Developers [https://developer.android.com/training/multiscreen/screendensities](https://developer.android.com/training/multiscreen/screendensities)
