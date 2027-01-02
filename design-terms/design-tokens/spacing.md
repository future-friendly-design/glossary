---
term: Spacing
slug: spacing
aliases:
  - whitespace
  - white space
  - spacing token
  - space token
keywords:
  - whitespace
  - white space
  - spacing token
  - space token
  - Gap and padding
  - gap
  - padding
  - margin
tags:
  - design-token
level: foundational
depth: deep
summary: "Spacing is the empty space between things on a page, and around the things inside a container."
tool_names:
  figma: Gap and padding
  css: gap, padding, margin
related:
  - scale
  - token-type
  - option-token
  - decision-token
  - breakpoint
  - design-token
child_of: design-token
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "padding-inline (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline
    type: code
  - title: "Guide to auto layout in Figma (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma
    type: design-tool
  - title: "Spacing (Atlassian Design System)"
    url: https://atlassian.design/foundations/spacing
    type: authority
license: CC-BY-4.0
---

# Spacing

## Definition

Spacing is the empty space between things on a page, and around the things inside a container.

A container is a box that holds other things, such as a card or a button. In a [design system](../design-system.md), each amount of space can be saved as a [design token](../design-token.md), a design decision written in a common language, and the amounts can line up on a [scale](scale.md), from the smallest to the largest.

### Why it matters in design systems

Spacing shows people what belongs together. Look at a card with a title, a line of text and a button. You know the title belongs to the text because they sit close together. When things are placed close together, people assume they are related.<sup>1</sup> Space does that work without a line or a colour.

Spacing also gives things enough room that you can understand what is going on as you look at them. When the same few amounts come back again and again, the page has a steady rhythm.

Without a shared set of amounts, every designer picks a number. One card has 14 pixels inside it and the next one has 17. Neither is wrong on its own, but together they look uneven, and a developer can't tell which one was meant. With a shared set, people choose from a short list, and pages made by different people fit together.

There are three kinds to know.

| Kind | Where the space is |
| --- | --- |
| Gap | Between the items in a container<sup>2</sup> |
| Padding | Inside a container, between its edge and its content<sup>3</sup> |
| Margin | Outside something, between it and what is next to it<sup>4</sup> |

In CSS, the code that styles web pages, all three exist. In Figma's auto layout, the feature that arranges layers for you, you set the gap and the padding on the container.<sup>5</sup> There is no margin, so designers add padding to a container instead.

These kinds add up. If a [component](../component.md), a reusable piece of an interface, has padding built into it, that space is added to the gap around it, and things can end up further apart than you planned.

### How teams do it

These published design systems all have a set of spacing amounts to choose from. They differ in how the amounts grow, and in how many sets there are.

| Design system | How the amounts grow | How many sets |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/foundations/spacing) | From a base of 8 pixels.<sup>6</sup> The number in the name is a percentage of it, so `space.200` is 16 pixels<sup>7</sup> | One, from 0 to 80 pixels |
| [Carbon](https://carbondesignsystem.com/elements/spacing/overview/), by IBM | In multiples of two, four and eight, from `spacing-01` at 2 pixels to `spacing-13` at 160 pixels<sup>8</sup> | One, used inside components and between them<sup>9</sup> |
| [GOV.UK](https://design-system.service.gov.uk/styles/spacing/), by the UK government | In steps of 5 pixels at first, then 10, up to 60<sup>10</sup> | Two. One changes with the size of the screen, and the other stays the same<sup>11</sup> |
| [Spectrum](https://spectrum.adobe.com/page/spacing/), by Adobe | By how the space looks to the eye<sup>12</sup> | Separate ones for inside a component and for the layout around it, which grow at different rates<sup>13</sup> |

### Common mistake

Naming the sides left and right. The start of a line is not always on the left.<sup>14</sup> Arabic and Hebrew are written from right to left, so space made for the left of a word ends up on the wrong side when the page is [localized](../../programming-terms/internationalization-and-localization/localization.md), which means adapted for a language and place. Say start and end, or `inline` and `block` as CSS does, and the space follows the [text direction](../../language-terms/writing-systems-and-scripts/text-direction.md).<sup>15</sup>

### Future friendly approach to spacing

**Start with one scale for everything.** You don't have to make separate spacing for pages and for components. If designers need help choosing, give them two small ranges of [decision tokens](decision-token.md), tokens named for how they are used, one for small things and one for large things.

This is the space inside a text input from Future Friendly UI, Sam Gordashko's design system.

| Token name | What it references | What it comes to |
| --- | --- | --- |
| `form.input.input-group.padding-inline` | `dimension.space.dynamic.sm` | `0.5rem` (8px) |
| `form.input.input-group.padding-block` | `dimension.space.dynamic.half` | `0.125rem` (2px) |
| `form.input.input-group.gap` | `dimension.space.dynamic.sm` | `0.5rem` (8px) |

`input-group` is the box that holds the text and any icons. In English, `padding-inline` is the space on the left and right of what is inside the box, and `padding-block` is the space above and below it. `gap` is the space between the text and an icon. The pixels in brackets are at the usual [text size](../typography/font-size.md) of 16px.

`dynamic` means the space is measured in `rem`, a unit that grows with the text size a reader has set. The same scale also exists as `dimension.space.fixed`, measured in pixels, which stays the same. In Future Friendly UI, the first is for space around text, so the space grows with the words. The second is for things that should never change size, such as a gap of one pixel.

Neither set changes with [density](density.md), how tight or roomy the interface is. Future Friendly UI keeps the amounts that do in a separate set, named `density.space`.

To set up your own spacing, try this.

* **Choose values in multiples of four.** It gives you rules to follow, so you are not choosing between every number from 1 to 100. You might start with 4, 8, 12, 16 and 24 pixels, and take bigger steps as things get larger. You can add a half step, such as 2 pixels, for very small gaps. If your team already uses another base, such as 5, the same idea works.
* **Call a margin a margin.** Figma's auto layout has no margin, but you can still name the token `margin` when you add it as padding, so developers know what you mean.
* **Leave room to press.** WCAG 2.2, the [accessibility](../design-systems/accessibility.md) guidelines for the web, require a target such as a button to be at least 24 by 24 CSS pixels, the pixels used in web code, at level AA. There are some exceptions. One is that a smaller target can pass if there is enough space around it.<sup>16</sup>

***

## References

**Parent:** [Design token](../design-token.md)

**Also called:**

* White space, or negative space: both are in [Cloudscape](https://cloudscape.design/foundation/visual-foundation/spacing), a design system by Amazon Web Services. White space does not have to be white

### Related terms and mentions

<details>

<summary>To choose the amounts: which list do people pick from? (6)</summary>

* [Decision token](decision-token.md): named for how a value is meant to be used. Two short lists, one for small things and one for large things, can help designers choose
* [Density](density.md): how tight or roomy the spacing in an interface is. If a team wants only some spaces to change with density, it can keep those tokens apart from the ones that stay
* [Design system](../design-system.md): its team can keep one set of amounts or several. GOV.UK has one that changes with the screen and one that stays the same
* [Option token](option-token.md): a value you can choose from. It can say "step 2", and not where to use that amount
* [Scale](scale.md): steps in an order, such as small to large. When designers share a scale, they do not pick 14 and 17 pixels for the same kind of card
* [Token type](token-type.md): says what kind of value a token holds. In the shared format an amount of space is a `dimension`, a number saved with its unit. A Figma variable holds only the number

</details>

<details>

<summary>To put space in a component: where does it go, and does it add up? (7)</summary>

* [Accessibility](../design-systems/accessibility.md): WCAG 2.2 requires a target, such as a button, to be at least 24 by 24 CSS pixels at Level AA, with some exceptions. A smaller one can pass if there is enough space around it
* [Component](../component.md): a part you reuse, such as a card. Space built into it is added to the gap around it, so things can end up further apart than you planned
* [Component anatomy](../design-systems/component-anatomy.md): the parts inside a component. An amount of space only makes sense on a part that can have it, such as a container
* [CSS](../../programming-terms/css.md): the code that styles web pages. CSS has margin, the space outside something, and Figma's auto layout does not. If you draw a margin as padding, tell the developers
* [Parent component](../design-systems/parent-component.md): sets the rules for the things inside it. The gap between them can be set there once, and not on each item
* [Vertical trim](../typography/vertical-trim.md): removes the empty space above and below text. Without it, equal padding can still look uneven, because the text box includes space nobody can see
* [Wrapper](../design-systems/wrapper.md): a container around other things. Some are there only to set the space between a label and its help text, and the name can tell a developer that

</details>

<details>

<summary>To support other languages and screens: does the space follow? (4)</summary>

* [Breakpoint](breakpoint.md): the width at which a design changes. Some teams change the space there too, so agree with your developers on which amounts change
* [Font size](../typography/font-size.md): the number that sets how large text is. Space in `rem` grows when a reader sets a larger text size, and not when only the font size of a label changes
* [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md): adapting a product to a language and a place. Translated text can be longer, shorter or taller, so test the space with it
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): which way text runs. Space made for the left of a word is on the wrong side in Arabic or Hebrew, and space named `start` or `inline` can follow the text

</details>

<details>

<summary>Backlinks: 29 pages that link to Spacing</summary>

**Design tokens (9):** [Alias token](alias-token.md) · [Brand](brand.md) · [Breakpoint](breakpoint.md) · [Density](density.md) · [Option token](option-token.md) · [Scale](scale.md) · [Theme dimension](theme-dimension.md) · [Token group](token-group.md) · [Token type](token-type.md)

**Writing systems & script terms (5):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md)

**Typography (5):** [Cap height](../typography/cap-height.md) · [Descender](../typography/descender.md) · [Font size](../typography/font-size.md) · [Line height](../typography/line-height.md) · [Vertical trim](../typography/vertical-trim.md)

**Design systems (8):** [Accessibility](../design-systems/accessibility.md) · [Component](../component.md) · [Component anatomy](../design-systems/component-anatomy.md) · [Mode](../design-systems/mode.md) · [Parent component](../design-systems/parent-component.md) · [Slot](../design-systems/slot.md) · [Theme](../theme.md) · [Wrapper](../design-systems/wrapper.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Internationalization & localization terms (1):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md)

</details>

### Further learning

* Code & specs: [padding-inline (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)
* Design tools: [Guide to auto layout in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma)
* Foundations: [Spacing (Atlassian Design System)](https://atlassian.design/foundations/spacing)

## Cited sources

1. "elements that are placed close to one another are assumed to be related." - Spacing, Atlassian Design System [https://atlassian.design/foundations/spacing](https://atlassian.design/foundations/spacing)
2. "The gap CSS shorthand property sets the gaps (also called gutters) between rows and columns on multi-column, flex, and grid containers." - gap, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap)
3. "The padding area, bounded by the padding edge, extends the content area to include the element's padding." - Introduction to the CSS box model, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction)
4. "The margin area, bounded by the margin edge, extends the border area to include an empty area used to separate the element from its neighbors." - Introduction to the CSS box model, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction)
5. "Set padding and gap" and "Padding is the empty or white space between the edge of a parent auto layout frame and its objects." - Guide to auto layout in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma)
6. "Our spacing system is built around a base unit of 8 pixels." - Spacing, Atlassian Design System [https://atlassian.design/foundations/spacing](https://atlassian.design/foundations/spacing)
7. "Each spacing value is a multiple of the base unit and ranges from 0px to 80px" and "space.200 is 200% of the size of the base unit, therefore represents 16px." - Spacing, Atlassian Design System [https://atlassian.design/foundations/spacing](https://atlassian.design/foundations/spacing)
8. "by using multiples of two, four, and eight." and "$spacing-01 0.125 2" and "$spacing-13 10 160" - Spacing, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/spacing/overview/](https://carbondesignsystem.com/elements/spacing/overview/)
9. "Spacing tokens can be used inside of components for building and between components for layout spacing." - Spacing, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/spacing/overview/](https://carbondesignsystem.com/elements/spacing/overview/)
10. "Spacing unit", "All screens", "1 5px", "2 10px", "9 60px" - Spacing, GOV.UK Design System [https://design-system.service.gov.uk/styles/spacing/](https://design-system.service.gov.uk/styles/spacing/)
11. "The Design System uses two different spacing scales – responsive and static." and "The responsive spacing scale adapts based on screen size." and "The static spacing scale stays the same for all screen sizes," - Spacing, GOV.UK Design System [https://design-system.service.gov.uk/styles/spacing/](https://design-system.service.gov.uk/styles/spacing/)
12. "Spectrum's spacing values are based on visual perception." - Spacing, Spectrum (Adobe) [https://spectrum.adobe.com/page/spacing/](https://spectrum.adobe.com/page/spacing/)
13. "Layout spacing and component spacing scale at different rates and serve different purposes." - Spacing, Spectrum (Adobe) [https://spectrum.adobe.com/page/spacing/](https://spectrum.adobe.com/page/spacing/)
14. "The start of a line is not always the left side of a line." - CSS logical properties and values, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
15. "The padding-inline CSS shorthand property defines the logical inline start and end padding of an element, which maps to physical padding properties depending on the element's writing mode, directionality, and text orientation." - padding-inline, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)
16. "The size of the target for pointer inputs is at least 24 by 24 CSS pixels, except when:" and "Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the bounding box of each, the circles do not intersect another target or the circle for another undersized target;" - Web Content Accessibility Guidelines (WCAG) 2.2, 2.5.8 Target Size (Minimum), Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
