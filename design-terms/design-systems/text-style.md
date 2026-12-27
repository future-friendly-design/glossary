---
term: Text style
slug: text-style
aliases:
  - type style
  - typography token
keywords:
  - type style
  - typography token
tags:
  - design-system
level: foundational
depth: deep
summary: "A text style combines a lot of different properties and attributes into one composite style for text."
tool_names:
  figma: Text style
related:
  - style
  - composite-token
  - typeface
  - line-height
  - breakpoint
child_of: style
status: voice-passed
updated: 2026-12-25
contributors:
  - sam-gordashko
further_reading:
  - title: "Typography type, Design Tokens Format Module 2025.10"
    url: https://www.designtokens.org/tr/2025.10/format/#x9-8-typography
    type: code
  - title: "Create and apply text styles (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles
    type: design-tool
license: CC-BY-4.0
---

# Text style

## Definition

A text style combines a lot of different properties and attributes into one composite style for text.

Composite means made of several parts. A text style is one kind of [style](style.md), a set of properties you define once in Figma and reuse. In a token file, the same idea is a [composite token](../design-tokens/composite-token.md), one [design token](../design-token.md) whose value is made of several parts.

### Why it matters in design systems

A heading has a [typeface](../../programming-terms/fonts/typeface.md), a [weight](../../programming-terms/fonts/font-weight.md), a size and a [line height](../typography/line-height.md), which is how much space each line takes up. A text style keeps them together under one name, so nobody has to set them one at a time.

Without text styles, one designer makes a page title 32 pixels and semi-bold, and another makes it 30 pixels and bold. Both look fine alone, and side by side they don't match. With a text style, both designers pick the same name and get the same title.

That name is what everyone will use, so it is worth getting right. Designers pick it, developers build it, and people who only open the file now and then have to find it quickly. A small set of clear names helps all of them. That is how a [design system](../design-system.md), the set of related systems that manage a team's design decisions, keeps its text the same across many pages.

It also helps to know what a text style leaves out, because that depends on the tool. In Figma, a design tool, it holds these.<sup>1</sup>

| Saved in a text style | Not saved |
| --- | --- |
| Font family, weight and size | Colour |
| Line height and [letter spacing](../typography/letter-spacing.md) | Alignment |
| Space between paragraphs, and indents | How the text box resizes |
| Underlines and other decoration | |
| Letter case, such as all capitals, and lists | |
| [OpenType features](../../programming-terms/fonts/opentype-features.md), instructions built into a font, some of them optional | |

In Figma, colour is a separate decision, so the same style can be dark on a page and white on a button. In Sketch, another design tool, you can choose whether to include the colour.<sup>2</sup>

### How teams do it

These published design systems all have names for their text. They build the names in different ways.

| Design system | How it names text | An example |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/foundations/typography) | The kind of text, then a size in words | `font.heading.large`<sup>3</sup> |
| [Primer](https://primer.style/product/primitives/typography/), by GitHub | The kind of text, then a size in words. `shorthand` means that all the settings come together<sup>4</sup> | `--text-title-shorthand-large`<sup>5</sup> |
| [Carbon](https://carbondesignsystem.com/elements/typography/type-sets/), by IBM | The kind of text, then a number. `heading-01` is 14 pixels and `heading-07` is 54 pixels, so here a bigger number means bigger text | `heading-03`<sup>6</sup> |
| [USWDS](https://designsystem.digital.gov/utilities/font-size-and-family/), the U.S. government's design system | It has small classes, which are names a developer adds to text on a web page to style it. One sets the font and the size, and another sets the weight | `.font-heading-lg`<sup>7</sup> and `.text-bold`<sup>8</sup> |

### Common mistake

Naming text styles `H1`, `H2` and `P`. Those are names for the parts of a web page, and they describe one use. Can you use a `P` style for words that are not a paragraph? If a page has a heading, a title and a subtitle, which one gets which name? The numbers confuse people too, because a bigger number usually means smaller text. When the `H1` is too large for a phone, you are stuck. Choose a name for the kind of text and its size, and let developers pick the right heading level for the page, which matters to people who use a screen reader, software that reads a page aloud. When the size and the heading level are tied together, people skip the `H1` because it looks too big, and the page ends up without one.

### Future friendly approach to text styles

**Name the kind of text, then the size, then how much it stands out.** How much something stands out is called [emphasis](../design-tokens/emphasis.md). These are four of the kinds of text in Future Friendly UI, Sam Gordashko's design system.

| Kind | What it is for | One of its styles |
| --- | --- | --- |
| `display` | Very large, decorative text, such as the first words on a home page | `font.display.lg-expressive` |
| `statement` | Headings and other short text that draws attention | `font.statement.2xl-strong` |
| `body` | Paragraphs and longer reading | `font.body.md-standard` |
| `label` | Words on parts of the interface, such as a button | `font.label.md-standard` |

The last word of `lg-expressive` is an [emphasis](../design-tokens/emphasis.md) word too. It is no heavier than `strong`, and in English it stands out by being italic.

In English, in its `white-label` brand, `font.statement.2xl-strong` is Inter, semi-bold, with a line height of `1.25`. Its size is `2rem` on mobile and `2.5rem` on desktop, because the size changes at a [breakpoint](../design-tokens/breakpoint.md). `rem` is a unit that grows with the text size a reader has set. The name of the style is the same on both.

To try this with your own text styles, start here.

* **Use emphasis words, not weights.** `strong` can be semi-bold, bold or black. If you change your mind, the name is still accurate. `heading-bold` is wrong the day you switch to semi-bold.
* **Choose words your team understands.** `statement` may not be the word for you. `heading-2xl-strong` works in the same way. Ask a few people what they think a name is for before you settle on it.
* **Check more than one [script](../../language-terms/writing-systems-and-scripts/script.md).** A line height that suits English can be too tight for scripts with marks above and below the symbols. If your product is used in several [languages](../../language-terms/linguistics/language.md), try each style with real text in all of them.
* **Check what is inside.** In Figma, the parts of a text style can use [variables](../figma-variable.md), named values you can reuse, and they don't have to. Open the style's settings to see, because only the parts that use variables can change with a [theme](../theme.md), the styling decisions for a specific context. Before you delete a variable, check that no text style is using it.

***

### Also called

Some teams say type style.<sup>9</sup> The [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md), which publishes a format for token files, calls the token type `typography`,<sup>10</sup> so you may hear typography token as well. Be careful with "font style". In CSS, the code that styles web pages, `font-style` is only the setting for italic and slanted text.<sup>11</sup>

### Related terms and mentions

[Ascender](../typography/ascender.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Composite token](../design-tokens/composite-token.md) · [Descender](../typography/descender.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md) · [Emphasis](../design-tokens/emphasis.md) · [Figma variable](../figma-variable.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Hierarchy](../design-tokens/hierarchy.md) · [Language](../../language-terms/linguistics/language.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Style](style.md) · [Theme](../theme.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Design systems](./)

### Further reading

* Code & specs: [Typography type, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
* Design tools: [Create and apply text styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)

### Sources

1. "Use the table below to see which properties are included in text styles." and "Color / fill" and "Horizontal and vertical alignment" and "Resizing behavior" - Create and apply text styles, Figma Learn [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)
2. "you can choose whether to include color and alignment as part of the style." - Text Styles, Sketch [https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/](https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/)
3. "font.heading.large" - Typography, Atlassian Design System [https://atlassian.design/foundations/typography](https://atlassian.design/foundations/typography)
4. "Use the font declaration to set all font properties at once" - Typography, Primer (GitHub) [https://primer.style/product/primitives/typography/](https://primer.style/product/primitives/typography/)
5. "--text-title-shorthand-large" - Typography, Primer (GitHub) [https://primer.style/product/primitives/typography/](https://primer.style/product/primitives/typography/)
6. "heading-01 Type: IBM Plex Sans Size: 14px", "heading-03 Type: IBM Plex Sans Size: 20px" and "heading-07 Type: IBM Plex Sans Size: 54px" - Type sets, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
7. "Type-based size and family utilities" and ".font-heading-lg" - Font size and family, U.S. Web Design System [https://designsystem.digital.gov/utilities/font-size-and-family/](https://designsystem.digital.gov/utilities/font-size-and-family/)
8. "CSS property: font-weight" and ".text-bold" - Text styles, U.S. Web Design System [https://designsystem.digital.gov/utilities/text-styles/](https://designsystem.digital.gov/utilities/text-styles/)
9. "controlled usage of type styles helps manage the display of content" - Typography, Carbon Design System [https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview](https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview)
10. "The $type property MUST be set to the string typography." - Design Tokens Format Module 2025.10, 9.8 Typography [https://www.designtokens.org/tr/2025.10/format/#x9-8-typography](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
11. "The font-style CSS property sets whether a font should be styled with a normal, italic, or oblique face from its font-family." - font-style, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style)
