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
related: [leading, vertical-trim, measure, typography]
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

In [typography](../../terms/typography.md), line height is the property in CSS and design tools that sets how much space each line of text takes up, including the text itself.<sup>1</sup> A property is one setting of a piece of text, like its size or its colour, and CSS is the code that styles web pages.

Designers use line height to set how far apart the lines of a paragraph sit,<sup>2</sup> a distance that typographers call [leading](leading.md). The space is vertical when lines run across the page. In [vertical text](../../terms/vertical-text.md), where the lines are columns, the same property sets how wide each column's share of the page is.<sup>3</sup>

### Why it matters in design systems

Type two lines of text in any design tool and they land a set distance apart. Every line of text sits in an invisible slot, and line height is the size of that slot. Software reads two measurements from the [font](../../programming-terms/fonts/font.md): the [ascent and the descent](../../programming-terms/fonts/ascent-and-descent.md). They say how much room to leave above and below the [baseline](baseline.md), the invisible line that the letters are lined up on. They belong to the whole font, so they are not the same as the [ascender](ascender.md) or the [descender](descender.md) of any one symbol. Software takes that room away from the line height, then puts half of what is left above the letters and half below.<sup>4</sup> So the number you type is never only the gap between lines. It is the letters plus the space around them. When the number is smaller than the letters, what is left is a negative amount, and the lines are pulled closer together than the letters are tall.<sup>5</sup>

What has to fit in the slot depends on the [script](../../language-terms/writing-systems-and-scripts/script.md) and the [language](../../language-terms/linguistics/language.md), and this is where a value chosen for English stops working. A [mark](../../language-terms/writing-systems-and-scripts/mark.md) is a smaller [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) added to a letter, such as an [accent](../../language-terms/writing-systems-and-scripts/diacritic.md). Stacked marks take up more vertical space on a letter. That extra height needs room between lines, which is what line height controls. Vietnamese is written in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and one Vietnamese vowel can carry two marks at once,<sup>6</sup> as in Tiếng Việt ("Vietnamese"). That can mean a larger value for the line height when working with the Vietnamese language compared to French. Capital letters with marks are a known tight spot.<sup>7</sup>

Other scripts need room in other places. [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) places vowel marks and [tone marks](../../language-terms/writing-systems-and-scripts/tone-mark.md), which show the pitch of the voice, above its letters, one above the other, and can add marks below the line too.<sup>8</sup> In the [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md), letters tend to travel further above and below the baseline than Latin letters do, and the line height has to allow for that.<sup>9</sup>

Usually you have to change the line height as well as the [letter spacing](letter-spacing.md), especially if you are working from English in the Latin script into something like Mongolian, because the two scripts do not take up space in the same way. The traditional [Mongolian script](../../language-terms/writing-systems-and-scripts/mongolian-script.md) is written in columns from top to bottom,<sup>10</sup> so there the line height is the width of a column.

A [design system](../design-system.md) that supports more than one script needs a line height for each one, and sometimes for each language, checked against real text.

### Example

In CSS, `line-height: 1.5` on 16px text gives a line height of 24px, because a plain number is multiplied by the font size.<sup>11</sup> In CSS, that value is the least height a line can have. Something taller in the line, such as a large image, makes that line taller.<sup>12</sup> In Figma, a line height can be a fixed number of pixels or a percentage of the font size,<sup>13</sup> so 150% on 16px text gives the same 24px.

Both tools also have a setting that leaves the choice to the font. In Figma it is called Auto, and it is the default. It uses the font's own default line height, which varies between [typefaces](../../programming-terms/fonts/typeface.md).<sup>14</sup> In CSS it is called `normal`, and it works the line height out from measurements stored in the font.<sup>15</sup> Two fonts at the same size can therefore produce lines that sit different distances apart.

### Also called

Figma: Line height · CSS: `line-height`. Also line spacing.<sup>16</sup> Leading is the typographer's word for the distance that line height sets.

### Common mistake

Saving a fixed line height in a text [style](../design-systems/style.md), and then changing the font. A fixed line height is a number that doesn't respond to the changes in the font. A percentage follows the font size, but not a change of typeface. Only Auto follows the font. Swap in a typeface for another script and the slot stays the size that suited the old one. The new letters and their marks may need more room than that, and stacked marks can then touch or overlap the line above or below.

CSS has its own version of this. A line height written as a length, such as `24px`, or as a percentage, is handed down to the text inside an element as one fixed length, even where the text inside is larger. A plain number is handed down as a number and multiplied again by each font size.<sup>17</sup>

### In practice

* **Store a ratio in the token.** A [design token](../design-token.md) is a named design decision that tools and code share. A plain number such as `1.5`, or a percentage in Figma, keeps its proportion when the font size changes. In CSS, a number with no unit is the preferred way to set line height in most cases.<sup>18</sup>
* **Know what [accessibility](../design-systems/accessibility.md) requires and what is advice.** The Web Content Accessibility Guidelines (WCAG) 2.2 are the W3C standard for accessible web content, and their Success Criterion 1.4.12 Text Spacing, Level AA, is a requirement. Nothing may be lost when a reader sets the line height to at least 1.5 times the font size, together with three other spacing values.<sup>19</sup> It is about your layout surviving the reader's change, and it does not require your own text to use 1.5.<sup>20</sup> The advice to use at least 1.5 for main paragraph text comes from MDN, a reference site for web developers, and it is advice.<sup>21</sup> In both cases, do not give text containers a fixed height.
* **Set it per script, and trim separately.** Give each script you support its own line height, and test it with real sentences that include capital letters with marks. Line height also adds space above the first line and below the last line of a text box. [Vertical trim](vertical-trim.md) removes that space without bringing the lines closer together.<sup>22</sup>

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Ascender](ascender.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Baseline](baseline.md) · [Composite token](../design-tokens/composite-token.md) · [Density](../design-tokens/density.md) · [Descender](descender.md) · [Design element](../design-systems/design-element.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](measure.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Phoneme](../../language-terms/linguistics/phoneme.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Style](../design-systems/style.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [System](../systems-thinking/system.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text style](../design-systems/text-style.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Token type](../design-tokens/token-type.md) · [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Typography](./)

### Further reading

* Code & specs: [line-height (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding Success Criterion 1.4.12: Text Spacing (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

### Sources

1. "The line-height CSS property sets the height of a line box in horizontal writing modes" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
2. "Line height allows you to control the vertical distance between lines of text in a paragraph" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
3. "In vertical writing modes, it sets the width of a line box" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
4. "Half the leading (its half-leading) is added above A of the first available font, and the other half below D of the first available font" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "Note: L may be negative" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
6. For the Vietnamese letter Ẩ, "Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>", which is one base letter followed by two marks - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
7. "Accented capitals pose a challenge for leading because of the limit of space" - Design Challenges, Vietnamese Typography [https://vietnamesetypography.com/design-challenges/](https://vietnamesetypography.com/design-challenges/)
8. "Thai places vowel and tone marks above base characters, one above the other, and can also add combining characters below the line" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
9. "the ascenders and descenders of Arabic letters tend to travel further from the baseline that is usual in Latin script text. Allowances for this need to be made for line height settings on a page" - Arabic, Modern Standard orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
10. "Mongolian script is written vertically, top to bottom, in columns that flow left to right" - Mongolian Traditional script orthography notes, r12a [https://r12a.github.io/scripts/mong/mn.html](https://r12a.github.io/scripts/mong/mn.html)
11. "The preferred line height is this number multiplied by the element's computed font-size" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
12. "'line-height' specifies the minimal height of line boxes within the element" - Visual formatting model details, CSS 2, W3C [https://www.w3.org/TR/CSS2/visudet.html](https://www.w3.org/TR/CSS2/visudet.html)
13. "Figma allows you to set a fixed line height in pixels (px) or a line height that's a percentage of the font size (%)" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
14. "By default, line height is set to Auto. This is calculated using the font's default line height, which varies between typefaces" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
15. "Determine the preferred line height automatically based on font metrics" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
16. "Line height (line spacing) to at least 1.5 times the font size" - Success Criterion 1.4.12 Text Spacing (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
17. "the first one inherits as a number, which will lead to different line heights if descendants have different font sizes; the last two as inherit as absolute lengths, which will not be influenced by the font size on descendants" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
18. "In most cases, this is the preferred way to set line-height and avoid unexpected results due to inheritance" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
19. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size" - Success Criterion 1.4.12 Text Spacing (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
20. "Content is not required to use these text spacing values. The requirement is to ensure that when a user overrides the authored text spacing, content or functionality is not lost" - Note 1 to Success Criterion 1.4.12 Text Spacing (Level AA), Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
21. "Use a minimum value of 1.5 for line-height for main paragraph content" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
22. "specifies whether to trim half-leading at the start/end of the box's content to better match its content edge to its text content" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
