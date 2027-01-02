---
term: Cap height
slug: cap-height
aliases: []
level: foundational
depth: core
summary: In typography, cap height is the distance from the baseline to the top of flat-topped capital letters, such as H.
related:
  - x-height
  - baseline
  - ascender
  - vertical-trim
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: CSS Inline Layout Module Level 3 (W3C)
    url: https://www.w3.org/TR/2024/WD-css-inline-3-20241218/
    type: code
  - title: Typography terms and definitions (Monotype)
    url: https://www.monotype.com/resources/expertise/typography-terms-and-definitions
    type: authority
  - title: Cap height (Google Fonts Knowledge)
    url: https://fonts.google.com/knowledge/glossary/cap_height
    type: resource
child_of: typography
contrasts_with:
  - x-height
license: CC-BY-4.0
tags:
  - typography
---

# Cap height

## Definition

In [typography](../../terms/typography.md), cap height is the distance from the baseline to the top of flat-topped capital letters, such as H.<sup>1</sup>

The [baseline](baseline.md) is the invisible line that [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) are lined up on. The measurement leaves out [diacritics](../../language-terms/writing-systems-and-scripts/diacritic.md), the accents and other small [marks](../../language-terms/writing-systems-and-scripts/mark.md) that can sit above a capital, as in É.<sup>2</sup> Round letters such as O usually reach a little higher than H, so that they do not look smaller,<sup>3</sup> and that is why a flat letter is used.

In [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) text, people see the baseline and the top of the capitals as the edges of the text.<sup>4</sup> At the same [font size](font-size.md), one [typeface](../../programming-terms/fonts/typeface.md) can have taller capitals than another.<sup>5</sup>

A [script](../../language-terms/writing-systems-and-scripts/script.md) is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). Only a script with capitals, such as Latin, [Cyrillic](../../language-terms/writing-systems-and-scripts/cyrillic.md) or [Greek](../../language-terms/writing-systems-and-scripts/greek-script.md), has a cap height to measure.<sup>6</sup> [Hebrew](../../language-terms/writing-systems-and-scripts/hebrew-script.md) has none.<sup>7</sup> On the web, every [font](../../programming-terms/fonts/font.md) still has a number for the cap height.<sup>8</sup> If the file does not hold one, the browser works it out, or uses another number from the font.<sup>9</sup> In Hebrew, the number may not match the height of any letter.

Type designers record cap height as one of four vertical measurements of a typeface. The other three are the [x-height](x-height.md), which is the height of short lowercase letters such as x, the height of the [ascenders](ascender.md), and the reach of the [descenders](descender.md) below the baseline.<sup>10</sup> A font file also stores an [ascent and a descent](../../programming-terms/fonts/ascent-and-descent.md). Those two tell software how much room to leave above and below the baseline, and they do not have to match any one letter.<sup>11</sup>

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), cap height is part of typography, and is related to the [components](../component.md) that put an icon beside text, such as a button, and to the scripts and typefaces your product uses. It matters because an icon that is centred on the text box, the invisible box around the text, can still look too high or too low beside a label.<sup>12</sup> In a script with capitals, your team can centre the icon on the capitals instead: turn on [vertical trim](vertical-trim.md#example) for the label, and centre the icon and the label on each other.<sup>13</sup> So your team has to decide what an icon lines up with in each script, and check it again when the typeface changes. Then the icon looks level with the words.

Say your team puts an icon beside a heading of `2.5rem` (40px), at a set distance from the baseline, as some icon sets do.<sup>14</sup> A [`rem`](font-size.md#definition) is a unit based on the reader's base text size, which is usually 16 pixels. The icon is centred on the capitals. Then the typeface changes from Cormorant Garamond to Lora, and the capitals get 3 pixels taller, as we measured in Chrome in December 2026. The middle of the capitals moves up by 1.5 pixels, and the icon does not, so it looks a little too low. If your team keeps that distance in one component, somebody changes it there once, and the icon moves up by 1.5 pixels wherever the component is used.

The size of a button can change too. [Vertical trim](vertical-trim.md) can end the text box at the top of the capitals.<sup>15</sup> With taller capitals, that box gets taller, and the button may grow, so check the padding, the [space](../design-tokens/spacing.md) between the text box and the edge of the button. Without a trim, the button's height usually depends on the [line height](line-height.md).<sup>16</sup>

When you add a language in a script without capitals, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md)<sup>17</sup> or Hebrew, ask somebody who reads the script what the icon should line up with.

### Do and don't

| Do | Don't |
| --- | --- |
| In one Figma text layer, type a large "Hx" in the old and new font.<sup>18</sup> Compare their heights. | Compare only font sizes. |
| Choose a [font size](font-size.md) for the label that keeps the x about the same height. Lowercase letters matter more in small text.<sup>19</sup> For labels in capitals, compare the H. Then check that the middle of the icon is still at the middle of the H. | Match only the H. The new x can be much shorter than the old.<sup>20</sup> |
| Test labels in the product, with your languages' accents, such as É (French) and Ế (Vietnamese). For cut-off accents, see [Line height](line-height.md#common-mistake). | Use `overflow: hidden` with a trim. This can hide accents, so Ế looks like E.<sup>21</sup> |

***

## References

**Parent:** [Typography](../../terms/typography.md)

### Related terms and mentions

<details>

<summary>To line up a label with an icon or a button: what changes when the font does? (8)</summary>

* [Component](../component.md): a reusable part of an interface, such as a button. If it puts an icon beside a label, check the two together when the cap height changes
* [Design system](../design-system.md): a rule such as "centre the icon on the cap height" works for scripts with capitals, so a system that supports other scripts needs another rule for them
* [Font](../../programming-terms/fonts/font.md): a font file can store its cap height, so a new font can move the line that an icon is centred on
* [Font size](font-size.md): the number that sets how large text is. At the same number, the capitals of two typefaces can differ in height
* [Line height](line-height.md): how much space each line of text takes up. When it is small, the accent on a capital such as É can be cut off
* [Spacing](../design-tokens/spacing.md): the empty space between things, such as the padding in a button. Check it when the capitals get taller and the text box is trimmed
* [Typeface](../../programming-terms/fonts/typeface.md): capitals can be taller in one typeface than in another at the same font size, so check the icon beside a label again
* [Vertical trim](vertical-trim.md): can end the text box at the top of the capitals. When the font changes, the box can get taller or shorter, and the button with it

</details>

<details>

<summary>To add a language: does the script have capitals, and do they carry accents? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has no capitals, so there is no cap height to line an icon up with. Ask somebody who reads it where the icon should sit
* [Cyrillic script](../../language-terms/writing-systems-and-scripts/cyrillic.md): has capital letters, so a Cyrillic font has a cap height to line up with
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark such as the accent on É. The cap height leaves it out, so it sits outside a box that is trimmed to the capitals
* [Greek script](../../language-terms/writing-systems-and-scripts/greek-script.md): has capital letters, so a rule about cap height can work for Greek text
* [Hebrew script](../../language-terms/writing-systems-and-scripts/hebrew-script.md): has no capitals. On the web, every font still has a cap height, but the number may not match the height of any Hebrew letter
* [Language](../../language-terms/linguistics/language.md): words and grammar that a community uses. If it is written without capitals, a rule about cap height does not help its text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has capital letters. The ones with an accent on top reach above the cap height, so test a label with a letter such as É
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. If it has no capitals, ask somebody who reads it what an icon should line up with

</details>

<details>

<summary>To compare the heights of a typeface: which measurement is which? (8)</summary>

* [Ascender](ascender.md): the part of a letter such as h that reaches above the x-height. Its top can be higher than the capitals, so it is measured separately from the cap height
* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): how much room a font asks for above and below the baseline. The ascent is another measurement than the cap height
* [Baseline](baseline.md): the invisible line that symbols are lined up on. The cap height is measured up from it
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a p. The cap height does not include it
* [Figure styles](figure-styles.md): the different designs of digits in a font. Lining digits are usually as tall as the capitals, so they suit a heading in capitals
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A capital can carry one or more, and the cap height stays the same
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. The cap height is the height of one kind of symbol, the flat-topped capitals
* [x-height](x-height.md): the matching measurement for short lowercase letters, such as x

</details>

<details>

<summary>Backlinks: 7 pages that link to Cap height</summary>

**Typography (5):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Figure styles](figure-styles.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Font terms (1):** [Typeface](../../programming-terms/fonts/typeface.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [CSS Inline Layout Module Level 3 (W3C)](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
* Foundations: [Typography terms and definitions (Monotype)](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
* Resource library: [Cap height (Google Fonts Knowledge)](https://fonts.google.com/knowledge/glossary/cap_height)

## Cited sources

1. "Cap height is the height of a typeface’s uppercase letters, measured from the baseline to the top of flat-topped glyphs" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
2. "The height from the baseline to the top of the uppercase letters (not including diacritics)" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
3. "The amount to which a round or pointed letter extends beyond comparable letters with flat tops or bottoms. This optical correction prevents those letters from appearing smaller" - Typography terms and definitions, Monotype [https://www.monotype.com/resources/expertise/typography-terms-and-definitions](https://www.monotype.com/resources/expertise/typography-terms-and-definitions)
4. "the visual boundaries of Latin text are the cap height and the alphabetic baseline" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024, section 6 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "This is usually slightly lower than the ascender height, and cap height can vary between typefaces" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
6. "Corresponds to the top of capital letters (such as “T”, “Б”, “Σ”) in Latin, Cyrillic, Greek, etc." - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
7. "There is no case distinction" - Hebrew orthography notes, r12a [https://r12a.github.io/scripts/hebr/he.html](https://r12a.github.io/scripts/hebr/he.html)
8. "However, a cap is defined even for fonts that do not contain Latin letters" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
9. "If reliable font metrics are not available, UAs may determine the cap-height from the height of an uppercase glyph", and otherwise "the font’s ascent must be used" - CSS Values and Units Module Level 4, W3C Working Draft, 12 March 2024 [https://www.w3.org/TR/2024/WD-css-values-4-20240312/](https://www.w3.org/TR/2024/WD-css-values-4-20240312/)
10. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
11. "these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
12. "It’s easy to vertically center the text container to an icon" "this often doesn’t yield the intended visual effect" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024, section 6 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
13. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: a 16px icon beside an H at 16px, in seven fonts, both centred with flexbox. Without a trim, the middle of the H was up to 2px away from the middle of the icon. With `text-box: trim-both cap alphabetic` on the label, it was at most 0.5px away
14. "vertical-align: -.125em" - Bootstrap Icons 1.13.2, bootstrap-icons.css [https://unpkg.com/bootstrap-icons@1.13.2/font/bootstrap-icons.css](https://unpkg.com/bootstrap-icons@1.13.2/font/bootstrap-icons.css)
15. "Use the cap-height baseline as the over edge" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
16. Our own test, December 2026: a button with the label Save, 16px text, a 24px line height and 12px of padding, in 23 fonts, in Chrome 159 and Firefox 162 on a Mac. Without a trim, it was 48 pixels tall in every font. With the line height left to the font (`normal`), it was 40 to 48 pixels. With `text-box: trim-both cap alphabetic` on the label, it was 34 to 36.2 pixels. With an icon of 20 pixels beside the trimmed label, it was 44 pixels tall in every font, because the icon was taller than the capitals
17. "There is no case distinction" - Arabic orthography notes, r12a [https://r12a.github.io/scripts/arab/arb.html](https://r12a.github.io/scripts/arab/arb.html)
18. "Many text properties can be set on individual characters" - Working with Text, Figma Developer Docs, Plugin API [https://developers.figma.com/docs/plugins/working-with-text/](https://developers.figma.com/docs/plugins/working-with-text/)
19. "Legibility of fonts, especially at small font sizes, is determined more by the size of lowercase letters than by the size of uppercase letters" - font-size-adjust, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/font-size-adjust)
20. Our own test, December 2026: the H and the x of both fonts from Google Fonts, at the same font size, in Chrome 159 and Firefox 162 on a Mac. As a share of the font size, the H was 71.4 percent in Open Sans and 72.3 percent in Josefin Sans. The x was 53.5 and 41.4 percent. With the H equally tall, the x of Josefin Sans is 24 percent shorter
21. Our own test, December 2026: ẾÉH in Open Sans and Inter, with 32px text and a 48px line height, in Chrome 159 and Firefox 162 on a Mac. With `text-box: trim-both cap alphabetic` and `overflow: hidden` on the label, both accents were gone. Without the trim, both were whole
