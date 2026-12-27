---
term: Fallback font
slug: fallback-font
aliases:
  - font stack
  - font fallback
keywords:
  - font stack
  - font fallback
level: intermediate
depth: deep
summary: "A fallback font is a font that software uses when your main font has no glyph for a character in the text, or is not available."
related:
  - font-coverage
  - font-subsetting
  - font
child_of: font
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: font-family (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family
    type: code
  - title: CSS Fonts Module Level 3 (W3C)
    url: https://www.w3.org/TR/css-fonts-3/
    type: authority
license: CC-BY-4.0
tags:
  - typography
---

# Fallback font

## Definition

A fallback font is a font that software uses when your main font has no glyph for a character in the text, or is not available.<sup>1</sup>

A fallback font is a kind of [font](font.md), the file that holds the shapes software uses to show text.<sup>2</sup> You can choose fallback fonts yourself, or the device chooses one for you.

A font only has [glyphs](glyph.md) for the [characters](../text-in-software/character.md) its makers chose to cover, and that set of characters is its [font coverage](font-coverage.md). So a product can name more than one font. It gives a list of fonts in order of preference, often called a font stack, and every font after the first one is a fallback.

### Why it matters in design systems

Look closely at a line of text that mixes two [scripts](../../language-terms/writing-systems-and-scripts/script.md), such as an English sentence with a name written in another script in the middle of it. Often the name looks a little heavier than the words around it, or a little larger, or it sits slightly higher on the line. It is being shown in a different font.

Two fonts set to the same size may not look the same size.<sup>3</sup> The fallback can look bigger or smaller than its neighbours even though every setting is identical. Fonts made for different scripts also need different amounts of room above and below the line,<sup>4</sup> which each font stores as its [ascent and descent](ascent-and-descent.md). So when a product adds a [language](../../language-terms/linguistics/language.md) and its text is shown in a fallback, a button that fitted its label in one language may no longer fit it in another. The button can grow when the [line height](../../design-terms/typography/line-height.md) is left to the font. With a set line height, the [marks](../../language-terms/writing-systems-and-scripts/mark.md) above and below the text can reach past the line.

A team can choose a fallback that sits better beside its main font, but only by naming it in its list of fonts and making sure the product loads it.<sup>5</sup> Figma, a design tool, shows a character that the font lacks in a font from [Noto](noto-fonts.md), a free collection for many scripts,<sup>6</sup> so the design can show another fallback than the product. Check the product too. If no font in the product's list has the glyphs, the browser and the device choose one, or an empty box appears.

This page may be showing you a font chosen that way right now. The Amharic word ሰላም ("selam", "peace") is written in [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). Unless the font this page uses for English also covers Ethiopic, some other font on your device is supplying those three glyphs, and it may not be a font that anyone who made this page chose. If you see three empty boxes instead, the browser found no font with Ethiopic glyphs that it could use on your device.

The software goes through the text one character at a time, and for each character it works down these steps until one of them succeeds.<sup>7</sup> A character and the marks stored after it are kept together when one font in your list has them all.<sup>8</sup>

| Step | What the software tries                                                | Who chose the result                                                                        |
| ---- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| 1    | The first font in your list.                                           | You.                                                                                        |
| 2    | Each later font in your list, in order.<sup>9</sup>                    | You.                                                                                        |
| 3    | A font on the device that has a glyph for the character.<sup>10</sup> A browser may leave out fonts that the person installed.<sup>11</sup> | The browser and the device. The result can differ from one browser to the next.<sup>12</sup> |
| 4    | Nothing has it, so a placeholder is shown.<sup>13</sup>                 | Nobody.                                                                                     |

These are the steps a web browser follows. They come from [CSS](../css.md), the language that sets how web pages look, where the list is written with a property called `font-family`. The placeholder in step 4 is usually an empty box, nicknamed [tofu](tofu.md).

Because the search runs for each character, a single line can be shown in two or three fonts, and so can a single word. When the font changes inside a word, software [shapes](../text-shaping-and-layout/text-shaping.md) each part by itself, so letters that should connect may stand apart.<sup>14</sup>

CSS only promises that lines will sit exactly one line height apart when all of their text is in the same font.<sup>15</sup> So mixed-script text can shift. When the line height is left to the font (`normal` in CSS), lines may sit further apart where the fallback appears.<sup>16</sup>

A fallback can also appear while a page loads. A font that has to be downloaded is not there in the first moment, so the page may be shown in a fallback first and then shown again when your font arrives. If the two fonts have different proportions, the whole layout moves in front of the reader. The closer the fallback's proportions are to your font's, the smaller that movement is.<sup>17</sup>

### Common mistake

Judging the fallback on your own screen. Step 3 depends on which fonts a device has, and a designer's computer often has fonts that a customer's phone does not, including ones installed for work. Text that looks fine to you may be shown in a different font on the next device, or as boxes on a third. Never having seen a problem tells you about your own machine and very little about anyone else's.

### In practice

* **Name a font for every script you support.** Put it in the list on purpose, so that step 3 is rarely reached. In a [design system](../../design-terms/design-system.md) this means the [font family](typeface.md) value is a list, not one name. For example, `font-family: "Noto Sans", "Noto Sans Ethiopic", sans-serif`. The Noto fonts are a free collection with a family for many scripts.
* **End the list with a generic name.** Names such as `sans-serif` mean "any font of this general kind". With one as the last item, the browser still has a font to try when the others are not available.<sup>18</sup> It is not a design choice, though. What a generic name gives you can change with the character, the language of the text and the person's own settings.<sup>19</sup>
* **Choose fallbacks that sit well beside the main font.** Compare them in a real mixed-script line, at the sizes you use. Look at [weight](font-weight.md), apparent size and the height of the line, and if they do not match, adjust the fallback or choose another one before you change the main font. Adjusting works for a font that your team declares in the code with `@font-face`, where `size-adjust` can make its glyphs larger or smaller.<sup>20</sup> It does not work for a font that the device picks.
* **Check that the fallback is correct, not only present.** A font can hold every character of a script and still lack the instructions it needs for connecting or stacking its shapes. [Font coverage](font-coverage.md) explains how to test for that.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Font stack: the ordered list of fonts, with the main one first, as in [MDN's guide to styling text](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals). Every font after the first one is a fallback
* Font fallback: what software does when it moves on to another font, as in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-3/)

### Related terms and mentions

<details>

<summary>To choose the fallback yourself: what goes in the list? (7)</summary>

* [CSS](../css.md): the code that styles web pages. A developer lists the fonts there in order, so hand over the order as well as the names
* [Design system](../../design-terms/design-system.md): can name a list of fonts instead of one font, so the device rarely has to choose for you
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): if none of the fonts in your list covers it, each device looks for a font of its own, or shows empty boxes
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Add the families for the scripts you support, after your main font
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Put a font in the list for each script you support
* [SIL fonts](sil.md): free fonts from SIL Global. One of them may be the better fallback when readers use forms of a symbol that other fonts do not have
* [Typeface](typeface.md): the design that a font carries. Compare the design of the fallback with the design of your main font, in one line of mixed text

</details>

<details>

<summary>To find out why one word looks different: did a fallback step in? (8)</summary>

* [Character](../text-in-software/character.md): software chooses a font for each character, so one word can be shown in two fonts
* [Faux bold](faux-bold.md): bold that software imitates. The fallback may have no bold, so the same style can be real bold in one script and imitated in another
* [Font coverage](font-coverage.md): the characters a font has shapes for. A fallback steps in where the coverage of your main font stops
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. A character whose glyph was left out of the copy is shown in a fallback, although the full font has the glyph
* [Glyph](glyph.md): the shape a font holds for a character. When the main font has none for a character, software looks in the next font
* [OpenType features](opentype-features.md): named instructions in a font file. The fallback may not have the feature you switched on, such as digits that line up, and nothing warns you
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. A change of font inside a word splits this step, so joined letters can come apart
* [Tofu](tofu.md): the empty box people see when no fallback has a shape for the character

</details>

<details>

<summary>To keep the layout steady: what can change when a fallback steps in? (7)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. The fallback has numbers of its own, so the text can jump
* [Font weight](font-weight.md): how thick the strokes are. The fallback can look heavier or lighter than the main font, so compare them in one line
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. Most kerning is stored in the font, so the gaps can look different in the fallback
* [Language](../../language-terms/linguistics/language.md): a button that fits its label in one language may not fit it in another, when that label is shown in the fallback
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. When it is left to the font (`normal` in CSS), lines can sit further apart where part of the text is in a fallback
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a symbol that attaches to another symbol. In a fallback, with a set line height, marks can reach past the line, so test words with marks above and below
* [x-height](../../design-terms/typography/x-height.md): the height of the short lowercase letters. If it is different in the fallback, that text looks like another size

</details>

<details>

<summary>Backlinks: 45 pages that link to Fallback font</summary>

**Font terms (11):** [Ascent and descent](ascent-and-descent.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [Noto fonts](noto-fonts.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md)

**Writing systems & script terms (25):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (2):** [Autonym](../../language-terms/linguistics/autonym.md) · [Language](../../language-terms/linguistics/language.md)

**Typography (3):** [Kerning](../../design-terms/typography/kerning.md) · [Line height](../../design-terms/typography/line-height.md) · [x-height](../../design-terms/typography/x-height.md)

**Programming Terms (1):** [CSS](../css.md)

**Internationalization & localization terms (1):** [Case mapping](../internationalization-and-localization/case-mapping.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Combining mark](../text-in-software/combining-mark.md)

</details>

### Further learning

* Code & specs: [font-family (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Foundations: [CSS Fonts Module Level 3 (W3C)](https://www.w3.org/TR/css-fonts-3/)

## Cited sources

1. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
2. "A font provides a resource containing the visual representation of characters" "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation, section 1 [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "For any given font size, the apparent size and legibility of text varies across fonts" - CSS Fonts Module Level 3, W3C Recommendation, section 3.6 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
4. "different scripts prefer different line metrics. Noto tries to provide suitable line metrics for each script rather than forcing all scripts to fit one" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
5. "The browser will select the first font in the list that is installed or that can be downloaded using a @font-face at-rule" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
6. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
7. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
8. "For a given cluster containing a base character, b and a sequence of combining characters c1, c2… , the entire cluster is matched using these steps" - CSS Fonts Module Level 4, W3C, section 5.3 [https://www.w3.org/TR/css-fonts-4/#cluster-matching](https://www.w3.org/TR/css-fonts-4/#cluster-matching)
9. "font selection is done one character at a time, so that if an available font does not have a glyph for a needed character, the latter fonts are tried" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
10. "If there are no more font families to be evaluated and no matching face has been found, then the user agent performs a system font fallback procedure to find the best match for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
11. "UAs may alternatively choose to not initially expose any user-installed fonts to aid privacy on the web" - CSS Fonts Module Level 4, W3C [https://www.w3.org/TR/css-fonts-4/](https://www.w3.org/TR/css-fonts-4/)
12. "The result of this procedure may vary across user agents" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
13. "If a particular character cannot be displayed using any font, the user agent should indicate by some means that a character is not being displayed" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
14. "if you change the font, font size, script, language, or direction within your string, then you will need to shape each run independently and output them independently" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
15. "When there is only one value of 'line-height' for all inline boxes in a block container box and they are all in the same font (and there are no replaced elements, inline-block elements, etc.), the above will ensure that baselines of successive lines are exactly 'line-height' apart" - CSS 2, W3C Recommendation, section 10.8.1 [https://www.w3.org/TR/CSS2/visudet.html#leading](https://www.w3.org/TR/CSS2/visudet.html#leading)
16. "Metrics from fonts other than the first available font only impact the layout bounds of an inline box with line-height: normal" - CSS Inline Layout Module Level 3, W3C [https://www.w3.org/TR/css-inline-3/](https://www.w3.org/TR/css-inline-3/)
17. "Authors are advised to use fallback fonts in their font lists that closely match the metrics of the downloadable fonts to avoid large page reflows where possible" - CSS Fonts Module Level 3, W3C Recommendation, section 4.8 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
18. "Authors are encouraged to append a generic font family as a last alternative for improved robustness" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
19. "the generics may be composite faces (with different typefaces based on such things as the Unicode range of the character, the language of the containing element, user preferences and system settings, among others)" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
20. "The size-adjust descriptor defines a multiplier for glyph outlines and metrics associated with this font, to allow the author to harmonize the designs of various fonts when rendered at the same font-size" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026, section 4.4 [https://www.w3.org/TR/css-fonts-5/](https://www.w3.org/TR/css-fonts-5/)
