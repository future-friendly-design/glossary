---
term: Truncation
slug: truncation
aliases:
  - text truncation
  - ellipsis
keywords:
  - text truncation
  - ellipsis
  - Truncate text
  - text-overflow
level: foundational
depth: deep
summary: >-
  Truncation is cutting text short so it fits the space it is given, usually
  with an ellipsis (…) to show that some of it is hidden.
tool_names:
  figma: Truncate text
  css: text-overflow
related:
  - text-expansion
  - internationalization
  - pseudolocalization
  - grapheme-cluster
child_of: internationalization
status: voice-passed
updated: 2026-12-27
contributors:
  - sam-gordashko
further_reading:
  - title: text-overflow (MDN)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow
    type: code
  - title: 'Understanding SC 1.4.4: Resize Text (W3C WAI)'
    url: https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
    type: authority
license: CC-BY-4.0
tags:
  - i18n-engineering
---

# Truncation

## Definition

Truncation is cutting text short so it fits the space it is given, usually with an ellipsis (…) to show that some of it is hidden.<sup>1</sup>

Truncation is one of the things [internationalization (i18n)](internationalization.md) has to plan for, because translated text is often longer and can be cut off.<sup>2</sup> Internationalization is the design and development work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.

When the styling of a page truncates text, the words are not deleted. They are still there, only hidden, and the end of the visible text is either replaced with an ellipsis or clipped,<sup>3</sup> and a clip can cut through the middle of a glyph, the shape you see on the screen.<sup>4</sup> Cutting text in code is different: the characters after the cut are gone.

A [design system](../../design-terms/design-system.md) usually gives a [component](../../design-terms/component.md) three choices when its text does not fit: wrap the text onto another line, let the box grow, or truncate the text.

### Why it matters in design systems

Most people have seen a long name in a narrow table column end in three dots. The dots tell the reader that something is missing, but not what.

Translation makes this come up more often. Text translated from a compact language such as English grows the most when it is short,<sup>5</sup> and a translation three times as long is not unusual for a single word ([text expansion](text-expansion.md)).<sup>6</sup> A button that fit its label in the first language can show only the first few [symbols](../../language-terms/writing-systems-and-scripts/symbol.md) of the second.

Cutting text also has an [accessibility](../../design-terms/design-systems/accessibility.md) side. W3C's accessibility guidance on resizing text gives the example of columns that a user can resize, as in a spreadsheet. It says truncation is acceptable there when the reader can still get to the full text, on focus (when they tab or click to it) or when they select it, and when something other than the cut itself tells them it is there.<sup>7</sup> A truncated label with no way to read the rest fails the reader who needs it.

Where the cut falls depends on the [script](../../language-terms/writing-systems-and-scripts/script.md) and the [writing direction](../../language-terms/writing-systems-and-scripts/text-direction.md), in three ways:

* **The unit of the cut.** Software should cut between whole [grapheme clusters](../text-in-software/grapheme-cluster.md), roughly the units a reader sees as single characters.<sup>8</sup> The Hindi greeting नमस्ते, written in [Devanagari](../../language-terms/writing-systems-and-scripts/devanagari.md), is three grapheme clusters, न, म and स्ते, but six [code points](../text-in-software/code-point.md), the numbers [Unicode](../text-in-software/unicode.md) gives each [character](../text-in-software/character.md). Cut after the fourth code point, it becomes नमस्, which ends on a [virama](../../language-terms/writing-systems-and-scripts/virama.md), the [mark](../../language-terms/writing-systems-and-scripts/mark.md) that cancels the vowel sound built into a consonant, in the middle of the third cluster. Older software, with rules from before Unicode 15.1 (2023), can count four, and cut exactly there.<sup>9</sup>
* **The side of the cut.** The ellipsis usually goes at the end of the line,<sup>10</sup> <sup>11</sup> and the end is not always the right-hand side. In [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) text the end is on the left. In [vertical text](../../terms/vertical-text.md), such as the traditional [Mongolian script](../../language-terms/writing-systems-and-scripts/mongolian-script.md), the line runs from top to bottom, so the end is at the bottom.<sup>12</sup> In a line that mixes both directions ([bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md)), the hidden characters are the ones that sit visually at the end,<sup>13</sup> which may not be the last words of the sentence.
* **Where a word ends.** Cutting at the end of a whole word means finding where words end. [Thai](../../language-terms/writing-systems-and-scripts/thai-script.md) does not put spaces between words,<sup>14</sup> so finding a word's end takes [segmentation](../text-in-software/segmentation.md), the process of dividing text into units such as words, which for Thai needs software that knows the language's words.

A truncation rule that was only tested in one language can break in any of these three ways, in a component that looks finished.

### Common mistake

Cutting text to a fixed number of characters in code, such as "the first 20 characters". In JavaScript, the length of a piece of text counts [code units](../text-in-software/code-unit.md), the pieces a character is stored in, not the characters a reader sees.<sup>15</sup> A cut by that count can split an emoji or separate a symbol from its mark, so the reader sees a broken symbol before the ellipsis. Let the layout decide where to cut, or count grapheme clusters when a limit must be counted.

### In practice

* **Write the overflow rule into every component that holds text.** Say whether the text wraps, the box grows, or the text is truncated, and make truncation the last choice. Name the text that must never be truncated, such as error messages, because the cut part is often the meaning. Decide for each component whether its label may be truncated.
* **Choose the way back for each component.** A table cell or a navigation item can show its full text when it receives focus.<sup>16</sup> A truncated line inside a link, such as a headline on a card, can leave the full text to the page the link opens.<sup>17</sup>
* **Test with fake translations.** [Pseudolocalization](pseudolocalization.md) puts a marker at the start and end of every piece of text, often a bracket, so a missing end marker shows where text was truncated.<sup>18</sup>

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* Truncate text: the setting in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)<sup>19</sup>. Beside it, Max lines sets how many lines are shown before the cut<sup>20</sup>
* `text-overflow`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow) that adds the ellipsis to one line. To cut after several lines, CSS has `line-clamp`<sup>21</sup>, which browsers so far support only under an older name, `-webkit-line-clamp`

### Related terms and mentions

<details>

<summary>To decide if text may be cut: what else can the component do? (5)</summary>

* [Accessibility](../../design-terms/design-systems/accessibility.md): means that people with disabilities can use what you make. If a text is cut, give readers a way to all of it, such as showing it when they select it or reach it with the keyboard
* [Component](../../design-terms/component.md): a reusable piece of an interface. It can also let the text wrap, or let the box grow. Say in its specification which one it does, and take care with button labels and error messages, because the hidden part is often the meaning
* [CSS](../css.md): the code that styles web pages. It can hide the end of the text and keep the words, and `text-overflow` adds the ellipsis. Other code can cut the text itself, and then the rest is gone
* [Design system](../../design-terms/design-system.md): the design decisions that teams share. Name there the text that may never be cut, so that each team does not have to decide this again
* [Text expansion](text-expansion.md): the growth in space that translated text often needs. A label that fits in the first language can be cut in the second, so test with longer text

</details>

<details>

<summary>To avoid cutting a character in half: what does the software count? (5)</summary>

* [Character](../text-in-software/character.md): the basic unit of text that software stores. What a reader sees as one can be several, so "the first 20 characters" can end in the middle of one
* [Code point](../text-in-software/code-point.md): the number Unicode gives a character. An accent can have a number of its own, so a cut between two numbers can take the accent off its letter
* [Code unit](../text-in-software/code-unit.md): the smallest piece of storage an encoding uses. The length of a text in JavaScript counts these, and a cut by that length can split an emoji
* [Grapheme cluster](../text-in-software/grapheme-cluster.md): roughly what a reader counts as one character. When a limit has to be counted, count these, and cut only between them
* [Unicode](../text-in-software/unicode.md): the standard that gives every character a number. It also has rules for where one visible character ends, so developers do not have to invent their own

</details>

<details>

<summary>To cut text in a script with marks: what has to stay together? (4)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. Cut नमस्ते after four code points and the reader sees नमस्, which stops in the middle of a written unit
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. It can be stored as a character of its own, so a cut can keep a symbol and lose its mark
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Test the cut in each script you support, because several symbols can belong to one written unit
* [Virama](../../language-terms/writing-systems-and-scripts/virama.md): a mark that cancels the vowel built into a consonant. A cut right after it can separate two consonants that belong together

</details>

<details>

<summary>To put the ellipsis in the right place: where does the line end? (5)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): left-to-right and right-to-left text in one line. The hidden part is what sits at the end of the line on the screen, so check that a name or a price is not the part that goes
* [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md): used to write Mongolian in columns, from top to bottom. The end of the line is at the bottom, so the ellipsis goes there
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. The line ends on the left, so an ellipsis drawn on the right is at the wrong end
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Set the direction in the code, because without it the ellipsis of an Arabic text can end up on the right
* [Vertical text](../../terms/vertical-text.md): text in columns that run from top to bottom, as Japanese can be set. The height of the column decides where the text is cut, and not its width

</details>

<details>

<summary>To test it in several languages: which problems does English hide? (5)</summary>

* [Language](../../language-terms/linguistics/language.md): a system of words and grammar that a community uses. A cut that looks fine in one language can break a character or a word in the next, so test in each one
* [Pseudolocalization](pseudolocalization.md): a test that swaps your text for a fake translation with a bracket at each end. When the closing bracket is missing, the text was cut
* [Script](../../language-terms/writing-systems-and-scripts/script.md): a set of symbols, marks and rules for writing. It decides which way the line runs and which symbols belong together, so one rule for cutting text may not fit them all
* [Segmentation](../text-in-software/segmentation.md): dividing text into characters, words or sentences. To cut after a whole word, software first has to find where that word ends
* [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md): used to write Thai and other languages. It has no spaces between words, so code that cuts at the last space may find none

</details>

<details>

<summary>Backlinks: 16 pages that link to Truncation</summary>

**Internationalization & localization terms (4):** [Internationalization (i18n)](internationalization.md) · [Localization (l10n)](localization.md) · [Pseudolocalization](pseudolocalization.md) · [Text expansion](text-expansion.md)

**Writing systems & script terms (4):** [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md)

**Language & linguistic terms (2):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Language](../../language-terms/linguistics/language.md)

**Text encoding & character terms (6):** [Code point](../text-in-software/code-point.md) · [Grapheme](../text-in-software/grapheme.md) · [Grapheme cluster](../text-in-software/grapheme-cluster.md) · [Segmentation](../text-in-software/segmentation.md) · [Surrogate pair](../text-in-software/surrogate-pair.md) · [UTF-8](../text-in-software/utf-8.md)

</details>

### Further learning

* Code: [text-overflow (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow)
* Foundations: [Understanding SC 1.4.4: Resize Text (W3C WAI)](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## Cited sources

1. "A common convention if text exceeds its space is to replace truncated text with an ellipsis" - Understanding SC 1.4.12: Text Spacing, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
2. "Expand the string to simulate the longer strings that can result from translation. Expanded strings reveal layout and truncation issues" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
3. "The text-overflow property sets how hidden overflow content is signaled to users. It can be clipped, display an ellipsis (…), or display a custom string" - text-overflow, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow)
4. "Characters may be only partially rendered" - CSS Overflow Module Level 3, section text-overflow (clip), W3C [https://www.w3.org/TR/css-overflow-3/](https://www.w3.org/TR/css-overflow-3/)
5. "the smaller the source message, the higher the likely translation length" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
6. "The 300% expansion from English to Italian is not at all surprising for a small string such as this" - Text size in translation, W3C Internationalization [https://www.w3.org/International/articles/article-text-size](https://www.w3.org/International/articles/article-text-size)
7. "truncation is acceptable if the component's full content is available on focus or after user activation and an indication that this information can be accessed, is provided to the user in some way besides the fact that it is truncated" - Understanding SC 1.4.4: Resize Text, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)
8. "The term "character" is used in this property definition for better readability and means "grapheme cluster" \[UAX29] for implementation purposes" - CSS Overflow Module Level 3, section text-overflow, W3C [https://www.w3.org/TR/css-overflow-3/](https://www.w3.org/TR/css-overflow-3/)
9. "Reissued for Unicode 15.1.0", dated 2023-08-16, is the first version with rule GB9c: "Do not break within certain combinations with Indic\_Conjunct\_Break (InCB)=Linker" - Unicode Standard Annex #29, Revision 43 [https://www.unicode.org/reports/tr29/tr29-43.html](https://www.unicode.org/reports/tr29/tr29-43.html). Revision 41, for Unicode 15.0, does not have it [https://www.unicode.org/reports/tr29/tr29-41.html](https://www.unicode.org/reports/tr29/tr29-41.html)
10. "place the ellipsis immediately adjacent to the end edge of the remaining inline content" - CSS Overflow Module Level 3, section text-overflow, W3C [https://www.w3.org/TR/css-overflow-3/](https://www.w3.org/TR/css-overflow-3/)
11. Not always at the end: "the beginning and end fit in the container and an ellipsis glyph indicates the missing text in the middle" - NSLineBreakMode.byTruncatingMiddle, Apple Developer Documentation [https://developer.apple.com/documentation/uikit/nslinebreakmode/bytruncatingmiddle](https://developer.apple.com/documentation/uikit/nslinebreakmode/bytruncatingmiddle)
12. "Mongolian-based systems are typically written using a top-to-bottom inline direction with a rightward (left-to-right) block flow direction" - CSS Writing Modes Level 4, W3C [https://www.w3.org/TR/css-writing-modes-4/](https://www.w3.org/TR/css-writing-modes-4/)
13. "These examples demonstrate which characters get hidden to make room for the ellipsis in a bidi situation: those visually at the end edge of the line" - CSS Overflow Module Level 3, section text-overflow, W3C [https://www.w3.org/TR/css-overflow-3/](https://www.w3.org/TR/css-overflow-3/)
14. "Thai words are not separated by spaces" - The Unicode Standard, Version 18.0, Chapter 16: Southeast Asia-I [https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/](https://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-16/)
15. "This property returns the number of code units in the string" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
16. "a mechanism is provided to reveal the truncated text on the page (for instance, the text appears on focus or on activation)" - Understanding SC 1.4.12: Text Spacing, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
17. "where the ellipsis is part of a section of content which includes a link, the truncated text is revealed on the linked page" - Understanding SC 1.4.12: Text Spacing, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
18. "Wrapping a string instantly reveals truncations in the product user interface because the delimiter is missing" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
19. "Toggle Truncate text to hide any content that goes beyond the maximum number of lines" - Explore text properties, Figma Help Center [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
20. "Max lines allows you to set the number of lines of text before it truncates" - Explore text properties, Figma Help Center [https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties)
21. "The line-clamp CSS property allows limiting of the contents of a block to the specified number of lines" and "For legacy support, the vendor-prefixed -webkit-line-clamp property only works in combination with the display property set to -webkit-box or -webkit-inline-box and the -webkit-box-orient property set to vertical" - line-clamp, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp). In MDN's browser data, read 27 December 2026, the name without the prefix is only in preview versions of Chrome, Firefox and Safari [https://github.com/mdn/browser-compat-data/blob/main/css/properties/line-clamp.json](https://github.com/mdn/browser-compat-data/blob/main/css/properties/line-clamp.json)
