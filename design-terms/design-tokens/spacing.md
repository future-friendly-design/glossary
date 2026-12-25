---
term: Spacing
slug: spacing
aliases:
  - whitespace
  - white space
  - spacing token
  - space token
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
version_added: 0.1
updated: 2026-12-25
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

A container is a box that holds other things, such as a card or a button. In a [design system](../design-system.md), each amount of space is saved as a [design token](../design-token.md), a design decision written in a common language, and the amounts line up on a [scale](scale.md), from the smallest to the largest.

### Why it matters in design systems

Look at a card with a title, a line of text and a button. You know the title belongs to the text because they sit close together. When things are placed close together, people assume they are related.<sup>1</sup> Space does that work without a line or a colour.

Spacing also gives things enough room that you can understand what is going on as you look at them. When the same few amounts come back again and again, the page has a steady rhythm.

There are three kinds to know.

| Kind | Where the space is |
| --- | --- |
| Gap | Between the items in a container<sup>2</sup> |
| Padding | Inside a container, between its edge and its content<sup>3</sup> |
| Margin | Outside something, between it and what is next to it<sup>4</sup> |

In CSS, the code that styles web pages, all three exist. In Figma's auto layout, the feature that arranges layers for you, you set the gap and the padding on the container.<sup>5</sup> There is no margin, so designers add padding to a container instead. If you do that, you can still name the token `margin`, so developers know what you mean.

These kinds add up. If a [component](../component.md), a reusable piece of an interface, has padding built into it, that space is added to the gap around it, and things can end up further apart than you planned.

### Example

This is the space inside a text input from Future Friendly UI, Sam Gordashko's design system.

| Token name | What it references | What it comes to |
| --- | --- | --- |
| `form.input.input-group.padding-inline` | `dimension.space.dynamic.sm` | `0.5rem` (8px) |
| `form.input.input-group.padding-block` | `dimension.space.dynamic.half` | `0.125rem` (2px) |
| `form.input.input-group.gap` | `dimension.space.dynamic.sm` | `0.5rem` (8px) |

`input-group` is the box that holds the text and any icons. In English, `padding-inline` is the space on the left and right of what is inside the box, and `padding-block` is the space above and below it. `gap` is the space between the text and an icon. The pixels in brackets are at the usual text size of 16px.

`dynamic` means the space is measured in `rem`, a unit that grows with the text size a reader has set. The same scale also exists as `dimension.space.fixed`, measured in pixels, which stays the same. Use the first for space around text, so the space grows with the words. Use the second for things that should never change size, such as a gap of one pixel.

### Also called

Designers also say white space or whitespace. White space does not have to be white. It is any empty area. In token files, the [token type](token-type.md), the kind of value a token holds, is `dimension`, which is an amount of distance in one direction.<sup>6</sup>

### Common mistake

Naming the sides left and right. The start of a line is not always on the left.<sup>7</sup> Arabic and Hebrew are written from right to left, so space made for the left of a word ends up on the wrong side when the page is [localized](../../programming-terms/internationalization-and-localization/localization.md), which means adapted for a language and place. Say start and end, or `inline` and `block` as CSS does, and the space follows the [text direction](../../language-terms/writing-systems-and-scripts/text-direction.md).<sup>8</sup>

### In practice

* **Choose values in multiples of four.** It gives you rules to follow, so you are not choosing between every number from 1 to 100. You might start with 4, 8, 12, 16 and 24 pixels, and take bigger steps as things get larger. You can add a half step, such as 2 pixels, for very small gaps.
* **Start with one scale for everything.** You don't have to make separate spacing for pages and for components. If designers need help choosing, give them two small ranges of [decision tokens](decision-token.md), tokens named for how they are used, one for small things and one for large things.
* **Leave room to press.** WCAG 2.2, the [accessibility](../design-systems/accessibility.md) guidelines for the web, require a target such as a button to be at least 24 by 24 CSS pixels, the pixels used in web code, at level AA. There are some exceptions. One is that a smaller target can pass if there is enough space around it.<sup>9</sup>

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Alias token](alias-token.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md) · [Brand](brand.md) · [Breakpoint](breakpoint.md) · [Component](../component.md) · [Component anatomy](../design-systems/component-anatomy.md) · [Decision token](decision-token.md) · [Density](density.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Mode](../design-systems/mode.md) · [Option token](option-token.md) · [Parent component](../design-systems/parent-component.md) · [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) · [Scale](scale.md) · [Slot](../design-systems/slot.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Theme](../theme.md) · [Theme dimension](theme-dimension.md) · [Token group](token-group.md) · [Token type](token-type.md) · [Vertical trim](../typography/vertical-trim.md) · [Design tokens](./)

### Further reading

* Code & specs: [padding-inline (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)
* Design tools: [Guide to auto layout in Figma (Figma Learn)](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma)
* Foundations: [Spacing (Atlassian Design System)](https://atlassian.design/foundations/spacing)

### Sources

1. "elements that are placed close to one another are assumed to be related." - Spacing, Atlassian Design System [https://atlassian.design/foundations/spacing](https://atlassian.design/foundations/spacing)
2. "The gap CSS shorthand property sets the gaps (also called gutters) between rows and columns on multi-column, flex, and grid containers." - gap, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap)
3. "The padding area, bounded by the padding edge, extends the content area to include the element's padding." - Introduction to the CSS box model, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction)
4. "The margin area, bounded by the margin edge, extends the border area to include an empty area used to separate the element from its neighbors." - Introduction to the CSS box model, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction)
5. "Set padding and gap" and "Padding is the empty or white space between the edge of a parent auto layout frame and its objects." - Guide to auto layout in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma)
6. "Represents an amount of distance in a single dimension in the UI, such as a position, width, height, radius, or thickness." - Design Tokens Format Module 2025.10, 8.2 Dimension [https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension](https://www.designtokens.org/tr/2025.10/format/#x8-2-dimension)
7. "The start of a line is not always the left side of a line." - CSS logical properties and values, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
8. "The padding-inline CSS shorthand property defines the logical inline start and end padding of an element, which maps to physical padding properties depending on the element's writing mode, directionality, and text orientation." - padding-inline, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)
9. "The size of the target for pointer inputs is at least 24 by 24 CSS pixels, except when:" and "Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the bounding box of each, the circles do not intersect another target or the circle for another undersized target;" - Web Content Accessibility Guidelines (WCAG) 2.2, 2.5.8 Target Size (Minimum), Level AA (a requirement) [https://www.w3.org/TR/WCAG22/#target-size-minimum](https://www.w3.org/TR/WCAG22/#target-size-minimum)
