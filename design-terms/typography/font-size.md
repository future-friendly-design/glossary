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

For example, a heading at 32 pixels (`px`) is twice as large as a paragraph at 16.

The number is not the height of the symbols that you see. Each [glyph](../../programming-terms/fonts/glyph.md), the shape of a letter or other [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) in a [font](../../programming-terms/fonts/font.md), is designed inside an invisible box, and the font size is the height of that box.<sup>2</sup> Most shapes do not fill it, and some reach past it,<sup>3</sup> such as many in Nastaliq, the sloping style used for Urdu.

Three units are common:

* **Pixels (`px`)** are what you type in Figma.<sup>4</sup>
* **`rem`** is what developers write in [CSS](../../programming-terms/css.md), the code that styles web pages. `1rem` is usually 16px, and it grows when a reader sets larger text in the browser.<sup>5</sup> <sup>6</sup>
* **Points (`pt`)** come from print. On the web, 12 points are 16 pixels.<sup>7</sup> Apple has another unit with that name: in an iPhone app, 16 pixels in a Figma iPhone frame are 16 points.<sup>8</sup>

Readers can set a size of their own too, called their "text size" on this page. On a phone, it changes apps that are built for it,<sup>9</sup> and usually not websites.<sup>10</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), font size is part of typography, and is related to your [text styles](../design-systems/text-style.md), to the [components](../component.md) that hold text, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because it helps decide whether people can read the text, and how much room the text takes. One font size may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which font sizes the product has, which kind of text gets each one, and which languages need another. Then people can read a long page and a small label.

Say your team saves `0.875rem` (14px) as a token for labels, and every button uses it. Then your product adds [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md), and somebody who reads it cannot count the dots that tell some letters apart. In your typeface, they can at `1rem` (16px), so the token gets that value in the language theme. In the code, every Arabic label follows, and the button has to grow. Arabic usually needs a taller [line height](line-height.md) too. In Figma, that takes a second text style: a [variable](../figma-variable.md) cannot switch a percentage.

When a font size changes, check these again:

| What to check | Why |
| --- | --- |
| [Line height](line-height.md) | Write a number with no unit in CSS, such as `1.5`, and a percentage in Figma, such as `150%`. It is multiplied by the font size,<sup>11</sup> so the lines follow. Pixels, or a percentage in CSS, [can stay fixed](line-height.md#common-mistake), and larger lines can overlap. |
| [Line length](line-length.md) | Larger text has fewer [characters](../../programming-terms/text-in-software/character.md) in a line, so it needs [another maximum width](line-length.md#do-and-dont). |
| [Letter spacing](letter-spacing.md) | As a percentage in Figma, or in `em` [on the text itself](letter-spacing.md#common-mistake), it is a share of the font size,<sup>12</sup> so it follows. If small Latin letters look crowded, first try [the next larger size](legibility.md#do-and-dont). Keep [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) at zero, and start Hindi, [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) and Chinese there. |
| Buttons and form fields | They have to grow with their text. In CSS, that text [has a size of its own](../../programming-terms/css.md#examples) until a developer sets it. |
| Colour contrast | WCAG 2.2, the standard for [accessible](../design-systems/accessibility.md) web content, requires 4.5:1, or 3:1 for text from 24px, or about 18.5px in bold (1.4.3, Level AA).<sup>13</sup> For Chinese, Japanese and Korean, it asks for an equivalent size and gives no number. |

### Do and don't

| Do | Don't |
| --- | --- |
| Make room for text at twice the size. WCAG 2.2 requires it, except for captions and text inside images (1.4.4, Level AA).<sup>14</sup> [Test it](#test-a-finished-page-with-larger-text). | Look for a smallest size in WCAG 2.2. It has none.<sup>15</sup> |
| In CSS, write `rem`, so that text follows the reader's text size. Divide the pixels in Figma by 16, or by 10 if your developer says that `html` (the whole page) is `62.5%`. | Write pixels in CSS, for the text or for `html`. Then it does not follow.<sup>6</sup> |
| [Check each size](#check-a-size-with-people-who-read-the-language) with people who read the language. | Copy the sizes of another product. It has its own typeface. |

#### Check a size with people who read the language

Do this for a new size or language, when text looks too small, and when the [typeface](../../programming-terms/fonts/typeface.md), the [weight](../../programming-terms/fonts/font-weight.md) or the style, such as italic, changes. At 16px, an x is 8.6px tall in Open Sans, and 7.7px in Georgia.<sup>16</sup> Very thin strokes and unusual shapes are harder to read.<sup>17</sup>

1. **For a new typeface or language, first match the size.** Set its text beside the old typeface or your main language, and [change its size until both look equally large](x-height.md#do-and-dont).
2. **Ask a developer for a test page** in [the right font](../../programming-terms/fonts/fallback-font.md#in-practice), with lists of words from your product, at the size you are checking. If a [mark](../../language-terms/writing-systems-and-scripts/mark.md), a small symbol added to another, is cut off, raise the [line height](line-height.md#do-and-dont), not the size.
3. **Do [the test with words on Legibility](legibility.md#do-and-dont)** on a phone and, with another list, on a computer, at that size, 100% zoom and text size "Medium". Ask more than one reader, also somebody who finds small text hard to read.
4. **If anybody gets a word wrong, or guesses one, go one step larger** on your [scale](../design-tokens/scale.md), the range of sizes you choose from, and test again with a new list. If that does not help, choose another typeface, weight or style.

If nobody does, keep the size. These readers can make out the words, but not everybody may, so [test larger text](#test-a-finished-page-with-larger-text) too.

#### Test a finished page with larger text

1. **Open a page in each language in Chrome,** on a computer. Right-click a paragraph and a label, select Inspect, and note the `font-size` in the tab Computed. Do the same in its menus, dialogs and error messages.
2. **In Chrome's settings, under Appearance, set "Font size" to "Very large".**<sup>18</sup> <sup>19</sup> Each number has to be 1.5 times as high, such as 24px in place of 16px. A heading may grow less, but has to grow. If a number is lower, ask a developer for `rem`, and if the lines are not further apart, for a line height with no unit. If text is cut off or covered, and readers cannot get to it in another way, ask for boxes that can grow (`min-height`, `min-width`).
3. **Set it back to "Medium", and zoom to 200%** with Ctrl and + (⌘ and + on a Mac). Paragraphs and labels have to look twice as large, uncut. A menu may now be behind a button. Text that does not grow may take its size from the width of the window (`vw`),<sup>20</sup> so ask for `rem`.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `font-size`: the name in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-size), the code that styles web pages
* Text size: in the code of [Android](https://developer.android.com/reference/android/widget/TextView) apps, as `textSize`. On this page, it means the size that readers set for themselves
* Point size: the name in print, as in [Butterick's Practical Typography](https://practicaltypography.com/point-size.html)

### Related terms and mentions

<details>

<summary>To choose a font size: what else decides how large text looks? (8)</summary>

* [Fallback font](../../programming-terms/fonts/fallback-font.md): the font that software uses when yours is missing or has no shape for a character. It gets the same font size, and can still look larger or smaller
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes. When part of the text is shown in another font, it can look larger or smaller at the same font size
* [Font weight](../../programming-terms/fonts/font-weight.md): how thick the strokes of a font are. Very thin strokes are harder to read, so check the font size again when the weight changes
* [Glyph](../../programming-terms/fonts/glyph.md): the shape of a character in a font. The font size is the height of the box it is designed in, so the number does not say how tall the shape itself is
* [Legibility](legibility.md): how easily people tell characters apart. Its tests can show that your smallest font size is too small in a language
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Its shape in a font is designed inside a box, and the font size is the height of that box
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. A new one can look larger or smaller at the same font size, so check every size again
* [x-height](x-height.md): the height of a lowercase x. In a script with lowercase letters, compare it in two typefaces to find the font size at which they look alike

</details>

<details>

<summary>To change a font size: what has to change with it? (8)</summary>

* [Breakpoint](../design-tokens/breakpoint.md): the width at which a design changes. Large headings can get a smaller font size on a phone there, while paragraphs keep theirs
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. Larger text has fewer of them in a line
* [Component](../component.md): a reusable part of an interface, such as a button. Let it grow with its text, or larger text is cut off
* [Letter spacing](letter-spacing.md): the space between characters. Saved in `em` or percent, it grows with the font size, and in pixels it does not
* [Line height](line-height.md): how much space each line takes up. Save it as a number times the font size, so that it grows with the text
* [Line length](line-length.md): how far a line runs. Larger text needs a wider maximum to hold as many characters
* [Readability](readability.md): how comfortably people read a block of text. The font size, the line height and the line length work together there, so check all three
* [Relationship](../systems-thinking/relationship.md): a connection between two parts. Its example is an icon that takes its size from the label beside it, so a larger label makes the icon larger too

</details>

<details>

<summary>To save and use it: where does the number live? (8)</summary>

* [CSS](../../programming-terms/css.md): the code that styles web pages. A size in `rem` follows the reader's own setting, and a size in pixels does not
* [Design system](../design-system.md): keeps one list of font sizes, so that the same kind of text is as large on every page
* [Design token](../design-token.md): a named design decision. When a font size is saved as one, a change reaches all the text that uses it
* [Figma variable](../figma-variable.md): holds the font size as a number of pixels, and can hold another one for each language or screen. It cannot switch a line height in percent, and an import may take only pixels, and not `rem`
* [Scale](../design-tokens/scale.md): a range of values in order. Choose a font size from it, in place of a new number each time
* [Spacing](../design-tokens/spacing.md): the empty space around things. In `rem`, it grows with the text size that a reader has set, and not when only the font size of a label changes
* [Style](../design-systems/style.md): a set of settings saved under one name in Figma. Save the font size and the line height together there, because they only look right together
* [Text style](../design-systems/text-style.md): saves the font size together with the typeface, the weight, the line height and the letter spacing

</details>

<details>

<summary>To include more readers and languages: who needs another size? (4)</summary>

* [Accessibility](../design-systems/accessibility.md): WCAG 2.2 has no smallest font size. It requires that people can make text twice as large, and more colour contrast for text below a certain size (both Level AA)
* [Language](../../language-terms/linguistics/language.md): a new one can need a larger font size, so ask somebody who reads it
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Two scripts can look like different sizes at the same font size, also in one line, such as kanji and kana in Japanese. Thai, with marks above marks, needs more detail than Latin
* [Theme](../theme.md): the styling decisions for one context. A language theme can hold another font size for Arabic, and the English one stays as it is

</details>

<details>

<summary>To check a script: what can go wrong in small text? (6)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): many of its letters differ only in their dots, so check that people can tell the dots and small marks apart at your smallest font size. Check Urdu by itself when it is in Nastaliq, where words slope down
* [Han characters script](../../language-terms/writing-systems-and-scripts/han-characters.md): used for Chinese and Japanese. Characters with many strokes have to be larger before people can read them, so test those at your smallest font size
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one. If it is cut off, raise the line height, and not the font size
* [Small caps](small-caps.md): capitals drawn about as tall as lowercase letters. In a script with no capital letters, such as Arabic, Hindi or Korean, a label stands out by its size, weight or colour instead
* [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md): how software chooses and places the shapes of a text. In Arabic and Hindi, a larger font size on only some letters can break a word
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): its marks stand above and below the letters, so check at your smallest size that people can tell them apart

</details>

<details>

<summary>Backlinks: 41 pages that link to Font size</summary>

**Typography (12):** [Baseline](baseline.md) · [Cap height](cap-height.md) · [Leading](leading.md) · [Legibility](legibility.md) · [Letter spacing](letter-spacing.md) · [Line height](line-height.md) · [Line length](line-length.md) · [Readability](readability.md) · [Small caps](small-caps.md) · [Tracking](tracking.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Writing systems & script terms (3):** [Ol Chiki script](../../language-terms/writing-systems-and-scripts/ol-chiki.md) · [Wancho script](../../language-terms/writing-systems-and-scripts/wancho-script.md) · [Warang Citi script](../../language-terms/writing-systems-and-scripts/warang-citi.md)

**Language & linguistic terms (1):** [L2 speakers (second language)](../../language-terms/linguistics/l2-speakers.md)

**Design tokens (13):** [Alias token](../design-tokens/alias-token.md) · [Breakpoint](../design-tokens/breakpoint.md) · [Composite token](../design-tokens/composite-token.md) · [Decision token](../design-tokens/decision-token.md) · [Density](../design-tokens/density.md) · [Design Tokens Community Group](../design-tokens/design-tokens-community-group.md) · [Option token](../design-tokens/option-token.md) · [Scale](../design-tokens/scale.md) · [Spacing](../design-tokens/spacing.md) · [Style Dictionary](../design-tokens/style-dictionary.md) · [Token group](../design-tokens/token-group.md) · [Token type](../design-tokens/token-type.md) · [Token value](../design-tokens/token-value.md)

**Design systems (5):** [Figma variable](../figma-variable.md) · [Style](../design-systems/style.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md) · [Variable collection](../design-systems/variable-collection.md)

**Systems thinking (3):** [Relationship](../systems-thinking/relationship.md) · [System](../systems-thinking/system.md) · [Systems map](../systems-thinking/systems-map.md)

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
3. "glyphs might render arbitrarily far outside their EM box" - CSS Fonts Module Level 4, W3C, the font-size property [https://www.w3.org/TR/css-fonts-4/#font-size-prop](https://www.w3.org/TR/css-fonts-4/#font-size-prop). In our own test, January 2027, in Chrome 159 on a Mac, the word پاکستان ("Pakistan") in Noto Nastaliq Urdu was 2.1 times as tall as the font size
4. "You can view the CSS pixel value (px) of any text in the Typography section in Dev Mode" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
5. "font size of the root element", in the table of units, beside rem. The root element is the whole page, `html` - CSS Values and Units Module Level 4, W3C [https://www.w3.org/TR/css-values-4/](https://www.w3.org/TR/css-values-4/)
6. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, with pages in English, Arabic, Hindi and Thai. The font size in the settings was 16, and then 24. In Chrome, text at `1rem` went from 16 to 24 pixels in all four languages. Text at 16px stayed at 16, also text at `1rem` on a page whose `html` was set to 16px. In Firefox, with only the size for Latin text changed, the English page did the same, and the other three did not change, because Firefox keeps a size for each group of languages. Text sized by the width of the window did not change in either
7. "1pt = 1/72nd of 1in" and "1px = 1/96th of 1in", so 12 points and 16 pixels are both a sixth of an inch - CSS Values and Units Module Level 4, W3C [https://www.w3.org/TR/css-values-4/](https://www.w3.org/TR/css-values-4/)
8. "px: Represents an idealized pixel on the viewport. The equivalent in Android is dp and iOS is pt" - Design Tokens Format Module 2025.10, 8.2.1 Validation, Design Tokens Community Group [https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation](https://www.designtokens.org/tr/2025.10/format/#x8-2-1-validation)
9. "it resizes based on the user's preferred text size", about `sp`, the unit for text in Android apps - Support different pixel densities, Android Developers [https://developer.android.com/training/multiscreen/screendensities](https://developer.android.com/training/multiscreen/screendensities)
10. A page has to ask for it with a tag named `text-scale`: "Documents without this meta tag will have an assumed default value of legacy" - CSS Fonts Module Level 5, W3C Working Draft [https://www.w3.org/TR/css-fonts-5/](https://www.w3.org/TR/css-fonts-5/)
11. "The preferred line height is this number multiplied by the element's computed font-size" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
12. "Equal to the computed value of the font-size property of the element on which it is used" - CSS Values and Units Module Level 4, W3C Working Draft, 6.1.1 Font-relative lengths: em [https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em](https://www.w3.org/TR/2024/WD-css-values-4-20240312/#em)
13. "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1" and "Large-scale text and images of large-scale text have a contrast ratio of at least 3:1" and "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.3 Contrast (Minimum) (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#contrast-minimum](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#contrast-minimum). 18 points are 24 pixels, and 14 points about 18.5. For Chinese, Japanese and Korean, it is the size that matches these
14. "Except for captions and images of text, text can be resized without assistive technology up to 200 percent without loss of content or functionality" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.4 Resize Text (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#resize-text](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#resize-text)
15. "Although WCAG has no minimum font size requirement, it is still a valid usability consideration" - Typefaces and Fonts, WebAIM [https://webaim.org/techniques/fonts/](https://webaim.org/techniques/fonts/). We also searched the text of WCAG 2.2 and found none
16. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: the height of the x at 16px, with the same result in both
17. "Fonts with extraordinarily thin strokes or unusual features and characteristics that reduce the familiarity of their letter forms are harder to read, especially at lower contrast levels" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Note 1 to the definition of large scale text [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-large-scale](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-large-scale)
18. "Change font size: Next to "Font size," click the Down arrow" - Change text, image & video sizes (zoom), Google Chrome Help [https://support.google.com/chrome/answer/96810](https://support.google.com/chrome/answer/96810?hl=en&co=GENIE.Platform%3DDesktop)
19. "{value: 16, name: loadTimeData.getString('medium')}" and "{value: 24, name: loadTimeData.getString('veryLarge')}" - the code of this menu in Chromium, the project that Chrome is built from, read 1 January 2027 [https://github.com/chromium/chromium/blob/main/chrome/browser/resources/settings/appearance_page/appearance_page.ts](https://github.com/chromium/chromium/blob/main/chrome/browser/resources/settings/appearance_page/appearance_page.ts)
20. "Failure of Success Criterion 1.4.4 due to incorrect use of viewport units to resize text" - Technique F94, W3C [https://www.w3.org/WAI/WCAG22/Techniques/failures/F94](https://www.w3.org/WAI/WCAG22/Techniques/failures/F94). In our own test, January 2027, text at `2vw` was as large at a zoom of 200% as at 100%, in Chrome 159 and Firefox 162 on a Mac
