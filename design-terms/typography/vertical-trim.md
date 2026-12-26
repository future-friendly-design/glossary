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
updated: 2026-12-26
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

In [typography](../../terms/typography.md), vertical trim is the setting that removes the extra space above and below the text in a text box, so the box ends at chosen edges, such as the cap height at the top and the baseline at the bottom.<sup>1</sup> The [cap height](cap-height.md) is the height of the capital letters, and the [baseline](baseline.md) is the invisible line that letters are lined up on.

A text box is normally taller than the letters inside it, for two reasons. The [font](../../programming-terms/fonts/font.md), the file that holds the letter shapes, often sets aside more height than most [characters](../../programming-terms/text-in-software/character.md) need, to leave room for the few that reach higher or lower.<sup>2</sup> And [line height](line-height.md), the setting for how much room each line gets, adds space above and below the letters, which CSS calls [leading](leading.md). Both kinds of space can be trimmed.<sup>3</sup> The trim is taken from above the first line and below the last line of the text,<sup>4</sup> so the lines in between stay the same distance apart.

### Why it matters in design systems

Put a short label inside a button and give it the same padding on every side. The label often looks a little too low or too high, and adjusting the padding by eye is the usual fix. The padding is equal. It is measured from the edge of the text box, though, and the text box includes empty space that nobody can see. Vertical trim takes that ambiguity out of the box,<sup>5</sup> so [spacing](../design-tokens/spacing.md) is measured from the letters.

Which edges should the box be cut back to? The top of the capital letters exists only in a [script](../../language-terms/writing-systems-and-scripts/script.md) that has capitals. The baseline is shared by more scripts, such as [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md),<sup>6</sup> but not by all. CSS, the code that styles web pages, treats the two edges as a choice. MDN, a reference site for web developers, describes three top edges, which are the font's full height (`text`), the capital letters (`cap`) and the short lowercase letters (`ex`), and two bottom edges, which are the font's full depth (`text`) and the baseline (`alphabetic`).<sup>7</sup> The specification defines two more pairs for [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) text, meaning Chinese, Japanese and Korean text. One pair is the top and bottom edges that the characters are designed to. The other is the top and bottom of the shapes themselves, which the specification calls their ink.<sup>8</sup> Nothing in the list stands for a [hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md), the top line that a script such as [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md) hangs from.<sup>9</sup>

Trimming to the capital letters has a cost even inside the [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md). Anything that rises above the capitals is now outside the box. That includes [ascenders](ascender.md) that are taller than the capitals, the [accent](../../language-terms/writing-systems-and-scripts/diacritic.md) on É, and the stacked [marks](../../language-terms/writing-systems-and-scripts/mark.md) of Vietnamese in Tiếng Việt ("Vietnamese"). At the bottom, when the box is trimmed to the baseline, [descenders](descender.md) hang below it. Edges tighter than the font's full height are more likely to cause overlap or overflow from parts that rise above them, and this matters most where text appears in several [languages](../../language-terms/linguistics/language.md).<sup>10</sup>

So vertical trim is a decision about which text a [component](../component.md) will hold. On a label whose words you control, in one script, trimming to the capitals and the baseline gives spacing you can trust. Where translated text or people's names appear, leave room above and below, or do not trim.

### Example

A button label in CSS can be trimmed with one line, `text-box: trim-both cap alphabetic`. The first word, `trim-both`, trims the top and the bottom.<sup>11</sup> Other values trim only one of them.<sup>12</sup> The next two, `cap alphabetic`, put the top edge at the top of the capital letters and the bottom edge on the baseline.<sup>13</sup> With that line in place, 12px of padding is 12px from the capitals and 12px from the baseline.

In Figma, the setting is called Vertical trim, and it is turned on for a text layer. Figma's help page describes it as removing the extra space above and below the text, and it does not name the edges. Figma's documentation for developers gives the setting two values, `CAP_HEIGHT` and `NONE`.<sup>14</sup> The text layer keeps its own measurements, and the layer around it may change size.<sup>15</sup>

### Do and don't

| Do | Don't |
| --- | --- |
| Choose the edges for each script, and test with real words. The capitals and the baseline suit text in a script with capital letters, when no accents rise above them. Where no edge fits, leave the text untrimmed. | Use the capitals and the baseline for every script. |
| Look at the height of the whole component after you trim, because a button or a row around the text can get shorter.<sup>16</sup> | Trim the label and keep the old padding. |
| Say in the component's notes that its text is trimmed. A padding [token](../design-token.md), a named design decision that tools and code share, describes a different distance on a trimmed layer. | Compare the padding of a trimmed and an untrimmed component as if they were the same. |
| Check that the layout still works without the trim. MDN says that `text-box-trim` has worked in the latest browsers since August 2026, and may not work in older ones (read on 26 December 2026).<sup>17</sup> | Rely on it for text that would not fit without it. |

### Common mistake

**Copying the CSS that Figma shows for a trimmed layer.** Figma Learn says that Dev Mode, the view developers use to inspect a design, shows `leading-trim: both;` for a layer with vertical trim turned on,<sup>18</sup> and that the setting translates to `leading-trim` and `text-edge`.<sup>19</sup> Those are the names from the earlier draft.<sup>20</sup> The properties in the current specification are `text-box-trim` and `text-box-edge`, so the copied lines are not the ones to ship, and a component built from them comes out taller than the design. Write the current properties by hand, and say in the [handoff](../design-systems/handoff.md) notes that the layer is trimmed.

***

### Also called

Figma: Vertical trim · CSS: `text-box-trim`, used together with `text-box-edge`, or both at once with the shorthand `text-box`.<sup>21</sup> Earlier drafts of the CSS specification called the two properties `leading-trim` and `text-edge`, which is where the name "leading trim" comes from.<sup>22</sup>

### Related terms and mentions

[Arabic script](../../language-terms/writing-systems-and-scripts/arabic-script.md) · [Ascender](ascender.md) · [Baseline](baseline.md) · [Cap height](cap-height.md) · [Character](../../programming-terms/text-in-software/character.md) · [CJK](../../language-terms/writing-systems-and-scripts/cjk.md) · [Component](../component.md) · [Descender](descender.md) · [Design token](../design-token.md) · [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md) · [Diacritic](../../language-terms/writing-systems-and-scripts/diacritic.md) · [Font](../../programming-terms/fonts/font.md) · [Handoff](../design-systems/handoff.md) · [Hanging baseline](../../language-terms/writing-systems-and-scripts/hanging-baseline.md) · [Language](../../language-terms/linguistics/language.md) · [Latin script](../../language-terms/writing-systems-and-scripts/latin-script.md) · [Leading](leading.md) · [Line height](line-height.md) · [Mark](../../language-terms/writing-systems-and-scripts/mark.md) · [Script](../../language-terms/writing-systems-and-scripts/script.md) · [Spacing](../design-tokens/spacing.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Typography](../../terms/typography.md) · [Typography](./)

### Further reading

* Code & specs: [text-box-trim (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
* Design tools: [Explore text properties (Figma Help)](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)

### Sources

1. "Use vertical trim to remove the extra space above and below text" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties); in CSS the matching property "specifies which of the over and under edges of text content to trim" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
2. "the ascent and descent font metrics themselves often include extra space above and below the most typical glyph shapes in order to accommodate occasional characters and diacritics that ascend or descend beyond the typical bounds" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
3. "This can include the leading at the text's block-start edge and block-end edges and the spacing defined inside the font" - text-box-edge, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge)
4. "trim the block-start side of the first formatted line to the specified metric of its root inline box" and "trim the block-end side of the last formatted line to the specified metric of its root inline box" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
5. "This allows text layers to behave like other components in your layout by removing ambiguity around the bounding box of text content" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
6. "Thai uses the so-called 'alphabetic' baseline, which is the same as for Latin and many other scripts" - Thai orthography notes, r12a [https://r12a.github.io/scripts/thai/th.html](https://r12a.github.io/scripts/thai/th.html)
7. "Valid over edge trimming values: text, cap, and ex. Valid under edge trimming values: text and alphabetic" - text-box-edge, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-edge)
8. The values ideographic and ideographic-ink are defined as "Use the ideographic-over baseline/ideographic-under baseline as the over/under edge" and "Use the ideographic-ink-over baseline/ideographic-ink-under baseline as the over/under edge", and the ideographic-under baseline "Corresponds to the line-under design edge of CJK (Han/Hangul/Kana) text" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
9. The full list of edges is "`[ text | ideographic | ideographic-ink ] | [ text | ideographic | ideographic-ink | cap | ex ] [ text | ideographic | ideographic-ink | alphabetic ]`" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
10. "Other values are more likely to result in overlap or overflow caused by ascents above the specified metrics (such as for diacritics), so authors using these values need to be careful to provide sufficient spacing for the text, particularly in multi-lingual contexts" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
11. "The start (over) and end (under) edges are both trimmed" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
12. "The start (over) edge is trimmed" and "The end (under) edge is trimmed" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
13. "trims the over edge of the text elements' block containers to the top of the capital letters and the under edge flush with the text baseline" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
14. "type: 'CAP_HEIGHT' | 'NONE'" - LeadingTrim, Figma Developer Docs, Plugin API [https://developers.figma.com/docs/plugins/api/LeadingTrim/](https://developers.figma.com/docs/plugins/api/LeadingTrim/)
15. "This setting won't change the measurements or properties of the text layer, but it may change the final dimensions of its parent layer" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
16. "This setting won't change the measurements or properties of the text layer, but it may change the final dimensions of its parent layer" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
17. "Since August 2026, this feature works across the latest devices and browser versions. This feature might not work in older devices or browsers" - text-box-trim, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim)
18. "If vertical trim is enabled on a text layer, you'll see leading-trim: both; in the Typography section in Dev Mode" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
19. "Vertical trim translates to two CSS properties in Dev Mode: leading-trim and text-edge. It's worth noting that both of these properties are draft features that aren't widely supported by web browsers" - Explore text properties, Figma Learn [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
20. "Renamed text-edge to text-box-edge and leading-trim to text-box-trim, and also renamed their initial values" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
21. "The text-box CSS shorthand property corresponds to the text-box-trim and text-box-edge properties" - text-box, MDN Web Docs [https://developer.mozilla.org/en-US/docs/Web/CSS/text-box](https://developer.mozilla.org/en-US/docs/Web/CSS/text-box)
22. "Renamed text-edge to text-box-edge and leading-trim to text-box-trim, and also renamed their initial values" - CSS Inline Layout Module Level 3, W3C Working Draft, 18 December 2024 [https://www.w3.org/TR/2024/WD-css-inline-3-20241218/](https://www.w3.org/TR/2024/WD-css-inline-3-20241218/)
