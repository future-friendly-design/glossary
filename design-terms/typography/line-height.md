---
term: Line height
slug: line-height
aliases: [line spacing]
keywords:
  - line spacing
tags: [typography]
level: foundational
depth: deep
summary: In typography, line height is how much space each line of text takes up, including the text itself.
tool_names:
  figma: Line height
  css: line-height
related: [leading, vertical-trim, line-length, typography, ascent-and-descent, design-token]
status: voice-passed
updated: 2027-01-02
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

In [typography](../../terms/typography.md), line height is how much space each line of text takes up, including the text itself.<sup>1</sup>

For example, a line height of `1.5` on 16px text gives each line 24px, because the number is multiplied by the [font size](font-size.md).<sup>2</sup> Raise it to `2` and each line gets 32px. The text stays the same size, and the lines sit further apart.

An older word is [leading](leading.md), from the strips of lead that printers put between lines of metal type.<sup>3</sup> It can mean only the extra space between the lines, without the text.<sup>4</sup> Another name is line spacing. In Figma<sup>5</sup> and in WCAG 2.2, the [accessibility](../design-systems/accessibility.md) standard ("Line height (line spacing)"<sup>6</sup>), it is the same as line height. In Word, `1.5` can be about `175%`, and in the code of phone apps, the number can be only the gap,<sup>7</sup> so write "line height" beside your number.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), line height is part of typography, and is related to your [text styles](../design-systems/text-style.md), to the [components](../component.md) that hold text, and to the [languages](../../language-terms/linguistics/language.md) you support. It matters because a text style gives every language the same line height, and some languages need more room for their [marks](../../language-terms/writing-systems-and-scripts/mark.md), small symbols added to others, such as [accents](../../language-terms/writing-systems-and-scripts/diacritic.md). One line height may not suit every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide the line height of each text style, which languages need another value, and which components must grow. Then the marks have room, and the lines are easier to [read](readability.md).

Take a list row with two lines of English at `1rem` (16px). A [`rem`](font-size.md#definition) is the reader's base text size, usually 16 pixels. The line height is a token with the value `1.5`, so each line is 24px. With 12px of padding, the empty [space](../design-tokens/spacing.md) inside the row, above and below, the row is 72px.

Then your product adds Thai, written in another [script](../../language-terms/writing-systems-and-scripts/script.md), a set of [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) used to write one or more languages. [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) letters and marks tend to reach further up and down than [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) ones.<sup>8</sup> In [Noto Sans Thai Looped](../../programming-terms/fonts/noto-fonts.md) at `1.5`, the mark under อยู่ reaches the edge of its line.<sup>9</sup> So your team tries `1.69`, about what Google's [Material 3](https://m3.material.io/styles/typography/type-scale-tokens) uses at 16px for Arabic, Hindi, Thai and Vietnamese.<sup>10</sup> Lines too far apart stop looking like one paragraph,<sup>11</sup> so somebody who reads Thai sees the page at `1.69` and at `2`, and chooses, as on [Readability](readability.md#do-and-dont). At `1.69`, the row grows to about 78px.

The token now needs two values. That is a signal that your tokens may need a language theme, which switches the value in the code. In Figma, a typed percentage ignores the theme, so Thai needs a second text style. A team without tokens makes the same style, and sets `1.69` for Thai in code.

### Do and don't

| Do | Don't |
| --- | --- |
| Test the line height in each language, with real words that have marks above or below, such as MẪU and Việt in Vietnamese, อยู่ in [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md), الله and تاريخ in Arabic, or ٱللَّٰهِ in Arabic with vowel marks. Put each word in a box one line tall, with no padding, that hides what goes past its edge (`overflow: hidden` in CSS, Clip content on a frame in Figma), beside a large copy that hides nothing. First turn off a [vertical trim](vertical-trim.md), which cuts the text box down to the capitals, and marks with it. It passes when no mark is cut off or missing, at every size the [text style](../design-systems/text-style.md) uses. | Test with English and call every language done. |
| Then check the finished page. Right-click the text and select Inspect: at `1.69`, text of 16px has to show a `line-height` of about 27px in the tab Computed. Then do [the test with larger text](font-size.md#test-a-finished-page-with-larger-text): there, it has to show about 41px. A fixed `27px` passes the first check, and stays 27px. | Look only at the design file. |
| Test your headings in the same way, because their lines are often tighter. [Readability](readability.md#line-heights-to-start-from) has line heights to start from in several languages. Urdu in the Nastaliq style and [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) with [vowel marks](../../language-terms/writing-systems-and-scripts/harakat.md) need far more than `1.69`. | Fix the paragraphs and stop there. |
| Test a new language too when it has the same [script](../../language-terms/writing-systems-and-scripts/script.md) in its [writing system](../../language-terms/writing-systems-and-scripts/writing-system.md) as one that you have. Vietnamese uses [Latin](../../language-terms/writing-systems-and-scripts/latin-script.md) letters, as French does, but can stack two [marks](../../language-terms/writing-systems-and-scripts/mark.md) on one letter.<sup>12</sup> | Keep the line height because the letters are the same. |
| Let buttons, cards and rows grow with their text, and [test that](readability.md#test-a-website-with-a-readers-spacing). Some readers set a larger line height themselves, such as with a browser extension.<sup>13</sup> WCAG 2.2 requires that nothing is lost when they set 1.5 times the [font size](font-size.md), with other text spacing (1.4.12, Level AA).<sup>14</sup> | Read 1.5 as a value that your design must have.<sup>15</sup> |
| Limit the [line length](line-length.md) first. A longer line often, and not always, reads better with a little more line height, because the eye has a longer way back.<sup>16</sup> Check it with a reader, as on [Readability](readability.md#do-and-dont). | Raise the line height to repair a line that is too long. |

### Common mistake

**Saving line height as a fixed number of pixels.** The font size changes on a smaller screen, and the line height stays the same. Developers may copy the pixels into the code, and then the lines do not grow when a reader sets a larger text size in the browser. Save a percentage in the Figma [text style](../design-systems/text-style.md), such as `150%`, and a number with no unit in the token and the code, such as `1.5`.<sup>17</sup> Do not copy the percentage into CSS. There, `150%` on a box becomes a fixed number of pixels for all the text in it, so larger text gets lines that are too close.<sup>18</sup> Type the percentage yourself, because Figma rounds to the nearest pixel when you switch the unit.<sup>19</sup>

**Text that is cut off.** The line height was chosen for one language, and the text is now in another. The marks reach past the line, and a box that hides whatever goes past its edge cuts them off. The setting that hides it is often `overflow: hidden` in [CSS](../../programming-terms/css.md),<sup>20</sup> or Clip content on a frame in Figma.<sup>21</sup> Check these, in this order:

1. **The line height.** Raise it for the language. In the code, a [theme](../theme.md) can give the token another value, or a CSS rule such as `:lang(th) { line-height: 1.69; }` can do it for text that is [marked as Thai](../../programming-terms/internationalization-and-localization/language-tag.md).<sup>22</sup> The number depends on your [font](../../programming-terms/fonts/font.md), so test it. Another rule on the same text can override it, so check the result. In Figma, give the language its own text style.
2. **The box.** Keep its padding, and give it a minimum height, never a fixed one, so that buttons, rows and fields grow with their text.
3. **[Vertical trim](vertical-trim.md).** Turn it off in a script without capital letters, such as Thai, Hindi or Arabic, and [work out the padding again](vertical-trim.md#do-and-dont), or, in one with capitals, leave room for the marks outside the box.
4. **The font.** If the marks are cut off in one app and not in another, the [limits stored in the font](../../programming-terms/fonts/ascent-and-descent.md) may be the cause.

**Changing the font and keeping the old line height.** A line height you type in Figma, in pixels or as a percentage, doesn't respond to the changes in the font. Only the Auto setting does.<sup>23</sup> It leaves the number to the font, so keep your percentage, which follows the font size, and check each text style again.

### Future friendly approach to line height

**Work out a percentage, so that you never need a fixed number of pixels.** This is how Future Friendly UI, Sam Gordashko's design system, does it for these [kinds of text](../design-systems/text-style.md). First choose the line height in pixels. Then save it as a percentage in Figma, and as a number with no unit in the token and the code.

These values do not cover text with taller marks, such as Vietnamese, Thai or Arabic. For those, see the numbers under "Why it matters in design systems", and test with real words.

| Kind of text | How the line height is chosen | Example | In Figma | Why |
| --- | --- | --- | --- | --- |
| `label`, such as a button | Font size plus 4px | 14px text, 18px line | `128.58%` | It is one or two lines, so it needs less space than a paragraph |
| `body`, in the interface | About 1.33 times the font size, rounded up to an even pixel | 16px text, 22px line | `137.5%` | Short text, such as a note or a message, reads well with less space |
| `body`, for long reading | 1.5 times the font size | 16px text, 24px line | `150%` | An article may need more space between lines |
| `statement`, a heading | Font size plus 8px, and at least 120% of the font size | 24px text, 32px line | `133.34%` | Below 120%, [accents](../../language-terms/writing-systems-and-scripts/diacritic.md) can touch the line above |
| `display`, very large text | At least 120% of the font size, and more if the font's accents need it | 88px text, 110px line | `125%` | Accents reach high, and large headlines go onto a second line on small screens |

To work out your own:

1. **Divide the line by the font size.** 18 ÷ 14 is 1.285714, and the digits continue.
2. **Round up to four decimals,** `1.2858`, which is `128.58%`. A number that is a little too small can make a browser draw the line a fraction short.
3. **Check every size the style uses.** One percentage has to give whole, even pixels on mobile and on desktop, so that buttons and rows line up on a 2px grid. If it does not, go up to the next percentage that does. At `120%`, 40px text gets a 48px line, and 50px text gets 60px.

If another way suits your team, use it.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `line-height`: the name in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height), the code that styles web pages
* Line spacing: in [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing) and in Figma. In Word and in the code of phone apps, its number can mean something else
* Leading: an older word, from [metal type](https://fonts.google.com/knowledge/glossary/line_height_leading). It has a second meaning, so it has [its own page](leading.md)

### Related terms and mentions

<details>

<summary>To make text readable for everyone: what do readers need? (3)</summary>

* [Accessibility](../design-systems/accessibility.md): some readers raise the line height to 1.5 times the font size, and no content can be lost when they do
* [Phoneme](../../language-terms/linguistics/phoneme.md): the smallest unit of sound in a language that can distinguish one word from another. Small text that shows how a word is said, called `ruby` in HTML, usually needs a taller line
* [Readability](readability.md): lines too close together are hard to read, and lines too far apart stop looking like one paragraph

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (9)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): its letters reach further than Latin ones, and its marks add more height
* [Fallback font](../../programming-terms/fonts/fallback-font.md): when the line height is left to the font, lines can sit further apart where part of the text is shown in another font
* [Language](../../language-terms/linguistics/language.md): two languages can need different line heights, even in the same script
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): one vowel can carry two marks in Vietnamese, so a line height chosen for English can be too tight
* [Script](../../language-terms/writing-systems-and-scripts/script.md): in some scripts, symbols and marks reach further up and down than in Latin
* [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md): a translation can be taller, not only longer
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): its marks reach well beyond Latin letters, so it needs more space between lines
* [Vertical text](../../terms/vertical-text.md): each line is a column, so line height sets its width and not its height
* [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md): the way one language is written. Two of them can share a script and still need different line heights, because one stacks more marks

</details>

<details>

<summary>To see what reaches past the line: how far up and down does text go, and from where? (9)</summary>

* [Ascender](ascender.md): reaches up, towards the line above
* [Baseline](baseline.md): the invisible line that symbols are lined up on. Line height is usually measured from one to the next
* [Descender](descender.md): reaches down, towards the line below
* [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md): a small mark that can add height above or below a symbol, and can be cut off
* [Harakat](../../language-terms/writing-systems-and-scripts/harakat.md): the vowel marks of Arabic, above and below the letters. Text that shows them needs a much larger line height
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): two can stack on one symbol, so the line needs more room
* [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md): puts symbols above and below each other, so the tallest stack sets the room you need
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. In some scripts, symbols reach further up and down, so the line needs more room
* [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md): can sit on top of another mark, as in Vietnamese

</details>

<details>

<summary>To choose or change a font: will the old line height still fit? (5)</summary>

* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): the two measurements in a font that tell software how much room to leave, and a mark can reach past them
* [Font](../../programming-terms/fonts/font.md): each file stores how much room software leaves for its text
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a collection of free fonts for many scripts. Two Noto fonts for one script can leave different room, so test the one you use
* [Script (typeface)](script-typeface.md): a typeface that looks like handwriting. It is a different thing from the scripts, such as Thai, that can need taller lines
* [Typeface](../../programming-terms/fonts/typeface.md): a new one may not fit the old line height

</details>

<details>

<summary>To save it and use it again: where does the value live, and what uses it? (8)</summary>

* [Component](../component.md): a button, a field or a row may need to grow taller when line height goes up
* [Composite token](../design-tokens/composite-token.md): holds line height together with the other text settings
* [CSS](../../programming-terms/css.md): the code that styles web pages. Write the line height there as a number with no unit, so that it follows the font size
* [Design system](../design-system.md): text is in almost every part of a product, so one decision about line height reaches far
* [Design token](../design-token.md): saves line height once, for design tools and code to share
* [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md): a short code that says which language a text is in. A CSS rule for Thai works only on text that has the tag for Thai
* [Text style](../design-systems/text-style.md): saves line height in Figma, with the font and the size. Choose a percentage, not pixels
* [Theme](../theme.md): can give the same token a different line height for each language

</details>

<details>

<summary>To space text well: which other spacing words will you meet? (5)</summary>

* [Font size](font-size.md): the number that the line height is multiplied by. When the text gets larger, each line gets taller
* [Leading](leading.md): an older word for it, which can also mean only the extra space between lines
* [Line length](line-length.md): how long a line runs. Limit it first. A longer line often reads better with a little more line height, because the eye has a longer way back
* [Spacing](../design-tokens/spacing.md): the empty space between things, such as the padding in a row. It is added to the line height, so check both when a row is too tall
* [Vertical trim](vertical-trim.md): removes the extra space above and below text, so that the label in a button can look centred

</details>

<details>

<summary>Backlinks: 62 pages that link to Line height</summary>

**Typography (13):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Font size](font-size.md) · [Leading](leading.md) · [Legibility](legibility.md) · [Line length](line-length.md) · [Measure](measure.md) · [Readability](readability.md) · [Script (typeface)](script-typeface.md) · [Vertical trim](vertical-trim.md) · [x-height](x-height.md)

**Writing systems & script terms (15):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Armenian script](../../language-terms/writing-systems-and-scripts/armenian-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Shirorekha](../../language-terms/writing-systems-and-scripts/shirorekha.md) · [Stacking script](../../language-terms/writing-systems-and-scripts/stacking-script.md) · [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Tone mark](../../language-terms/writing-systems-and-scripts/tone-mark.md) · [Vertical text](../../terms/vertical-text.md) · [Writing system](../../language-terms/writing-systems-and-scripts/writing-system.md)

**Language & linguistic terms (2):** [Language](../../language-terms/linguistics/language.md) · [Phoneme](../../language-terms/linguistics/phoneme.md)

**Design tokens (6):** [Breakpoint](../design-tokens/breakpoint.md) · [Composite token](../design-tokens/composite-token.md) · [Density](../design-tokens/density.md) · [Design token](../design-token.md) · [Theme dimension](../design-tokens/theme-dimension.md) · [Token type](../design-tokens/token-type.md)

**Design systems (8):** [Accessibility](../design-systems/accessibility.md) · [Component](../component.md) · [Design element](../design-systems/design-element.md) · [Figma variable](../figma-variable.md) · [Mode](../design-systems/mode.md) · [Style](../design-systems/style.md) · [Text style](../design-systems/text-style.md) · [Theme](../theme.md)

**Systems thinking (1):** [System](../systems-thinking/system.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Font terms (8):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md) · [Fallback font](../../programming-terms/fonts/fallback-font.md) · [Font](../../programming-terms/fonts/font.md) · [Font coverage](../../programming-terms/fonts/font-coverage.md) · [GPOS](../../programming-terms/fonts/gpos.md) · [Noto fonts](../../programming-terms/fonts/noto-fonts.md) · [OpenType](../../programming-terms/fonts/opentype.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (4):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md)

**Text shaping & layout terms (1):** [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (2):** [Combining mark](../../programming-terms/text-in-software/combining-mark.md) · [Unicode](../../programming-terms/text-in-software/unicode.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [line-height (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
* Foundations: [Understanding Success Criterion 1.4.12: Text Spacing (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)

## Cited sources

1. "Line height is the vertical distance between two lines of type, measured from the baseline of one line of type to the baseline of the next" - Line height & leading, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/line_height_leading](https://fonts.google.com/knowledge/glossary/line_height_leading)
2. "The preferred line height is this number multiplied by the element's computed font-size" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
3. "the strips of lead that were inserted between each row (called “leading”) of type" - Line height & leading, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/line_height_leading](https://fonts.google.com/knowledge/glossary/line_height_leading)
4. "the traditional notion of leading; i.e., the extra space between lines. The tallest rectangle represents line height; i.e., the combination of the line itself *and* the additional spacing between lines" - Line height & leading, Google Fonts Knowledge, the description of its picture [https://fonts.google.com/knowledge/glossary/line_height_leading](https://fonts.google.com/knowledge/glossary/line_height_leading)
5. "This is the same as line spacing" - Explore text properties, about line height, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "Line height (line spacing) to at least 1.5 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
7. In Word: "Single, 1.5 lines, and Double are equivalent to about 117%, 175%, and 233% line spacing" - Line spacing, Butterick's Practical Typography [https://practicaltypography.com/line-spacing.html](https://practicaltypography.com/line-spacing.html). In iPhone apps, `lineSpacing` is only the gap: "The distance in points between the bottom of one line fragment and the top of the next" - NSParagraphStyle, Apple Developer [https://developer.apple.com/documentation/uikit/nsparagraphstyle/linespacing](https://developer.apple.com/documentation/uikit/nsparagraphstyle/linespacing). In Android apps, `lineSpacingExtra` is added to each line, and `lineSpacingMultiplier` multiplies the whole line: each line "will have its height multiplied by mult and have add added to it" - TextView, Android Developers [https://developer.android.com/reference/android/widget/TextView](https://developer.android.com/reference/android/widget/TextView)
8. "extenders and combining marks reach well beyond the Latin ascenders and descenders, creating a need for larger line spacing" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
9. Our own test, January 2027: อยู่ in Noto Sans Thai Looped from Google Fonts, in a box one line tall with `overflow: hidden`, in Chrome 159 and Firefox 162 on a Mac, at screen scales 1 and 2. At 16px and a line height of 1.5, no space was left below its lowest mark, and nothing was cut off. At 14px it was cut off in three of the four runs, and at 20px in all. At 1.69 it was never cut off, and at 16px there were 1 to 2 pixels below it. The 20,000 most common Thai words in a list from film subtitles all need less than 1.6 in this font, also in bold
10. The token `md.ref.typeface.body-large.line-height` is 27, with the language height set to medium, and `md.sys.typescale.body-large.size` is 16. Arabic, Hindi, Thai and Vietnamese are in that group - Typography, Material Design 3, language height tokens, read 26 December 2026 [https://m3.material.io/styles/typography/type-scale-tokens](https://m3.material.io/styles/typography/type-scale-tokens)
11. "Small line heights can make text difficult to read. Large line heights can make text look messy and disjointed" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
12. For the Vietnamese letter Ẩ, "Normalization Form D decomposes this combination into the combining character sequence, such as \<U+0041, U+0302, U+0309>", which is one base letter followed by two marks - The Unicode Standard, Version 18.0, Chapter 7: Europe-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-7/)
13. "How such changes are achieved is up to the user, who may choose a user stylesheet, bookmarklet, extension, or application" - Understanding Success Criterion 1.4.12: Text Spacing, under User Responsibility, W3C [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
14. "no loss of content or functionality occurs by setting all of the following and by changing no other style property: Line height (line spacing) to at least 1.5 times the font size" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA) [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
15. "Content is not required to use these text spacing values" - Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation, Success Criterion 1.4.12 Text Spacing (Level AA), Note 1 [https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#text-spacing)
16. "Longer lines usually require more line height. Distinguishing between lines of text can be difficult when the eye has to travel from the end of one long line to the beginning of the next". The same paragraph adds: "long lines of text can benefit from slightly less line height than usual, as too much line height can make each individual line appear too prominent" - Typography, U.S. Web Design System [https://designsystem.digital.gov/components/typography/](https://designsystem.digital.gov/components/typography/)
17. "using a unitless value ensures that the line height will scale proportionately" - line-height, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/line-height)
18. "the first one inherits as a number, which will lead to different line heights if descendants have different font sizes", and a percentage is passed on as an absolute length - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/). In our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac, text of 32px in a box of 16px text had lines of 48px with `1.5` on the box, and of 24px with `150%`
19. "You can switch between fixed and percentage line heights and Figma will convert the value for you, to the nearest pixel" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
20. "Overflow content is clipped at the element's padding box" - overflow, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
21. "Clip Content: Hide any objects within the frame that extend beyond the frame's bounds" - Frames in Figma Design, Figma Learn [https://help.figma.com/hc/en-us/articles/360041539473-Frames-in-Figma-Design](https://help.figma.com/hc/en-us/articles/360041539473-Frames-in-Figma-Design)
22. "The :lang() CSS pseudo-class matches elements based on the language they are determined to be in" - :lang(), MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/:lang](https://developer.mozilla.org/en-US/docs/Web/CSS/:lang)
23. "This is calculated using the font's default line height, which varies between typefaces" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
