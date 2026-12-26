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

In [typography](../../terms/typography.md), line height is the property in CSS and design tools that sets how much space each line of text takes up, including the text itself.<sup>1</sup> CSS is the code that styles web pages.

For example, a line height of `1.5` on 16px text gives each line 24px, because the number is multiplied by the font size.<sup>2</sup> Raise it to `2` and each line gets 32px. The letters stay the same size, and the lines sit further apart. Typographers call that distance [leading](leading.md).

### Why it matters in design systems

Line height decides how much room text gets, and text is in almost every part of a product. In a [design system](../design-system.md), pay the most attention to it when the system supports multiple languages, when the typeface or the font changes, and when people have a lot to read.

| Connected to | What line height changes |
| --- | --- |
| [Readability](readability.md) | Lines that are too close together are hard to read. Lines that are too far apart stop looking like one paragraph.<sup>3</sup> |
| [Accessibility](../design-systems/accessibility.md) | Some people need more space between lines to read. The WCAG 2.2 standard requires that nothing is lost when a reader raises the line height to 1.5 times the font size, together with other text spacing (Level AA).<sup>4</sup> |
| Multiple [languages](../../language-terms/linguistics/language.md) | Two languages can need different values, even when both are written in Latin letters. Vietnamese can stack two [marks](../../language-terms/writing-systems-and-scripts/mark.md) on one letter,<sup>5</sup> so it can need taller lines than French. |
| [Scripts](../../language-terms/writing-systems-and-scripts/script.md) | A script here is the set of symbols a language is written with, such as [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md), [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md). It is not a [handwriting style of typeface](script-typeface.md) or a piece of code. Letters and marks in Arabic and Thai tend to reach further up and down than letters in Latin do.<sup>6</sup><sup>7</sup> |
| [Typeface](../../programming-terms/fonts/typeface.md) and [font](../../programming-terms/fonts/font.md) | Each font file stores [how much room it needs](../../programming-terms/fonts/ascent-and-descent.md) above and below its letters. Choose a new typeface, or swap one font file for another, and the old line height may no longer fit. |
| [Components](../component.md) | Line height sets how tall each line is inside a button, a form field or a table row, so the component may need to grow too. |
| [Design tokens](../design-token.md) and [themes](../theme.md) | Saved as a token, a named design decision that tools and code share, line height can change with the language, the screen size or the [density](../design-tokens/density.md), which is how tightly the interface is packed. |

### How teams do it

Two teams publish how they set body text in many languages. The numbers are the line height divided by the font size.

| Language | [Material 3](https://m3.material.io/styles/typography/type-scale-tokens), by Google | [BBC World Service](https://github.com/bbc/simorgh), on wide screens |
| --- | --- | --- |
| English | `1.5`<sup>8</sup> | `1.38`<sup>9</sup> |
| Vietnamese | `1.69`<sup>10</sup> | `1.38`, and more for large headings<sup>11</sup> |
| Arabic | `1.69` | `1.63`<sup>12</sup> |
| Thai | `1.69` | `1.75`<sup>13</sup> |
| Hindi | `1.69` | `1.67`<sup>14</sup> |
| Burmese | `1.94`<sup>15</sup> | `1.78`<sup>16</sup> |

They do not agree, so treat these as places to start. If you are not sure, start with the larger one. Then test with your own font.

### Example

A product in English adds Thai. This is one made-up decision, the line height of a 16px paragraph, in each place it is saved.

| Where | English | Thai | Unit |
| --- | --- | --- | --- |
| Design token | `1.5` | `1.75` | None, it multiplies the font size<sup>17</sup> |
| Figma [text style](../design-systems/text-style.md) | `150%` | `175%` | Percentage |
| Figma [variable](../figma-variable.md), with a [mode](../design-systems/mode.md) for each language | `24` | `28` | Pixels |
| CSS | `1.5` | `1.75` | None |

In Figma, a text style can hold either a percentage or a variable. A percentage follows the font size and cannot switch with a mode. A variable can switch, but Figma read ours as pixels when we tested it in October 2026. Save `28`, because `1.75` would become 1.75 pixels.

In CSS, the value switches by itself when the page says which language the text is in, with `lang="th"`:<sup>18</sup>

```css
:root, :lang(en) { --line-height-body: 1.5; }
:lang(th) { --line-height-body: 1.75; }

p { line-height: var(--line-height-body); }
```

### Do and don't

| Do | Don't |
| --- | --- |
| Test each language with real words that have marks above or below, such as MẪU in Vietnamese or อยู่ in Thai. | Test with English and call every language done. |
| Save the token as a number with no unit, such as `1.75`. | Save only a fixed size, such as `28px`, which does not follow the font size. |
| Let buttons, rows and fields grow taller with their text. | Give them a fixed height. |
| Check headings as well as paragraphs, because their lines are often tighter. | Fix the paragraphs and stop there. |

### Also called

Figma: Line height · CSS: `line-height`. Also line spacing.<sup>19</sup>

### Common mistake

**Text that is cut off.** The line height was chosen for one language, and the text is now in another. The marks reach past the line, and a box that hides whatever goes past its edge cuts them off.<sup>20</sup> Check both the line height and the box.

**Changing the font and keeping the old line height.** A fixed line height is a number that doesn't respond to the changes in the font. A percentage doesn't either. In Figma, only Auto follows the font.<sup>21</sup>

### Future friendly approach to line height

_Draft. This section is waiting for Sam Gordashko's yes, and is not published until she gives it._

**Get the text right first, then change the app to suit the text.** You can't just take a font style, change the font family and the font weight, and expect it to work 100% of the time. When marks are cut off in a Figma design, try this on a copy:

* **Set the line height to Auto,** and the height of the text layer to "Hug contents". If the marks come back, one of those two was the problem.
* **Find the smallest line that fits.** In the Noto Sans fonts, we measured about `1.26` for Latin, `1.32` for Vietnamese and `1.47` for Thai. Anything smaller can cut off a mark, and comfortable reading needs more.

***

### Related terms and mentions

[Accessibility](../design-systems/accessibility.md) · [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Ascender](ascender.md) · [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Baseline](baseline.md) · [Component](../component.md) · [Composite token](../design-tokens/composite-token.md) · [Density](../design-tokens/density.md) · [Descender](descender.md) · [Design element](../design-systems/design-element.md) · [Design system](../design-system.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Figma variable](../figma-variable.md) · [Font](../../programming-terms/fonts/font.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Letter spacing](letter-spacing.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Measure](measure.md) · [Mode](../design-systems/mode.md) · [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Phoneme](../../language-terms/linguistics/phoneme.md) · [Readability](readability.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Script (typeface)](script-typeface.md) · [Script rules](../../language-terms/writing-systems-and-scripts/script-rules.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Style](../design-systems/style.md) · [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md) · [System](../systems-thinking/system.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Text style](../design-systems/text-style.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Theme](../theme.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Token type](../design-tokens/token-type.md) · [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md) · [Typeface](../../programming-terms/fonts/typeface.md) · [Typography](../../terms/typography.md) · [Vertical text](../../terms/vertical-text.md) · [Vertical trim](vertical-trim.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) · [Typography](./)

### Further reading

* Code & specs: [line-height (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding Success Criterion 1.4.12: Text Spacing (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

### Sources

1. "The line-height CSS property sets the height of a line box in horizontal writing modes" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
2. "The preferred line height is this number multiplied by the element's computed font-size" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
3. "Small line heights can make text difficult to read. Large line heights can make text look messy and disjointed" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
4. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
5. For the Vietnamese letter Ẩ, "Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>", which is one base letter followed by two marks - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
6. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
7. "the ascenders and descenders of Arabic letters tend to travel further from the baseline that is usual in Latin script text" - Arabic, Modern Standard orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
8. The token `md.ref.typeface.body-large.line-height` is 24, with the language height set to small, and `md.sys.typescale.body-large.size` is 16. Languages in the Latin script are in that group, except Vietnamese - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
9. `fontSize: 16, lineHeight: 22`, the `bodyCopy` size on screens 600px and wider - latin.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latin.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latin.ts)
10. The token `md.ref.typeface.body-large.line-height` is 27, with the language height set to medium, and `md.sys.typescale.body-large.size` is 16. Arabic, Hindi, Thai and Vietnamese are in that group - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
11. `fontSize: 16, lineHeight: 22`, the `bodyCopy` size, and `fontSize: 44, lineHeight: 58`, the `canon` size, both on screens 600px and wider. In latin.ts the same size is `fontSize: 44, lineHeight: 48` - latinWithDiacritics.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latinWithDiacritics.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/latinWithDiacritics.ts)
12. `fontSize: 16, lineHeight: 26`, the `bodyCopy` size on screens 600px and wider - arabic.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/arabic.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/arabic.ts)
13. `fontSize: 16, lineHeight: 28`, the `bodyCopy` size on screens 600px and wider - thai.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/thai.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/thai.ts)
14. `fontSize: 18, lineHeight: 30`, the `bodyCopy` size on screens 600px and wider - devanagari.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/devanagari.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/devanagari.ts)
15. The token `md.ref.typeface.body-large.line-height` is 31, with the language height set to large, and `md.sys.typescale.body-large.size` is 16. Burmese is in that group - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
16. `fontSize: 18, lineHeight: 32`, the `bodyCopy` size on screens 600px and wider - burmese.ts, Simorgh, the code of the BBC World Service sites, read 26 December 2026 [https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/burmese.ts](https://github.com/bbc/simorgh/blob/4670ed59561653dbd0831eeca26d62be6143479a/src/app/components/ThemeProvider/fontScripts/burmese.ts)
17. "The number SHOULD be interpreted as a multiplier of the fontSize" - Design Tokens Format Module 2025.10, Typography [https://www.designtokens.org/tr/2025.10/format/#typography](https://www.designtokens.org/tr/2025.10/format/#typography)
18. "The :lang() CSS pseudo-class matches elements based on the language they are determined to be in" - :lang(), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:lang](https://developer.mozilla.org/en-US/docs/Web/CSS/:lang)
19. "Line height (line spacing) to at least 1.5 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
20. "Overflow content is clipped at the element's padding box" - overflow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
21. "This is calculated using the font's default line height, which varies between typefaces" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
