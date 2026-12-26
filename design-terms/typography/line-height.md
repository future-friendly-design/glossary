---
term: Line height
slug: line-height
aliases: [line spacing]
tags: [typography]
level: foundational
depth: deep
summary: In typography, line height is the property in CSS and design tools that sets how much space each line of text takes up, including the text itself.
tool_names:
  figma: Line height
  css: line-height
related: [leading, vertical-trim, measure, typography, ascent-and-descent, design-token]
status: voice-passed
version_added: 0.1
updated: 2026-12-26
contributors: [sam-gordashko]
further_reading:
  - title: "line-height (MDN)"
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/line-height
    type: code
  - title: "Explore text properties (Figma Help)"
    url: https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: "Understanding Success Criterion 1.4.12: Text Spacing (WCAG 2.2)"
    url: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html
    type: authority
child_of: typography
contrasts_with:
  - leading
license: CC-BY-4.0
---

# Line height

## Definition

In [typography](../../terms/typography.md), line height is the property in CSS and design tools that sets how much space each line of text takes up, including the text itself.<sup>1</sup> CSS is the code that styles web pages, and a property is one thing you can set in it, like the size or the colour of text.

For example, a line height of `1.5` on 16px text gives each line 24px, because the number is multiplied by the font size.<sup>2</sup> Raise it to `2` and each line gets 32px, so the lines sit further apart while the letters stay the same size.

Designers use line height to set how far apart the lines of a paragraph sit,<sup>3</sup> a distance that typographers call [leading](leading.md). In [vertical text](../../terms/vertical-text.md), where the lines are columns, as in the traditional [Mongolian script](../../language-terms/writing-systems-and-scripts/mongolian-script.md), the CSS property sets the width that each column gets.<sup>4</sup>

### Why it matters in design systems

The relationships between line height and a [design system](../design-system.md) are strongest when a product supports more than one [script](../../language-terms/writing-systems-and-scripts/script.md), when the [typeface](../../programming-terms/fonts/typeface.md) changes, and when text sits inside a box, such as a button. For example:

* **Text that is cut off.** When a line is not tall enough, the letters and their marks reach past its top and bottom edges. A web browser still draws them, so they can run into the line above or below.<sup>5</sup> If a box is set to hide whatever goes past its edge, they are cut off.<sup>6</sup> In our test in Chrome, a one-line text field cut them off even without that setting. So check two things: the line height and the box. If text is cut off in one app and not in another, the font may be the cause, and [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) explains why.
* **Support for more than one script or language.** A [mark](../../language-terms/writing-systems-and-scripts/mark.md) is a smaller [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) added to a letter, such as an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md). Stacked marks take up more vertical space on a letter. That extra height needs room between lines, which is what line height controls.
  * [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) places vowel marks and [tone marks](../../language-terms/writing-systems-and-scripts/tone-mark.md) one above the other, and can add marks below the line too.<sup>7</sup>
  * In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), the letters tend to reach further up and down than letters in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) do. When marks are added, the line height needs to be significantly larger than for the Latin script.<sup>8</sup>
  * Vietnamese and French are both written in the Latin script. One Vietnamese vowel can carry two marks at once,<sup>9</sup> as in Tiếng Việt ("Vietnamese"), so Vietnamese can need a larger line height than French.
* **Spacing inside components.** A web browser shares the extra space in a line evenly. If the [font](../../programming-terms/fonts/font.md) asks for 20px and the line height is 24px, 2px goes above the font's 20px and 2px goes below.<sup>10</sup> So a larger line height also makes a button or a table row taller, unless its height is fixed or it already has enough room.
* **Design tokens and themes.** Save the line height as a [design token](../design-token.md), a named design decision that tools and code share. Then a [theme](../theme.md) can change it for each script or [language](../../language-terms/linguistics/language.md).

### How teams do it

These two published design systems set body text in many languages. They do not agree, and their fonts are different too, so use the numbers as a starting point. If you are not sure, start with the larger one, because lines that are a little loose are safer than text that is cut off. Then test with your own font and real text.

| Group in Material 3, from shortest to tallest text | Line height in Material 3, for text at size 16 | Line height on BBC World Service sites, on screens 600px and wider |
| --- | --- | --- |
| Small: Cyrillic, Greek, Hebrew, and languages in the Latin script except Vietnamese<sup>11</sup> | 24 (`1.5`)<sup>12</sup> | Latin script, such as English: 22px on 16px text (`1.38`)<sup>13</sup> |
| Medium: Arabic, Chinese, Hindi, Japanese, Thai, Vietnamese and most other languages<sup>14</sup> | 27 (`1.69`)<sup>15</sup> | Arabic: 26px on 16px (`1.63`)<sup>16</sup><br>Hindi: 30px on 18px (`1.67`)<sup>17</sup><br>Thai: 28px on 16px (`1.75`)<sup>18</sup><br>Vietnamese: 22px on 16px (`1.38`)<sup>19</sup> |
| Large: Burmese and Telugu<sup>20</sup> | 31 (`1.94`)<sup>21</sup> | Burmese: 32px on 18px (`1.78`)<sup>22</sup><br>Telugu: 30px on 18px (`1.67`)<sup>23</sup> |
| Extra large: Nastaliq, a style of the Arabic script<sup>24</sup> | 41 (`2.56`)<sup>25</sup> | No separate value |

The number in brackets is the line height divided by the font size, rounded to two decimals. For other small text, multiply that number by the size and round up to a whole pixel. For example, an Arabic button label at 14px could start at 14 × `1.69`, which is 23.66, so 24px. Large headings usually need a smaller number. [Material 3](https://m3.material.io/styles/typography/type-scale-tokens) is Google's design system. The [code of the BBC World Service sites](https://github.com/bbc/simorgh) is public. Narrower screens have their own values there. On most phones, Thai is 24px on 16px (`1.5`).<sup>26</sup>

Look at Vietnamese. The BBC gives its paragraphs the same line height as English, and gives its large headings more: 58px on 44px text, where English gets 48px.<sup>27</sup>

### Example

A product in English adds Thai. Here is one decision, the line height of a 16px paragraph, followed from the token to the web page. The names and values are made up.

| Where the value lives | English | Thai | Unit |
| --- | --- | --- | --- |
| Design token, `line-height.body` | `1.5` | `1.75` | None. The number is multiplied by the font size.<sup>28</sup> |
| Figma, typed into a [text style](../design-systems/text-style.md) | `150%` | `175%` | A percentage of the font size<sup>29</sup> |
| Figma, saved in a [variable](../figma-variable.md) with one [mode](../design-systems/mode.md), a set of values you can switch to, for each language | `24` | `28` | Pixels |
| CSS | `1.5` | `1.75` | None |

**In Figma, choose between a percentage and a variable.** A text style can hold either one.

* **A percentage** follows the font size. It cannot switch with a mode, so you need a separate text style for each script.
* **A number variable,** also inside a text style, can switch between English and Thai with a mode. It holds a plain number, such as `24`,<sup>30</sup> and not a percentage. Figma's help page says that number variables work on line height,<sup>31</sup> and does not say which unit they use. In our own test in October 2026, Figma read the number as pixels, so `1.5` became 1.5 pixels. Save `28`, not `1.75`, and work out a new number for each font size.

**In CSS, the value can switch by itself.** The page has to say which language each part is in, with `lang="th"` in the HTML. Then `:lang(th)` finds the Thai text:<sup>32</sup>

```css
:root, :lang(en) { --line-height-body: 1.5; }
:lang(th) { --line-height-body: 1.75; }

p { font-size: 1rem; line-height: var(--line-height-body); }
```

The first line saves the value for English and for any other language, unless that text sits inside a Thai part. The second changes it for Thai, and the last one uses it. At the usual browser text size, `1rem` is 16px, so a line in an English paragraph is 24px tall and a line in a Thai paragraph is 28px. A few Thai words inside an English paragraph keep the English line height.

To add Vietnamese, give it a line of its own with `:lang(vi)`, and a mode or a text style in Figma. Start its paragraphs at `1.69`, the larger value in the table above. The BBC uses `1.38`, so a smaller value may work if your test shows that no marks touch or are cut off.

### Do and don't

| Do | Don't |
| --- | --- |
| Give each script its own line height, and a language its own when its marks stack higher. Test it with real words that carry its tallest and lowest marks. Ẫ in Vietnamese and ที่นี่ in Thai show tall ones, and อยู่ in Thai shows a low one. | Use the value chosen for English everywhere. |
| Store the token as a number with no unit, such as `1.75`, so that it follows the font size. | Store a fixed length, such as `28px`, as the only value. |
| Give buttons, rows and fields a minimum height, and padding, which is space inside the box, so that they grow with the text. The [accessibility](../design-systems/accessibility.md) standard WCAG 2.2 requires that no content or function is lost when a reader raises the line height to 1.5 times the font size and also widens the space between paragraphs, letters and words (Level AA).<sup>33</sup> | Give a box that holds text a fixed height and hide what goes past it. |
| Check headings separately. Their lines are often set tighter, so marks can touch there first. | Fix the paragraphs and assume that the headings are fine. |
| Turn off [vertical trim](vertical-trim.md), which cuts the text box down to the letters, when marks can rise above the capital letters and the box hides what goes past it. | Trim to the capital letters in every language. |

What WCAG says in that row is a requirement. A minimum height and padding are one way to meet it, and the other rows are advice. Your own line height does not have to be 1.5. Your design has to keep working when a reader changes it to 1.5.<sup>34</sup> The advice to use at least 1.5 for paragraphs comes from MDN, a reference site for web developers.<sup>35</sup>

### Also called

Figma: Line height · CSS: `line-height`. Also line spacing.<sup>36</sup>

### Common mistake

Saving a fixed line height in a [text style](../design-systems/text-style.md), and then changing the font. A fixed line height is a number that doesn't respond to the changes in the font. A percentage follows the font size, but not a change of typeface. Only Auto, Figma's default, follows the font,<sup>37</sup> as `normal` does in CSS.<sup>38</sup> Swap in a typeface for another script and each line stays the height that suited the old one. The new letters and their marks may need more room than that, and stacked marks can then touch the line above or be cut off.

CSS has its own version of this. Set `24px` or `150%` on a whole section with 16px text, and everything inside it that has no line height of its own gets the same 24px, even a large heading. Set the plain number `1.5`, and it is worked out again for each font size.<sup>39</sup>

### Future friendly approach to line height

_Draft. This section is waiting for Sam Gordashko's yes, and is not published until she gives it._

**Get the text right first, then change the app to suit the text.** You can't just take a font style, change the font family and the font weight, and expect it to work 100% of the time. Usually you have to change the line height as well as the [letter spacing](letter-spacing.md), especially if you are working from English in the Latin script into something like the traditional Mongolian script, because the two scripts do not take up space in the same way.

When marks are cut off in a Figma design, try this on a copy:

* **Install the font first.** Without it, Figma cannot show the text properly.
* **Change the line height to Auto,** and set the height of the text layer to "Hug contents", so that it grows with the text. If the marks come back, the line height or the height of the box was the problem. Change one at a time to find out which.
* **Measure the smallest line your script needs.** We measured the Noto Sans fonts with the tallest and lowest shapes we could find. Everything stayed inside one line at about `1.26` for Latin, `1.32` for Vietnamese and `1.47` for Thai. Looped Thai, the traditional style with small loops on its letters, needed `1.85`. These are the smallest values that do not cut anything off, not comfortable ones for reading, and another font can need more.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Ascender](ascender.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Baseline](baseline.md) · [Composite token](../design-tokens/composite-token.md) · [Density](../design-tokens/density.md) · [Descender](descender.md) · [Design element](../design-systems/design-element.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](measure.md) · [Mode](../design-systems/mode.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Phoneme](../../language-terms/linguistics/phoneme.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Style](../design-systems/style.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [System](../systems-thinking/system.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text style](../design-systems/text-style.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Theme](../theme.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Token type](../design-tokens/token-type.md) · [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Typography](./)

### Further reading

* Code & specs: [line-height (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding Success Criterion 1.4.12: Text Spacing (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

### Sources

1. "The line-height CSS property sets the height of a line box in horizontal writing modes" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
2. "The preferred line height is this number multiplied by the element's computed font-size" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
3. "Line height allows you to control the vertical distance between lines of text in a paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
4. "In vertical writing modes, it sets the width of a line box" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
5. "Overflow content is not clipped and may be visible outside the element's padding box" - overflow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
6. "Overflow content is clipped at the element's padding box" - overflow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
7. "Thai places vowel and tone marks above base characters, one above the other, and can also add combining characters below the line" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
8. "With the addition of diacritics above and below the letters, the line height needs to be significantly higher than for Latin script text" - Arabic, Modern Standard orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
9. For the Vietnamese letter Ẩ, "Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>", which is one base letter followed by two marks - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
10. "Half the leading (its half-leading) is added above A of the first available font, and the other half below D of the first available font" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. "Small (base): Cyrillic, Greek, Hebrew, Latin-based languages (except Vietnamese)" - Typography, Material Design 3, "Language script categories" [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
12. The token `md.ref.typeface.body-large.line-height` is 24, with the language height set to small. The size, `md.sys.typescale.body-large.size`, is 16 - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
13. `fontSize: 16, lineHeight: 22`, the `bodyCopy` size on screens 600px and wider - latin.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latin.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latin.ts)
14. "Medium (~7% taller): Amharic, Arabic, Armenian, Bangla, Chinese, Gujarati, Hindi, Japanese, Kannada, Khmer, Korean, Lao, Malayalam, Odia, Punjabi, Sinhala, Tamil, Thai, Vietnamese, most other languages" - Typography, Material Design 3, "Language script categories" [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
15. The token `md.ref.typeface.body-large.line-height` is 27, with the language height set to medium - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
16. `fontSize: 16, lineHeight: 26`, the `bodyCopy` size on screens 600px and wider - arabic.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/arabic.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/arabic.ts)
17. `fontSize: 18, lineHeight: 30`, the `bodyCopy` size on screens 600px and wider - devanagari.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/devanagari.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/devanagari.ts)
18. `fontSize: 16, lineHeight: 28`, the `bodyCopy` size on screens 600px and wider - thai.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/thai.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/thai.ts)
19. `fontSize: 16, lineHeight: 22`, the `bodyCopy` size on screens 600px and wider - latinWithDiacritics.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latinWithDiacritics.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latinWithDiacritics.ts)
20. "Large (~30% taller): Burmese, Telugu" - Typography, Material Design 3, "Language script categories" [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
21. The token `md.ref.typeface.body-large.line-height` is 31, with the language height set to large - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
22. `fontSize: 18, lineHeight: 32`, the `bodyCopy` size on screens 600px and wider - burmese.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/burmese.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/burmese.ts)
23. `import devanagariScript from '../fontScripts/devanagari'`, so Telugu uses the Devanagari sizes, where `bodyCopy` is `fontSize: 18, lineHeight: 30` - telugu.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/themes/telugu.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/themes/telugu.ts)
24. "Extra large (~100% taller): Nastaliq" - Typography, Material Design 3, "Language script categories" [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
25. The token `md.ref.typeface.body-large.line-height` is 41, with the language height set to extra large - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
26. `fontSize: 16, lineHeight: 24`, the `bodyCopy` size on screens from 320px to 599px wide - thai.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/thai.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/thai.ts)
27. `fontSize: 44, lineHeight: 58`, the `canon` size on screens 600px and wider. In latin.ts the same size is `fontSize: 44, lineHeight: 48` - latinWithDiacritics.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latinWithDiacritics.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latinWithDiacritics.ts)
28. "The number SHOULD be interpreted as a multiplier of the fontSize" - Design Tokens Format Module 2025.10, Typography [https://www.designtokens.org/tr/2025.10/format/#typography](https://www.designtokens.org/tr/2025.10/format/#typography)
29. "Figma allows you to set a fixed line height in pixels (px) or a line height that's a percentage of the font size (%)" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
30. "Number variables use number values such as 24 or -8" - Overview of variables, collections, and modes, Figma Learn [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
31. "Number variables can be applied to" - Overview of variables, collections, and modes, Figma Learn, where the list includes "Line height" [https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes](https://help.figma.com/hc/en-us/articles/14506821864087-Overview-of-variables-collections-and-modes)
32. "The :lang() CSS pseudo-class matches elements based on the language they are determined to be in" - :lang(), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:lang](https://developer.mozilla.org/en-US/docs/Web/CSS/:lang)
33. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
34. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Note 1 to Success Criterion 1.4.12 Text Spacing (Level AA), WCAG 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
35. "Use a minimum value of 1.5 for line-height for main paragraph content" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
36. "Line height (line spacing) to at least 1.5 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
37. "This is calculated using the font's default line height, which varies between typefaces" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
38. "Determine the preferred line height automatically based on font metrics" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
39. "the first one inherits as a number, which will lead to different line heights if descendants have different font sizes; the last two as inherit as absolute lengths, which will not be influenced by the font size on descendants" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
