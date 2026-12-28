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
summary: "A fallback font is a font that software uses when your main font is not available, or has no shape for a character in the text."
related:
  - font-coverage
  - font-subsetting
  - font
child_of: font
status: voice-passed
updated: 2026-12-28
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

A fallback font is a font that software uses when your main font is not available, or has no shape for a character in the text.<sup>1</sup>

Any [font](font.md), the file that holds the shapes software uses to show text,<sup>2</sup> can be a fallback. For example, a team can write this in [CSS](../css.md), the code that styles web pages:

```css
font-family: "Google Sans", sans-serif;
```

This is a list of fonts in order of preference, often called a font stack. Google Sans is the main font, and every font after it is a fallback. The last item, `sans-serif`, is a generic name. It asks for any font of a general kind, here one whose strokes have plain ends.

When nothing in the list can show a character, the browser looks for another font on the device.<sup>3</sup> That font is a fallback too, but the team did not choose it.

### Why it matters in design systems

In the whole [design system](../../design-terms/design-system.md), a fallback font belongs to the [typography](../../terms/typography.md) part, where a team decides how its text looks. It is related to the code part, which holds the list of fonts that the browser reads. That relationship matters on every website that names a font, because the team cannot be sure that its main font is on each reader's device, or that it will load.<sup>4</sup>

The team decides which fonts are in the list, and in what order. Three things then decide which of them a reader sees: the fonts on the device, whether a font loads, and the [characters](../text-in-software/character.md) in the text.

| When a fallback steps in | What the reader sees | What the team decides |
| --- | --- | --- |
| The main font is not on the device, and the code does not say where to download it<sup>5</sup> | The text in the next font in the list that the browser can use | Which fonts come next, and in what order |
| The main font has no shape for a character,<sup>6</sup> such as one from another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages | Only those characters in another font, and the rest in the main font | Which font to use for each script the product supports |
| The main font is still being downloaded | A short moment with no text, or the text in a fallback. The main font can then replace it<sup>7</sup> | What readers see first, with a CSS setting called `font-display`. It depends on how important the main font is to the page<sup>8</sup> |
| The main font did not load, for example because the site it comes from is down<sup>9</sup> | The text in a fallback | How close the fallback should look to the main font, because it is all this reader sees |

A fallback can also change the layout. Text in it can look bigger or smaller than text in the main font, even at the same size.<sup>10</sup> Fonts made for different scripts also need different amounts of room above and below the line,<sup>11</sup> which each font stores as its [ascent and descent](ascent-and-descent.md). So when a product adds a [language](../../language-terms/linguistics/language.md) and its text is shown in a fallback, a button that fitted its label may no longer fit it. When the [line height](../../design-terms/typography/line-height.md), the space that one line of text takes up, is left to the font (`normal` in CSS), the line can get taller, and the button with it.<sup>12</sup> With a set line height, the [marks](../../language-terms/writing-systems-and-scripts/mark.md) above and below the symbols, such as accents or vowel marks, can reach past the line.

The layout can also move in front of the reader, when the main font loads and replaces the fallback. The closer the proportions of the two fonts are, the smaller that movement is.<sup>13</sup>

A design file does not show which font a reader gets. A [text style](../../design-terms/design-systems/text-style.md) in Figma, a design tool, saves the font family, but Figma's list of what it saves has no fallback fonts.<sup>14</sup> When the font lacks a character, Figma shows it in a font from [Noto](noto-fonts.md), a free collection for many scripts.<sup>15</sup> It also shows a missing font icon when you do not have a font that the file uses,<sup>16</sup> but that says nothing about your readers' devices. So check the product too.

### Example

You may be looking at a fallback right now. The Amharic word ሰላም ("selam", "peace") is written in [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). Unless the font this page uses for English also covers Ethiopic, the shapes of those three characters, called [glyphs](glyph.md), come from another font. They may look a little heavier or larger than the words around them, or sit slightly higher. You may have seen the same when an English sentence has a name in another script. If you see three empty boxes, the browser found no font that it could use for them.

The browser chooses a font for each character.<sup>17</sup> It works down these steps until one succeeds, and skips a font that is not available or has no glyph for the character.<sup>18</sup>

| Step | What the browser tries | Who chose the result |
| --- | --- | --- |
| 1 | The first font in your list | You |
| 2 | Each later font in your list, in order<sup>19</sup> | You, but a generic name chooses only the kind of font |
| 3 | A font on the device that has a glyph for the character.<sup>20</sup> A browser may leave out fonts that the person installed<sup>21</sup> | The browser and the device. The result can differ from one browser to the next<sup>22</sup> |
| 4 | No font has it, so the browser shows a placeholder.<sup>23</sup> It is usually an empty box, nicknamed [tofu](tofu.md) | Nobody |

Even one word can be shown in two or three fonts. Software then [shapes](../text-shaping-and-layout/text-shaping.md) each part by itself, picking and placing the glyphs for one part at a time. So letters that should connect may stand apart.<sup>24</sup>

### Common mistake

Judging the fallback on your own screen. A designer's computer often has fonts installed for work that a customer's phone does not have. If your main font is one of them, you may never see the fallback. Text that looks fine to you may be in a different font on the next device, and in boxes on a third. Your own screen tells you very little about anyone else's.

### In practice

* **Name a font for every script you support,** so that the device rarely has to choose one. For example, `font-family: "Noto Sans", "Noto Sans Ethiopic", sans-serif`. The product also has to download each font that is not already on the device.<sup>25</sup> A [design token](../../design-terms/design-token.md), a named design decision that tools and code share, can hold one font name or the whole list.<sup>26</sup>
* **End the list with a generic name.** The browser then still has a font to try when the others are not available.<sup>27</sup> Which font that is can change with the character, the language of the text and the person's own settings.<sup>28</sup> So it does not replace choosing a font for each script.
* **Choose fallbacks that sit well beside the main font.** Compare [weight](font-weight.md), apparent size and line height in a real line that mixes your scripts. If they do not match, adjust the fallback or choose another one before you change the main font. In CSS, `size-adjust` can resize a font that your team declares with `@font-face`,<sup>29</sup> but not one that the device picks.
* **Check that the fallback is correct, not only present.** A font can have a glyph for every character of a script and still lack the instructions for connecting or stacking them. [Font coverage](font-coverage.md) explains how to test for that.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Font stack: the ordered list of fonts, with the main one first, as in [MDN's guide to styling text](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals). Every font after the first one is a fallback
* Font fallback: what software does when it moves on to another font, as in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-3/)

### Related terms and mentions

<details>

<summary>To choose the fallback yourself: what goes in the list? (5)</summary>

* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): if none of the fonts in your list covers it, each device looks for a font of its own, or shows empty boxes
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Add the families for the scripts you support, after your main font
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Put a font in the list for each script you support
* [SIL fonts](sil.md): free fonts from SIL Global. One of them may be the better fallback when readers use forms of a symbol that other fonts do not have
* [Typeface](typeface.md): the design that a font carries. Compare the design of the fallback with the design of your main font, in one line of mixed text

</details>

<details>

<summary>To get the list into the product: where is it kept? (4)</summary>

* [CSS](../css.md): the code that styles web pages. A developer lists the fonts there in order, so hand over the order as well as the names
* [Design system](../../design-terms/design-system.md): can name a list of fonts instead of one font, so that each product does not have to choose its own fallbacks
* [Design token](../../design-terms/design-token.md): a named design decision that tools and code share. It can hold one font name or the whole list, so check which, or the fallbacks can be left out of the code
* [Typography](../../terms/typography.md): the work of deciding how text looks. That work covers the fallbacks too, because for some readers they are the font on the page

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

<summary>To keep the layout steady: what can change when a fallback steps in? (8)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. The fallback has numbers of its own, so the text can jump
* [Font weight](font-weight.md): how thick the strokes are. The fallback can look heavier or lighter than the main font, so compare them in one line
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. Most kerning is stored in the font, so the gaps can look different in the fallback
* [Language](../../language-terms/linguistics/language.md): a button that fits its label in one language may not fit it in another, when that label is shown in the fallback
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. When it is left to the font (`normal` in CSS), lines can sit further apart where part of the text is in a fallback
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a symbol that attaches to another symbol. In a fallback, with a set line height, marks can reach past the line, so test words with marks above and below
* [Text style](../../design-terms/design-systems/text-style.md): text properties saved under one name, such as the font family and the line height. Text in a fallback gets that same line height, so test the style with both fonts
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

1. "A user agent iterates through the list of family names until it matches an available font that contains a glyph for the character to be rendered" "This allows for differences in available fonts across platforms and for differences in the range of characters supported by individual fonts" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
2. "A font provides a resource containing the visual representation of characters" "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation, section 1 [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "If there are no more font families to be evaluated and no matching face has been found, then the user agent performs a system font fallback procedure to find the best match for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
4. "Since you can't guarantee the availability of the fonts you want to use on your webpages (even a web font could fail for some reason), you can supply a font stack so that the browser has multiple fonts it can choose from" - Fundamental text and font styling, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)
5. "The browser will select the first font in the list that is installed or that can be downloaded using a @font-face at-rule" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
6. "font selection is done one character at a time, so that if an available font does not have a glyph for a needed character, the latter fonts are tried" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
7. "During this period, if the font face is not loaded, any element attempting to use it must instead render with an invisible fallback font face" "During this period, if the font face is not loaded, any element attempting to use it must instead render with a fallback font face. If the font face successfully loads during the swap period, the font face is then used normally" - CSS Fonts Module Level 4, W3C, section 3.2 [https://www.w3.org/TR/css-fonts-4/](https://www.w3.org/TR/css-fonts-4/)
8. "it's difficult to recommend an approach as it depends on individual preferences, how important the web font is to the page and brand, and how jarring a late-arriving font can be when swapped in" - Best practices for fonts, web.dev [https://web.dev/articles/font-best-practices](https://web.dev/articles/font-best-practices)
9. "If for some reason the site serving the font is unavailable, the default serif font will be used", about a list that ends with `serif` - CSS Fonts Module Level 3, W3C Recommendation, section 4.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
10. "For any given font size, the apparent size and legibility of text varies across fonts" - CSS Fonts Module Level 3, W3C Recommendation, section 3.6 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
11. "different scripts prefer different line metrics. Noto tries to provide suitable line metrics for each script rather than forcing all scripts to fit one" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
12. "Metrics from fonts other than the first available font only impact the layout bounds of an inline box with line-height: normal" - CSS Inline Layout Module Level 3, W3C [https://www.w3.org/TR/css-inline-3/](https://www.w3.org/TR/css-inline-3/)
13. "Authors are advised to use fallback fonts in their font lists that closely match the metrics of the downloadable fonts to avoid large page reflows where possible" - CSS Fonts Module Level 3, W3C Recommendation, section 4.8 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
14. "Use the table below to see which properties are included in text styles", where the row for the font is "Font family, weight, and size" - Create and apply text styles, Figma Learn [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)
15. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
16. "A missing font icon appears in the left sidebar of a Figma Design file if you don't have access to a font being used" - Missing font alert in Figma Design, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956994-Missing-font-alert-in-Figma-Design](https://help.figma.com/hc/en-us/articles/360039956994-Missing-font-alert-in-Figma-Design)
17. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
18. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
19. "font selection is done one character at a time, so that if an available font does not have a glyph for a needed character, the latter fonts are tried" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
20. "If there are no more font families to be evaluated and no matching face has been found, then the user agent performs a system font fallback procedure to find the best match for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
21. "UAs may alternatively choose to not initially expose any user-installed fonts to aid privacy on the web" - CSS Fonts Module Level 4, W3C [https://www.w3.org/TR/css-fonts-4/](https://www.w3.org/TR/css-fonts-4/)
22. "The result of this procedure may vary across user agents" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
23. "If a particular character cannot be displayed using any font, the user agent should indicate by some means that a character is not being displayed" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
24. "if you change the font, font size, script, language, or direction within your string, then you will need to shape each run independently and output them independently" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
25. "The browser will select the first font in the list that is installed or that can be downloaded using a @font-face at-rule" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
26. "Represents a font name or an array of font names (ordered from most to least preferred)" - Design Tokens Format Module 2025.10, Design Tokens Community Group [https://www.designtokens.org/tr/2025.10/format/](https://www.designtokens.org/tr/2025.10/format/)
27. "Authors are encouraged to append a generic font family as a last alternative for improved robustness" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
28. "the generics may be composite faces (with different typefaces based on such things as the Unicode range of the character, the language of the containing element, user preferences and system settings, among others)" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
29. "The size-adjust descriptor defines a multiplier for glyph outlines and metrics associated with this font, to allow the author to harmonize the designs of various fonts when rendered at the same font-size" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026, section 4.4 [https://www.w3.org/TR/css-fonts-5/](https://www.w3.org/TR/css-fonts-5/)
