---
term: Breakpoint
slug: breakpoint
aliases:
  - responsive breakpoint
  - layout breakpoint
keywords:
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
updated: 2027-01-02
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

A breakpoint is where a design switches from one layout to another. Open a website on your phone, then on a laptop. The menu may move, two columns may become one, and the biggest heading may shrink. The points where the layout changes like this are the breakpoints.<sup>1</sup>

With light and dark [mode](../design-systems/mode.md), a person can choose. A breakpoint changes the design by itself, when the width changes. That means designers and developers need to agree on two things ahead of time, the widths and what changes at each one. If they don't, a designer may draw the phone layout for screens up to 767 pixels wide while the code switches at 640. On every screen in between, people see a layout nobody planned.

When the breakpoints are part of the design system, everyone works from the same list. Each breakpoint you support is another version of the design to draw, build and test, so the number you choose sets how much work there is.

### How teams do it

These published systems have different numbers of breakpoints, at different widths. The widths below are where each one starts.

| System | Breakpoints for width |
| --- | --- |
| [Tailwind CSS](https://tailwindcss.com/docs/responsive-design) | Five, from `sm` at 640 pixels to `2xl` at 1536<sup>2</sup> |
| [Carbon](https://carbondesignsystem.com/elements/2x-grid/overview/), by IBM | Five: Small at 320 pixels, Medium at 672, Large at 1056, X-Large at 1312 and Max at 1584<sup>3</sup> |
| [Atlassian](https://atlassian.design/foundations/grid) | Six, from `xxs` at 320 pixels to `xl` at 1768<sup>4</sup> |
| [Android](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes), by Google | Five groups, called window size classes. Compact is anything under 600, then Medium starts at 600, Expanded at 840, Large at 1200 and Extra-large at 1600.<sup>5</sup> They are measured in `dp`, a unit Android uses in place of pixels |

Width is not the only thing a team can use. Android has a second set of size classes for height.<sup>6</sup> There are also ways to use fewer breakpoints for text and space. [Utopia](https://utopia.fyi/), a set of tools for the web, helps you make sizes that grow smoothly with the screen.<sup>7</sup>

### Common mistake

Supporting every breakpoint a framework offers. A framework is a ready-made set of code to build with, and it may give you five or six. If you compare them and the values are exactly the same for three of those sizes, you don't need three versions. If your team only cares about mobile and desktop, choosing two is a valid decision, and it keeps things simple. Write down why.

### Future friendly approach to breakpoints

**Start with two, mobile and desktop, and add another when the design needs it.** Future Friendly UI, Sam Gordashko's design system, has two sets of sizes. The mobile set is for screens 320 to 767 pixels wide, and the desktop set starts at 768 pixels. The names below are [decision tokens](decision-token.md), named for how they are used.

| Token name | Mobile | Desktop |
| --- | --- | --- |
| `responsive.size.breakpoint-min-width` | `320px` | `768px` |
| `responsive.font-size.display-lg` | `5rem` (80px) | `8.75rem` (140px) |
| `responsive.font-size.statement-2xl` | `2rem` (32px) | `2.5rem` (40px) |
| `responsive.font-size.body-md` | `1rem` (16px) | `1rem` (16px) |
| `responsive.font-size.label-md` | `0.875rem` (14px) | `0.875rem` (14px) |

The names start with `responsive` because that is where the switch happens. The [text style](../design-systems/text-style.md) page explains `display`, `statement`, `body` and `label`. The big sizes change at the breakpoint. The sizes for reading and for labels do not. [Readability](../typography/readability.md#future-friendly-approach-to-readability) shows how these sizes work together with the [line height](../typography/line-height.md) and the [line length](../typography/line-length.md).

Your product may need more than two. To find out, try this.

* **Ask your developers what responsive means in your product.** Ask what is not responsive too. They might say that [font sizes](../typography/font-size.md) change, that [spacing](spacing.md) sometimes changes, and that rounded corners stay the same.
* **Let the content decide the width.** Make the window slowly narrower and watch for the point where the design stops working. The advice from web.dev, Google's guide to building websites, is to choose breakpoints that way and not from popular device sizes.<sup>8</sup>
* **Don't make everything smaller on mobile.** Large headings can shrink. Text that people read should stay the same size, and so should the label on a button.
* **Check the narrowest case.** WCAG 2.2, the [accessibility](../design-systems/accessibility.md) guidelines for the web, require that content which scrolls up and down still works at a width of 320 CSS pixels, the pixels used in web code, without scrolling sideways too, at level AA. Content that needs both directions to make sense, such as a map or a data table, is an exception. The same rule helps people who zoom in. A window 1280 pixels wide, zoomed to 400%, acts like one that is 320 wide.<sup>9</sup>
* **Ask if the container matters more than the screen.** A card can sit in a wide page or in a narrow side panel on the same screen. On the web, a container query changes a design by the size of the box it sits in, and not the size of the screen.<sup>10</sup>

***

## References

**Parent:** [Theme](../theme.md)

**Also called:**

* Window size class: the name on [Android](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) for each group of widths between two breakpoints

### Related terms and mentions

<details>

<summary>To decide what changes at each width: what gets smaller, and what stays? (9)</summary>

* [Accessibility](../design-systems/accessibility.md): WCAG 2.2 requires content that scrolls up and down to work at a width of 320 CSS pixels with no sideways scrolling, at Level AA, with some exceptions. A page zoomed to 400% can reach that width on a laptop
* [Decision token](decision-token.md): named for how a value is meant to be used. A heading can use the same name on a phone and a laptop, and get another size at the breakpoint
* [Density](density.md): how tight or roomy the spacing in an interface is. It is about how much somebody wants to see, and not about the size of the screen
* [Font size](../typography/font-size.md): the number that sets how large text is. Large headings can get a smaller one on a phone, while paragraphs keep theirs
* [Line height](../typography/line-height.md): how much space each line takes up. Saved as a number times the font size, it follows when a heading gets smaller at a breakpoint
* [Line length](../typography/line-length.md): how far a line runs. On a wide screen text needs a maximum, and on a narrow one the whole block is narrower
* [Readability](../typography/readability.md): how comfortably a reader moves through a block of text. Large headings can get smaller on a phone, while paragraphs keep their size
* [Spacing](spacing.md): the empty space between things and inside them. It changes with the screen in some systems and not in others, so agree on it with your developers
* [Text style](../design-systems/text-style.md): a saved set of choices for text. Large headings can shrink on a phone, while the text people read and the label on a button can stay the same size

</details>

<details>

<summary>To set it up and share it: how do the design file and the code switch at the same width? (7)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. The design file and the CSS need the same width, so write the number down and give it to the developers
* [Design system](../design-system.md): holds one list of breakpoints for everybody. If a design switches at 767 pixels and the code at 640, people on the screens in between see a layout nobody planned
* [Figma variable](../figma-variable.md): a named value in Figma. It can hold one font size for mobile and another for desktop, if your Figma plan has modes
* [Mode](../design-systems/mode.md): one of the sets of values you can switch between. People can choose light or dark, and at a breakpoint the code switches by itself when the width changes
* [Platform](../design-systems/platform.md): an environment that apps are built for, such as Android or iOS. Android measures widths in `dp` and not in pixels, so write the unit in your list of breakpoints
* [Theme dimension](theme-dimension.md): one switch, such as brand, or light and dark. Screen size can be a switch too, and then it can mix with every brand
* [Variable collection](../design-systems/variable-collection.md): a group of related variables in Figma. Screen size can have a collection of its own, so the sizes can switch while the colours stay

</details>

<details>

<summary>Backlinks: 11 pages that link to Breakpoint</summary>

**Design tokens (3):** [Density](density.md) · [Spacing](spacing.md) · [Theme dimension](theme-dimension.md)

**Typography (2):** [Font size](../typography/font-size.md) · [Readability](../typography/readability.md)

**Design systems (5):** [Accessibility](../design-systems/accessibility.md) · [Mode](../design-systems/mode.md) · [Platform](../design-systems/platform.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

</details>

### Further learning

* Code & specs: [Responsive web design (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
* Design tools: [Modes for variables (Figma Learn)](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
* Foundations: [Reflow, Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/#reflow)

## Cited sources

1. "The points at which a media query is introduced, and the layout changes, are known as breakpoints." - Responsive web design, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
2. "There are five breakpoints by default," and "sm 40rem (640px)" and "2xl 96rem (1536px)" - Responsive design, Tailwind CSS [https://tailwindcss.com/docs/responsive-design](https://tailwindcss.com/docs/responsive-design)
3. "Small 320 / 20", "Medium 672 / 42", "Large 1056 / 66", "X-Large 1312 / 82", "Max 1584 / 99" - 2x Grid, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/2x-grid/overview/](https://carbondesignsystem.com/elements/2x-grid/overview/)
4. "Mobile xxs 320 - 479px", "Tablet xs 480 - 767px", "Tablet s 768 - 1023px", "Desktop m 1024 - 1439px", "Desktop l 1440 - 1767px", "Desktop xl 1768+px" - Grid, Atlassian Design System [https://atlassian.design/foundations/grid](https://atlassian.design/foundations/grid)
5. "Compact width width < 600dp", "Medium width 600dp ≤ width < 840dp", "Expanded width 840dp ≤ width < 1200dp", "Large width 1200dp ≤ width < 1600dp", "Extra-large width width ≥ 1600dp" - Use window size classes, Android Developers (Google) [https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)
6. "your app has two window size classes—one for width, one for height." - Use window size classes, Android Developers (Google) [https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)
7. "Elegantly scale type and space without breakpoints" - Utopia [https://utopia.fyi/](https://utopia.fyi/)
8. "It's best to choose your breakpoints based on your content rather than popular device sizes," - Media queries, web.dev (advice) [https://web.dev/learn/design/media-queries](https://web.dev/learn/design/media-queries)
9. "Content can be presented without loss of information or functionality, and without requiring scrolling in two dimensions for:" and "Vertical scrolling content at a width equivalent to 320 CSS pixels;" and "Except for parts of the content which require two-dimensional layout for usage or meaning." and "320 CSS pixels is equivalent to a starting viewport width of 1280 CSS pixels wide at 400% zoom." - Web Content Accessibility Guidelines (WCAG) 2.2, 1.4.10 Reflow, Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#reflow](https://www.w3.org/TR/WCAG22/#reflow)
10. "container size queries apply styles specifically based on the container's dimensions." - CSS container queries, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)
