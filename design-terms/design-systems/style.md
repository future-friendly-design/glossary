---
term: Style
slug: style
aliases:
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
version_added: 0.1
updated: 2026-12-24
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

### Why it matters in design systems

Think of a heading. It has a [typeface](../../programming-terms/fonts/typeface.md), a [font weight](../../programming-terms/fonts/font-weight.md), a font size, a [line height](../typography/line-height.md) and [letter spacing](../typography/letter-spacing.md), and they only look right together. If you don't save that as a style, you are asking designers to recreate those settings by hand every single time.

A value made of several values is called composite. In a token file the same idea is a [composite token](../design-tokens/composite-token.md), a [design token](../design-token.md) made up of several named values.<sup>4</sup> For text settings and shadows, a style is the way to bring one into Figma, because a single variable cannot hold the whole set. As with a variable, the style is a way to use the token in Figma, and it is not the token.

You don't have to choose one or the other. A style can hold values you type in, or it can use variables for some of them.<sup>5</sup> Using variables inside a style is what lets it change with a [mode](mode.md), one of the sets of values you can switch between. It does not work the other way around. A style cannot be used inside another style or a variable.<sup>6</sup>

| You want to save | Use |
| --- | --- |
| One colour, or one number such as a space or a corner | A variable |
| Text settings, a shadow or a gradient | A style |
| Text settings or a shadow that change with a [theme](../theme.md), the styling decisions for a specific context such as a [brand](../design-tokens/brand.md) | A style that uses variables |

### Example

This is one [text style](text-style.md) from Future Friendly UI, Sam Gordashko's [design system](../design-system.md). It is written as a composite token named `font.body.md-standard`, and each part references another token. The values below come from its brand named `white-label`.

| Part | What it references | What it comes to in English |
| --- | --- | --- |
| Font family | `language.font-family.body` | Inter |
| Font weight | `language.font-weight.body-standard` | regular |
| Font size | `responsive.font-size.body-md` | `1rem` |
| Line height | `brand-calculated.line-heights.body-md-comfortable` | `1.375` |
| Letter spacing | `brand-identity.letter-spacing.body-md` | `0em` |

A designer picks one style and gets all five settings. When the [language](../../language-terms/linguistics/language.md) is switched to Ukrainian, the font family becomes Noto Sans and the designer does not have to pick a new style. `rem` is a unit that grows with the text size a reader has set, and `em` is a unit equal to the font size of the text.

### Also called

Figma: style, or by its kind: color style, text style, effect style, layout guide style, animation style. An effect style that holds a shadow is usually a box shadow in CSS, the code that styles web pages, so "box shadow" is the clearer name to use with developers. In everyday talk "style" can also mean the whole look of something. In CSS, developers use it for any rule that changes how a page looks. This page covers only the Figma sense.

### Common mistake

Expecting a text style to match the code. A text style looks like one thing in Figma, but in code its parts are separate properties, and Figma's settings do not line up with them one for one. A style called `Heading 1` does not make the text a heading on a web page either. That is a separate choice a developer makes, and it matters to [people who use a screen reader](accessibility.md), software that reads a page aloud. Share the style's name and the values inside it, and say what the text is for.

### In practice

* **Save it when the settings belong together.** If you would never change the font size without looking at the line height, that is a style. A single value on its own usually works better as a variable.
* **Name the job, not the look.** `body/md-standard` still makes sense after the typeface changes. `inter-16-regular` does not.
* **Expect to set borders by hand.** Figma has no border style. A border's colour, width and corner are separate settings, so give each one its own variable.

***

### Related terms and mentions

[Accessibility](accessibility.md) · [Brand](../design-tokens/brand.md) · [Case mapping](../../programming-terms/internationalization-and-localization/case-mapping.md) · [Component library](component-library.md) · [Composite token](../design-tokens/composite-token.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Elevation](../design-tokens/elevation.md) · [Faux bold](../../programming-terms/fonts/faux-bold.md) · [Figma variable](../figma-variable.md) · [Figure styles](../typography/figure-styles.md) · [Font weight](../../programming-terms/fonts/font-weight.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Language](../../language-terms/linguistics/language.md) · [Letter spacing](../typography/letter-spacing.md) · [Line height](../typography/line-height.md) · [Mode](mode.md) · [Scoping](scoping.md) · [Small caps](../typography/small-caps.md) · [Text style](text-style.md) · [Theme](../theme.md) · [Tracking](../typography/tracking.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Variable collection](variable-collection.md) · [Design systems](./)

### Further reading

* Design tools: [The difference between variables and styles (Figma Learn)](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)

### Sources

1. "Animation styles can only be applied to objects while in Figma Motion." - Guide to styles in Figma, Figma Learn [https://help.figma.com/hc/en-us/articles/360039238753-Guide-to-styles-in-Figma](https://help.figma.com/hc/en-us/articles/360039238753-Guide-to-styles-in-Figma)
2. "Styles are built to hold a combination of values, where all values get expressed all at once." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
3. "Variables are built to hold one or more single, reusable values, but only one value can be expressed at a time." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
4. "A design token whose value is made up of multiple, named child values." - Design Tokens Format Module 2025.10, 3.9 Composite (design) token [https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token](https://www.designtokens.org/tr/2025.10/format/#x3-9-composite-design-token)
5. "variables can be applied to styles and other variables" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
6. "styles cannot be used in other styles or variables" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
