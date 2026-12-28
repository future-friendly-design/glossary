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
updated: 2026-12-28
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

In [typography](../../terms/typography.md), vertical trim is the setting that removes the extra space above and below the text in a text box, so the box ends at chosen edges, such as the cap height at the top and the baseline at the bottom.<sup>1</sup> The [cap height](cap-height.md) is the height of the capital letters, and the [baseline](baseline.md) is the invisible line that symbols are lined up on.

A text box is normally taller than the symbols inside it, for two reasons. The [font](../../programming-terms/fonts/font.md), the file that holds the shapes of the symbols, often sets aside more height than most [characters](../../programming-terms/text-in-software/character.md) need, to leave room for the few that reach higher or lower.<sup>2</sup> And [line height](line-height.md), the setting for how much room each line gets, usually adds space above and below the symbols, which CSS calls [leading](leading.md). Both kinds of space can be trimmed.<sup>3</sup> The trim is taken from above the first line and below the last line of the text,<sup>4</sup> so the lines in between stay the same distance apart.

### Why it matters in design systems

Vertical trim is a text setting in the typography part of a [design system](../design-system.md). It cuts away the extra space above and below the text, so it changes the [components](../component.md) around that text, such as a button or a table row. Without a trim, the line height helps decide how tall a button is. With one, the [font](../../programming-terms/fonts/font.md) helps decide it. Pay attention when a team turns the trim on, when the font changes, and when a label is shown in more than one [language](../../language-terms/linguistics/language.md).

Put a short label in a button with the same padding on every side, and it can still look a little too low or too high. Padding is measured from the edge of the text box, and that box includes space nobody can see. Vertical trim takes the space away,<sup>5</sup> so the [spacing](../design-tokens/spacing.md) is measured from the chosen edges. But the button around the text can get shorter too,<sup>6</sup> so its padding has to be chosen again.

Take a button with 16px text, a 24px line height and 12px of padding above and below. It is 48 pixels tall, in the font Open Sans and in EB Garamond. Trimmed to the top of the capitals and the baseline, it is 35.4 pixels tall in Open Sans and 34.4 in EB Garamond.<sup>7</sup> The two differ because the [cap height](cap-height.md) can be different in each typeface.<sup>8</sup> So when the font changes, a trimmed button can get taller or shorter at the same font size.

The [script](../../language-terms/writing-systems-and-scripts/script.md), the set of symbols a language is written with, decides whether an edge fits the text. The top of the capital letters exists only in a script that has capitals. The baseline is shared by more scripts, such as [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md),<sup>9</sup> but [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) hangs from a top line, which is called the [hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md). CSS has a draft of other edges for Chinese, Japanese and Korean ([CJK](../../language-terms/writing-systems-and-scripts/cjk.md)) text.<sup>10</sup> The one we tried worked in Firefox and not in Chrome (December 2026),<sup>11</sup> so test before you count on them.

The language matters just as much. English and Vietnamese are both written in the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md), but Vietnamese stacks [marks](../../language-terms/writing-systems-and-scripts/mark.md) above its letters, as in Tiếng Việt ("Vietnamese"). In a box trimmed to the capitals, those marks can reach outside the box, where they are more likely to overlap what is above.<sup>12</sup>

So before a team trims a label, it has to decide what text the component will hold. If the team writes the words, in a script with capitals and with no accents above them, equal padding around the trimmed label gives the same space above the capitals and below the baseline. [Descenders](descender.md) still hang below the box. If the label is translated, or shows a person's name, leave room for the marks, or do not trim.

### Example

A button label in CSS can be trimmed with one line, `text-box: trim-both cap alphabetic`. The first word, `trim-both`, trims the top and the bottom.<sup>13</sup> Other values trim only one of them.<sup>14</sup> The next two, `cap alphabetic`, put the top edge at the top of the capital letters and the bottom edge on the baseline.<sup>15</sup> With that line in place, 12px of padding is 12px from the capitals and 12px from the baseline.

In Figma, the setting is called Vertical trim, and it is turned on for a text layer. Figma's help page describes it as removing the extra space above and below the text, and it does not name the edges. Figma's documentation for developers gives the setting two values, `CAP_HEIGHT` and `NONE`.<sup>16</sup> The text layer keeps its own measurements, and the layer around it may change size.<sup>17</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Choose the trim edges for each script, and test with real words. The capitals and the baseline suit text in a script with capital letters, when no accents rise above them. Where no edge fits, leave the text untrimmed. | Use the capitals and the baseline for every script. |
| Look at the height of the whole component after you trim, because a button or a row around the text can get shorter.<sup>18</sup> | Trim the label and keep the old padding. |
| Say in the component's notes that its text is trimmed. A padding [token](../design-token.md), a named design decision that tools and code share, usually leaves less space above and below the symbols when the layer is trimmed. | Compare the padding of a trimmed and an untrimmed component as if they were the same. |
| Check that the layout still works without the trim. MDN says that `text-box-trim` has worked in the latest browsers since August 2026, and may not work in older ones (read on 26 December 2026).<sup>19</sup> | Rely on it for text that would not fit without it. |

### Common mistake

**Copying the CSS that Figma shows for a trimmed layer.** Figma Learn says that Dev Mode, the view developers use to inspect a design, shows `leading-trim: both;` for a layer with vertical trim turned on,<sup>20</sup> and that the setting translates to `leading-trim` and `text-edge`.<sup>21</sup> Those are the names from the earlier draft.<sup>22</sup> The properties in the current specification are `text-box-trim` and `text-box-edge`, so the copied lines are not the ones to ship, and a component built from them comes out taller than the design. Write the current properties by hand, and say in the [handoff](../design-systems/handoff.md) notes that the layer is trimmed.

***

## References

**Parent:** [Typography](../../terms/typography.md)

**Also called:**

* `text-box-trim`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim), the code that styles web pages. It is used with `text-box-edge`, which sets the edges, and `text-box` sets both at once<sup>23</sup>
* Leading trim, or `leading-trim`: the name in [earlier drafts of the CSS specification](https://www.w3.org/TR/2020/WD-css-inline-3-20200618/).<sup>24</sup> Figma still shows it to developers

### Related terms and mentions

<details>

<summary>To keep the spacing right in a button or a row: what else changes when you trim? (5)</summary>

* [Component](../component.md): a button or a row can get shorter when its label is trimmed, so choose its padding again
* [Design system](../design-system.md): a trim on a shared text style can change the height of many components, so look at buttons and rows together when you turn it on
* [Design token](../design-token.md): a named design decision that tools and code share. The same padding token usually leaves less space above and below the symbols on a trimmed label than on an untrimmed one
* [Handoff](../design-systems/handoff.md): when a design goes to the people who build it. Say which text layers are trimmed, because the code that Figma shows for them uses old names
* [Spacing](../design-tokens/spacing.md): the empty space around the things in a container. After a trim, the padding is measured from the edges you chose for the trim and not from the taller text box

</details>

<details>

<summary>To choose the edges: where should the box end? (7)</summary>

* [Baseline](baseline.md): the invisible line that symbols are lined up on. It is a common bottom edge, and descenders hang below it
* [Cap height](cap-height.md): the height of the capital letters. It is a common top edge, and it can be different in each typeface
* [Character](../../programming-terms/text-in-software/character.md): one unit of text, such as a letter. A few characters reach higher or lower than the rest, and fonts often keep room for them. A trim can remove that room
* [Descender](descender.md): the part of a glyph that drops below the baseline, such as the tail of a p. It hangs out of a box that is trimmed at the baseline
* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of the symbols. The font decides where each edge is, so a trimmed box can get taller or shorter when the font changes
* [Leading](leading.md): in CSS, the extra space that line height usually adds above and below the symbols. A trim takes it off above the first line and below the last
* [Line height](line-height.md): how much space each line takes up. A trim does not change the distance between the lines in a paragraph

</details>

<details>

<summary>To add a language: does the edge exist in its script, and what ends up outside the box? (8)</summary>

* [CJK](../../language-terms/writing-systems-and-scripts/cjk.md): CSS has a draft of other edges for Chinese, Japanese and Korean text. Test them before you use them, because browsers may not support them yet
* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): a script that hangs from a top line, so a label that is trimmed at the bottom baseline may look wrong to a reader
* [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md): the top line that the symbols of some scripts hang from. In these scripts, the top edge that matters is not the cap height
* [Language](../../language-terms/linguistics/language.md): two languages can share a script and still need a different trim. Vietnamese stacks marks above its letters, and English does not
* [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md): has capitals, so the cap height can be an edge. Accents above the capitals still end up outside the box
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a small symbol that is added to another one, such as an accent. Leave room for the marks outside the box, or do not trim
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols used for writing. The top of the capitals is an edge only in a script that has capitals
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): sits on a baseline, and it has no capitals. Its marks can end up outside a trimmed box, so check with real words

</details>

<details>

<summary>Backlinks: 13 pages that link to Vertical trim</summary>

**Typography (6):** [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Descender](descender.md) · [Leading](leading.md) · [Line height](line-height.md)

**Writing systems & script terms (4):** [Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md)

**Design tokens (1):** [Spacing](../design-tokens/spacing.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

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
5. "This allows text layers to behave like other components in your layout by removing ambiguity around the bounding box of text content" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "This setting won't change the measurements or properties of the text layer, but it may change the final dimensions of its parent layer" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
7. Our own test, December 2026: a button with the label Save, in Chrome 159 and Firefox 162 on a Mac, without a trim and then with `text-box: trim-both cap alphabetic`
8. "This is usually slightly lower than the ascender height, and cap height can vary between typefaces" - Cap height, Google Fonts Knowledge [https://fonts.google.com/knowledge/glossary/cap_height](https://fonts.google.com/knowledge/glossary/cap_height)
9. "Thai uses the so-called 'alphabetic' baseline, which is the same as for Latin and many other scripts" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
10. The values ideographic and ideographic-ink are defined as "Use the ideographic-over baseline/ideographic-under baseline as the over/under edge" and "Use the ideographic-ink-over baseline/ideographic-ink-under baseline as the over/under edge", and the ideographic-under baseline "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. Our own test, December 2026: a Japanese label, 保存 ("save"), at 16px with a 24px line height and `text-box: trim-both ideographic ideographic`. In Firefox 162 the box went from 24 to 16.5 pixels. In Chrome 159 it stayed at 24
12. "Other values are more likely to result in overlap or overflow caused by ascents above the specified metrics (such as for diacritics), so authors using these values need to be careful to provide sufficient spacing for the text, particularly in multi-lingual contexts" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
13. "The start (over) and end (under) edges are both trimmed" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
14. "The start (over) edge is trimmed" and "The end (under) edge is trimmed" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
15. "trims the over edge of the text elements' block containers to the top of the capital letters and the under edge flush with the text baseline" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
16. "type: 'CAP_HEIGHT' | 'NONE'" - LeadingTrim, Figma Developer Docs, Plugin API [https://developers.figma.com/docs/plugins/api/LeadingTrim/](https://developers.figma.com/docs/plugins/api/LeadingTrim/)
17. "This setting won't change the measurements or properties of the text layer, but it may change the final dimensions of its parent layer" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
18. "This setting won't change the measurements or properties of the text layer, but it may change the final dimensions of its parent layer" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
19. "Since August 2026, this feature works across the latest devices and browser versions. This feature might not work in older devices or browsers" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
20. "If vertical trim is enabled on a text layer, you'll see leading-trim: both; in the Typography section in Dev Mode" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
21. "Vertical trim translates to two CSS properties in Dev Mode: leading-trim and text-edge. It's worth noting that both of these properties are draft features that aren't widely supported by web browsers" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
22. "Renamed text-edge to text-box-edge and leading-trim to text-box-trim, and also renamed their initial values" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
23. "The text-box CSS shorthand property corresponds to the text-box-trim and text-box-edge properties" - text-box, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box)
24. "Renamed text-edge to text-box-edge and leading-trim to text-box-trim, and also renamed their initial values" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
