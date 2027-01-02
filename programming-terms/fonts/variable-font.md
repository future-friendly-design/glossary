---
term: Variable font
slug: variable-font
aliases:
  - VF
  - OpenType variable font
keywords:
  - VF
  - OpenType variable font
level: intermediate
depth: core
summary: "A variable font is a kind of font file that holds a range of styles of a typeface, such as its weights, in a single file."
related:
  - font-weight
  - typeface
  - font
  - font-subsetting
child_of: font
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: Variable fonts (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts
    type: code
  - title: Explore text properties (Figma Learn)
    url: >-
      https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: OpenType Font Variations Overview (Microsoft)
    url: https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Variable font

## Definition

A variable font is a kind of font file that holds a range of styles of a typeface, such as its weights, in a single file.<sup>1</sup>

This is different from a standard [font](font.md), which has only one style or weight per file. This means to support a normal font weight and a bold font weight, with a variable font that holds both weights the product only needs to load one font file, and with a standard font it would need to load two font files. Developers also call a standard font a static font.<sup>2</sup>

A font's style menu usually offers a range of weights: Light, Regular, Semibold, Bold. Behind each name on that list there is normally a separate font file.<sup>3</sup> With a variable font the list can become a slider, because the weight changes along a line called an axis. An axis is a range of numbers, such as 100 to 900 for the weight. [Font weight](font-weight.md) also becomes a number you can set exactly: a [design token](../../design-terms/design-token.md), a design decision with a name, can ask for `550`, or even `425.5`.<sup>4</sup>

A font weight taken from a variable font is worked out from the type designer's own drawings, and it is not counted as a fake, unlike [faux bold](faux-bold.md), where a browser thickens the regular shapes because no bold was available.<sup>5</sup>

Weight is one of five axes with agreed names (weight, width, slant, italic and optical size),<sup>6</sup> and a type designer can add axes of their own.<sup>7</sup> Optical size changes the shapes to suit small or large text.<sup>8</sup> The type designer can also give familiar names to points along an axis, so a style menu can still show Light and Semibold the way an ordinary [typeface](typeface.md) family does.<sup>9</sup>

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more [languages](../../language-terms/linguistics/language.md). Each variable font has only the axes, the ranges and the scripts that its makers put in. This is what a browser shows when a page asks for more:<sup>10</sup>

| What the page asks for | What the reader sees |
| --- | --- |
| Weight 700, from a font that goes from 300 to 600 | 600, the heaviest that the font has. Nothing is faked |
| Weight 700, from a font that goes from 300 to 500 | 500, thickened by the browser: [faux bold](faux-bold.md) |
| Italic, from a font with no italic and no slant | [Faux italic](faux-italic.md): the upright shapes, slanted by the browser |
| Text in a script that the font does not have | Usually another font, called a [fallback font](fallback-font.md), with weights of its own |

The first two rows differ because the browser leaves a weight of 600 or more as it is. The page on [font weight](font-weight.md#definition) has the whole rule.

Some families come as two variable fonts, one upright and one italic.<sup>11</sup>

A variable font is not automatically a smaller file than a standard font. The file is larger than a single ordinary font,<sup>12</sup> so it saves anything only when a product would otherwise load several styles. We compared the web fonts of 16 families, for seven scripts. A variable font with only a weight axis was 1.8 to 3.6 times as large as the regular font alone. We did not compare fonts for Chinese, Japanese and Korean: they come in slices, so compare the slices that a page loads. This is what was smaller:<sup>13</sup>

| Weights that you use from the family | What was smaller |
| --- | --- |
| Two | Two standard fonts, in 12 of 16 families |
| Three | The variable font, in 14 of 16 families |
| Four or more | The variable font, in every family |

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a variable font is part of [typography](../../terms/typography.md), and is related to font weight and to the font files in your code. It matters because a variable font can give your team every weight in its range, and can still be a larger download than the few standard fonts that it replaces. So your team has to decide whether one file with a range is better for this product than a few standard fonts. Then people get the weights that your team designed, and do not download more than they need.

A variable font can suit a system where typography is part of the visual identity, because it gives finer control. For example, a designer can choose 550 where 500 looks too light and 600 too heavy.

Say your product is in English and [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), and a developer suggests a variable font. The designer and the developer answer four questions together:

1. **How many weights do we use from each font family?** The designer counts them in the [text styles](../../design-terms/design-systems/text-style.md). Count each family by itself. Regular and bold in an English family and in an Arabic family is two and two, and not four. With one or two, standard fonts are often smaller. With three or more, the variable font usually is, but with three it was larger for [Noto Sans Arabic](noto-fonts.md) and Noto Sans Thai.<sup>13</sup> So the developer compares the sizes of the files that the product would load, after any [font subsetting](font-subsetting.md), which makes a smaller copy of a file.
2. **Does the file have our scripts and our languages?** A variable font covers only the [characters](../text-in-software/character.md) that somebody drew, like any other font. If it has no Arabic, you need a second font for Arabic, variable or not. [Font coverage](font-coverage.md) shows how to check.
3. **Does it have the weights and the italic that we need?** Test the file as under [Try it in a free font](#try-it-in-a-free-font), which shows each axis with its two ends. If no axis there is called `ital` or `slnt`, ask the developer whether the family has an italic in a second file. If it does, the developer adds the size of that file. If it does not, as in Noto Sans Arabic,<sup>14</sup> the browser slants the upright shapes where your product asks for italic. The page on [faux italic](faux-italic.md#in-practice) says what to do.
4. **What does the font for the other script do with our numbers?** Say the English text uses 550, and the Arabic font family has only 400 and 700. Above 500, the browser goes up to the next heavier weight, so it shows the Arabic text in 700.<sup>15</sup> The designer can use a number that both fonts have, such as 400 or 700, or look for an Arabic family that has 550 too. A third way is a language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language), the decisions that change with the active language: there, Arabic gets a number of its own.

A weight that a designer sets with the slider in Figma, a design tool, reaches your product only if the product loads the variable font too. So the designer tells the developer the name of the font and the number.

### In your tools and code

* **In Figma:** a variable font has a Variable tab in the type settings, with a slider and a box for the number of each axis.<sup>16</sup> That is not a [Figma variable](../../design-terms/figma-variable.md), a named value that you can reuse, such as the number of a weight.
* **In [CSS](../css.md),** the code that styles web pages: the font is loaded with a rule called `@font-face`. A face is one font of a family. A developer can cause a faux bold there by mistake. If this rule names only 400, the browser fakes the bold, although the file has a bold of its own. So the developer writes the whole range of the font there, such as `font-weight: 100 900` for Inter, or adds one `@font-face` rule for each weight that you use. For a standard font, the rule names only the weight of that file. To check a range, put the font file that the website loads in [the test below](#try-it-in-a-free-font). Every weight that your product uses has to be inside two ranges: the one in the rule, and the one between the two ends of the row `wght` there. A look at the page is not enough: with `100 500` for Inter, 900 is a faux bold.<sup>17</sup> Then check in Chrome, under Rendered Fonts, that the text on the page is in your font, and that it says "Network resource", a file that the page loaded. The page on [fallback fonts](fallback-font.md#in-practice) shows where to look. To show a text in 550, the developer writes `font-weight: 550` in the rule for that text.<sup>18</sup>

#### Try it in a free font

[Inter](https://fonts.google.com/specimen/Inter) is a free variable font with two axes, weight and optical size. To move along the weight axis, try this:<sup>19</sup>

1. On that page, select "Get font". If a tip opens, select "Get font" again. Then select "Download all", and open the zip file.
2. Drag `Inter-VariableFont_opsz,wght.ttf`, and not the file with Italic in its name, onto [Wakamai Fondue](https://wakamaifondue.com/), a free website that tests a font without sending it to a server.
3. Under "Variable", find the slider in the row `wght`, for weight. The numbers 100 and 900 are its lightest and its heaviest weight.
4. Double-click the number in the box beside "Reset", and type 500 in its place. You do not need to press Return. Do the same with 550, and then with 600. The strokes of the text above get a little thicker, and its lines a little longer. Then type 900, to see a big difference.

Ask a developer for your own font file, and drag it there too. If there is no slider, that file is not a variable font. Ask whether the family also comes as one.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* OpenType Font Variations: the name of the technology in the [OpenType specification](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)

### Related terms and mentions

<details>

<summary>To decide on a variable font: what does it give that ordinary fonts do not? (6)</summary>

* [Faux bold](faux-bold.md): bold that software imitates by thickening the regular shapes. The bold in a variable font comes from the type designer's own drawings
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. Compare a variable font with standard fonts after the cut, because people download the copies
* [Font weight](font-weight.md): how thick the strokes are. In a variable font it can be any number inside the range, such as 550
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. With three weights, the variable font was larger for Arabic and Thai in our test, so compare the files for each family
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Every style in the file has the same symbols, so a range of weights adds none
* [Typography](../../terms/typography.md): a variable font gives finer control over the look of text, which helps most when typography is part of what people recognize

</details>

<details>

<summary>To set it up: what do you check in the design and in the code? (7)</summary>

* [CSS](../css.md): the code that styles web pages. If the rules that load a variable font name only weights below 600, the browser fakes the bold
* [Design system](../../design-terms/design-system.md): write down which fonts are variable, and the range of each one, so nobody designs with a weight that is outside it
* [Design token](../../design-terms/design-token.md): a design decision with a name. It can hold a weight such as `550`. When the font does not have that weight, a browser goes up to the next heavier one, such as 700
* [Figma variable](../../design-terms/figma-variable.md): a named value in Figma. It can save the number of a weight, and does not change the shapes of a font. The name only looks alike
* [OpenType](opentype.md): the most widely used format for font files. Variable fonts were added to it later, so check that each tool you use supports them
* [Text style](../../design-terms/design-systems/text-style.md): saves the weight, the size and other settings of text. Count the weights in your text styles before you choose between one file and several
* [Typeface](typeface.md): the design that a font carries. The type designer decides which styles can be changed and how far, so look at the ranges before you plan with them

</details>

<details>

<summary>To use it in several languages: what is not in the file? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): used for Arabic, Urdu and other languages. Its font can have other weights than your English one, so compare the two ranges before you choose a number
* [Character](../text-in-software/character.md): one unit of text, such as a letter. Software chooses a font for each one, so one word can be partly in the variable font and partly in another
* [Fallback font](fallback-font.md): the font software uses when the main one has no shape for a character. It may have only two weights, so 550 can come out as bold there
* [Faux italic](faux-italic.md): italic that software imitates by slanting the shapes. A variable font for weights often has no italic, so check for a second file
* [Font coverage](font-coverage.md): the characters a font has shapes for. A range of weights says nothing about them, so check each of your languages
* [Language](../../language-terms/linguistics/language.md): two languages can share a script and need different letters, so check the file for each language and not only for the script
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. If the file does not have yours, you need another font for it
* [Theme](../../design-terms/theme.md): the styling decisions for one context, such as a language. A theme for Arabic can hold a weight that the Arabic font really has

</details>

<details>

<summary>Backlinks: 8 pages that link to Variable font</summary>

**Font terms (7):** [Faux bold](faux-bold.md) · [Faux italic](faux-italic.md) · [Font](font.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [OpenType](opentype.md) · [Typeface](typeface.md)

**Design systems (1):** [Variation](../../design-terms/design-systems/variation.md)

</details>

### Further learning

* Code & specs: [Variable fonts (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
* Design tools: [Explore text properties (Figma Learn)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [OpenType Font Variations Overview (Microsoft)](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)

## Cited sources

1. "OpenType Font Variations allow a font designer to incorporate multiple font faces within a font family into a single font resource" - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
2. "you can choose to build your site with static fonts, and use variable fonts as progressive enhancement" - Introduction to variable fonts on the web, web.dev (Google) [https://web.dev/articles/variable-fonts](https://web.dev/articles/variable-fonts)
3. "each font would represent one specific width/weight/style combination" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
4. "Fractional weights are valid" - CSS Fonts Module Level 4, W3C Working Draft: 2.2. Font weight: the font-weight property [https://www.w3.org/TR/css-fonts-4/#font-weight-prop](https://www.w3.org/TR/css-fonts-4/#font-weight-prop)
5. "Variable fonts, where the font designer has provided one or more axes of variation do not count as font synthesis" - CSS Fonts Module Level 4, W3C Working Draft: 2.8. Controlling synthetic faces [https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro](https://www.w3.org/TR/css-fonts-4/#font-synthesis-intro)
6. "The five currently registered axes are weight, width, slant, italic, and optical size" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
7. "Fonts may use tags defined in this registry, or may use foundry-defined tags" - OpenType Design-Variation Axis Tag Registry, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg](https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg)
8. "adapting glyph proportions, stem weights, and details to be appropriate to specific sizes of displayed text" - Registered design-variation axis tag: opsz, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxistag\_opsz](https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxistag_opsz)
9. "the designer may identify particular variation instances as “Light” or “Semibold”" - OpenType Font Variations Overview, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview](https://learn.microsoft.com/en-us/typography/opentype/spec/otvaroverview)
10. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: Public Sans, cut to a range from 300 to 500, 550 or 600. The weights 600, 700 and 900 were faked in the first two, and stayed at 600 in the third. Italic was slanted by the browser in the variable fonts Public Sans (Latin), Noto Sans Arabic, Noto Sans Thai, Noto Sans Devanagari and Noto Sans JP, which hold no italic and no slant
11. "You may also find that some variable fonts come split into two files: one for uprights and all their variations, and one containing the italic variations." - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
12. "That file would be larger than a single font, but in most cases smaller or about the same size as the 4 you might load for body copy" - Variable fonts, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable\_fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)
13. Our own comparison, December 2026: the sizes of the `.woff2` files in the Fontsource packages, which hold copies of Google Fonts. Nine Latin families (Noto Sans also in Cyrillic), three Arabic, and Noto Sans Devanagari, Thai, Hebrew and Ethiopic. Two weights are 400 and 700, three are 400, 500 and 700, and four are 400 to 700. With three weights, the standard fonts were smaller for Noto Sans Arabic and Noto Sans Thai. We also made web fonts from four full font files. Three that hold widths as well, Noto Sans Arabic, Devanagari and Thai, were 4 to 5.5 times as large as their regular font alone. Noto Sans JP, for Japanese, was 1.9 times
14. Our own look, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Wakamai Fondue. Recursive, which has a slant, showed a row `slnt`, and the upright files of Inter and Alegreya showed neither. We did not try a font with `ital`. In the [Google Fonts repository](https://github.com/google/fonts), Noto Sans Arabic, Devanagari, Thai and SC, and Vazirmatn, have one upright variable font each and no italic. The names are in the OpenType Design-Variation Axis Tag Registry, OpenType specification (Microsoft) [https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg](https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg)
15. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: a list of fonts with the variable font Public Sans first, and then Noto Sans Arabic in 400 and 700. With 400, 450 and 500, the Arabic word مستشفى came in 400. With 550 and 600, it came in 700
16. "From the Variable tab you can use the sliders and input boxes to change the values of each axis." - Use variable fonts, Figma Learn, read in December 2026 [https://help.figma.com/hc/en-us/articles/5579502031511](https://help.figma.com/hc/en-us/articles/5579502031511)
17. "To declare the font to be used for a range of font weights, declare a space-separated pair of font-weight values as the value for the font-weight descriptor." - font-weight descriptor, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-weight). Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: five variable fonts with weights from 100 to 900. With `font-weight: 400`, 700 was faked. With `100 900`, or with no weight in the rule, it was real. It was also real with two rules for the same file, `400` and `700`, but then 500 looked like 400, and 600 like 700. In January 2027, we asked for 100 to 900 in seven variable fonts, for English, Arabic, Hindi, Thai and Chinese, with the right range and with eight wrong rules. When the range ended too low, such as `100 500` or `100 800`, all the heavier weights looked the same. When it started too high, such as `200 900` or `400 900`, all the lighter ones did. When the font file was missing, a fallback font also showed several weights. With `400 700` for Inter, the weights from 400 to 700 were as wide as with `100 900`. In a copy of Inter that ends at 500, loaded with `100 900`, 700 was as wide as 500. A file of Noto Sans Arabic with only regular, loaded with `100 900`, stayed regular when we asked for 700
18. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: the word Hamburgefonstiv at 100px in the variable font Figtree, loaded with the range `300 900`. It was 789px wide with `font-weight: 500`, 793px with `550` and 797px with `600`
19. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with Inter, version 4.001, and Wakamai Fondue. A file of Inter with only one weight showed no slider there. The licence of Inter is the SIL Open Font License: [https://github.com/google/fonts/tree/main/ofl/inter](https://github.com/google/fonts/tree/main/ofl/inter). The help on Wakamai Fondue says: "Everything is processed inside the browser—your font will not be sent to a server!" [https://wakamaifondue.com/](https://wakamaifondue.com/)
