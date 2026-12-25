---
term: Text style
slug: text-style
aliases:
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
version_added: 0.1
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

That name is what everyone will use, so it is worth getting right. Designers pick it, developers build it, and people who only open the file now and then have to find it quickly. A small set of clear names helps all of them.

It also helps to know what a text style leaves out. In Figma, it holds these.<sup>1</sup>

| Saved in a text style | Not saved |
| --- | --- |
| Font family, weight and size | Colour |
| Line height and [letter spacing](../typography/letter-spacing.md) | Alignment |
| Space between paragraphs, and indents | How the text box resizes |
| Underlines and other decoration | |
| Letter case, such as all capitals, and lists | |
| [OpenType features](../../programming-terms/fonts/opentype-features.md), extra options built into a font | |

Colour is a separate decision, so the same style can be dark on a page and white on a button.

### Example

Future Friendly UI, Sam Gordashko's [design system](../design-system.md), names its text styles by the kind of text, then the size, then the [emphasis](../design-tokens/emphasis.md), which is how much it stands out. These are four of its kinds.

| Kind | What it is for | One of its styles |
| --- | --- | --- |
| `display` | Very large, decorative text, such as the first words on a home page | `font.display.lg-expressive` |
| `statement` | Headings and other short text that draws attention | `font.statement.2xl-strong` |
| `body` | Paragraphs and longer reading | `font.body.md-standard` |
| `label` | Words on parts of the interface, such as a button | `font.label.md-standard` |

In English, in its `white-label` brand, `font.statement.2xl-strong` is Inter, semi-bold, with a line height of `1.25`. Its size is `2rem` on mobile and `2.5rem` on desktop, because the size changes at a [breakpoint](../design-tokens/breakpoint.md). Its name is the same on both.

### Also called

Some teams say type style.<sup>2</sup> The [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md), which publishes a format for token files, calls the token type `typography`,<sup>3</sup> so you may hear typography token as well. Be careful with "font style". In CSS, the code that styles web pages, `font-style` is only the setting for italic and slanted text.<sup>4</sup>

### Common mistake

Naming text styles `H1`, `H2` and `P`. Those are names for the parts of a web page, and they describe one use. Can you use a `P` style for words that are not a paragraph? If a page has a heading, a title and a subtitle, which one gets which name? The numbers confuse people too, because a bigger number usually means smaller text. When the `H1` is too large for a phone, you are stuck. Choose a name for the kind of text and its size, and let developers pick the right heading level for the page, which matters to people who use a screen reader, software that reads a page aloud. When the size and the heading level are tied together, people skip the `H1` because it looks too big, and the page ends up without one.

### In practice

* **Use emphasis words, not weights.** `strong` can be semi-bold, bold or black. If you change your mind, the name is still accurate. `heading-bold` is wrong the day you switch to semi-bold.
* **Choose words your team understands.** `statement` may not be the word for you. `heading-2xl-strong` works in the same way. Ask a few people what they think a name is for before you settle on it.
* **Check more than one [script](../../language-terms/writing-systems-and-scripts/script.md).** A line height that suits English can be too tight for scripts with marks above and below the symbols. If your product is used in several [languages](../../language-terms/linguistics/language.md), try each style with real text in all of them.
* **Check what is inside.** The parts of a text style can use [variables](../figma-variable.md), named values you can reuse, and they don't have to. Open the style's settings to see, because only the parts that use variables can change with a [theme](../theme.md), the styling decisions for a specific context. Before you delete a variable, check that no text style is using it.

***

### Related terms and mentions

[Breakpoint](../design-tokens/breakpoint.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Composite token](../design-tokens/composite-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md) · [Emphasis](../design-tokens/emphasis.md) · [Figma variable](../figma-variable.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Hierarchy](../design-tokens/hierarchy.md) · [Language](../../language-terms/linguistics/language.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Style](style.md) · [Theme](../theme.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Design systems](./)

### Further reading

* Code & specs: [Typography type, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
* Design tools: [Create and apply text styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)

### Sources

1. "Use the table below to see which properties are included in text styles." and "Color / fill" and "Horizontal and vertical alignment" and "Resizing behavior" - Create and apply text styles, Figma Learn [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)
2. "controlled usage of type styles helps manage the display of content" - Typography, Carbon Design System [https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview](https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview)
3. "The $type property MUST be set to the string typography." - Design Tokens Format Module 2025.10, 9.8 Typography [https://www.designtokens.org/tr/2025.10/format/#x9-8-typography](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
4. "The font-style CSS property sets whether a font should be styled with a normal, italic, or oblique face from its font-family." - font-style, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-style)
