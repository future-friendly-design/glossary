---
term: Ascent and descent
slug: ascent-and-descent
aliases:
  - ascent
  - descent
keywords:
  - ascent
  - descent
level: intermediate
depth: core
summary: Ascent and descent are two measurements in a font that tell software how much room to leave above and below the baseline.
related:
  - font
  - ascender
  - descender
  - baseline
  - line-height
  - fallback-font
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: "Ascent and descent metrics (CSS Inline Layout Module Level 3, W3C)"
    url: https://www.w3.org/TR/2024/WD-css-inline-3-20241218/
    type: code
  - title: Vertical metrics (Glyphs)
    url: https://glyphsapp.com/learn/vertical-metrics
    type: authority
child_of: font
contrasts_with:
  - ascender
  - descender
license: CC-BY-4.0
tags:
  - shaping-layout
---

# Ascent and descent

## Definition

Ascent and descent are two measurements in a font that tell software how much room to leave above and below the baseline.<sup>1</sup>

The ascent is the height above the [baseline](../../design-terms/typography/baseline.md), the invisible line that letters such as "x" sit on. The descent is the depth below it. Both belong to the whole [font](font.md), the file that holds the shapes software uses to show text. A font file can store three pairs of these numbers, and the operating system or the app decides which pair it uses.<sup>2</sup> The descent is usually written as a negative value in two of the three.<sup>3</sup>

Together, the two numbers place the text in its line. When you set the [line height](../../design-terms/typography/line-height.md), [CSS](../css.md), the code that styles web pages, takes the space that is left over, and puts half of it above the ascent and half below the descent.<sup>4</sup> In CSS, that space is called [leading](../../design-terms/typography/leading.md). When the line height is left to the font (Auto in Figma, `normal` in CSS), software works it out from the font's own measurements.<sup>5</sup>

The ascent and the descent are easy to mix up with an [ascender](../../design-terms/typography/ascender.md) and a [descender](../../design-terms/typography/descender.md). Those are parts of one [glyph](glyph.md), the shape a font holds for a [character](../text-in-software/character.md), such as the top of an "h" or the tail of a "p". The ascent and the descent do not have to match any one glyph.<sup>6</sup> A [mark](../../language-terms/writing-systems-and-scripts/mark.md) can reach past them. In the font [Noto Sans Thai Looped](noto-fonts.md), the [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) vowel mark under the consonant in ฎู goes below the descent, as we measured in Chrome and Firefox in December 2026.

How much room there is depends on who made the font. Google's guide for font makers asks for an ascent as tall as the Vietnamese letter Ắ, except in fonts for Chinese, Japanese and Korean, known together as [CJK](../../language-terms/writing-systems-and-scripts/cjk.md). It strongly suggests planning for that letter even in a font that does not support Vietnamese yet. The guide is written mainly for the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), and says that it may not fully work for [scripts](../../language-terms/writing-systems-and-scripts/script.md) such as Burmese and [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md).<sup>7</sup> Not every font is made this way. In our test, Ắ reached past the ascent in 6 of 12 fonts.<sup>8</sup>

In many font files, one of the three pairs is a top and a bottom limit for Windows, and some Windows software cuts off the parts of a glyph that go past them.<sup>9</sup>

CJK fonts can use one pair for another job as well. When such a font is made for both horizontal and [vertical text](../../terms/vertical-text.md), the rules of [OpenType](opentype.md), a font file format, say that the pair called `sTypoAscender` and `sTypoDescender` has to mark the top and the bottom of the box that each glyph is designed in.<sup>10</sup> So these two numbers do not tell you how far a [symbol](../../language-terms/writing-systems-and-scripts/symbol.md) or a mark reaches.

In CSS, a developer can give a font other numbers, with `ascent-override` and `descent-override`. This works for a font that the team declares in the code with `@font-face`, and not for one that the device picks.<sup>11</sup> When a new font replaces the old one, a label with a [vertical trim](../../design-terms/typography/vertical-trim.md) stays in the middle by itself, because the trim cuts at the capitals.<sup>12</sup> To keep a label without a trim in its place, a developer takes five steps:

1. **Find the numbers of the old font.** They are in its file: drag it onto the website [FontDrop](https://fontdrop.info/), and look under Data. FontDrop calls them ascender and descender, as in `hheaAscender`, and means the ascent and the descent of the whole font. Divide each one by the units per em, the size of the grid that the font was drawn on, and write it as a percentage, without a minus sign. If the line height is left to the font, do the same with the line gap, a number for extra space between lines, also when it is 0.<sup>13</sup>
2. **Choose a pair.** A file can hold three pairs. If they are the same, copy that pair. If they differ, browsers and computers can use different ones.<sup>14</sup> Then start with the pair called `hhea`, which a Mac often uses.
3. **Write the pair into the `@font-face` rule of the new font,** such as `ascent-override: 107%; descent-override: 29%;`. If the line height is left to the font, the line gap of the same pair goes there too, as `line-gap-override`. The Windows pair has none, so write `0%`.<sup>13</sup> If each [weight](font-weight.md) or style has a rule of its own, write the numbers into every one.
4. **Compare the label before and after,** on a Mac and on Windows, and in more than one browser. Lay one screenshot over the other: the letters have to stand at the same height. If the label still moves, try the next pair. Then look at a label with marks, such as MẪU or ปั้น, and raise the line height if the old numbers push a mark out of its line.<sup>15</sup>
5. **If no pair keeps the label in place in every browser,** use other padding, or a vertical trim for text with capitals, and check the label in each browser.

Safari supports `ascent-override`, `descent-override` and `line-gap-override` only since version 27.3, from December 2026,<sup>16</sup> so in older versions the text can still move.

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), the ascent and the descent are part of [typography](../../terms/typography.md), and are related to the font files in the code and to the [components](../../design-terms/component.md) that hold text, such as a button. They matter because each font has its own two numbers, so the text can move up or down when another font takes its place. So your team has to decide how to keep the label in the middle of its button: with a vertical trim, with the numbers of the old font, or with other padding. Then the button still looks right to people after the font changes.

Say your team changes the [typeface](typeface.md) of its buttons from Open Sans to Vollkorn. The [font size](../../design-terms/typography/font-size.md) and the line height stay the same, and the label still moves up by about 2 pixels, because the new font has another ascent and descent. When a developer gives Vollkorn the numbers of Open Sans, the label stays where it was.<sup>17</sup> With a vertical trim, which ends the text box at the capitals and the baseline, the label is in the middle in both fonts.<sup>12</sup> But the trim goes by the capitals, so it does not fit a [language](../../language-terms/linguistics/language.md) without them, such as [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) or Hindi. And the button can still change its height, because the capitals of the new font can be taller or shorter. If the line height is left to the font, the space between lines can change too, and the card or the row around the text can get taller or shorter. So look at every [text style](../../design-terms/design-systems/text-style.md) again when the font changes.

One page can also use two fonts. A [fallback font](fallback-font.md), the one software uses when your main font has no glyph for a character or is not available, has its own ascent and descent, so the text can jump at the moment when one font replaces the other. A line can also get taller when only one word of it is in the fallback font. In our test, a line in Inter grew from 20 to 34 pixels when an Arabic word came into it. That happened with the line height left to the font, and not with a line height of 24 pixels.<sup>18</sup> But a fixed line height makes no room for the marks, and they can reach past the line.

A new language can show that the two numbers do not leave enough room for its marks. So check each font with real text in every language you support. If marks are cut off in one app and not in another, the font may be the cause, and a higher line height alone may not fix it. Then try another font for that language. That is a signal that the font may need to live in the language [theme](../../design-terms/theme.md#when-one-setting-does-not-suit-every-language) (design decisions for one language).

***

## References

**Parent:** [Font](font.md)

**Also called:**

* Vertical metrics: what type designers call these and similar measurements, as in the font editor [Glyphs](https://glyphsapp.com/learn/vertical-metrics)<sup>19</sup>
* Ascender and descender: the names that a font file often uses for the two numbers, as in its [`hhea` table](https://learn.microsoft.com/en-us/typography/opentype/spec/hhea).<sup>20</sup> When a developer says "the font's ascender", they may mean the ascent

### Related terms and mentions

<details>

<summary>To change the font: why did the text or the row around it move? (9)</summary>

* [Component](../../design-terms/component.md): a part of an interface, such as a button. Its label can move up or down with a new font, although nobody changed the component
* [Design system](../../design-terms/design-system.md): when it changes its font, labels can move in every component at once, so decide once how to deal with it
* [Fallback font](fallback-font.md): the font software uses when the main one cannot show the text. It has an ascent and a descent of its own, so the text can jump when one font replaces the other
* [Font weight](font-weight.md): how thick the strokes of a font are. When each weight has a rule of its own in the CSS, write the numbers into every one
* [Leading](../../design-terms/typography/leading.md): in CSS, what is left of the line height after the ascent and the descent are taken away. A new font can change it, although the line height is the same
* [Line height](../../design-terms/typography/line-height.md): when it is set to Auto in Figma or `normal` in CSS, software works it out from the font's own measurements, so a new font can change it
* [Text style](../../design-terms/design-systems/text-style.md): saves the font, the size and the line height together, and not the ascent and the descent. Those come with the font, so look at the text again after a change
* [Typeface](typeface.md): the design that a font file carries. A new font file has its own ascent and descent, so a centred label may move
* [Vertical trim](../../design-terms/typography/vertical-trim.md): ends the text box at chosen edges, such as the capitals and the baseline. Then a new ascent and descent no longer move the label, but the button can still change its height

</details>

<details>

<summary>To add a language: do its marks fit in the room that the font leaves? (10)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has no capital letters, so a vertical trim that goes by the capitals does not fit it
* [Design token](../../design-terms/design-token.md): a named design decision that tools and code share. The token for a typeface can hold another one for a language, so test the text of that language in its own typeface
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used for Hindi. Google's guide for font makers may not fully work for it, so look at Hindi words in your font
* [Language](../../language-terms/linguistics/language.md): a new language can have taller or deeper marks than the font leaves room for, so test the font with real text
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): used for English and Vietnamese, for example. Google's guide for font makers is written mainly for it, so a font made that way can still be too tight for another script
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. A mark can reach past the ascent or the descent
* [Noto fonts](noto-fonts.md): a collection of free fonts for many scripts. Two Noto fonts for one script can leave different room, so test the one you use
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. Fonts for two scripts can leave different room, so look at the line again when you add one
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): has marks above and below its consonants. In some fonts a lower mark goes below the descent, so test for marks that are cut off
* [Theme](../../design-terms/theme.md): can give one token another typeface for each language. The product then needs the font files of each typeface

</details>

<details>

<summary>To name what you measure: is it the whole font or one glyph? (7)</summary>

* [Ascender](../../design-terms/typography/ascender.md): the part of one glyph that reaches higher than short symbols, for example the top of a lowercase "b" beside an "x". The ascent is about the whole font
* [Baseline](../../design-terms/typography/baseline.md): the invisible line that symbols are lined up on. The ascent is measured up from it, and the descent down
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): Chinese, Japanese and Korean. In fonts made for vertical and horizontal text, one pair of numbers normally marks the box each glyph is designed in, not how far the symbols reach
* [Descender](../../design-terms/typography/descender.md): the part of one glyph that drops below the baseline, such as the tail of a "p". The descent is about the whole font
* [Glyph](glyph.md): the shape a font holds for a character. It can be shorter than the ascent, or reach past it
* [OpenType](opentype.md): a font file format. Such a file can store three pairs of these numbers, so ask which pair somebody means
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom. A CJK font made for it normally uses one pair of numbers for the top and the bottom of each glyph's box

</details>

<details>

<summary>To explain what they are: which words come up? (5)</summary>

* [Character](../text-in-software/character.md): one unit of text, such as a letter. The ascent and the descent belong to the whole font, so they do not have to match the shape of any one character
* [CSS](../css.md): the code that styles web pages. `ascent-override` and `descent-override` can give a font the two numbers of another one
* [Font size](../../design-terms/typography/font-size.md): the number that sets how large text is. The ascent and descent grow with it, and differ between fonts at the same number
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In CJK fonts, one pair of numbers can mark a box, and not how far a symbol reaches
* [Typography](../../terms/typography.md): the work of deciding how text looks. A new font brings its own ascent and descent, so that decision can also move the text

</details>

<details>

<summary>Backlinks: 10 pages that link to Ascent and descent</summary>

**Font terms (3):** [Fallback font](fallback-font.md) · [Font](font.md) · [Typeface](typeface.md)

**Typography (7):** [Ascender](../../design-terms/typography/ascender.md) · [Baseline](../../design-terms/typography/baseline.md) · [Cap height](../../design-terms/typography/cap-height.md) · [Descender](../../design-terms/typography/descender.md) · [Leading](../../design-terms/typography/leading.md) · [Line height](../../design-terms/typography/line-height.md) · [Vertical trim](../../design-terms/typography/vertical-trim.md)

</details>

### Further learning

* Code & specs: [Ascent and descent metrics (CSS Inline Layout Module Level 3, W3C)](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
* Foundations: [Vertical metrics (Glyphs)](https://glyphsapp.com/learn/vertical-metrics)

## Cited sources

1. "CSS assumes that every font has font metrics that specify a characteristic height above the baseline" and "a characteristic depth below it", "which CSS uses for laying out text and boxes in an inline formatting context" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
2. "there are no less than three sets of values that deal with your vertical metrics inside a font file" and "Depending on which OS you’re on and which application you’re in, a different set is used for rendering the font on the screen" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
3. "the usWinDescent value treats distances below the baseline as positive values; thus, usWinDescent is usually a positive value, while sTypoDescender and hhea.descender are usually negative" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
4. "Half the leading (its half-leading) is added above A of the first available font, and the other half below D of the first available font", where A is the ascent and D the descent - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024, 5.3 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "Determine the preferred line height automatically based on font metrics" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/); "This is calculated using the font's default line height, which varies between typefaces" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "these are metrics of the font as a whole and need not correspond to the ascender and descender of any individual glyph" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
7. "we now require that (typo/hhea)Ascender be equal to Abreveacute U+1EAE" and "Even if the font does not support Vietnamese yet", under "Requirements for all fonts (except CJK)", and "Latin-focused and probably will not fully work for other complex scripts, such as Burmese or Devanagari", about these rules - Vertical metrics, Google Fonts guide [https://googlefonts.github.io/gf-guide/metrics.html](https://googlefonts.github.io/gf-guide/metrics.html)
8. Our own test, December 2026: the shape of Ắ and the ascent in 12 font files from Google Fonts. Ắ was higher than the ascent in Inter, Lora, Playfair Display, Raleway, Roboto and Vollkorn, and not in Alegreya, Cormorant Garamond, EB Garamond, Open Sans, Source Sans 3 and Spectral
9. "Windows GDI will clip any portion of a TrueType glyph outline that appears above the usWinAscent value" and "appears below (-1 × usWinDescent)" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
10. "For CJK (Chinese, Japanese, and Korean) fonts that are intended to be used for vertical (as well as horizontal) layout, the required value for sTypoAscender is that which describes the top of the ideographic em-box", and the same for sTypoDescender and "the bottom of the ideographic em-box" - OS/2 and Windows metrics table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/os2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2)
11. "We may override the metrics of a local fallback font to match the primary font, which is a web font" and "This reduces layout shifting when switching from fallback to the primary font" - CSS Fonts Module Level 4, W3C Working Draft, 3 December 2026, 4.11 Default font metrics overriding [https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-metrics-override-desc](https://www.w3.org/TR/2026/WD-css-fonts-4-20261203/#font-metrics-override-desc)
12. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the label Save in 13 fonts from Google Fonts, in a box with the same padding above and below, measured at ten times the size and counted back to 16px. With `text-box: trim-both cap alphabetic`, the middle of the capitals was at most 0.1px away from the middle of the box. Without it, it was up to 1.4px away
13. "fontdrop.info is a website that allows you to view font tables and other font-related information from the browser", "ascent-override = ascent/unitsPerEm", "line-gap-override = line-gap/unitsPerEm" and "there is no such thing as winLineGap", with "Units per em (UPM) refers to the grid size that was used when designing the font" - Improved font fallbacks, Chrome for Developers [https://developer.chrome.com/blog/font-fallbacks](https://developer.chrome.com/blog/font-fallbacks)
14. "programs on Windows devices typically follow the convention of using typo* metrics if a font has set USE_TYPO_METRICS and using win* metrics if not" - Improved font fallbacks, Chrome for Developers [https://developer.chrome.com/blog/font-fallbacks](https://developer.chrome.com/blog/font-fallbacks). In our own test, December 2026, on a Mac, with fonts whose pairs differ: with the setting off, Chrome 159 and Firefox 162 used the `hhea` pair. With it on, Firefox used the `sTypo` pair, and Chrome did so only in fonts that have a `STAT` table. We then changed a copy of Arial so that its pairs differ, with the setting on and no `STAT` table. With its `hhea` pair in the new font, the label stayed in place in Chrome and moved in Firefox. With its `sTypo` pair, it was the other way round
15. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: three capitals with two marks each (ẨỄỘ) in Open Sans at 16px, with a line height of 1.5, in a box one line tall. With the font's own numbers, they were whole. With the numbers of Vollkorn (95.2% and 44.1%), the word Save stood where it had been in Vollkorn, and the marks lost 1 pixel at the top. At a line height of 1.69 they were whole. ปั้น in Noto Sans Thai Looped, with the same numbers, was whole at 1.8
16. "Since December 2026, this feature works across the latest devices and browser versions", with Safari from version 27.3 in the browser compatibility data - ascent-override and descent-override, read 26 December 2026, and line-gap-override, read 1 January 2027, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override), [https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/line-gap-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/line-gap-override) and [https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override)
17. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac: the label Save at 16px with a line height of 24px, in 13 fonts from Google Fonts. The baseline was highest in Vollkorn, and 2px (Chrome) or 2.5px (Firefox) lower in Open Sans. With `ascent-override: 106.9%` and `descent-override: 29.3%`, the numbers of Open Sans, it was at the same height in all 13, measured at ten times the size
18. Our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, at 16px: the word News in Inter, and then the same line with the Arabic word أخبار in Noto Sans Arabic as the fallback font. With `line-height: normal`, the line went from 20px to 34px. In 12 other fonts it also became 34px. With `line-height: 24px`, it stayed at 24px
19. "the vertical metrics you enter for each of your masters: ascender, cap height, x-height and descender" - Vertical metrics, Glyphs [https://glyphsapp.com/learn/vertical-metrics](https://glyphsapp.com/learn/vertical-metrics)
20. The 'hhea' table of a font holds "ascender Typographic ascent" and "descender Typographic descent" - hhea - Horizontal header table, OpenType specification 1.9.1, Microsoft Learn [https://learn.microsoft.com/en-us/typography/opentype/spec/hhea](https://learn.microsoft.com/en-us/typography/opentype/spec/hhea)
