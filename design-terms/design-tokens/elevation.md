---
term: Elevation
slug: elevation
aliases:
  - elevation token
  - shadow token
  - depth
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
version_added: 0.1
updated: 2026-12-25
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

On a flat screen, a shadow is the usual way to show it. In a [design system](../design-system.md), each level of elevation can be saved as a [design token](../design-token.md), a design decision written in a common language. It is a [composite token](composite-token.md), one whose value is made of several parts, because a shadow has many decisions within it.

### Why it matters in design systems

A menu opens over a page, and you can tell at once that the menu is in front. Nothing has really moved. The shadow lets you distinguish what is in front from what is behind it.

It helps to name the elevation and not the shadow, because a team can change what the shadow looks like and the name still fits.

A shadow on a web page is described by how far it moves sideways and down, how blurry it is, how much it spreads, and its colour.<sup>1</sup> Several shadows can be stacked to make one level.<sup>2</sup>

Shadows have colour in them, so elevation belongs in your plan for dark [mode](../design-systems/mode.md) too. Shadows can be harder to see on a dark background, so some systems also make a surface lighter the higher it sits.<sup>3</sup> When you plan elevation, plan the background colour with it.

### Examples

These come from Future Friendly UI, Sam Gordashko's design system.

**A filled button you press.** The button changes its elevation as you use it.

| What is happening | Elevation token | How it looks |
| --- | --- | --- |
| Nobody is using it, or the pointer is over it | `elevation.interactive.on-theme.standard` | Slightly lifted off the page |
| It is being pressed | `elevation.interactive.on-theme.recessed` | Pushed in, with the shadow on the inside |
| It is turned off | `elevation.interactive.on-theme.none` | Flat |

`interactive` means things you can press, and `on-theme` means it sits on the usual background.

**Three sizes of thing.** Words such as `standard` and `high` can repeat, and each size of thing has its own shadows. The strongest shadow for a button is much smaller than the strongest shadow for a dialog, a box that opens over the whole page.

| Used for | Its strongest token | Largest blur |
| --- | --- | --- |
| Buttons and controls | `elevation.interactive.on-theme.standard` | 3px |
| Small containers, such as menus | `elevation.small-container.on-theme.high` | 40px |
| Dialogs | `elevation.large-container.on-theme.high` | 64px |

**Light and dark.** The main layers of `elevation.small-container.on-theme.standard` are black at 10% opacity in light mode, so most of the page shows through, and black at 50% in dark mode. The size of the shadow stays the same. Only the colour changes, because each colour [references](alias-token.md) a token that switches with the mode.

### Also called

You may hear shadow or depth. In CSS, the code that styles web pages, the property is `box-shadow`. In Figma you save a shadow as an effect style, a kind of [style](../design-systems/style.md), and blurs can be saved that way too.<sup>4</sup> When you talk with developers, be literal. If it is a box shadow, call it a box shadow.

Some systems use elevation for more than the shadow. In Atlassian's design system it is a layered surface, and most levels are a surface colour and a shadow together.<sup>5</sup>

### Common mistake

Using the same large shadow on everything. A strong shadow made for a big panel looks wrong on a small button, because the depth is out of proportion to its size. Give small things and large things their own range of shadows, even if you call the levels by the same names.

### In practice

* **Skip the shadow when there is no visible shape.** A button with no background, only text, should stay flat. Give it a shadow and the text looks as if it is hovering over the page.
* **Don't let a shadow do the work alone.** Shadows are soft, and some people will not see them. WCAG 2.2, the [accessibility](../design-systems/accessibility.md) guidelines for the web, require at least 3:1 contrast for the visual information people need to identify a control and its state, such as pressed, measured against the colours next to it, at level AA.<sup>6</sup> Controls that are turned off are an exception, and so are controls that keep the browser's own look. If the shadow is the only thing that shows where a control is, or that it is pressed, add a border or a background that meets it.
* **Name levels in words that can stay true.** `low`, `standard` and `high` still fit after you redraw the shadows. A name such as `shadow-4px` does not.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Alias token](alias-token.md) · [Colour ramp](colour-ramp.md) · [Composite token](composite-token.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Emphasis](emphasis.md) · [Mode](../design-systems/mode.md) · [Style](../design-systems/style.md) · [Design tokens](./)

### Further reading

* Code & specs: [box-shadow (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
* Design tools: [Apply effects to layers (Figma Learn)](https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers)
* Foundations: [Elevation (Atlassian Design System)](https://atlassian.design/foundations/elevation)

### Sources

1. "A box shadow is described by X and Y offsets relative to the element, blur and spread radius, and color." - box-shadow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
2. "You can set multiple effects separated by commas." - box-shadow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
3. "Shadows can be harder to see in dark mode, so dark mode elevations also rely on different surface colors." and "the higher the elevation, the lighter the surface looks." - Elevation, Atlassian Design System [https://atlassian.design/foundations/elevation](https://atlassian.design/foundations/elevation)
4. "You can also create Styles for shadow and blur effects." and "Learn how to create effect styles." - Apply effects to layers, Figma Learn [https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers](https://help.figma.com/hc/en-us/articles/360041488473-Apply-effects-to-layers)
5. "Most elevations consist of surfaces and shadows." - Elevation, Atlassian Design System [https://atlassian.design/foundations/elevation](https://atlassian.design/foundations/elevation)
6. "The visual presentation of the following have a contrast ratio of at least 3:1 against adjacent color(s):" and "Visual information required to identify user interface components and states, except for inactive components or where the appearance of the component is determined by the user agent and not modified by the author;" - Web Content Accessibility Guidelines (WCAG) 2.2, 1.4.11 Non-text Contrast, Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#non-text-contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
