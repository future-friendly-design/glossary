---
term: Font size
slug: font-size
aliases:
  - text size
  - type size
  - point size
keywords:
  - text size
  - type size
  - point size
level: foundational
depth: core
summary: In typography, font size is the number that sets how large text is, such as 16 pixels.
tool_names:
  figma: Font size
  css: font-size
related:
  - x-height
  - text-style
  - line-height
  - readability
  - legibility
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: font-size (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-size
    type: code
  - title: Explore text properties (Figma Help)
    url: https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
  - title: 'Understanding Success Criterion 1.4.4: Resize Text (WCAG 2.2)'
    url: https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
    type: authority
child_of: typography
license: CC-BY-4.0
tags:
  - typography
---

# Font size

## Definition

In [typography](../../terms/typography.md), font size is the number that sets how large text is, such as 16 pixels.<sup>1</sup>

For example, a heading at 32 pixels (px) is twice as large as a paragraph at 16.

The number is not the height of the letters that you see. Each [glyph](../../programming-terms/fonts/glyph.md), the shape of a letter or other [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) in a font, is designed inside an invisible box, and the font size is the height of that box.<sup>2</sup> So one [typeface](../../programming-terms/fonts/typeface.md), the design of the symbols, can look larger than another. At 16px, an x is 8.6px tall in Open Sans, and 7.7px in Georgia.<sup>3</sup>

Three units are common:

* **Pixels (px)** are what you type in Figma.<sup>4</sup>
* **`rem`** is what developers write for a website. `1rem` is usually 16px, and it grows when a reader sets larger text in the browser.<sup>5</sup> <sup>6</sup>
* **Points (pt)** come from print. On the web, 12 points are 16 pixels.<sup>7</sup>

Figma and [CSS](../../programming-terms/css.md), the code that styles web pages, both say "font size". Readers can set a size of their own too, in a browser or on a phone. This page calls that their "text size".

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), font size is part of typography, and is related to your [text styles](../design-systems/text-style.md), to the [components](../component.md) that hold text, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because it helps decide whether people can read the text, and how much room the text takes. One font size may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which font sizes the product has, which kind of text gets each one, and which languages need another. Then people can read a long page and a small label.

Say your team saves `0.875rem` (14px) as a token. The text style for labels uses it, and every button uses the text style. Then your product adds [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), and somebody who reads it cannot count the dots that tell some letters apart. In your typeface, they can at `1rem` (16px), so the token gets that value in the language theme. In the code, every Arabic label follows, and the button has to be able to grow. In Figma, a [variable](../figma-variable.md) can switch the size, but not a [line height](line-height.md) in percent. Arabic needs a taller one, such as `169%`, so make a second text style.

On a phone, a large heading may need a smaller size, as on [Breakpoint](../design-tokens/breakpoint.md#future-friendly-approach-to-breakpoints).

### Do and don't

| Do | Don't |
| --- | --- |
| Start paragraphs at `1rem` (16px). The design systems of the U.S. and South Korean governments give that as the least for most text.<sup>8</sup> <sup>9</sup> If it looks smaller than in your old typeface, go up 1px at a time until they look alike, and use the nearest size on your [scale](../design-tokens/scale.md). If none is near, ask your team about a step in between. | Expect one number to look the same in every [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages. [x-height](x-height.md#do-and-dont) says how to compare two scripts. |
| Start headings at `1.25rem`, `1.5rem`, `1.75rem` and `2rem` (20, 24, 28 and 32px), as Atlassian does.<sup>10</sup> On a page with all of them, people have to see which heading belongs under which. | Use two sizes that people cannot tell apart. |
| Start your smallest labels at `0.75rem` (12px), the smallest size of Atlassian and Carbon.<sup>10</sup> <sup>11</sup> Then test each language, as on [Legibility](legibility.md#what-to-check-in-each-script), with somebody who reads it. In Arabic, use your next larger size until they can count the dots. | Look for a smallest size in WCAG 2.2, the standard for [accessible](../design-systems/accessibility.md) web content. It has none.<sup>12</sup> |
| In CSS, write `rem`: divide the pixels in Figma by 16, or by 10 if the code sets `html` to `62.5%`. | Write pixels in CSS, for the text or for the whole page (`html`). The text then stays small when a reader sets a larger text size.<sup>6</sup> |

#### Test a finished page with larger text

1. **Open your product in Chrome,** on a computer, and take a screenshot of a page in each language.
2. **In Chrome's settings, under Appearance, set "Font size" to "Very large".**<sup>13</sup> <sup>14</sup> All text has to be larger than in the screenshot, with its lines further apart. If not, ask a developer for `rem`, and for a line height with no unit. Nothing may be cut off or covered, unless the reader has another way to see it, such as a menu behind a button.
3. **Set it back to "Medium", and zoom in** with Ctrl and + (⌘ and + on a Mac) until all text is twice as large. Again, nothing may be cut off or covered. WCAG 2.2 requires this (1.4.4, Level AA).<sup>15</sup> Text in pixels can pass, so do step 2 too.
4. **If something is cut off,** ask for `min-height` and `min-width` in place of `height` and `width`, and test again.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `font-size`: the name in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-size), the code that styles web pages
* Text size: in the code of [Android](https://developer.android.com/reference/android/widget/TextView) apps, as `textSize`. On this page, it means the size that readers set for themselves
* Point size: the name in print, as in [Butterick's Practical Typography](https://practicaltypography.com/point-size.html)

### Related terms and mentions

<details>

<summary>To choose a font size: what else decides how large text looks? (7)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. When part of the text is shown in another font, it can look larger or smaller at the same font size
* [Glyph](../../programming-terms/fonts/glyph.md): the shape of a character in a font. The font size is the height of the box it is designed in, so the shape itself is usually smaller than the number
* [Legibility](legibility.md): how easily people tell characters apart. Its tests show whether your smallest font size is large enough in each language
* [Readability](readability.md): how comfortably people read a block of text. It has a line height and a width to go with the font size
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. It is designed inside a box, and the font size is the height of that box
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. A new one can look larger or smaller at the same font size, so check every size again
* [x-height](x-height.md): the height of a lowercase x. Compare it in two typefaces to find the font size at which they look alike

</details>

<details>

<summary>To save and use it: where does the number live? (9)</summary>

* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes. Large headings can get a smaller font size on a phone there, while paragraphs keep theirs
* [Component](../component.md): a reusable part of an interface, such as a button. Let it grow with its text, or larger text is cut off
* [CSS](../../programming-terms/css.md): the code that styles web pages. A size in `rem` follows the reader's own setting, and a size in pixels does not
* [Design system](../design-system.md): keeps one list of font sizes, so that the same kind of text is as large on every page
* [Design token](../design-token.md): a named design decision. When a font size is saved as one, a change reaches all the text that uses it
* [Figma variable](../figma-variable.md): holds the font size as a number of pixels, and can hold another one for each language or screen. It cannot switch a line height in percent
* [Line height](line-height.md): how much space each line takes up. Save it as a number times the font size, so that it grows with the text
* [Scale](../design-tokens/scale.md): a range of values in order. Choose a font size from it, in place of a new number each time
* [Text style](../design-systems/text-style.md): saves the font size together with the typeface, the weight, the line height and the letter spacing

</details>

<details>

<summary>To include more readers and languages: who needs another size? (5)</summary>

* [Accessibility](../design-systems/accessibility.md): WCAG 2.2 has no smallest font size. It requires that people can make text twice as large (Level AA)
* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many of its letters differ only in their dots, so check that people can count them at your smallest font size
* [Language](../../language-terms/linguistics/language.md): a new one can need a larger font size, so ask somebody who reads it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Two scripts can look like different sizes at the same font size
* [Theme](../theme.md): the styling decisions for one context. A language theme can hold another font size for Arabic, and the English one stays as it is

</details>

<details>

<summary>Backlinks: 23 pages that link to Font size</summary>

**Typography (11):** [Baseline](baseline.md) · [Cap height](cap-height.md) · [Leading](leading.md) · [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Line length](line-length.md) · [Readability](readability.md) · [Tracking](tracking.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Design tokens (3):** [Breakpoint](../design-tokens/breakpoint.md) · [Composite token](../design-tokens/composite-token.md) · [Token type](../design-tokens/token-type.md)

**Design systems (3):** [Figma variable](../figma-variable.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md)

**Systems thinking (2):** [Relationship](../systems-thinking/relationship.md) · [Systems map](../systems-thinking/systems-map.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Font terms (2):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [font-size (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-size)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding Success Criterion 1.4.4: Resize Text (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## Cited sources

1. "Font size controls the scale of your text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
2. "in digital type it is the imaginary area that encompasses each character in a font. The height of the body equals the point size" - Typography terms and definitions, under Body, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: the height of the x at 16px, with the same result in both
4. "You can view the CSS pixel value (px) of any text in the Typography section in Dev Mode" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
5. "font size of the root element", in the table of units, beside rem. The root element is the whole page, `html` - CSS Values and Units Module Level 4, W3C [https://www.w3.org/TR/css-values-4/](https://www.w3.org/TR/css-values-4/)
6. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with pages in English, Arabic, Hindi and Thai. The font size in the settings was 16, and then 24. In Chrome, text at `1rem` went from 16 to 24 pixels in all four languages. Text at 16px stayed at 16, also text at `1rem` on a page whose `html` was set to 16px. In Firefox, with only the size for Latin text changed, the English page did the same, and the other three did not change, because Firefox keeps a size for each group of languages. Text sized by the width of the window did not change in either
7. "1pt = 1/72nd of 1in" and "1px = 1/96th of 1in", so 12 points and 16 pixels are both a sixth of an inch - CSS Values and Units Module Level 4, W3C [https://www.w3.org/TR/css-values-4/](https://www.w3.org/TR/css-values-4/)
8. "For most text, including body copy, use at least an effective size of 16px" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
9. "본문 폰트 크기는 모든 사용자가 쉽게 읽을 수 있도록 최소 16px 이상으로 설정한다" (set the font size of body text to at least 16px, so that every user can read it easily) - 타이포그래피, KRDS, the design system of the South Korean government, read 1 January 2027 [https://www.krds.go.kr/html/site/style/style_03.html](https://www.krds.go.kr/html/site/style/style_03.html). The page sets 17px as the default, because its typeface is relatively small, and its table also has 15 and 13px, for less important text and notes
10. The tables give `font.heading.medium` as "1.25 rem / 20 px", `font.heading.large` as "1.5 rem / 24 px", `font.heading.xlarge` as "1.75 rem / 28 px" and `font.heading.xxlarge` as "2 rem / 32 px". The smallest font size on the page is "0.75 rem / 12 px", as in `font.body.small` - Typography, Atlassian Design System, read 1 January 2027 [https://atlassian.design/foundations/typography](https://atlassian.design/foundations/typography)
11. The smallest font size on the page is "Size: 12px / .75rem", as in `label-01`, which "can be used for field labels in components, error messages, and captions" - Type sets, Carbon Design System, IBM, read 1 January 2027 [https://carbondesignsystem.com/elements/typography/type-sets/](https://carbondesignsystem.com/elements/typography/type-sets/)
12. "Although WCAG has no minimum font size requirement, it is still a valid usability consideration" - Typefaces and Fonts, WebAIM [https://webaim.org/techniques/fonts/](https://webaim.org/techniques/fonts/). We also searched the text of WCAG 2.2 and found none
13. "Change font size: Next to "Font size," click the Down arrow" - Change text, image & video sizes (zoom), Google Chrome Help [https://support.google.com/chrome/answer/96810](https://support.google.com/chrome/answer/96810?hl=en&co=GENIE.Platform%3DDesktop)
14. "{value: 16, name: loadTimeData.getString('medium')}" and "{value: 24, name: loadTimeData.getString('veryLarge')}" - the code of this menu in Chromium, the project that Chrome is built from, read 1 January 2027 [https://github.com/chromium/chromium/blob/main/chrome/browser/resources/settings/appearance_page/appearance_page.ts](https://github.com/chromium/chromium/blob/main/chrome/browser/resources/settings/appearance_page/appearance_page.ts)
15. "Except for captions and images of text, text can be resized without assistive technology up to 200 percent without loss of content or functionality" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.4 Resize Text (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#resize-text](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#resize-text)
