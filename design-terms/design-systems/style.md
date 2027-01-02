---
term: Style
slug: style
aliases:
  - Figma style
  - color style
  - effect style
keywords:
  - Figma style
  - color style
  - effect style
tags:
  - design-system
level: foundational
depth: deep
summary: "A style is a set of properties or attributes that you define once in Figma and reuse across your design."
tool_names:
  figma: Style
related:
  - figma-variable
  - composite-token
  - mode
  - theme
  - design-token
  - design-system
child_of: design-system
contrasts_with:
  - figma-variable
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "The difference between variables and styles (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles
    type: design-tool
license: CC-BY-4.0
---

# Style

## Definition

A style is a set of properties or attributes that you define once in Figma and reuse across your design.

You can create styles for colour, text, effects such as shadows, and layout guides. Figma also has animation styles, which work only in Figma Motion, its animation feature.<sup>1</sup> A style can hold several values at once,<sup>2</sup> and that is the main difference from a [Figma variable](../figma-variable.md), a named and reusable value that shows one value at a time.<sup>3</sup>

You don't have to choose one or the other. A style can hold values you type in, or it can use variables for some of them.<sup>4</sup> Using variables inside a style is what lets it change with a [mode](mode.md), one of the sets of values you can switch between. It does not work the other way around. A style cannot be used inside another style or a variable.<sup>5</sup>

### Why it matters in design systems

Think of a heading. It has a [typeface](../../programming-terms/fonts/typeface.md), a [font weight](../../programming-terms/fonts/font-weight.md), a [font size](../typography/font-size.md), a [line height](../typography/line-height.md) and [letter spacing](../typography/letter-spacing.md), and they only look right together. A style saves all of those settings under one name in Figma, a design tool, so a designer can apply the whole set at once.

If you don't save that as a style, you are asking designers to recreate those settings by hand every single time. Someone gets the size right and forgets the line height, and now the product has two headings that almost match.

With a style, every heading that uses it is the same. If the team changes the style, the headings that use it change too. That helps a [design system](../design-system.md), the set of related systems that manage a team's design decisions, stay consistent across many files and many people. The same is true for a shadow, which also has several settings that belong together.

### How teams do it

Design tools save sets of settings in similar ways, and teams differ on what they use styles for.

| Who | What it does |
| --- | --- |
| [Primer](https://primer.style/product/getting-started/figma/), by GitHub, in Figma | Uses styles for text and shadows for now, and wants to move everything to variables<sup>6</sup> |
| [Penpot](https://help.penpot.app/user-guide/design-systems/assets/), another design tool | Saves [typography](../../terms/typography.md) styles for text.<sup>7</sup> It also has a token that groups several text settings<sup>8</sup> |
| [Sketch](https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/layer-styles/), another design tool | Has Text Styles for text and Layer Styles for shapes.<sup>9</sup> You choose whether a text style includes colour and alignment<sup>10</sup> |

### Common mistake

Expecting a text style to match the code. A text style looks like one thing in Figma, but in code its parts are separate properties, and Figma's settings do not line up with them one for one. A style called `Heading 1` does not make the text a heading on a web page either. That is a separate choice a developer makes, and it matters to [people who use a screen reader](accessibility.md), software that reads a page aloud. Share the style's name and the values inside it, and say what the text is for.

### Future friendly approach to styles

**Save a style when the settings belong together.** This table is one way to decide. Styles for a single colour work too.

| You want to save | Try |
| --- | --- |
| One colour, or one number such as a space or a corner | A variable |
| Text settings, a shadow or a gradient | A style |
| Text settings or a shadow that change with a [theme](../theme.md), the styling decisions for a specific context such as a [brand](../design-tokens/brand.md) | A style that uses variables |

A value made of several values is called composite. In a token file the same idea is a [composite token](../design-tokens/composite-token.md), a [design token](../design-token.md) made up of several named values.<sup>11</sup> For text settings and shadows, a style is the way to bring one into Figma, because a single variable cannot hold the whole set. As with a variable, the style is a way to use the token in Figma, and it is not the token.

This is one [text style](text-style.md) from Future Friendly UI, Sam Gordashko's design system. It is written as a composite token named `font.body.md-standard`, and each part references another token. The values below come from its brand named `white-label`.

| Part | What it references | What it comes to in English |
| --- | --- | --- |
| Font family | `language.font-family.body` | Inter |
| Font weight | `language.font-weight.body-standard` | regular |
| Font size | `responsive.font-size.body-md` | `1rem` |
| Line height | `brand-calculated.line-heights.body-md-comfortable` | `1.375` |
| Letter spacing | `brand-identity.letter-spacing.body-md` | `0em` |

A designer picks one style and gets all five settings. When the [language](../../language-terms/linguistics/language.md) is switched to Ukrainian, the font family becomes [Noto Sans](../../programming-terms/fonts/noto-fonts.md) and the designer does not have to pick a new style. `rem` is a unit that grows with the text size a reader has set, and `em` is a unit equal to the font size of the text.

To try this in your own file, start here.

* **Save it when the settings belong together.** If you would never change the font size without looking at the line height, that is a style. A single value on its own usually works better as a variable.
* **Name the job, not the look.** `body/md-standard` still makes sense after the typeface changes. `inter-16-regular` does not.
* **Expect to set borders by hand.** Figma has no border style. A border's colour, width and corner are separate settings, so give each one its own variable.

***

## References

**Parent:** [Design system](../design-system.md)

**Also called:**

* Layer Style: the name in [Sketch](https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/layer-styles/), a design tool, for a style on a shape

### Related terms and mentions

<details>

<summary>To choose how to save a setting: a style, a variable or both? (8)</summary>

* [Brand](../design-tokens/brand.md): one kind of theme. One text style can show another typeface for each brand when its font family is a variable
* [Composite token](../design-tokens/composite-token.md): one token with several values that belong together. For text or a shadow, a style can bring one into Figma. There is no style for a border
* [Design token](../design-token.md): a design decision that can be used in any tool. The style is not the token, and the two may not hold the same settings
* [Figma variable](../figma-variable.md): a value saved under a name in Figma. It can be enough for one colour or one size, and a style keeps several settings together
* [Language](../../language-terms/linguistics/language.md): people may read the same screen in English or Ukrainian. When the typeface is a variable, one style can show the right one for each
* [Mode](mode.md): one of the sets of values you can switch between. A style changes with the mode only when it uses variables that have a value for each
* [Scoping](scoping.md): limits where a variable shows up in Figma. Styles cannot be scoped, but you can hide one when you publish the library
* [Theme](../theme.md): the styling decisions for one context, such as dark mode. A shadow that is different in dark mode can be a style that uses variables

</details>

<details>

<summary>To save text settings: what has to stay together? (8)</summary>

* [Font size](../typography/font-size.md): the number that sets how large text is. Do not change it without looking at the line height, so save the two together
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. When people set it by hand, two headings can end up almost the same
* [Letter spacing](../typography/letter-spacing.md): the space between the characters in a piece of text. It can be right for one size and wrong for another, so save the two together
* [Line height](../typography/line-height.md): how much space each line takes up. It is easy to forget when somebody copies only the size
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. A style can change to one for a language, so check that the family has every weight that the style uses
* [Text style](text-style.md): the kind of style that holds the settings for text
* [Typeface](../../programming-terms/fonts/typeface.md): the design of the symbols and marks of a script. The size and line height that suit one may not suit another, so save them together
* [Typography](../../terms/typography.md): every choice about how text looks. A text style saves several of these choices together

</details>

<details>

<summary>To share a style: what does it bring along, and what does it not say? (4)</summary>

* [Accessibility](accessibility.md): whether people with disabilities can use what you make. A style called `Heading 1` does not make a heading for a screen reader, so say what the text is for
* [Component library](component-library.md): the collection a team publishes. Styles can be published in it too, so everybody picks from the same ones
* [CSS](../../programming-terms/css.md): the code that styles web pages. There, the parts of a text style are separate settings, so share the values as well as the name
* [Elevation](../design-tokens/elevation.md): how far something looks lifted off the page. In CSS, the shadow of a box is `box-shadow`, and a developer may not know the name "effect style"

</details>

<details>

<summary>Backlinks: 12 pages that link to Style</summary>

**Design systems (5):** [Component library](component-library.md) · [Figma variable](../figma-variable.md) · [Scoping](scoping.md) · [Text style](text-style.md) · [Variable collection](variable-collection.md)

**Writing systems & script terms (1):** [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md)

**Typography (1):** [Font size](../typography/font-size.md)

**Design tokens (3):** [Composite token](../design-tokens/composite-token.md) · [Design token](../design-token.md) · [Elevation](../design-tokens/elevation.md)

**Internationalization & localization terms (1):** [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Design tools: [The difference between variables and styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)

## Cited sources

1. "Animation styles can only be applied to objects while in Figma Motion." - Guide to styles in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360039238753-Guide-to-styles-in-Figma](https://help.figma.com/hc/en-us/articles/360039238753-Guide-to-styles-in-Figma)
2. "Styles are built to hold a combination of values, where all values get expressed all at once." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
3. "Variables are built to hold one or more single, reusable values, but only one value can be expressed at a time." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
4. "variables can be applied to styles and other variables" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
5. "styles cannot be used in other styles or variables" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
6. "Our goal is to move everything over to variables, but at the moment only color and size tokens are supported. This is why we still provide text and shadow tokens using styles." - Primer in Figma, Primer (GitHub) [https://primer.style/product/getting-started/figma/](https://primer.style/product/getting-started/figma/)
7. "Penpot allows you to save typography styles with a set of reusable properties." - Assets, Penpot [https://help.penpot.app/user-guide/design-systems/assets/](https://help.penpot.app/user-guide/design-systems/assets/)
8. "Typography tokens are composite entities that group several text properties into a single token definition." - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
9. "Layer Styles work in exactly the same way as Text Styles. The only difference is that they work with shape layers, while Text Styles work with text layers." - Layer Styles, Sketch [https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/layer-styles/](https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/layer-styles/)
10. "you can choose whether to include color and alignment as part of the style." - Text Styles, Sketch [https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/](https://www.sketch.com/docs/components-and-styles/text-and-layer-styles/text-styles/)
11. "A design token whose value is made up of multiple, named child values." - Design Tokens Format Module 2025.10, 3.9 Composite (design) token [https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token)
