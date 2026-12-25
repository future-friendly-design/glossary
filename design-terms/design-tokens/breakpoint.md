---
term: Breakpoint
slug: breakpoint
aliases:
  - responsive breakpoint
  - layout breakpoint
tags:
  - design-token
level: foundational
depth: deep
summary: "A breakpoint is the width at which a design changes to suit a smaller or larger screen."
related:
  - theme
  - mode
  - spacing
  - variable-collection
  - text-style
  - density
child_of: theme
contrasts_with:
  - density
status: voice-passed
version_added: 0.1
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Responsive web design (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design
    type: code
  - title: "Modes for variables (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables
    type: design-tool
  - title: "Reflow, Web Content Accessibility Guidelines 2.2"
    url: https://www.w3.org/TR/WCAG22/#reflow
    type: authority
license: CC-BY-4.0
---

# Breakpoint

## Definition

A breakpoint is the width at which a design changes to suit a smaller or larger screen.

You can read it as "if this, then that". If the screen is at least this wide, then use these sizes. Changing with the screen is called responsive design, and in a [design system](../design-system.md) it can be one kind of [theme](../theme.md), the styling decisions for a specific context. The breakpoint is the condition that switches it.

### Why it matters in design systems

Open a website on your phone, then on a laptop. The menu may move, two columns may become one, and the biggest heading may shrink. The points where the layout changes like this are the breakpoints.<sup>1</sup>

With light and dark [mode](../design-systems/mode.md), a person can choose. A breakpoint changes the design by itself, when the width changes. That means designers and developers have to agree on two things ahead of time, the widths and what changes at each one. Ask your developers what responsive means in your product. Ask what is not responsive too. They might say that font sizes change, that [spacing](spacing.md) sometimes changes, and that rounded corners stay the same.

Each breakpoint you support is another version of the design to draw, build and test, so the number you choose sets how much work there is.

### Example

Future Friendly UI, Sam Gordashko's design system, has two sets of sizes. The mobile set is for screens 320 to 767 pixels wide, and the desktop set starts at 768 pixels. The names below are [decision tokens](decision-token.md), named for how they are used.

| Token name | Mobile | Desktop |
| --- | --- | --- |
| `responsive.size.breakpoint-min-width` | `320px` | `768px` |
| `responsive.font-size.display-lg` | `5rem` (80px) | `8.75rem` (140px) |
| `responsive.font-size.statement-2xl` | `2rem` (32px) | `2.5rem` (40px) |
| `responsive.font-size.body-md` | `1rem` (16px) | `1rem` (16px) |
| `responsive.font-size.label-md` | `0.875rem` (14px) | `0.875rem` (14px) |

The names start with `responsive` because that is where the switch happens. The [text style](../design-systems/text-style.md) page explains `display`, `statement`, `body` and `label`. The big sizes change at the breakpoint. The sizes for reading and for labels do not.

### Also called

People sometimes say screen size when they mean a breakpoint. A screen size is how big the screen is, and a breakpoint is the width where the design changes. In Figma, a screen size can be set up as a mode in a [variable collection](../design-systems/variable-collection.md), a group of related [variables](../figma-variable.md).<sup>2</sup>

The short names can clash. In Radix Themes `sm` starts at 768 pixels,<sup>3</sup> and in Tailwind CSS `sm` starts at 640 pixels.<sup>4</sup> Say the number as well as the name.

### Common mistake

Supporting every breakpoint a framework offers. A framework is a ready-made set of code to build with, and it may give you five or six. If you compare them and the values are exactly the same for three of those sizes, you don't need three versions. If your team only cares about mobile and desktop, choosing two is a valid decision, and it keeps things simple. Write down why.

### In practice

* **Let the content decide the width.** Make the window slowly narrower and watch for the point where the design stops working. The advice from web.dev, Google's guide to building websites, is to choose breakpoints that way and not from popular device sizes.<sup>5</sup>
* **Don't make everything smaller on mobile.** Large headings can shrink. Text that people read should stay the same size, and so should the label on a button.
* **Check the narrowest case.** WCAG 2.2, the [accessibility](../design-systems/accessibility.md) guidelines for the web, require that content which scrolls up and down still works at a width of 320 CSS pixels, the pixels used in web code, without scrolling sideways too, at level AA. Content that needs both directions to make sense, such as a map or a data table, is an exception. The same rule helps people who zoom in. A window 1280 pixels wide, zoomed to 400%, acts like one that is 320 wide.<sup>6</sup>
* **Ask if the container matters more than the screen.** A card can sit in a wide page or in a narrow side panel on the same screen. On the web, a container query changes a design by the size of the box it sits in, and not the size of the screen.<sup>7</sup>

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Decision token](decision-token.md) · [Design system](../design-system.md) · [Figma variable](../figma-variable.md) · [Mode](../design-systems/mode.md) · [Spacing](spacing.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Variable collection](../design-systems/variable-collection.md) · [Design tokens](./)

### Further reading

* Code & specs: [Responsive web design (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
* Foundations: [Reflow, Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/#reflow)

### Sources

1. "The points at which a media query is introduced, and the layout changes, are known as breakpoints." - Responsive web design, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
2. "The variable collection might have three modes: desktop, tablet, and mobile." - Modes for variables, Figma Learn [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
3. "sm" and "Tablets (portrait)" and "768px" - Breakpoints, Radix Themes [https://www.radix-ui.com/themes/docs/theme/breakpoints](https://www.radix-ui.com/themes/docs/theme/breakpoints)
4. "sm" and "40rem (640px)" - Responsive design, Tailwind CSS [https://tailwindcss.com/docs/responsive-design](https://tailwindcss.com/docs/responsive-design)
5. "It's best to choose your breakpoints based on your content rather than popular device sizes," - Media queries, web.dev (advice) [https://web.dev/learn/design/media-queries](https://web.dev/learn/design/media-queries)
6. "Content can be presented without loss of information or functionality, and without requiring scrolling in two dimensions for:" and "Vertical scrolling content at a width equivalent to 320 CSS pixels;" and "Except for parts of the content which require two-dimensional layout for usage or meaning." and "320 CSS pixels is equivalent to a starting viewport width of 1280 CSS pixels wide at 400% zoom." - Web Content Accessibility Guidelines (WCAG) 2.2, 1.4.10 Reflow, Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#reflow](https://www.w3.org/TR/WCAG22/#reflow)
7. "container size queries apply styles specifically based on the container's dimensions." - CSS container queries, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)
