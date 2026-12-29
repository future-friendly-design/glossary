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

This list of fonts, in order of preference, is often called a font stack. Google Sans is the main font, and every font after it is a fallback. The last item, `sans-serif`, is a generic name. With it, the browser chooses a font of one kind, here one with plain ends on its strokes.<sup>3</sup>

When nothing in the list can show a [character](../text-in-software/character.md), one unit of text, the browser usually looks for another font on the device,<sup>4</sup> a fallback that the team did not choose.

On a website, these are four cases in which a fallback steps in:

| When a fallback steps in | What the reader sees | What the team decides |
| --- | --- | --- |
| The main font is not on the device,<sup>5</sup> and the code has no `@font-face` for it, a CSS rule that tells the browser where to find a font file<sup>6</sup> | The text in the next font in the list that the browser can use | Which fonts come next, and in what order |
| The main font has no shape for a character,<sup>7</sup> such as one from another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used for writing. That is a gap in its [font coverage](font-coverage.md) | Those characters in another font, and the rest in the main font | Which font to use for each script the product supports. [Languages](../../language-terms/linguistics/language.md) that share characters, such as Chinese and Japanese, can need different fonts<sup>8</sup> |
| The main font is still being downloaded | This depends on the CSS setting `font-display`. For example, with `block`, there is no text for a short time, and then a fallback if the main font is still not there. With `swap`, there is a fallback almost at once. In both, the main font replaces the fallback once it has loaded. With `optional`, the fallback stays unless the main font is there almost at once. If nobody sets it, the browser decides<sup>9</sup> | Which setting to use, which depends partly on how important the main font is to the page<sup>10</sup> |
| The main font did not load, for example because its site is down<sup>11</sup> | The text in a fallback | How close the fallback should look to the main font, because it is all this reader sees |

A design tool, such as Figma, can use a fallback too. When a font lacks a character, Figma shows that character in a font from [Noto](noto-fonts.md), a free collection for many scripts.<sup>12</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), a fallback font is part of [typography](../../terms/typography.md), and is related to the [languages](../../language-terms/linguistics/language.md) you support, to [line height](../../design-terms/typography/line-height.md) and to the list of fonts in your [CSS](../css.md). It matters because it is the font that some readers see instead of your main font. Their text can then look out of place, or no longer fit its button.

Say your product adds a language that your main font has no shapes for. Its labels are shown in a fallback. They can look bigger or smaller, even at the same font size.<sup>13</sup> Fonts for different scripts can also need different room above and below the [baseline](../../design-terms/typography/baseline.md), the invisible line that text is lined up on.<sup>14</sup> Each font stores that room as its [ascent and descent](ascent-and-descent.md).

Line height is the space that one line takes up. When it is left to the font (`normal` in CSS), the line can get taller, and the button with it.<sup>15</sup> When it is a set number, the [marks](../../language-terms/writing-systems-and-scripts/mark.md) above or below a symbol, such as [accents](../../language-terms/writing-systems-and-scripts/diacritic.md), can reach past the line, and a box that hides what goes past its edge cuts them off.

The page can also move when the main font replaces the fallback. Fonts with similar proportions make that movement smaller.<sup>16</sup>

In Figma, a [text style](../../design-terms/design-systems/text-style.md) saves the [font family](typeface.md), and Figma's help page lists no fallback fonts among the things a text style saves.<sup>17</sup> So the person or AI agent who writes the code has to find the list in the code or in the [design tokens](../../design-terms/design-token.md), named design decisions that tools and code share, or ask the team. The design file can also show a different fallback from the product's. So check the product too.

### Example

You may be looking at a fallback right now. The Amharic word ሰላም ("selam", "peace") is written in [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md). Unless the font this page uses for English also covers Ethiopic, the shapes of those three characters, called [glyphs](glyph.md), come from another font. They may look heavier, larger or higher than the words around them. If you see three empty boxes, the browser found no font to use.

The browser chooses a font for each character.<sup>18</sup> A mark can be a separate character, called a [combining mark](../text-in-software/combining-mark.md), stored after the one it belongs to. They are kept together when one font in the list has both.<sup>19</sup> So when the main font has no shape for the mark, its symbol can change font too. These steps describe websites, and the browser stops at the first one that succeeds.

| Step | What the browser tries | Who chose the result |
| --- | --- | --- |
| 1 | Each font in your list, in order. The browser moves on when a font is not available or has no glyph for the character<sup>20</sup> | You, but a generic name chooses only the kind of font |
| 2 | A font on the device that has a glyph for the character.<sup>21</sup> A browser may leave out fonts that the person installed<sup>22</sup> | The browser and the device. The result can differ between browsers<sup>23</sup> |
| 3 | The browser finds no font that it can use, so it shows a placeholder,<sup>24</sup> usually an empty box, nicknamed [tofu](tofu.md) | Nobody |

One word can be shown in two or three fonts. Software then [shapes](../text-shaping-and-layout/text-shaping.md) each part by itself, picking and placing its glyphs separately. So symbols that should connect may stand apart.<sup>25</sup>

### Common mistake

Judging the fallback on your own screen. Somebody who designs or builds the product often has fonts that a customer's phone does not. If the main font is one of those fonts, they may never see the fallback. Text that looks fine to them may be in another font, or in boxes, on the next device.

### In practice

* **Name a font for every script you support,** such as `font-family: "Noto Sans", "Noto Sans Ethiopic", sans-serif`. Then the device does not have to choose for those scripts, as long as the fonts load and have the characters. The browser downloads a font when a developer has written an `@font-face` rule for it and the page uses it.<sup>26</sup> A design token can hold one font name or the whole list.<sup>27</sup>
* **Give Japanese, Korean, Simplified Chinese and Traditional Chinese a list each.** They can share characters that are stored in the same way, but readers of each expect small differences in the shapes.<sup>28</sup> The browser takes the first font in the list that has the character. So in one shared list with a Chinese font first, Japanese text can get Chinese shapes. A developer can write a list for one language in CSS, such as `:lang(ja)` for Japanese.<sup>29</sup> The list works when the text is marked with its [language tag](../internationalization-and-localization/language-tag.md), a short code for its language. [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) explains more.
* **End the list with a generic name.** The browser then has a font to try when the others are not available.<sup>30</sup> Which font that is can change with the character, the language of the text and the person's own settings.<sup>31</sup> So still choose a font for each script.
* **Choose fallbacks that sit well beside the main font.** Compare [weight](font-weight.md), apparent size and the room above and below the baseline, in text that mixes your scripts. If the two fonts do not match, adjust or replace the fallback before you change the main font. `size-adjust` can resize a font that has an `@font-face` rule,<sup>32</sup> but not one that the device picks. For scripts with lowercase letters, `font-size-adjust` can even out the apparent size too,<sup>33</sup> as [x-height](../../design-terms/typography/x-height.md) explains.
* **Check that the fallback is correct, not only present.** A font can have a glyph for every character of a script and still lack the instructions for connecting or stacking them. So show real words in the fallback to somebody who reads the language. [Font coverage](font-coverage.md) explains the test.

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Font stack: the ordered list of fonts, with the main one first, as in [MDN's guide to styling text](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals). Every font after the first one is a fallback
* Font fallback: what software does when it moves on to another font, as in the [CSS specification for fonts](https://www.w3.org/TR/css-fonts-3/)

### Related terms and mentions

<details>

<summary>To choose the fallback yourself: what goes in the list? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean. They share characters whose shapes differ by language, so make a list for each language
* [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md): if none of the fonts in your list covers it, each device looks for a font of its own, or shows empty boxes
* [Font coverage](font-coverage.md): the characters a font has shapes for. A fallback steps in where the coverage of your main font stops
* [Language](../../language-terms/linguistics/language.md): two languages that share characters can need different fonts, such as Chinese and Japanese. So choose by language, and not only by script
* [Noto fonts](noto-fonts.md): a free collection of fonts for many scripts. Add the families for the scripts you support, after your main font
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Put a font in the list for each script you support
* [SIL fonts](sil.md): free fonts from SIL Global. One of them may be the better fallback when readers use forms of a symbol that other fonts do not have
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Check that the fallback has a shape for every symbol and mark that your language uses

</details>

<details>

<summary>To get the list into the product: where is it kept? (5)</summary>

* [CSS](../css.md): the code that styles web pages. A developer lists the fonts there in order, so hand over the order as well as the names
* [Design system](../../design-terms/design-system.md): can name a list of fonts instead of one font, so that each product does not have to choose its own fallbacks
* [Design token](../../design-terms/design-token.md): a named design decision that tools and code share. It can hold one font name or the whole list, so check which, or the fallbacks can be left out of the code
* [Language tag](../internationalization-and-localization/language-tag.md): a short code that says which language a text is in. Without it, a list that is only for Japanese is not used
* [Typography](../../terms/typography.md): the work of deciding how text looks. That work covers the fallbacks too, because for some readers they are the font on the page

</details>

<details>

<summary>To find out why one word looks different: did a fallback step in? (8)</summary>

* [Character](../text-in-software/character.md): software chooses a font for each character, so one word can be shown in two fonts
* [Combining mark](../text-in-software/combining-mark.md): a mark stored as a character of its own. When the main font does not have it, the symbol it belongs to can change font too
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark added to a symbol, such as an accent. When the main font has no shape for it, look for a symbol in another font in the middle of a word
* [Font subsetting](font-subsetting.md): making a smaller copy of a font file. A character whose glyph was left out of the copy is shown in a fallback, although the full font has the glyph
* [Glyph](glyph.md): the shape a font holds for a character. When the main font has none for a character, software looks in the next font
* [OpenType features](opentype-features.md): named instructions in a font file. The fallback may not have the feature you switched on, such as digits that line up, and nothing warns you
* [Text shaping](../text-shaping-and-layout/text-shaping.md): the step in which software picks shapes from the font and places them. A change of font inside a word splits this step, so symbols that should connect can come apart
* [Tofu](tofu.md): the empty box people see when software finds no font with a shape for the character. A box in place of an icon usually means that the icon font did not load

</details>

<details>

<summary>To match the fallback with the main font: what do you compare? (5)</summary>

* [Faux bold](faux-bold.md): bold that software imitates. The fallback may have no bold, so the same style can be real bold in one script and imitated in another
* [Font weight](font-weight.md): how thick the strokes are. The fallback can look heavier or lighter than the main font, so compare them in one line
* [Kerning](../../design-terms/typography/kerning.md): adjusting the space between two glyphs. The kerning in a font works only between its own glyphs, so in a browser a glyph from the fallback has none with the glyphs beside it
* [Typeface](typeface.md): the design that a font carries. Compare the design of the fallback with the design of your main font, in one line of mixed text
* [x-height](../../design-terms/typography/x-height.md): the height of the short lowercase letters. If it is different in the fallback, that text looks like another size

</details>

<details>

<summary>To keep the layout steady: what can change when a fallback steps in? (5)</summary>

* [Ascent and descent](ascent-and-descent.md): how much room to leave above and below the baseline. The fallback has numbers of its own, so the text can jump
* [Baseline](../../design-terms/typography/baseline.md): the invisible line that text is lined up on. When the main font did not load, the fallback decides how high this line is, so a word can move up or down beside an icon
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. When it is left to the font (`normal` in CSS), lines can sit further apart where part of the text is in a fallback
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a symbol that attaches to another symbol. In a fallback, with a set line height, marks can reach past the line, so test words with marks above and below
* [Text style](../../design-terms/design-systems/text-style.md): text properties saved under one name, such as the font family and the line height. Text in a fallback gets that same line height, so test the style with both fonts

</details>

<details>

<summary>Backlinks: 50 pages that link to Fallback font</summary>

**Font terms (11):** [Ascent and descent](ascent-and-descent.md) · [Faux bold](faux-bold.md) · [Font](font.md) · [Font coverage](font-coverage.md) · [Font subsetting](font-subsetting.md) · [Font weight](font-weight.md) · [Glyph](glyph.md) · [Noto fonts](noto-fonts.md) · [OpenType features](opentype-features.md) · [SIL fonts](sil.md) · [Tofu](tofu.md)

**Writing systems & script terms (25):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Bengali-Assamese script](../../language-terms/writing-systems-and-scripts/bengali-assamese.md) · [Brahmic scripts](../../language-terms/writing-systems-and-scripts/brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](../../language-terms/writing-systems-and-scripts/canadian-aboriginal-syllabics.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Ethiopic script](../../language-terms/writing-systems-and-scripts/ethiopic-script.md) · [Georgian script (Mkhedruli)](../../language-terms/writing-systems-and-scripts/georgian-script.md) · [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md) · [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md) · [Hangul script](../../language-terms/writing-systems-and-scripts/hangul.md) · [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md) · [Hiragana script](../../language-terms/writing-systems-and-scripts/hiragana.md) · [Katakana script](../../language-terms/writing-systems-and-scripts/katakana.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Syloti Nagri script](../../language-terms/writing-systems-and-scripts/syloti-nagri.md) · [Tamil script](../../language-terms/writing-systems-and-scripts/tamil-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (5):** [Autonym](../../language-terms/linguistics/autonym.md) · [Endangered language](../../language-terms/linguistics/endangered-language.md) · [Glottolog](../../language-terms/linguistics/glottolog.md) · [ISO 639](../../language-terms/linguistics/iso-639.md) · [Language](../../language-terms/linguistics/language.md)

**Typography (4):** [Kerning](../../design-terms/typography/kerning.md) · [Line height](../../design-terms/typography/line-height.md) · [Script (typeface)](../../design-terms/typography/script-typeface.md) · [x-height](../../design-terms/typography/x-height.md)

**Design systems (1):** [Text style](../../design-terms/design-systems/text-style.md)

**Programming Terms (1):** [CSS](../css.md)

**Internationalization & localization terms (1):** [Case mapping](../internationalization-and-localization/case-mapping.md)

**Text shaping & layout terms (1):** [Text shaping](../text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Combining mark](../text-in-software/combining-mark.md)

</details>

### Further learning

* Code & specs: [font-family (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
* Foundations: [CSS Fonts Module Level 3 (W3C)](https://www.w3.org/TR/css-fonts-3/)

## Cited sources

1. "A user agent iterates through the list of family names until it matches an available font that contains a glyph for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
2. "A font provides a resource containing the visual representation of characters" "At the simplest level it contains information that maps character codes to shapes (called glyphs) that represent these characters" - CSS Fonts Module Level 3, W3C Recommendation, section 1 [https://www.w3.org/TR/css-fonts-3/#introduction](https://www.w3.org/TR/css-fonts-3/#introduction)
3. "have stroke endings that are plain" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1.1 [https://www.w3.org/TR/css-fonts-3/#generic-font-families](https://www.w3.org/TR/css-fonts-3/#generic-font-families)
4. "a user agent may use a system font fallback procedure to locate an appropriate font that does" "If there are no more font families to be evaluated and no matching face has been found, then the user agent performs a system font fallback procedure to find the best match for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, sections 2 and 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
5. "The browser will select the first font in the list that is installed or that can be downloaded using a @font-face at-rule" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
6. "The @font-face rule allows for linking to fonts that are automatically fetched and activated when needed" - CSS Fonts Module Level 3, W3C Recommendation, section 4.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
7. "font selection is done one character at a time, so that if an available font does not have a glyph for a needed character, the latter fonts are tried" - font-family, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-family)
8. "some Chinese and Japanese characters are unified to have the same Unicode code point, although the abstract glyphs are not the same in the two languages" - CSS Fonts Module Level 3, W3C Recommendation, section 5.6 [https://www.w3.org/TR/css-fonts-3/#font-matching-examples](https://www.w3.org/TR/css-fonts-3/#font-matching-examples)
9. "Gives the font face a short block period (3s is recommended in most cases) and an infinite swap period" "the browser draws the text immediately with a fallback if the font face isn't loaded, but swaps the font face in as soon as it loads" "once the text has been painted to the screen with a fallback font instead, it must not be rendered with the optional font for the rest of the page's lifetime" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, section 4.9 [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/)
10. "it's difficult to recommend an approach as it depends on individual preferences, how important the web font is to the page and brand, and how jarring a late-arriving font can be when swapped in" - Best practices for fonts, web.dev [https://web.dev/articles/font-best-practices](https://web.dev/articles/font-best-practices)
11. "If for some reason the site serving the font is unavailable, the default serif font will be used", about a list that ends with `serif` - CSS Fonts Module Level 3, W3C Recommendation, section 4.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
12. "If a font doesn't support a character you input, Figma will render that specific character in a Noto font" - Add text in Chinese, Japanese, and Korean, Figma Learn [https://help.figma.com/hc/en-us/articles/360040449673](https://help.figma.com/hc/en-us/articles/360040449673)
13. "For any given font size, the apparent size and legibility of text varies across fonts" - CSS Fonts Module Level 3, W3C Recommendation, section 3.6 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
14. "different scripts prefer different line metrics. Noto tries to provide suitable line metrics for each script rather than forcing all scripts to fit one" - Noto fonts FAQ (the Noto project, archived repository) [https://github.com/notofonts/noto-fonts/blob/main/FAQ.md](https://github.com/notofonts/noto-fonts/blob/main/FAQ.md)
15. "Metrics from fonts other than the first available font only impact the layout bounds of an inline box with line-height: normal" - CSS Inline Layout Module Level 3, W3C [https://www.w3.org/TR/css-inline-3/](https://www.w3.org/TR/css-inline-3/)
16. "Authors are advised to use fallback fonts in their font lists that closely match the metrics of the downloadable fonts to avoid large page reflows where possible" - CSS Fonts Module Level 3, W3C Recommendation, section 4.8 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
17. "Use the table below to see which properties are included in text styles", where the row for the font is "Font family, weight, and size" - Create and apply text styles, Figma Learn [https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles](https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles)
18. "For each character in the run a font family is chosen and a particular font face is selected containing a glyph for that character" - CSS Fonts Module Level 3, W3C Recommendation, section 5 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
19. "If all characters in the sequence b + c1 + c2 … are completely supported by the font, select this font for the sequence", where b is a base character and c1 and c2 are combining characters - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, section 5.3 [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#cluster-matching](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#cluster-matching)
20. "If no matching face exists or the matched face does not contain a glyph for the character to be rendered, the next family name is selected and the previous three steps repeated" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
21. "If there are no more font families to be evaluated and no matching face has been found, then the user agent performs a system font fallback procedure to find the best match for the character to be rendered" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
22. "UAs may alternatively choose to not initially expose any user-installed fonts to aid privacy on the web" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026 [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/)
23. "The result of this procedure may vary across user agents" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
24. "If a particular character cannot be displayed using any font, the user agent should indicate by some means that a character is not being displayed" - CSS Fonts Module Level 3, W3C Recommendation, section 5.2 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
25. "if you change the font, font size, script, language, or direction within your string, then you will need to shape each run independently and output them independently" - What HarfBuzz doesn't do, HarfBuzz Manual [https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html](https://harfbuzz.github.io/what-harfbuzz-doesnt-do.html)
26. "user agents must only download those fonts that are referred to within the style rules applicable to a given page" - CSS Fonts Module Level 3, W3C Recommendation, section 4.8 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
27. "Represents a font name or an array of font names (ordered from most to least preferred)" - Design Tokens Format Module 2025.10, Design Tokens Community Group [https://www.designtokens.org/tr/2025.10/format/](https://www.designtokens.org/tr/2025.10/format/)
28. "text in Simplified Chinese, Traditional Chinese, Japanese, and Korean languages may share the same code point for an ideographic character, but speakers of these languages expect the glyphs used to vary in small details from language to language" - Why use the language attribute?, W3C Internationalization [https://www.w3.org/International/questions/qa-lang-why](https://www.w3.org/International/questions/qa-lang-why)
29. "the CSS selector syntax may be used to create language-sensitive typography", with an example that uses `*:lang(ja)` - CSS Fonts Module Level 3, W3C Recommendation, section 5.6 [https://www.w3.org/TR/css-fonts-3/#font-matching-examples](https://www.w3.org/TR/css-fonts-3/#font-matching-examples)
30. "Authors are encouraged to append a generic font family as a last alternative for improved robustness" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
31. "the generics may be composite faces (with different typefaces based on such things as the Unicode range of the character, the language of the containing element, user preferences and system settings, among others)" - CSS Fonts Module Level 3, W3C Recommendation, section 3.1.1 [https://www.w3.org/TR/css-fonts-3/](https://www.w3.org/TR/css-fonts-3/)
32. "The size-adjust descriptor defines a multiplier for glyph outlines and metrics associated with this font, to allow the author to harmonize the designs of various fonts when rendered at the same font-size" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026, section 4.4 [https://www.w3.org/TR/css-fonts-5/](https://www.w3.org/TR/css-fonts-5/)
33. "The font-size-adjust property provides a way to preserve the readability and apparent size of text when font fallback occurs" - CSS Fonts Module Level 5, W3C Working Draft, 17 December 2026, section 3.4 [https://www.w3.org/TR/css-fonts-5/](https://www.w3.org/TR/css-fonts-5/)
