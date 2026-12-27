---
term: Elevation
slug: elevation
aliases:
  - elevation token
  - shadow token
  - depth
keywords:
  - elevation token
  - shadow token
  - depth
  - Effect style
  - box-shadow
tags:
  - design-token
level: foundational
depth: deep
summary: "Elevation is how far something looks lifted off the page, or pressed into it."
tool_names:
  figma: Effect style
  css: box-shadow
related:
  - composite-token
  - style
  - mode
  - decision-token
  - colour-ramp
  - design-token
child_of: composite-token
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "box-shadow (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow
    type: code
  - title: "Apply effects to layers (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers
    type: design-tool
  - title: "Elevation (Atlassian Design System)"
    url: https://atlassian.design/foundations/elevation
    type: authority
license: CC-BY-4.0
---

# Elevation

## Definition

Elevation is how far something looks lifted off the page, or pressed into it.

A screen is flat, so teams show elevation with a shadow, a change in the background colour, or both. In a [design system](../design-system.md), each level of elevation can be saved as a [design token](../design-token.md), a design decision written in a common language. A shadow has many decisions within it, so it can be saved as a [composite token](composite-token.md), one whose value is made of several parts.

### Why it matters in design systems

Elevation makes one thing look closer to you than another. A menu opens over a page, and you can tell at once that the menu is in front. Nothing has really moved. The shadow under the menu lets you distinguish what is in front from what is behind it.

A shadow on a web page is described by how far it moves sideways and down, how blurry it is, how much it spreads, and its colour.<sup>1</sup> Several shadows can be stacked to make one level.<sup>2</sup> That is a lot to choose each time. Without shared levels, two designers draw two different shadows for the same kind of menu, and one menu looks as if it floats higher than the other for no reason.

When a design system has a few levels of elevation, a designer picks a level and gets all of those decisions at once. If the team redraws the shadow for a level, everything that uses that level can change with it.

Shadows have colour in them, so elevation belongs in your plan for dark [mode](../design-systems/mode.md) too, the dark version of a design. A shadow that shows up well on a white page can be harder to see on a dark one.<sup>3</sup>

### How teams do it

These published design systems all show what is in front, and they do it with different mixes of shadow and colour.

| Design system | How it shows elevation | What the levels are called |
| --- | --- | --- |
| [Fluent](https://fluent2.microsoft.design/elevation), by Microsoft | Shadows. The higher something is, the bigger the blur<sup>4</sup> | By the size of the blur, from `shadow2` to `shadow64`<sup>5</sup> |
| [Atlassian](https://atlassian.design/foundations/elevation) | A surface colour for each level, and a shadow too on the highest two.<sup>6</sup> In dark mode, a higher surface is also lighter, because shadows are harder to see there<sup>7</sup> | By where the surface sits: sunken, default, raised and overlay<sup>8</sup> |
| [Material Design 3](https://developer.android.com/develop/ui/compose/designsystems/material3), by Google | Mainly a tint of colour over the surface, as well as shadows<sup>9</sup> | [By number on Android](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/elevation/res/values/tokens.xml), from `level0` to `level5`<sup>10</sup> |
| [Carbon](https://carbondesignsystem.com/elements/color/overview/), by IBM | Background colours stacked in layers. In dark themes, each layer is one step lighter<sup>11</sup> | It calls them layers, and [numbers them](https://carbondesignsystem.com/elements/color/tokens/): `layer-01`, `layer-02` and `layer-03`<sup>12</sup> |

### Common mistake

Using the same large shadow on everything. A strong shadow made for a big panel looks wrong on a small button, because the depth is out of proportion to its size. Give small things and large things their own range of shadows, even if you call the levels by the same names.

### Future friendly approach to elevation

**Give small things and large things their own shadows, and use the same few words for the levels.** These examples come from Future Friendly UI, Sam Gordashko's design system.

**A filled button you press.** The button changes its elevation as you use it.

| What is happening | Elevation token | How it looks |
| --- | --- | --- |
| Nobody is using it, or the pointer is over it | `elevation.interactive.on-theme.standard` | Slightly lifted off the page |
| It is being pressed | `elevation.interactive.on-theme.recessed` | Pushed in, with the shadow on the inside |
| It is turned off | `elevation.interactive.on-theme.none` | Flat |

`interactive` means things you can press, and `on-theme` means it sits on the usual background.

How much a button stands out, called its [emphasis](emphasis.md), matters too. A subtle button, which shows almost no shape behind its label, uses `none` even when nobody has turned it off.

**Three sizes of thing.** Words such as `standard` and `high` can repeat, and each size of thing has its own shadows. The strongest shadow for a button is much smaller than the strongest shadow for a dialog, a box that opens over the whole page.

| Used for | Its strongest token | Largest blur |
| --- | --- | --- |
| Buttons and controls | `elevation.interactive.on-theme.standard` | 3px |
| Small containers, such as menus | `elevation.small-container.on-theme.high` | 40px |
| Dialogs | `elevation.large-container.on-theme.high` | 64px |

**Light and dark.** The main layers of `elevation.small-container.on-theme.standard` are black at 10% opacity in light mode, so most of the page shows through, and black at 50% in dark mode. The size of the shadow stays the same. Only the colour changes, because each colour [references](alias-token.md) a token that switches with the mode.

Your levels can be different from these. To plan your own, try this.

* **Name levels in words that can stay true.** It helps to name the elevation and not the shadow, because a team can change what the shadow looks like and the name still fits. `low`, `standard` and `high` still fit after you redraw the shadows. A name such as `shadow-4px` does not.
* **Plan the background colour with it.** In dark mode a shadow may not be enough, so decide at the same time if a higher surface should also be lighter.
* **Skip the shadow when there is no visible shape.** A button with no background, only text, should stay flat. Give it a shadow and the text looks as if it is hovering over the page.
* **Don't let a shadow do the work alone.** Shadows are soft, and some people will not see them. WCAG 2.2, the [accessibility](../design-systems/accessibility.md) guidelines for the web, require at least 3:1 contrast for the visual information people need to identify a control and its state, such as pressed, measured against the colours next to it, at level AA.<sup>13</sup> Controls that are turned off are an exception, and so are controls that keep the browser's own look. If the shadow is the only thing that shows where a control is, or that it is pressed, add a border or a background that meets it. This does not mean that every button needs a border.<sup>14</sup>

***

## References

**Parent:** [Composite token](composite-token.md)

**Also called:**

* Depth: also used in [Atlassian's design system](https://atlassian.design/foundations/elevation), where surfaces and shadows together give "the impression of lift or depth"

### Related terms and mentions

<details>

<summary>To save a level: what goes in it, and what do developers call it? (6)</summary>

* [Alias token](alias-token.md): takes its value from another token. The colour inside a shadow can do that, so the colour can switch in dark mode while the size stays
* [CSS](../../programming-terms/css.md): the code that styles web pages. It draws a shadow with a property called `box-shadow`, so "box shadow" is the name a web developer knows
* [Decision token](decision-token.md): named for how a value is meant to be used. Level names such as `low` and `high` stay true after the shadow changes, and `shadow-4px` may not
* [Design system](../design-system.md): with shared levels, two menus do not float at different heights for no reason
* [Design token](../design-token.md): a design decision with a name. One token for each level saves people from choosing the blur, the spread and the colour every time
* [Style](../design-systems/style.md): holds several values at once in Figma. A shadow is saved there as an effect style, and a developer may not know that name

</details>

<details>

<summary>To choose a level: how do you show what is in front? (4)</summary>

* [Accessibility](../design-systems/accessibility.md): some people do not see a soft shadow. WCAG 2.2 requires a contrast of at least 3:1 for what people need to identify a control and its state, at Level AA, with some exceptions
* [Colour ramp](colour-ramp.md): one colour in steps. In Carbon's dark themes, each layer is one step lighter, so a surface colour for each level can take its value from a ramp
* [Emphasis](emphasis.md): how much something stands out. A subtle button may show no shape behind its label, and a shadow would make the text look as if it floats
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between, such as dark mode. A shadow can be hard to see on a dark page, so decide if a higher surface is also lighter

</details>

<details>

<summary>Backlinks: 8 pages that link to Elevation</summary>

**Design tokens (3):** [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Emphasis](emphasis.md)

**Design systems (4):** [Accessibility](../design-systems/accessibility.md) · [Design system](../design-system.md) · [Mode](../design-systems/mode.md) · [Style](../design-systems/style.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

</details>

### Further learning

* Code & specs: [box-shadow (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
* Design tools: [Apply effects to layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers)
* Foundations: [Elevation (Atlassian Design System)](https://atlassian.design/foundations/elevation)

## Cited sources

1. "A box shadow is described by X and Y offsets relative to the element, blur and spread radius, and color." - box-shadow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
2. "You can set multiple effects separated by commas." - box-shadow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
3. "Shadows can be harder to see in dark mode," - Elevation, Atlassian Design System [https://atlassian.design/foundations/elevation](https://atlassian.design/foundations/elevation)
4. "The shadow ramp references increasing blur values to indicate shadow size and, thereby, distance." - Elevation, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/elevation](https://fluent2.microsoft.design/elevation)
5. "For example, shadow 2 has 2 pixel blur and shadow 64 has 64 pixel blur." - Elevation, Fluent 2 (Microsoft) [https://fluent2.microsoft.design/elevation](https://fluent2.microsoft.design/elevation)
6. "The highest two elevation surfaces, raised and overlay, are paired with shadows to create more depth." - Elevation, Atlassian Design System [https://atlassian.design/foundations/elevation](https://atlassian.design/foundations/elevation)
7. "Shadows can be harder to see in dark mode, so dark mode elevations also rely on different surface colors." and "the higher the elevation, the lighter the surface looks." - Elevation, Atlassian Design System [https://atlassian.design/foundations/elevation](https://atlassian.design/foundations/elevation)
8. "There are four basic elevation levels:" and "Sunken", "Default", "Raised", "Overlay" - Elevation, Atlassian Design System [https://atlassian.design/foundations/elevation](https://atlassian.design/foundations/elevation)
9. "Material 3 represents elevation mainly using tonal color overlays." and "in addition to shadows." - Material Design 3 in Compose, Android Developers (Google) [https://developer.android.com/develop/ui/compose/designsystems/material3](https://developer.android.com/develop/ui/compose/designsystems/material3)
10. "m3_sys_elevation_level0" and "m3_sys_elevation_level5" - Material Components for Android, elevation tokens file (Google) [https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/elevation/res/values/tokens.xml](https://raw.githubusercontent.com/material-components/material-components-android/master/lib/java/com/google/android/material/elevation/res/values/tokens.xml)
11. "Colors in the neutral gray palette are layered on top of each other to create depth and spatial associations." and "In the dark themes, layers become one step lighter with each added layer." - Color, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/overview/](https://carbondesignsystem.com/elements/color/overview/)
12. "$layer-01", "$layer-02", "$layer-03" - Color tokens, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/color/tokens/](https://carbondesignsystem.com/elements/color/tokens/)
13. "The visual presentation of the following have a contrast ratio of at least 3:1 against adjacent color(s):" and "Visual information required to identify user interface components and states, except for inactive components or where the appearance of the component is determined by the user agent and not modified by the author;" - Web Content Accessibility Guidelines (WCAG) 2.2, 1.4.11 Non-text Contrast, Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#non-text-contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
14. "This success criterion does not require that controls have a visual boundary indicating the hit area." - Understanding Success Criterion 1.4.11: Non-text Contrast, W3C (explains the requirement) [https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
