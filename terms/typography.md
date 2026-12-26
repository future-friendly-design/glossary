---
term: Typography
slug: typography
aliases: []
level: foundational
depth: core
summary: Typography is the work of deciding how written text looks.
related:
  - typeface
  - font
  - legibility
  - readability
status: voice-passed
version_added: 0.1
updated: 2026-12-24
contributors:
  - sam-gordashko
further_reading:
  - title: "What is typography? (Butterick's Practical Typography)"
    url: https://practicaltypography.com/what-is-typography.html
    type: authority
  - title: Google Fonts Knowledge
    url: https://fonts.google.com/knowledge
    type: resource
license: CC-BY-4.0
tags:
  - typography
---

# Typography

## Definition

Typography is the work of deciding how written text looks.<sup>1</sup>

The same words stay the same text however they are shown, and typography is every choice about how they appear.<sup>2</sup> Choosing a [typeface](../programming-terms/fonts/typeface.md), the design of the [symbols](../language-terms/writing-systems-and-scripts/symbol.md) and [marks](../language-terms/writing-systems-and-scripts/mark.md), is one of those choices, and the [font](../programming-terms/fonts/font.md) that carries it is only one part of typography.<sup>3</sup>

The other terms in this section are the pieces of that work:

* **What type is measured from.** The [baseline](../design-terms/typography/baseline.md) is the line the others are measured from. [Cap height](../design-terms/typography/cap-height.md) and [x-height](../design-terms/typography/x-height.md) are two measurements of a typeface. A [glyph](../programming-terms/fonts/glyph.md) is the shape a font holds for a character. An [ascender](../design-terms/typography/ascender.md) is the part of a glyph that rises above the x-height, and a [descender](../design-terms/typography/descender.md) is the part that drops below the baseline.
* **The space between letters.** [Kerning](../design-terms/typography/kerning.md) adjusts one pair. [Tracking](../design-terms/typography/tracking.md) adjusts a whole piece of text, and design tools and CSS, the code that styles web pages, call the control for it [letter spacing](../design-terms/typography/letter-spacing.md).
* **The space between lines, and how long a line runs.** [Leading](../design-terms/typography/leading.md) is an older word for the space between lines, and [line height](../design-terms/typography/line-height.md) is how much space each line takes up, including the text. [Vertical trim](../design-terms/typography/vertical-trim.md) removes the extra space above and below a block of text. [Measure](../design-terms/typography/measure.md) is the length of a line.
* **What all of it is for.** [Legibility](../design-terms/typography/legibility.md) is whether a reader can see and recognise [characters](../programming-terms/text-in-software/character.md), and tell one from another. [Readability](../design-terms/typography/readability.md) is whether they can move through the text comfortably.
* **Styles a typeface can include.** [Small caps](../design-terms/typography/small-caps.md) and [figure styles](../design-terms/typography/figure-styles.md) are extra designs inside a typeface, and a [script typeface](../design-terms/typography/script-typeface.md) is a kind of typeface.

### Why it matters in design systems

Open almost any screen of a product and most of what you see is text. Somebody decided how that text looks, or nobody did and the defaults decided for them.

In a [design system](../design-terms/design-system.md), typography is a [composite design decision](../design-terms/design-tokens/composite-token.md). It has lots of different parts in it. The bare minimum to create a text [style](../design-terms/design-systems/style.md) is a font family, a [font weight](../programming-terms/fonts/font-weight.md), a font size, a line height and letter spacing. It is always a composite because those things have to work in harmony. A colour is one value. A [text style](../design-terms/design-systems/text-style.md) is several values that only make sense together, so changing one of them, such as the typeface, means checking the others again.

Those decisions are made once and then used on every screen, which is why they are worth making on purpose.

None of them carries over from one [script](../language-terms/writing-systems-and-scripts/script.md) to another untouched. When a design system adds a [language](../language-terms/linguistics/language.md), look at each part of its [writing system](../language-terms/writing-systems-and-scripts/writing-system.md), identify which typography properties it maps to, and decide again for that script. A line height tuned for English can be too tight for Vietnamese, which uses the same [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md) with marks stacked above its letters.

***

### Related terms and mentions

[Abjad](../language-terms/writing-systems-and-scripts/abjad.md) · [Ascender](../design-terms/typography/ascender.md) · [Baseline](../design-terms/typography/baseline.md) · [Brand](../design-terms/design-tokens/brand.md) · [Breaking change](../design-terms/breaking-change.md) · [Cap height](../design-terms/typography/cap-height.md) · [Character](../programming-terms/text-in-software/character.md) · [Component](../design-terms/component.md) · [Composite token](../design-terms/design-tokens/composite-token.md) · [Density](../design-terms/design-tokens/density.md) · [Descender](../design-terms/typography/descender.md) · [Design system](../design-terms/design-system.md) · [Figure styles](../design-terms/typography/figure-styles.md) · [Font](../programming-terms/fonts/font.md) · [Font weight](../programming-terms/fonts/font-weight.md) · [Glyph](../programming-terms/fonts/glyph.md) · [Hanging baseline](../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Joining](../language-terms/writing-systems-and-scripts/joining.md) · [Kerning](../design-terms/typography/kerning.md) · [Language](../language-terms/linguistics/language.md) · [Latin script](../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](../design-terms/typography/leading.md) · [Legibility](../design-terms/typography/legibility.md) · [Letter spacing](../design-terms/typography/letter-spacing.md) · [Line height](../design-terms/typography/line-height.md) · [Mark](../language-terms/writing-systems-and-scripts/mark.md) · [Measure](../design-terms/typography/measure.md) · [Orthography](../language-terms/writing-systems-and-scripts/orthography.md) · [Readability](../design-terms/typography/readability.md) · [Scale](../design-terms/design-tokens/scale.md) · [Script](../language-terms/writing-systems-and-scripts/script.md) · [Script (typeface)](../design-terms/typography/script-typeface.md) · [Script rules](../language-terms/writing-systems-and-scripts/script-rules.md) · [Small caps](../design-terms/typography/small-caps.md) · [Style](../design-terms/design-systems/style.md) · [Symbol](../language-terms/writing-systems-and-scripts/symbol.md) · [Text direction](../language-terms/writing-systems-and-scripts/text-direction.md) · [Text style](../design-terms/design-systems/text-style.md) · [Token type](../design-terms/design-tokens/token-type.md) · [Tracking](../design-terms/typography/tracking.md) · [Typeface](../programming-terms/fonts/typeface.md) · [Variable font](../programming-terms/fonts/variable-font.md) · [Vertical trim](../design-terms/typography/vertical-trim.md) · [White-label](../design-terms/design-tokens/white-label.md) · [Writing system](../language-terms/writing-systems-and-scripts/writing-system.md) · [x-height](../design-terms/typography/x-height.md) · [Typography](../design-terms/typography/)

### Further reading

* Foundations: [What is typography? (Butterick's Practical Typography)](https://practicaltypography.com/what-is-typography.html)
* Resource library: [Google Fonts Knowledge](https://fonts.google.com/knowledge)

### Sources

1. "Typography is the visual component of the written word", and it "encompasses all the considerations about the visual appearance of type" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
2. "A text stays the same no matter how it's rendered" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
3. "Fonts are one part of that" - What is typography?, Butterick's Practical Typography [https://practicaltypography.com/what-is-typography.html](https://practicaltypography.com/what-is-typography.html)
