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
updated: 2027-01-02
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

The strokes are the lines that a [symbol](../../language-terms/writing-systems-and-scripts/symbol.md), such as a letter, is made of. They are not the outline that Figma calls a stroke. For example, regular and **bold** are two weights.

A [typeface](typeface.md), which tools list as a font family, may come in nine weights, or two, or only one. Each weight is usually a file of its own, a [font](font.md).<sup>2</sup> So a weight is not a setting that works on any text: the software needs a font that has it.

Weight is written as a number in the font file<sup>3</sup> and in [CSS](../css.md), the code that styles web pages. The usual numbers go from 100 to 900. In one font family, a bigger number should never look lighter than a smaller one.<sup>4</sup> These names often go with the numbers:<sup>5</sup>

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

The names can differ between families: 400 can also be called Book, or Roman, which can also mean upright.<sup>6</sup>

Very thin strokes can be hard to read, most of all with low contrast.<sup>7</sup> But bold does not always make small text clearer. In a study from 2005, of Latin letters on the screens of that time, thicker strokes helped only where the strokes were the thinnest in the test.<sup>8</sup> It did not test [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), Hindi or Chinese. So put one sentence in regular and in bold, at the size of your small text, and ask somebody who reads the language which is easier to read. Use that weight for plain small text in that language and script.

Two more things change with the weight:

* **The contrast that a text needs.** The [accessibility](../../design-terms/design-systems/accessibility.md) standard WCAG 2.2 requires 4.5:1 at Level AA, and 3:1 for large text: from about 18.5px in bold, and from 24px in a lighter weight, or an equivalent size in Chinese, Japanese and Korean.<sup>9</sup> So check it again when you take a lighter weight.
* **The shapes, when only a part of a word is bold.** In scripts whose symbols join or combine, as in Hindi, Arabic, Bengali and Tamil, make whole words bold, because the word can break.<sup>10</sup> [Text shaping](../text-shaping-and-layout/text-shaping.md#in-practice) says what else can break one.

For a browser, a font family is only the files that the page loads under one name, or, when it loads none, the fonts on the device with that name. It is not every weight that the makers sell.<sup>11</sup> When a web page asks for a weight that the family does not have, the browser uses one that the family has.<sup>12</sup> It takes two steps, and a variable font follows the same two:<sup>13</sup>

1. **It picks a weight that the family has.** When 500, medium, is missing, it goes down, usually to 400. When a number above 500 is missing, such as 550 or 600, it goes up to the next heavier weight. If there is none, it takes the heaviest weight that the family has.
2. **It thickens that weight, if it is too light for a bold.** This happens when the page asks for 600 or more, and the weight from step 1 is below 600. The result is an imitation, called [faux bold](faux-bold.md).

Here is the result for four weights in three font families:<sup>14</sup>

| The page asks for | Family with 400, 500, 600 and 700 | Family with 400 and 700 | Family with only 400 |
| --- | --- | --- | --- |
| 400, regular | 400 | 400 | 400 |
| 500, medium | 500 | 400, the same as regular | 400, the same as regular |
| 600, semibold | 600 | 700, the same as bold | Faux bold |
| 700, bold | 700 | 700 | Faux bold, the same as semibold |

This picture shows the first two families with a Thai word:

<figure><img src="../../.gitbook/assets/font-weight-missing-medium.png" alt="The Thai word ข้อความ in regular, medium and bold, in two rows. In the first row, each word is heavier than the one before it. In the second row, regular and medium look the same, and only bold is heavier."><figcaption><p>The word ข้อความ ("message") in Noto Sans Thai. Above, the page has 400, 500 and 700. Below, it has only 400 and 700. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

A developer can forbid the faux bold for a language in CSS, as the page on [faux bold](faux-bold.md#in-practice) shows. That does not help with a missing medium, because the browser does not fake one.

Figma, a design tool, works in another way. Its menu shows the weights that the font family has,<sup>15</sup> and it does not make a faux bold, its support team said in January 2025.<sup>16</sup>

A [variable font](variable-font.md) is one file that can hold a whole range of weights. Then the page can use any number in that range, such as 550.<sup>17</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), font weight is part of [typography](../../terms/typography.md), and is related to your [text styles](../../design-terms/design-systems/text-style.md) and to the fonts for each [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). It matters because a difference in weight can show people what is important, and that difference can disappear in a font with few weights. One weight may not suit every language, so it may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../../design-terms/design-token.md) (named design decisions) that changes with the active language. So your team has to decide which steps of weight the system uses, such as regular, medium and bold, and which languages need another weight for a step. Then people can see what is important in each language.

Say your product shows a list of messages in English. A message that nobody has opened is in medium, and the others are in regular. Then the product adds [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md). The Thai font family that the designer chose has only regular and bold. So the browser shows medium as regular, and all messages look the same in Thai. No error appears.

Your team can find this before the people who read Thai do:

1. **List the weights that exist.** A designer asks a developer which font files the product loads for each script, and which weights each file has. A bold file can also have fewer [characters](../text-in-software/character.md) than the regular one: [Font coverage](font-coverage.md#in-practice) shows how to check each file. The designer keeps the list with the [documentation](../../design-terms/design-systems/documentation.md) of the text styles.
2. **Compare the list with your steps of weight.** Save each step as a number in a design token, because the names of weights differ. Then look at each font family in the list. If the product loads no weight for one of your steps, that step will look like another one, or become a faux bold.
3. **Decide what to do about that step.** The designer brings these choices to the team:
   * Choose another Thai font family, one that has medium. Ask somebody who reads Thai whether it is easy to read.
   * Use fewer steps in the whole system, such as only regular and bold.
   * Show the difference in a second way too, such as with a dot beside the message.
   * Give the token another number for Thai, in the language theme. In the case above, medium becomes 700. Then medium and bold look the same in Thai, so do this only if nobody has to tell them apart.
4. **Look at the finished screen.** The developer puts one Thai word on a test page in every step, one under the other, with the lightest at the top. The page uses the fonts and tokens that the product has for Thai. A computer can have the same fonts of its own, as a Mac has many [Noto fonts](noto-fonts.md), and the test must not use those. So the developer checks in Chrome, under Rendered Fonts, that it says "Network resource" beside the font. The page on [fallback fonts](fallback-font.md#in-practice) shows where to look. Then the designer looks at the page. Each word should look heavier than the word above it. If you chose the dot or another number for a step, that step may look the same as its neighbour. The test finds steps that look the same. It does not show whether a bold is real, and the page on [faux bold](faux-bold.md#in-practice) has a test for that.

Two scripts can also stand side by side, such as a Thai name in an English sentence. Both fonts then get the same number, and one can still look darker.<sup>18</sup> The designer looks at such a sentence with somebody who reads Thai, at the size of the product. If the name stands out although it should not, the developer first checks that the page loads this weight of the Thai font, and that both texts have the same size. If so, look for a Thai font with strokes about as thick as those of your English font.

The page on [font terms](README.md#when-you-add-a-language) has the other steps for adding a language, such as looking for a [faux italic](faux-italic.md), a faked slant.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* `font-weight`: the name in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-weight), the code that styles web pages
* Font weight or style: the name of the menu in [Figma's help centre](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)

### Related terms and mentions

<details>

<summary>To save a weight: will it mean the same in every font? (8)</summary>

* [Composite token](../../design-terms/design-tokens/composite-token.md): a token with several values. One for typography holds a weight beside the font family, so check that this family has that weight
* [CSS](../css.md): the code that styles web pages. When a family does not have the weight that the code asks for, the browser uses a nearby one, or fakes a bold
* [Design system](../../design-terms/design-system.md): keep a list of the weights that each of its fonts really has, so nobody designs with one that is missing
* [Design token](../../design-terms/design-token.md): a design decision with a name. Save a number in it, because the names of weights change from family to family
* [Scale](../../design-terms/design-tokens/scale.md): steps in an order. Four steps of weight can shrink to two in a font that has only regular and bold
* [Text style](../../design-terms/design-systems/text-style.md): saves the weight with the font, the size and the line height. When the font changes, check that the new one has that weight
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. It can give a weight token another number where the font has no medium
* [Typography](../../terms/typography.md): the work of deciding how text looks. Weight works together with size and spacing, so look at them again when the weight changes

</details>

<details>

<summary>To check a font before you use a weight: does the font have it? (8)</summary>

* [Documentation](../../design-terms/design-systems/documentation.md): the part of a design system that shows people how to use it. Keep the list of weights there, or the next designer uses one that a font does not have
* [Faux bold](faux-bold.md): bold that software imitates when a family has no bold font. It is not the same as a nearby weight, which the family has
* [Font coverage](font-coverage.md): the characters a font has shapes for. A bold file can have fewer than the regular one, so check each file
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Many of its families have only one weight, so look at the family before you plan your steps
* [Small caps](../../design-terms/typography/small-caps.md): small capital letters. Arabic, Hindi and Thai have no capitals, so a heading there can need a bold instead. Check that the font for that script has one
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Its lines are the strokes that get thicker, so one with many lines can fill up in a heavy weight
* [Typeface](typeface.md): the design that a font carries. One may come in nine weights and another in one, so look at the family before you plan with it
* [Variable font](variable-font.md): one file that can hold a range of weights. You can use any number inside its range, and not only the hundreds

</details>

<details>

<summary>To make a text bolder: what do you look at again? (5)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): making a product that people with disabilities can use. Large text needs less contrast, and bold counts as large from a smaller size
* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many of its letters differ only in their dots, so look at the dots when you compare regular and bold at a small size
* [Line length](../../design-terms/typography/line-length.md): how far a line runs. Bold text is usually wider, so a maximum that you measured in regular can be too narrow for it. The approach at the end of that page measures the boldest weight
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. Bold on a part of a word can split this step, and a Hindi or Arabic word can break
* [Tracking](../../design-terms/typography/tracking.md): the adjustment of the space between all the characters in a piece of text by the same amount. In some fonts, the letters of a bolder label look crowded, and a little added space can help in English. The page on letter spacing says how much

</details>

<details>

<summary>To add a language: do the weights still work? (8)</summary>

* [Character](../text-in-software/character.md): software chooses a font for each character, so a name in another script may be shown in a font with fewer weights
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): the writing systems of China, Japan and Korea. Two or three scripts can share a line there, so their weights have to look even
* [Emphasis](../../design-terms/design-tokens/emphasis.md): what makes one part stand out. Medium and regular can look the same in a font that has no medium, so the difference is lost
* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. If it looks too heavy or too light beside the main font, check first that its right weight is loaded, and then try another fallback
* [Faux italic](faux-italic.md): italic that software imitates by slanting the shapes. The script of a new language may have no italic, so decide how it shows titles and emphasis
* [Language](../../language-terms/linguistics/language.md): ask people who read it whether they can see each step of weight, because a step that is clear in English can be too small in another font
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Another script is often shown in another font, so list the weights for each script
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): some fonts for Thai have only one or two weights, so look at every step of weight with a Thai word

</details>

<details>

<summary>Backlinks: 38 pages that link to Font weight</summary>

**Font terms (12):** [Ascent and descent](ascent-and-descent.md) · [Fallback font](fallback-font.md) · [Faux bold](faux-bold.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [GPOS](gpos.md) · [Noto fonts](noto-fonts.md) · [OpenType](opentype.md) · [OpenType features](opentype-features.md) · [Typeface](typeface.md) · [Variable font](variable-font.md)

**Writing systems & script terms (3):** [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md)

**Language & linguistic terms (1):** [Creole](../../language-terms/linguistics/creole.md)

**Typography (8):** [Font size](../../design-terms/typography/font-size.md) · [Legibility](../../design-terms/typography/legibility.md) · [Letter spacing](../../design-terms/typography/letter-spacing.md) · [Line length](../../design-terms/typography/line-length.md) · [Measure](../../design-terms/typography/measure.md) · [Readability](../../design-terms/typography/readability.md) · [Small caps](../../design-terms/typography/small-caps.md) · [Tracking](../../design-terms/typography/tracking.md)

**Design tokens (5):** [Brand](../../design-terms/design-tokens/brand.md) · [Composite token](../../design-terms/design-tokens/composite-token.md) · [Emphasis](../../design-terms/design-tokens/emphasis.md) · [Theme dimension](../../design-terms/design-tokens/theme-dimension.md) · [Token type](../../design-terms/design-tokens/token-type.md)

**Design systems (3):** [Style](../../design-terms/design-systems/style.md) · [Text style](../../design-terms/design-systems/text-style.md) · [Theme](../../design-terms/theme.md)

**Systems thinking (2):** [System](../../design-terms/systems-thinking/system.md) · [Systems thinking](../../design-terms/systems-thinking/systems-thinking.md)

**Programming Terms (1):** [CSS](../css.md)

**Internationalization & localization terms (1):** [Case mapping](../internationalization-and-localization/case-mapping.md)

**Text encoding & character terms (1):** [Plane / Basic Multilingual Plane](../text-in-software/plane-bmp.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-weight (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-weight)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)

## Cited sources

1. "specifies the weight of glyphs in the font, their degree of blackness or stroke thickness" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
2. "A font resource without variation-related tables provides data for a single font face." - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
3. "Indicates the visual weight (degree of blackness or thickness of strokes) of the characters in the font" - OS/2: OS/2 and Windows Metrics Table, usWeightClass, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/os2#usweightclass](https://learn.microsoft.com/en-us/typography/opentype/spec/os2#usweightclass)
4. "The scale is relative, so a face with a larger weight value must never appear lighter" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
5. "These roughly correspond to the commonly used weight names below: 100 - Thin 200 - Extra Light (Ultra Light) 300 - Light 400 - Normal 500 - Medium 600 - Semi Bold (Demi Bold) 700 - Bold 800 - Extra Bold (Ultra Bold) 900 - Black (Heavy)" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
6. "400 roughly corresponds with a face that would be labeled as Regular, Book, Roman and 700 roughly matches a face that would be labeled as Bold" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop)
7. "Fonts with extraordinarily thin strokes or unusual features and characteristics that reduce the familiarity of their letter forms are harder to read, especially at lower contrast levels" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Note 1 to the definition of large scale text [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-large-scale](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-large-scale)
8. "Increased stroke width (bold) improved threshold legibility but only at the thinnest width tested" - Text legibility and the letter superiority effect, by Sheedy, Subbaram, Zimmerman and Hayes, Human Factors, 2005. We read only the summary. It measured the smallest size at which people could still recognise letters and words, in six fonts for Latin letters [https://pubmed.ncbi.nlm.nih.gov/16553067/](https://pubmed.ncbi.nlm.nih.gov/16553067/)
9. "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1" and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1" and "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.3 Contrast (Minimum) (a requirement, Level AA) [https://www.w3.org/TR/WCAG22/#contrast-minimum](https://www.w3.org/TR/WCAG22/#contrast-minimum)
10. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, in Noto fonts: bold on a part of हिन्दी, of the Bengali ক্ষ and of the Tamil கொ broke the word in both browsers, the last two with a dotted circle. In كتب, the letters stood apart in Firefox, and stayed connected in Chrome
11. "This descriptor defines the font family name that will be used in all CSS font family name matching. It overrides the font family names contained in the underlying font data" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, section 4.2 [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/)
12. "When a weight is specified for which no face exists, a face with a nearby weight is used" - CSS Fonts Module Level 3, W3C Recommendation: 3.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-3/#font-weight-prop](https://www.w3.org/TR/css-fonts-3/#font-weight-prop). For 300 and lighter, the browser looks for a lighter weight first. The whole order is in 5.2. Matching font styles [https://www.w3.org/TR/css-fonts-3/#font-style-matching](https://www.w3.org/TR/css-fonts-3/#font-style-matching)
13. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: ten families, made from files of Public Sans with different weights, asked for 100 to 900. A bold was faked for 600 to 900 when the heaviest file was 300, 400 or 500, and not when it was 600. Three variable fonts that ended at 500, 550 and 600 gave the same results: a bold was faked in the first two, from 600 on
14. Our own test, as in the source above. The two browsers used the same weight every time
15. "Every font family will come with its own selection of styles." - Explore text properties, Figma Learn, read in December 2026 [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
16. "At present, Figma does not support faux font weights." - Figma Community Support, Figma Forum, 17 January 2025 [https://forum.figma.com/suggest-a-feature-11/be-able-to-set-to-italic-with-the-blinker-font-8093/index2.html](https://forum.figma.com/suggest-a-feature-11/be-able-to-set-to-italic-with-the-blinker-font-8093/index2.html)
17. "a user agent using a font which supports a range of weights should behave the same as if a font is present at each individual weight in the range" - CSS Fonts Module Level 4, W3C Working Draft: 2.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-4/#font-weight-prop](https://www.w3.org/TR/css-fonts-4/#font-weight-prop)
18. Our own measurement, December 2026, of two Latin fonts that both say that their weight is 700. The capital I, one plain stroke, is 13.5 percent of the font size wide in DM Sans Bold, and 16.2 percent in Montserrat Bold
