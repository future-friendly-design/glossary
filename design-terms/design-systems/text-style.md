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
updated: 2027-01-02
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

A heading has a [typeface](../../programming-terms/fonts/typeface.md), a [weight](../../programming-terms/fonts/font-weight.md), a [size](../typography/font-size.md) and a [line height](../typography/line-height.md), which is how much space each line takes up. A text style keeps them together under one name, so nobody has to set them one at a time.

Without text styles, one designer makes a page title 32 pixels and semi-bold, and another makes it 30 pixels and bold. Both look fine alone, and side by side they don't match. With a text style, both designers pick the same name and get the same title.

That name is what everyone will use, so it is worth getting right. Designers pick it, developers build it, and people who only open the file now and then have to find it quickly. A small set of clear names helps all of them. That is how a [design system](../design-system.md), the set of related systems that manage a team's design decisions, keeps its text the same across many pages.

It also helps to know what a text style leaves out, because that depends on the tool. In Figma, a design tool, it holds these.<sup>1</sup>

| Saved in a text style | Not saved |
| --- | --- |
| Font family, weight and size | Colour |
| Line height and [letter spacing](../typography/letter-spacing.md) | Alignment |
| Space between paragraphs, and indents | How the text box resizes |
| Underlines and other decoration | [Fallback fonts](../../programming-terms/fonts/fallback-font.md), because the style holds one [font](../../programming-terms/fonts/font.md)<sup>2</sup> |
| Letter case, such as all capitals, and lists | |
| [OpenType features](../../programming-terms/fonts/opentype-features.md), instructions built into a font, some of them optional | |
| [Vertical trim](../typography/vertical-trim.md), which removes the space above and below the text | |
| Wrap style, which decides where the lines break | |

In Figma, colour is a separate decision, so the same style can be dark on a page and white on a button. In Sketch, another design tool, you can choose whether to include the colour.<sup>3</sup>

### How teams do it

These published design systems all have names for their text. They build the names in different ways.

| Design system | How it names text | An example |
| --- | --- | --- |
| [Atlassian](https://atlassian.design/foundations/typography) | The kind of text, then a size in words | `font.heading.large`<sup>4</sup> |
| [Primer](https://primer.style/product/primitives/typography/), by GitHub | The kind of text, then a size in words. `shorthand` means that all the settings come together<sup>5</sup> | `--text-title-shorthand-large`<sup>6</sup> |
| [Carbon](https://carbondesignsystem.com/elements/typography/type-sets/), by IBM | The kind of text, then a number. `heading-01` is 14 pixels and `heading-07` is 54 pixels, so here a bigger number means bigger text | `heading-03`<sup>7</sup> |
| [USWDS](https://designsystem.digital.gov/utilities/font-size-and-family/), the U.S. government's design system | It has small classes, which are names a developer adds to text on a web page to style it. One sets the font and the size, and another sets the weight | `.font-heading-lg`<sup>8</sup> and `.text-bold`<sup>9</sup> |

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

In English, in its `white-label` brand, `font.statement.2xl-strong` is Inter, semi-bold, with a line height of `1.25`. Its size is `2rem` on mobile and `2.5rem` on desktop, because the size changes at a [breakpoint](../design-tokens/breakpoint.md). `rem` is a unit that grows with the text size a reader has set. The name of the style is the same on both. The style does not hold a maximum [line length](../typography/line-length.md), so that has a token of its own. [Readability](../typography/readability.md#future-friendly-approach-to-readability) shows how they work together.

To try this with your own text styles, start here.

* **Use emphasis words, not weights.** `strong` can be semi-bold, bold or black. If you change your mind, the name is still accurate. `heading-bold` is wrong the day you switch to semi-bold.
* **Choose words your team understands.** `statement` may not be the word for you. `heading-2xl-strong` works in the same way. Ask a few people what they think a name is for before you settle on it.
* **Check more than one [script](../../language-terms/writing-systems-and-scripts/script.md).** A line height that suits English can be too tight for scripts with marks above and below the symbols. If your product is used in several [languages](../../language-terms/linguistics/language.md), try each style with real text in all of them. When one setting does not suit them all, that is a signal: it may need to live in a language [theme](../theme.md#when-one-setting-does-not-suit-every-language), the decisions that change with the active language. A line height that you type in Figma cannot change that way, so there the language needs another text style.
* **Check what is inside.** In Figma, the parts of a text style can use [variables](../figma-variable.md), named values you can reuse, and they don't have to. Open the style's settings to see, because only the parts that use variables can change with a theme, the styling decisions for a specific context. Before you delete a variable, check that no text style is using it.

***

## References

**Parent:** [Style](style.md)

**Also called:**

* Type style: the name in [Carbon](https://www.carbondesignsystem.com/building-blocks/foundations/typography/overview), by IBM
* `typography`: the name of the matching type of token in [the shared format for token files](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)

### Related terms and mentions

<details>

<summary>To name a text style: will the name still be right later? (4)</summary>

* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes. The size of a style can change there while its name stays the same
* [Emphasis](../design-tokens/emphasis.md): how much something stands out. A word such as `strong` still fits when semi-bold becomes bold
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. A style with `bold` in its name is wrong on the day the weight changes
* [Hierarchy](../design-tokens/hierarchy.md): the order of importance. `H1` and `H2` are levels on a web page, so a style with that name is hard to use for anything else

</details>

<details>

<summary>To fill in a text style: what does a text style hold? (8)</summary>

* [Font size](../typography/font-size.md): the number that sets how large text is. When it changes with the screen, the name of the style can stay the same
* [Letter spacing](../typography/letter-spacing.md): the space between the characters in a piece of text. In Figma, type it as a percentage into the style itself, because a number variable is read as pixels
* [Line height](../typography/line-height.md): how much space each line takes up. It is saved with the size, because the two only look right together
* [Line length](../typography/line-length.md): how far a line runs. A text style does not hold its maximum, so save that in a token of its own
* [OpenType features](../../programming-terms/fonts/opentype-features.md): instructions built into a font, some of them optional. In Figma, a text style can save which of the optional ones are on, such as kerning, or digits of equal width for prices. A font that does not have one cannot show it
* [Readability](../typography/readability.md): how comfortably a reader moves through a block of text. It depends on the size and the line height in the style, and on the line length, which you save beside it
* [Typeface](../../programming-terms/fonts/typeface.md): the design of the symbols and marks of a script. It is one of the settings, and it can come from a variable. When it changes, look at the size and the line height of every style again, because the new one can look larger or smaller, and sit higher or lower
* [Vertical trim](../typography/vertical-trim.md): the setting that removes the extra space above and below the text in a text box. In Figma, a text style can hold it. A button with that style can then get shorter, so look at its padding again

</details>

<details>

<summary>To use a text style in more languages and themes: what has to be checked again? (6)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font software uses when the one in the style is not available, or has no shape for a character. The style does not say which font that is, so look for the list in the code
* [Figma variable](../figma-variable.md): a value saved under a name in Figma. It can hold another typeface for each language, so check which text styles use it
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. A style holds one font, and another script often needs a second one
* [Language](../../language-terms/linguistics/language.md): try each style with real text in every language you support
* [Script](../../language-terms/writing-systems-and-scripts/script.md): the symbols, marks and rules used to write one or more languages. A line height that suits English text can be too tight for the marks in another script
* [Theme](../theme.md): the styling decisions for one context, such as a brand. Only the parts of the style that use variables can change with it

</details>

<details>

<summary>To share a text style with developers: what is it called in the tokens? (4)</summary>

* [Composite token](../design-tokens/composite-token.md): one token with several values that belong together. A typography token is one of these, and it may not hold everything that the text style holds
* [Design system](../design-system.md): with one set of names for its text styles, designers and developers can use the same name
* [Design token](../design-token.md): a design decision written down with a name. The text style is a way to use one in Figma, and it is not the token
* [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md): writes a shared format for token files. The format has a type called `typography`, so a developer may say typography token

</details>

<details>

<summary>Backlinks: 36 pages that link to Text style</summary>

**Design systems (3):** [Figma variable](../figma-variable.md) · [Style](style.md) · [Theme](../theme.md)

**Writing systems & script terms (1):** [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md)

**Typography (15):** [Ascender](../typography/ascender.md) · [Descender](../typography/descender.md) · [Figure styles](../typography/figure-styles.md) · [Font size](../typography/font-size.md) · [Kerning](../typography/kerning.md) · [Leading](../typography/leading.md) · [Legibility](../typography/legibility.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Readability](../typography/readability.md) · [Script (typeface)](../typography/script-typeface.md) · [Small caps](../typography/small-caps.md) · [Tracking](../typography/tracking.md) · [Vertical trim](../typography/vertical-trim.md) · [x-height](../typography/x-height.md)

**Design tokens (4):** [Breakpoint](../design-tokens/breakpoint.md) · [Composite token](../design-tokens/composite-token.md) · [Emphasis](../design-tokens/emphasis.md) · [Hierarchy](../design-tokens/hierarchy.md)

**Font terms (11):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Faux italic](../../programming-terms/fonts/faux-italic.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Ligature](../../programming-terms/fonts/ligature.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [OpenType features](../../programming-terms/fonts/opentype-features.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Variable font](../../programming-terms/fonts/variable-font.md)

**Internationalization & localization terms (1):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [Typography type, Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/#x9-8-typography)
* Design tools: [Create and apply text styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)

## Cited sources

1. "Use the table below to see which properties are included in text styles." and "Color / fill" and "Horizontal and vertical alignment" and "Resizing behavior" - Create and apply text styles, Figma Learn [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles) ; "Include a wrap style in the style's type properties when you create or edit it" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties) ; "leadingTrim: LeadingTrim" - TextStyle, Figma Plugin API [https://developers.figma.com/docs/plugins/api/TextStyle/](https://developers.figma.com/docs/plugins/api/TextStyle/)
2. "fontName: FontName" - TextStyle, Figma Plugin API [https://developers.figma.com/docs/plugins/api/TextStyle/](https://developers.figma.com/docs/plugins/api/TextStyle/) ; "readonly family: string" - FontName, Figma Plugin API [https://developers.figma.com/docs/plugins/api/FontName/](https://developers.figma.com/docs/plugins/api/FontName/)
3. "you can choose whether to include color and alignment as part of the style." - Text Styles, Sketch [https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/](https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/)
4. "font.heading.large" - Typography, Atlassian Design System [https://atlassian.design/foundations/typography](https://atlassian.design/foundations/typography)
5. "Use the font declaration to set all font properties at once" - Typography, Primer (GitHub) [https://primer.style/product/primitives/typography/](https://primer.style/product/primitives/typography/)
6. "--text-title-shorthand-large" - Typography, Primer (GitHub) [https://primer.style/product/primitives/typography/](https://primer.style/product/primitives/typography/)
7. "heading-01 Type: IBM Plex Sans Size: 14px", "heading-03 Type: IBM Plex Sans Size: 20px" and "heading-07 Type: IBM Plex Sans Size: 54px" - Type sets, Carbon Design System (IBM) [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
8. "Type-based size and family utilities" and ".font-heading-lg" - Font size and family, U.S. Web Design System [https://designsystem.digital.gov/utilities/font-size-and-family/](https://designsystem.digital.gov/utilities/font-size-and-family/)
9. "CSS property: font-weight" and ".text-bold" - Text styles, U.S. Web Design System [https://designsystem.digital.gov/utilities/text-styles/](https://designsystem.digital.gov/utilities/text-styles/)
