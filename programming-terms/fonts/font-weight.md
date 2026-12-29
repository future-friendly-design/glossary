---
term: Font weight
slug: font-weight
aliases:
  - weight
keywords:
  - weight
  - Font weight or style
level: foundational
depth: core
summary: >-
  Font weight is how thick the strokes of a font are, from very thin to very
  heavy.
tool_names:
  figma: Font weight or style
  css: font-weight
related:
  - faux-bold
  - variable-font
  - typeface
  - font
child_of: font
status: voice-passed
updated: 2026-12-26
contributors:
  - sam-gordashko
further_reading:
  - title: font-weight (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-weight
    type: code
  - title: Explore text properties (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
license: CC-BY-4.0
tags:
  - typography
---

# Font weight

## Definition

Font weight is how thick the strokes of a font are, from very thin to very heavy.<sup>1</sup>

Font weight is one of the styling properties that describe a [font](font.md), the file that holds the shapes software uses to show text.<sup>2</sup>

Regular and bold are two weights. A [typeface](typeface.md) may come in nine of them, or two, or only one. Each weight of a typeface is usually its own font file,<sup>3</sup> and in [CSS](../css.md), the code that styles web pages, the `font-weight` property tells the browser which one to look for.<sup>4</sup>

### Why it matters in design systems

Bold text looks darker than the text around it, and that difference is weight. [Design systems](../../design-terms/design-system.md) use it all the time, because a change of weight is a common way to show that one piece of text matters more than another.

In CSS, and inside a font file, weight is written as a number. The usual scale runs from 100 to 900 in steps of 100, and each step is at least as dark as the one before it.<sup>5</sup> Regular sits at 400, where a family may call it Regular, Book or Roman, and bold sits at 700.<sup>6</sup> These are the names that usually go with the numbers:<sup>7</sup>

| Number | Common name                 |
| ------ | --------------------------- |
| 100    | Thin                        |
| 200    | Extra Light, or Ultra Light |
| 300    | Light                       |
| 400    | Normal, or Regular          |
| 500    | Medium                      |
| 600    | Semi Bold, or Demi Bold     |
| 700    | Bold                        |
| 800    | Extra Bold, or Ultra Bold   |
| 900    | Black, or Heavy             |

The names are habits, not rules, and the match between a name and a number is only rough. The scale is also relative: inside one family a bigger number should never look lighter,<sup>8</sup> but nothing promises that 500 in one family is as dark as 500 in another.

A weight is not a setting that software can apply to any text. Each font file records the weight of the shapes it holds.<sup>9</sup> A weight is available only when the software has a font file that holds it.

When a web page asks for a weight that has no file, the browser does not stop. It uses a nearby weight.<sup>10</sup> The rule has a direction. A request above 500 looks at heavier files first, so semibold (600) in a family that has only regular and bold comes out bold.<sup>11</sup> A request for 500 tries 400 first, so medium comes out regular.<sup>12</sup> And when a family has no bold at all, a browser will often make one by thickening the regular shapes, which is called [faux bold](faux-bold.md).<sup>13</sup>

This is where products in more than one [script](../../language-terms/writing-systems-and-scripts/script.md) run into trouble. Software chooses a font for each [character](../text-in-software/character.md),<sup>14</sup> so text in another script may be shown in a different font family, and each family comes in its own set of weights. Families with only a few weights are common.<sup>15</sup> A weight [scale](../../design-terms/design-tokens/scale.md) designed around a family with nine weights can land, in another script, on a family that has two.

Here are four weight [tokens](../../design-terms/design-token.md) meeting two font families in the same product, in a browser:

| Token    | Number asked for | Family with 400, 500, 600 and 700 | Family with 400 and 700 only |
| -------- | ---------------- | ------------------------------- | -------------------------- |
| regular  | 400              | 400                             | 400                        |
| medium   | 500              | 500                             | 400, the same as regular   |
| semibold | 600              | 600                             | 700, the same as bold      |
| bold     | 700              | 700                             | 700                        |

Four levels of [emphasis](../../design-terms/design-tokens/emphasis.md) in one script have become two in the other, and nobody chose that.

A [variable font](variable-font.md) works differently, because one file can hold a range of weights, and then any number inside the range can be used, not only the hundreds.<sup>16</sup>

For a design system, this means doing three things:

* **Record the number of each weight.** The names change from family to family, and the number is what CSS asks for.
* **Write down which weights really exist.** Your font list is the ordered list of fonts your product names. For every font on it, in every script, record the weights it has.
* **Decide what medium and semibold become where they do not exist.** If a faked bold is not acceptable, say so in code. The CSS property `font-synthesis` tells a browser whether it may make one.<sup>17</sup>

***

## References

**Parent:** [Font](font.md)

**Also called:**

* `font-weight`: the name in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-weight), the code that styles web pages
* Font weight or style: the name of the menu in [Figma's help centre](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)

### Related terms and mentions

<details>

<summary>To save a weight: will it mean the same in every font? (6)</summary>

* [Composite token](../../design-terms/design-tokens/composite-token.md): a token with several values. One for typography holds a weight beside the font family, so check that this family has that weight
* [CSS](../css.md): the code that styles web pages. When a family does not have the weight that the code asks for, the browser uses a nearby one
* [Design system](../../design-terms/design-system.md): keep a list of the weights that each of its fonts really has, so nobody designs with one that is missing
* [Design token](../../design-terms/design-token.md): a design decision with a name. Save a number in it, because the names of weights change from family to family
* [Scale](../../design-terms/design-tokens/scale.md): steps in an order. Four steps of weight can shrink to two in a font that has only regular and bold
* [Text style](../../design-terms/design-systems/text-style.md): saves the weight with the font, the size and the line height. When the font changes, check that the new one has that weight

</details>

<details>

<summary>To check a font before you use a weight: does the font have it? (3)</summary>

* [Faux bold](faux-bold.md): bold that software imitates when a family has no bold font. To spot it, compare one large word with the same word in a real bold
* [Typeface](typeface.md): the design that a font carries. One may come in nine weights and another in one, so look at the family before you plan with it
* [Variable font](variable-font.md): one file that can hold a range of weights. You can use any number inside its range, and not only the hundreds

</details>

<details>

<summary>To add a script: do the weights still work? (5)</summary>

* [Character](../text-in-software/character.md): software chooses a font for each character, so a name in another script may be shown in a font with fewer weights
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Two or three scripts can share a line there, so their weights have to look even
* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. Medium and regular can look the same in a font that has no medium, so the difference is lost
* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. If it looks too heavy or too light beside the main font, try another fallback
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Another script is often shown in another font, so list the weights for each script

</details>

<details>

<summary>Backlinks: 23 pages that link to Font weight</summary>

**Font terms (8):** [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (3):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md)

**Language & linguistic terms (1):** [Creole](../../language-terms/linguistics/creole.md)

**Typography (3):** [Legibility](../../design-terms/typography/legibility.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md)

**Design tokens (3):** [Composite token](../../design-terms/design-tokens/composite-token.md) · [Emphasis](../../design-terms/design-tokens/emphasis.md) · [Token type](../../design-terms/design-tokens/token-type.md)

**Design systems (2):** [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md)

**Systems thinking (1):** [Systems thinking](../../design-terms/systems-thinking/systems-thinking.md)

**Internationalization & localization terms (1):** [Case mapping](../internationalization-and-localization/case-mapping.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-weight (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-weight)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)

## Cited sources

1. "specifies the weight of glyphs in the font, their degree of blackness or stroke thickness" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
2. "A font family defines a set of faces that vary in weight, width or slope" - CSS Fonts Module Level 3, W3C Recommendation: 3.1. Font family: the font-family property [https://www.w3.org/TR/css-fonts-3/#font-family-prop](https://www.w3.org/TR/css-fonts-3/#font-family-prop)
3. "A font resource without variation-related tables provides data for a single font face." - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
4. "‘font-weight’ is matched next, so it will always reduce the matching set to a single font face" - CSS Fonts Module Level 3, W3C Recommendation: 5.2. Matching font styles [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
5. "These values form an ordered sequence, where each number indicates a weight that is at least as dark as its predecessor" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
6. "400 roughly corresponds with a face that would be labeled as Regular, Book, Roman and 700 roughly matches a face that would be labeled as Bold" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
7. "These roughly correspond to the commonly used weight names below: 100 - Thin 200 - Extra Light (Ultra Light) 300 - Light 400 - Normal 500 - Medium 600 - Semi Bold (Demi Bold) 700 - Bold 800 - Extra Bold (Ultra Bold) 900 - Black (Heavy)" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
8. "The scale is relative, so a face with a larger weight value must never appear lighter" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
9. "Indicates the visual weight (degree of blackness or thickness of strokes) of the characters in the font" - OS/2: OS/2 and Windows Metrics Table, usWeightClass, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/os2#usweightclass](https://learn.microsoft.com/en-us/typography/opentype/spec/os2#usweightclass)
10. "When a weight is specified for which no face exists, a face with a nearby weight is used" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
11. "If the desired weight is greater than 500, weights above the desired weight are checked in ascending order followed by weights below the desired weight in descending order until a match is found" - CSS Fonts Module Level 3, W3C Recommendation: 5.2. Matching font styles [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
12. "If the desired weight is 500, 400 is checked first and then the rule for desired weights less than 400 is used" - CSS Fonts Module Level 3, W3C Recommendation: 5.2. Matching font styles [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
13. "bold faces are often synthesized by user agents for faces that lack actual bold faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
14. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation: 5. Font Matching Algorithm [https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm](https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm)
15. "Quite often there are only a few weights available for a particular font family" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
16. "a user agent using a font which supports a range of weights should behave the same as if a font is present at each individual weight in the range" - CSS Fonts Module Level 4, W3C Working Draft: 2.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-4/#font-weight-prop](https://www.w3.org/TR/css-fonts-4/#font-weight-prop)
17. "This property controls whether user agents are allowed to synthesize bold or oblique font faces when a font family lacks bold or italic faces" - CSS Fonts Module Level 3, W3C Recommendation: 3.8. Controlling synthetic faces: the font-synthesis property [https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop](https://www.w3.org/TR/css-fonts-3/#font-synthesis-prop)
