---
term: Figma variable
slug: figma-variable
aliases:
  - variable
keywords:
  - variable
tags:
  - design-system
level: foundational
depth: deep
summary: "A Figma variable is a named, reusable value in Figma that can change based on a condition, such as light or dark mode."
tool_names:
  figma: Variable
related:
  - design-token
  - style
  - variable-collection
  - mode
  - scoping
  - alias-token
  - theme
  - design-system
  - variant
child_of: design-system
contrasts_with:
  - design-token
  - style
  - variant
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: "Overview of variables, collections, and modes (Figma Learn)"
    url: https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes
    type: design-tool
license: CC-BY-4.0
---

# Figma variable

## Definition

A Figma variable is a named, reusable value in Figma that can change based on a condition, such as light or dark mode.

It is a way to use a [design token](design-token.md) in Figma, and it is not the token. A design token expresses a design decision in a way that belongs to no one tool, and a variable belongs to Figma. Variables sit in a [variable collection](design-systems/variable-collection.md), a group of related variables. Each set of values you can switch between is a [mode](design-systems/mode.md).

Figma has six types of variable.<sup>1</sup>

| Type | What it holds | Where you might use it |
| --- | --- | --- |
| Color | A solid colour, with optional opacity<sup>2</sup> | The background of a button |
| Number | A number<sup>3</sup> | Padding, corner radius, font size |
| String | Text<sup>4</sup> | The name of a [typeface](../programming-terms/fonts/typeface.md), or a label in another [language](../language-terms/linguistics/language.md) |
| Boolean | True or false<sup>5</sup> | Showing or hiding a layer |
| Timing | A length of time in milliseconds<sup>6</sup> | How long an animation takes |
| Easing | How an animation speeds up and slows down<sup>7</sup> | A menu sliding open |

A variable can also reference another variable of the same type, which means it takes that variable's value.<sup>8</sup> Figma calls this aliasing, and it is how the chain of references in an [alias token](design-tokens/alias-token.md) can be rebuilt in Figma.

### Why it matters in design systems

A Figma variable is a value saved once in Figma, a design tool, under a name such as `card-background`. (This name is made up.) You apply the name to your design, and Figma fills in the value.

Picture a card drawn in light mode that also has to work in dark mode. With colours typed in by hand, you copy the card and recolour every part. If someone later changes a colour, both cards have to be fixed. With Figma variables, you apply each one once and switch the frame, which is the box around the design, and the card changes.

A Figma variable also lets a whole team change a decision in one place. If `card-background` becomes a different white, every card that uses the variable follows. That helps keep the design files close to the [design tokens](design-token.md), the design decisions a design system shares between design and code. A design system is the set of related systems that manage a team's design decisions.

### How teams do it

Design tools have different ways to store a reusable value, and a team can use Figma's for only some of its values.

| Who | What it does |
| --- | --- |
| [Primer](https://primer.style/product/getting-started/figma/), by GitHub, in Figma | Uses variables for colour and size, and styles for text and shadows<sup>9</sup> |
| [Penpot](https://help.penpot.app/user-guide/design-systems/design-tokens/), another design tool | Has design tokens built in, based on the Design Tokens Community Group's format<sup>10</sup> |
| [Sketch](https://www.sketch.com/docs/components-and-styles/color-variables/), another design tool | Has Color Variables. Change one and every layer that uses it changes.<sup>11</sup> You can export them as colour tokens<sup>12</sup> |

### Common mistake

Expecting a Figma variable to be the CSS variable in the code. They can share a name and a value, but nothing in the design file runs in the product. A Figma variable has a setting called code syntax, where you type the name a developer should see when they inspect the design.<sup>13</sup> That setting shows a name. It does not create the variable in the code or keep the two values the same, so someone, or some tool, still has to do that.

### Future friendly approach to Figma variables

**Use them for the values that need to switch.** Theme switching is the main super power of Figma variables. A [theme](theme.md) is the styling decisions for a specific context, such as a [brand](design-tokens/brand.md) or a user preference. If you want one design to switch between contexts in Figma, such as light and dark, you need variables.<sup>14</sup> You need a Professional, Education, Organization, Government or Enterprise plan to use modes.<sup>15</sup> If your work never needs to switch themes, you don't have to start with variables. A [style](design-systems/style.md), a set of properties you save and reuse, may be enough.

Say you make a number variable called `space/sm` that holds `8`. You apply it to the padding of a card and to the gap between two buttons. When you change the variable to `12`, both spaces change.

The value is `8` and not `8px`, because a number variable holds only the number. The same design token in a file can carry its unit, such as `0.5rem`, where `rem` is a unit that grows with the text size a reader has set. The two hold the same decision in different forms.

To try this in your own file, start here.

* **Remap before you delete.** When a variable should have a different value, change what it references instead of deleting it. The layers that use it keep following it.
* **Check the unit on letter spacing.** Figma reads a number variable on [letter spacing](typography/letter-spacing.md) as pixels, not as a percentage.<sup>16</sup> A value meant as a percentage of the font size will come out wrong. So type it into the [text style](design-systems/text-style.md) as a percentage instead.
* **Hide what people should not pick.** As the list of variables grows, use [scoping](design-systems/scoping.md) to limit where each one shows up, so that people find the right one faster.

***

### Also called

Figma's own word is "variable". The full name here keeps it apart from three other terms.

| Name | How it differs |
| --- | --- |
| Design token | The design decision itself, which can be used in any tool. Figma says that aliasing variables lets you implement design tokens.<sup>17</sup> |
| CSS variable | A value set in CSS, the code that styles web pages, and used in the finished product. Its formal name is custom property.<sup>18</sup> |
| [Variant](design-systems/variant.md) | One version of a Figma [component](component.md), a part you reuse such as a button. Variants of a component are grouped together.<sup>19</sup> The two words look alike and mean different things. |

### Related terms and mentions

[Alias token](design-tokens/alias-token.md) · [Brand](design-tokens/brand.md) · [Breakpoint](design-tokens/breakpoint.md) · [Component](component.md) · [Component library](design-systems/component-library.md) · [Composite token](design-tokens/composite-token.md) · [Design token](design-token.md) · [Design Tokens Community Group](design-tokens/design-tokens-community-group.md) · [Extended collection](design-systems/extended-collection.md) · [Language](../language-terms/linguistics/language.md) · [Letter spacing](typography/letter-spacing.md) · [Line height](typography/line-height.md) · [Mode](design-systems/mode.md) · [Option token](design-tokens/option-token.md) · [Platform](design-systems/platform.md) · [Scoping](design-systems/scoping.md) · [Source of truth](source-of-truth.md) · [Style](design-systems/style.md) · [Syntax](design-tokens/syntax.md) · [Systems thinking](systems-thinking/systems-thinking.md) · [Text style](design-systems/text-style.md) · [Theme](theme.md) · [Token group](design-tokens/token-group.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Variable collection](design-systems/variable-collection.md) · [Variant](design-systems/variant.md) · [Design systems](design-systems/)

### Further reading

* Design tools: [Overview of variables, collections, and modes (Figma Learn)](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)

### Sources

1. "There are six types of variables." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
2. "Solid fills, with optional opacity" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
3. "Number values" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
4. "Text strings" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
5. "True, false values" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
6. "Duration in milliseconds" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
7. "Easing curve or spring animation" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
8. "Any variable can reference another variable of the same type." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
9. "at the moment only color and size tokens are supported. This is why we still provide text and shadow tokens using styles." - Primer in Figma, Primer (GitHub) [https://primer.style/product/getting-started/figma/](https://primer.style/product/getting-started/figma/)
10. "Penpot Design Tokens adhere to the Design Tokens Format Module and its definitions" - Design tokens, Penpot [https://help.penpot.app/user-guide/design-systems/design-tokens/](https://help.penpot.app/user-guide/design-systems/design-tokens/)
11. "Change a Color Variable once and it updates every layer that uses it." - Color Variables, Sketch [https://www.sketch.com/docs/components-and-styles/color-variables/](https://www.sketch.com/docs/components-and-styles/color-variables/)
12. "You can export Color Variables as Color Tokens" - Color Variables, Sketch [https://www.sketch.com/docs/components-and-styles/color-variables/](https://www.sketch.com/docs/components-and-styles/color-variables/)
13. "A variable's code syntax will appear in code snippets in Dev Mode when inspecting elements using the variable." - Create and manage variables and collections, Figma Learn [https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections](https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections)
14. "If you want to create different contexts for your design elements (such as light and dark modes) you will need to use variables and variable modes." - The difference between variables and styles, Figma Learn [https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles](https://help.figma.com/hc/en-us/articles/15871097384471-The-difference-between-variables-and-styles)
15. "Professional, Education, Organization, Government, and Enterprise plans" - Modes for variables, Figma Learn (read 25 December 2026) [https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables](https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables)
16. "Letter spacing (interpreted as Px, not %)" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
17. "Also called, "aliasing," this gives you the ability to implement design tokens." - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
18. "Custom properties (sometimes referred to as CSS variables or cascading variables) are entities defined by CSS authors that represent specific values to be reused throughout a document." - Using CSS custom properties (variables), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties)
19. "Variants allow you to group and organize similar components into a single container." - Create and use variants, Figma Learn [https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants)
