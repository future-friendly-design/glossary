---
term: Vertical trim
slug: vertical-trim
aliases:
  - leading trim
  - leading-trim
keywords:
  - leading trim
  - leading-trim
  - text-box-trim
level: advanced
depth: deep
summary: In typography, vertical trim is the setting that removes the extra space above and below the text in a text box, so the box ends at chosen edges, such as the cap height at the top and the baseline at the bottom.
tool_names:
  figma: Vertical trim
  css: text-box-trim
related:
  - cap-height
  - baseline
  - line-height
  - leading
  - typography
status: voice-passed
updated: 2027-01-02
contributors:
  - sam-gordashko
further_reading:
  - title: text-box-trim (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim
    type: code
  - title: Explore text properties (Figma Help)
    url: >-
      https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties
    type: design-tool
child_of: typography
license: CC-BY-4.0
tags:
  - typography
---

# Vertical trim

## Definition

In [typography](../../terms/typography.md), vertical trim is the setting that removes the extra space above and below the text in a text box, so the box ends at chosen edges, such as the cap height at the top and the baseline at the bottom.<sup>1</sup> The [cap height](cap-height.md) is the height of the capital letters, and the [baseline](baseline.md) is the invisible line that [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) are lined up on.

A text box, the invisible box around the text, is normally taller than the symbols inside it, for two reasons. The [font](../../programming-terms/fonts/font.md) often sets aside more height than most [characters](../../programming-terms/text-in-software/character.md) need, to leave room for the few that reach higher or lower.<sup>2</sup> And [line height](line-height.md), which is how much space each line takes up, usually adds some space above and below the symbols. [CSS](../../programming-terms/css.md), the code that styles web pages, calls that added space [leading](leading.md).

Vertical trim can remove both kinds of space.<sup>3</sup> It only cuts above the first line and below the last one,<sup>4</sup> so the lines in between stay the same distance apart. In CSS, a trimmed text box is shorter.<sup>5</sup> In CSS and in Figma, the [component](../component.md) around it can get shorter too.<sup>6</sup> In CSS, a developer can choose the edges. In Figma, the trim is on or off, in the Basics tab of the type settings (in the right sidebar, under Typography), and its top edge is the cap height.<sup>7</sup> A [text style](../design-systems/text-style.md) in Figma can hold the trim.<sup>8</sup>

Trimming to the cap height only suits a [script](../../language-terms/writing-systems-and-scripts/script.md) that has capital letters. A script is a set of symbols used to write one or more [languages](../../language-terms/linguistics/language.md). [Arabic](../../language-terms/writing-systems-and-scripts/arabic-script.md) has no capitals.

### Why it matters in design systems

If we zoom out to look at a [design system](../design-system.md), vertical trim is part of typography, and is related to the [components](../component.md) that hold text, such as a button, to the [spacing](../design-tokens/spacing.md) inside them, and to the languages you support. It matters because the padding of a button, the space around its text, starts at the edge of the text box, and that box also holds empty space. One trim may not work for every language, so it may need to live in the language [theme](../theme.md#when-one-setting-does-not-suit-every-language). That is the part of your [design tokens](../design-token.md) (named design decisions) that changes with the active language. So your team has to decide which text gets a trim, in which languages, and how much padding the button then needs. Then a label can sit in the middle of its button.

Put a short label in a button with the same padding above and below. The label can still sit a little too low or too high, because the empty space in its text box is not always the same on both sides. With a trim to the capitals and the baseline, that space is gone.<sup>9</sup> In all ten fonts that we tested, the capitals then had the same space above and below them.<sup>10</sup>

The button also gets shorter when its height comes from its text, so choose the padding again: take the height of the trimmed label from the height that you want, and halve the rest. In Open Sans at 16px, a button of 48px needs (48 − 11.4) ÷ 2, about 18.3px, above and below.<sup>11</sup> In ten fonts, a trim made a button of 48px between 34.4 and 35.6px tall, because the cap height can be different in each [typeface](../../programming-terms/fonts/typeface.md).<sup>11</sup> <sup>12</sup> So look again at the buttons with a trimmed label when the font changes.

Then think about the languages you support. English and Vietnamese are both written in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), but Vietnamese stacks [marks](../../language-terms/writing-systems-and-scripts/mark.md) above its letters, as in Tiếng Việt ("Vietnamese"). When the text box is trimmed to the capitals, those marks can stick out of the top, and they are more likely to overlap what is above.<sup>13</sup> In our test in ten fonts, they reached up to 0.37 times the [font size](font-size.md) above the capitals.<sup>14</sup> So if a label is translated, or shows a name, leave at least 8px above 16px text. If Vietnamese needs more, turn its trim off, which can make the button taller. That is a signal that your tokens may need a language theme. In the code, the trim is `trim-both cap alphabetic` in English and `normal` in Vietnamese. Without tokens, a developer writes `.label:lang(vi) { text-box: normal }`.<sup>15</sup> In Figma, a text style can hold the trim, so Vietnamese needs a second one. A theme does not help with a name in another language on an English screen, so leave at least this much padding around a trimmed label of 16px:<sup>14</sup>

| Names in | Above | Below |
| --- | --- | --- |
| Vietnamese, Thai, or Arabic without vowel marks | 8px | 8px |
| Hindi, in the [Noto fonts](../../programming-terms/fonts/noto-fonts.md) | 8px | 9px |
| Arabic without vowel marks, in the font Amiri | 8px | 11px |
| Arabic with vowel marks, in the Noto fonts and Cairo | 13px | 12px |
| Urdu in the Nastaliq style, in bold | 29px for almost all words. The tallest reached 39px | 11px for almost all words |

Some fonts need more, so test names in yours.

### Example

A button label in CSS can be trimmed with one line, `text-box: trim-both cap alphabetic`. The first word, `trim-both`, trims the top and the bottom.<sup>16</sup> The next two, `cap alphabetic`, put the top edge at the top of the capital letters and the bottom edge on the baseline.<sup>17</sup> A [descender](descender.md), such as the tail of a p, still hangs below the box, and in most typefaces the top of a b sticks out a little above it.<sup>14</sup>

The line does nothing on a button that is laid out with flexbox, a way in CSS to place things side by side, such as an icon and a label. There, put the label in an element of its own, such as a `span`, and trim that element.<sup>18</sup>

The top of the capitals and the baseline do not fit every script, but Chrome 159 and Firefox 162 trimmed the text all the same (December 2026):<sup>19</sup>

* [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) has no capitals, and its marks can reach well above tall Latin letters,<sup>20</sup> although it sits on the same baseline.<sup>21</sup>
* [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) hangs from a line at the top, called the [hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md).
* Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) text has other edges in a draft of CSS.<sup>22</sup> The one we tried, `ideographic`, worked only in Firefox,<sup>23</sup> so test before you count on them.

### Do and don't

| Do | Don't |
| --- | --- |
| Trim to the capitals and the baseline only in a language that has capital letters, and leave room for names in other scripts. Where no edge fits, as in Arabic, Hindi or Thai, leave the text untrimmed, with `text-box: normal`. Under Inspect, in the tab Computed, `text-box-trim` has to be `none` for the label, for the button, and for everything between them. If it is not in the list, tick "Show all" in Chrome, or "Browser styles" in Firefox. Without a trim, a label is as tall as its line height: with a line of 27px, a button of 48px needs (48 − 27) ÷ 2, or 10.5px, above and below.<sup>11</sup> Then look at words such as MẪU, ปั้น or पुल in the button: no mark may be cut off or touch the edge. | Use the capitals and the baseline for every script. |
| Say in the component's notes that its text is trimmed. | Compare the padding of a component with trimmed text and one without as if they were the same. |
| Check that the layout still works without the trim: a developer sets `text-box: normal` on every label for a moment, and no text may be cut off or cover something else. MDN says that `text-box-trim` has worked in the latest browsers since August 2026, and may not work in older ones (read on 26 December 2026).<sup>24</sup> | Rely on it for text that would not fit without it. |

### Common mistake

**Copying the CSS that Figma shows for a trimmed layer.** Figma Learn says that Dev Mode, the view developers use to inspect a design, shows two properties for a layer with vertical trim turned on, `leading-trim` and `text-edge`, and that web browsers do not widely support them.<sup>25</sup> Those are the names from the earlier draft,<sup>26</sup> and when we tested `leading-trim: both`, Chrome 159 and Firefox 162 did not trim the text.<sup>27</sup> So the component can come out taller than the design. Write the current properties, `text-box-trim` and `text-box-edge`, by hand.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `text-box-trim`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim), the code that styles web pages. It is used with `text-box-edge`, which sets the edges, and `text-box` sets both at once<sup>28</sup>
* Leading trim, or `leading-trim`: the name in [earlier drafts of the CSS specification](https://www.w3.org/TR/2020/WD-css-inline-3-20200618/).<sup>29</sup> Figma still shows it to developers

### Related terms and mentions

<details>

<summary>To keep the spacing right in a button or a row: what else changes when you trim? (8)</summary>

* [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md): two measurements in a font. They decide where an untrimmed label stands in its button, and that page shows how to keep it there when the font changes
* [Component](../component.md): a button or a row can get shorter when its label is trimmed, so choose its padding again
* [CSS](../../programming-terms/css.md): the code that styles web pages. Write the trim as `text-box-trim` and `text-box-edge`, and not with the older name that Figma shows
* [Design system](../design-system.md): a trim on a shared text style can change the height of many components, so look at buttons and rows together when you turn it on
* [Font size](font-size.md): the number that sets how large text is. Marks reach further past the trimmed box when it goes up, so leave more room
* [Handoff](../design-systems/handoff.md): when a design goes to the people who build it. Say which text layers are trimmed, because the code that Figma shows for them uses old names
* [Spacing](../design-tokens/spacing.md): the empty space around the things in a container. After a trim, the padding is measured from the edges you chose for the trim and not from the taller text box
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a set of symbols shares. Each one can have another cap height, so a button with a trimmed label can change size with it

</details>

<details>

<summary>To save the trim: what else does it change, and for which languages? (5)</summary>

* [Design token](../design-token.md): a named design decision that tools and code share. The same padding token usually leaves less space above and below the symbols on a trimmed label than on an untrimmed one
* [Language](../../language-terms/linguistics/language.md): two languages can share a script and still need a different trim. Vietnamese stacks marks above its letters, and English does not
* [Noto fonts](../../programming-terms/fonts/noto-fonts.md): a free collection of fonts for many scripts. The room for Hindi in the table was measured in them, and another font can need more, so measure yours
* [Text style](../design-systems/text-style.md): a set of text settings saved under one name. In Figma it can hold the trim, so look at every component that uses the style
* [Theme](../theme.md): the styling decisions for one context, such as a language. In the code, a theme can switch the trim off for a language whose marks reach above the capitals

</details>

<details>

<summary>To choose the edges: where should the box end? (8)</summary>

* [Baseline](baseline.md): the invisible line that symbols are lined up on. It is a common bottom edge, and descenders hang below it
* [Cap height](cap-height.md): the height of the capital letters. It is a common top edge, and it can be different in each typeface
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. A few characters reach higher or lower than the rest, and fonts often keep room for them. A trim can remove that room
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a p. It hangs out of a box that is trimmed at the baseline
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. The font decides where each edge is, so a trimmed box can get taller or shorter when the font changes
* [Leading](leading.md): in CSS, the extra space that line height usually adds above and below the symbols. A trim takes it off above the first line and below the last
* [Line height](line-height.md): how much space each line takes up. A trim does not change the distance between the lines in a paragraph
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script, such as a letter. Some symbols reach past the edge you choose, so test the trim with real words

</details>

<details>

<summary>To add a language: does the edge exist in its script, and what ends up outside the box? (8)</summary>

* [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md): has no capitals, so the cap height is not an edge of its letters. Leave Arabic text untrimmed
* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): CSS has a draft of other edges for Chinese, Japanese and Korean text. Test them before you use them, because browsers may not support them yet
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): a script that hangs from a top line, so a label that is trimmed at the bottom baseline may look wrong to a reader
* [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md): the top line that the symbols of some scripts hang from. In these scripts, the top edge that matters is not the cap height
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has capitals, so the cap height can be an edge. Accents above the capitals still end up outside the box
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. Leave room for the marks outside the box, or do not trim
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used to write one or more languages. The top of the capitals fits the text only in a script that has capitals
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): sits on a baseline, and it has no capitals. Its marks can end up outside a trimmed box, so leave Thai text untrimmed

</details>

<details>

<summary>Backlinks: 16 pages that link to Vertical trim</summary>

**Typography (6):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Leading](leading.md) · [Line height](line-height.md)

**Writing systems & script terms (4):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Design tokens (1):** [Spacing](../design-tokens/spacing.md)

**Design systems (2):** [Text style](../design-systems/text-style.md) · [Theme](../theme.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Font terms (1):** [Ascent and descent](../../programming-terms/fonts/ascent-and-descent.md)

**Browse by topic (1):** [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [text-box-trim (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)

## Cited sources

1. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties); in CSS the matching property "specifies which of the over and under edges of text content to trim" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
2. "the ascent and descent font metrics themselves often include extra space above and below the most typical glyph shapes in order to accommodate occasional characters and diacritics that ascend or descend beyond the typical bounds" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
3. "This can include the leading at the text's block-start edge and block-end edges and the spacing defined inside the font" - text-box-edge, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge)
4. "trim the block-start side of the first formatted line to the specified metric of its root inline box" and "trim the block-end side of the last formatted line to the specified metric of its root inline box" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. Our own test, December 2026: the word Save at 16px with a 24px line height, in Chrome 159 and Firefox 162 on a Mac. With `text-box: trim-both cap alphabetic`, its text box got shorter than 24 pixels
6. "This setting won't change the measurements or properties of the text layer, but it may change the final dimensions of its parent layer" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
7. "type: 'CAP_HEIGHT' | 'NONE'" - LeadingTrim, Figma Developer Docs, Plugin API [https://developers.figma.com/docs/plugins/api/LeadingTrim/](https://developers.figma.com/docs/plugins/api/LeadingTrim/). "Toggle vertical trim" is in the list for the Basics tab - Explore text properties, Figma Learn, read 1 January 2027, and we did not try it in the app [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
8. "leadingTrim: LeadingTrim", in the list of properties of a text style - TextStyle, Figma Developer Docs, Plugin API [https://developers.figma.com/docs/plugins/api/TextStyle/](https://developers.figma.com/docs/plugins/api/TextStyle/)
9. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
10. Our own test, December 2026: a button with the label Save, 16px text, a 24px line height and 12px of padding, in Chrome 159 and Firefox 162 on a Mac, in Open Sans, EB Garamond, Inter, Roboto, Source Sans 3, Arial, Georgia, Verdana, Times New Roman and Helvetica Neue. Without a trim, the space above and below the capitals differed by up to 1.6 pixels. With `text-box: trim-both cap alphabetic`, both were 12 pixels
11. Our own test, December 2026: a button with the label Save, 16px text, a 24px line height and 12px of padding above and below, in Chrome 159 and Firefox 162 on a Mac, without a trim and then with `text-box: trim-both cap alphabetic`. The fonts were Open Sans, EB Garamond, Inter, Roboto, DM Sans, Source Sans 3, Arial, Georgia, Verdana and Times New Roman. EB Garamond gave the shortest button, and Inter and Verdana the tallest. In January 2027, in the same browsers, a trimmed label was 11.42 pixels tall in Open Sans, 10.4 in EB Garamond and 11.6 in Inter, and with the padding worked out in this way each button was 48 pixels tall. So was a button with ปั้น, पुल or تاريخ in Noto Sans, untrimmed, with a line height of `1.69` and 10.5 pixels of padding, and no mark touched the edge. With the trim on a `div` or a `span` around the label, `text-box-trim` was `none` on the label, and the text was still trimmed or moved
12. "This is usually slightly lower than the ascender height, and cap height can vary between typefaces" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
13. The same draft warns about this for `line-fit-edge`, a property beside `text-box-trim` that uses the same kind of edges: "Other values are more likely to result in overlap or overflow caused by ascents above the specified metrics (such as for diacritics), so authors using these values need to be careful to provide sufficient spacing for the text, particularly in multi-lingual contexts" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
14. Our own test, January 2027, in Chrome 159 and Firefox 162 on a Mac: ten fonts from Google Fonts at 100px. The marks of ẨỄỖ reached 28 to 37 pixels above the H, and the top of a b up to 5.5 pixels. In Inter, the b and the H were equally tall. In a 16px label with this trim and Open Sans as the main font, we then measured lists of thousands of common words, in regular, semi-bold and bold. The page on readability says where they come from. In Noto fonts and Cairo, Thai words stuck out by up to 7 pixels above the box and 5.2 below it, and Arabic words without vowel marks by 5.1 and 7.8. Hindi words stuck out by 3.2 above and 8.8 below, in Noto Serif Devanagari. Arabic words with vowel marks stuck out by 12.9 above and 11.4 below. In Amiri, the numbers are 6.4 and 10.6 without vowel marks, and 13.2 and 14.6 with them. In bold Scheherazade New, ٱللَّٰهِ stuck out by 14 above. In bold Noto Nastaliq Urdu, 99.9% of 11,885 words stuck out by no more than 28.5 above and 10.9 below, and ایکسچینج ("exchange") by 39 above
15. "If the single keyword normal is specified, it sets text-box-trim to none" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024, 6.1 Shorthand for Text Box Trimming [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/). In our own test, January 2027, in Arial at 16px with a 24px line height, in Chrome 159 and Firefox 162 on a Mac, a CSS variable with these two values and the rule with `:lang(vi)` did the same: the box of an English label was 11.5 pixels tall, and the box of a Vietnamese one stayed at 24
16. "The start (over) and end (under) edges are both trimmed" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
17. "trims the over edge of the text elements' block containers to the top of the capital letters and the under edge flush with the text baseline" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
18. `text-box` applies to "block containers and inline boxes", and a flexbox container is neither of them - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/). In our own test, December 2026, in Chrome 159 and Firefox 162 on a Mac, the flexbox button stayed 48 pixels tall. With the line on a `span` around the label, it was 35.4 pixels tall in Open Sans
19. Our own test, December 2026: labels at 16px with a 24px line height and `text-box: trim-both cap alphabetic`, in Chrome 159 and Firefox 162 on a Mac. In Noto Sans JP, Hiragino Sans, PingFang SC, Noto Sans Thai, Thonburi and Noto Sans Devanagari, the box of a Japanese, a Thai or a Hindi label went from 24 to between 9.9 and 13.8 pixels
20. "extenders and combining marks reach well beyond the Latin ascenders and descenders" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
21. "Thai uses the so-called 'alphabetic' baseline, which is the same as for Latin and many other scripts" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
22. The values ideographic and ideographic-ink are defined as "Use the ideographic-over baseline/ideographic-under baseline as the over/under edge" and "Use the ideographic-ink-over baseline/ideographic-ink-under baseline as the over/under edge", and the ideographic-under baseline "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
23. Our own test, December 2026: a Japanese label, 保存 ("save"), at 16px with a 24px line height and `text-box: trim-both ideographic ideographic`. In Firefox 162 the box went from 24 to 16.5 pixels. In Chrome 159 it stayed at 24
24. "Since August 2026, this feature works across the latest devices and browser versions. This feature might not work in older devices or browsers" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
25. "Vertical trim translates to two CSS properties in Dev Mode: leading-trim and text-edge. It’s worth noting that both of these properties are draft features that aren’t widely supported by web browsers" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
26. "Renamed text-edge to text-box-edge and leading-trim to text-box-trim, and also renamed their initial values" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
27. Our own test, December 2026: the word Save at 16px with a 24px line height, in Chrome 159 and Firefox 162 on a Mac. With `leading-trim: both` the box stayed 24 pixels tall, and both browsers reported that they do not support that property. With `text-box: trim-both cap alphabetic` it got shorter
28. "The text-box CSS shorthand property corresponds to the text-box-trim and text-box-edge properties" - text-box, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box)
29. "Renamed text-edge to text-box-edge and leading-trim to text-box-trim, and also renamed their initial values" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
