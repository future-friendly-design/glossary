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
  - accessibility
child_of: internationalization
status: voice-passed
updated: 2027-01-02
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

For example, here is a list in English and in German:

<figure><img src="../../.gitbook/assets/truncation-two-reports.png" alt="Two lists side by side. In English, the names are Sales report 2025 and Sales report 2026. In German, in a column with the same width, both names are shown as Vertriebsbericht 2 followed by three dots, so they look the same."><figcaption><p>The German names are "Vertriebsbericht 2025" and "Vertriebsbericht 2026". The cut hides the only part that is different. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

Truncation is one of the things [internationalization (i18n)](internationalization.md) has to plan for, because translated text is often longer and can be cut off.<sup>2</sup> That is the work that makes a product able to be adapted to other [languages](../../language-terms/linguistics/language.md) and places.

A text can be cut in two ways:

| What to compare | The browser hides the end | Code cuts the text first |
| --- | --- | --- |
| How it is done | With a style, in [CSS](../css.md), the code that styles web pages<sup>3</sup> | A developer writes, for example, "show the first 20 characters" |
| Where the rest is | Still in the page, but nobody sees it | Nowhere on this screen |
| What a screen reader, software that reads the screen aloud, can get | The whole text. In our test, Chrome 159 passed it on<sup>4</sup> | Only the part before the cut |

Where the cut falls depends on the [script](../../language-terms/writing-systems-and-scripts/script.md), a set of symbols used to write one or more languages, and on its [direction](../../language-terms/writing-systems-and-scripts/text-direction.md):

* **Between units that a reader sees as one [character](../text-in-software/character.md).** Such a unit is called a [grapheme cluster](../text-in-software/grapheme-cluster.md). The Hindi word नमस्ते ("hello") has three: न, म and स्ते. CSS asks browsers to cut only between them.<sup>5</sup> In our test, Firefox 162 did, and Chrome 159 sometimes cut inside one, in five scripts of South Asia.<sup>6</sup>
* **At the end of the line.** The ellipsis stands there,<sup>7</sup> and in [right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md) text the end is on the left. The browser follows the direction that a developer has set, and not the language. So an English name in a box that runs from right to left loses its beginning.<sup>8</sup>

When these two go wrong:

<figure><img src="../../.gitbook/assets/truncation-two-cuts.png" alt="Two texts, each in full and after the cut. The Hindi text नमस्ते दुनिया becomes three symbols and three dots, and the last symbol is only half of its unit. The name Christina Rodriguez stands on the right, and becomes three dots followed by tina Rodriguez."><figcaption><p>Above, the last symbol is half of a unit. Below, the name has lost its beginning. Chrome 159 on a Mac, December 2026.</p></figcaption></figure>

### Why it matters in design systems

If we zoom out to look at a [design system](../../design-terms/design-system.md), truncation is part of the [components](../../design-terms/component.md) that hold text, and is related to [text expansion](text-expansion.md), the growth of translated text, and to [accessibility](../../design-terms/design-systems/accessibility.md). It matters because a cut can hide the words that a person needs, and in another language it hides other words. So your team has to decide which text may never be cut, and how people get to the rest of a text that is. Then people can read all of it, also with a keyboard, on a phone or with a screen reader.

Say your product has the list of reports from the picture. The column was drawn for the English names. In German, the year is hidden, so a person has to open a report to find out which one it is. The team looks at the English list, and does not notice. A test with fake text ([pseudolocalization](pseudolocalization.md)) shows such a cut before there is a translation.

The team takes these steps:

1. **List the text that is never cut.** The designer writes it in the specification of each component, the page that says how it looks and behaves. For example: buttons, tabs, menu items, table headings, error messages, prices, dates, and every part that tells two things apart, such as the year here. This text wraps, which means that it continues on the next line, or its box grows.
2. **Choose the way to the full text,** for everything else:

   | The way | Mouse | Keyboard | Touch screen |
   | --- | --- | --- | --- |
   | The cut text is a link to a page that shows all of it | Yes | Yes | Yes |
   | A "Show more" button opens the rest in the same place | Yes | Yes | Yes |
   | A tooltip, a small box that appears beside the text | Yes | Only when people can reach the text with the Tab key | Often not |
   | The `title` attribute, a tooltip that the browser makes | Yes | Not reliable<sup>9</sup> | Not reliable |

   So a tooltip can be an extra, and is not the only way. For a tooltip that your team builds, the accessibility standard WCAG 2.2 has three requirements at Level AA. People can close it without moving the mouse or the keyboard focus (with two exceptions), they can move the mouse onto it, and it stays until they are done.<sup>10</sup>

3. **Build it.** The developer lets the browser hide the end. For names and other text that people typed, the developer adds `dir="auto"` to the box that holds the text, also when the text wraps. Then the browser finds the direction of each name from the first character that has one, such as a letter, and keeps its beginning.<sup>11</sup> But in a list on an Arabic page, "Anna" then stands on the left and أحمد on the right. Keep all the names in a list on one side, the side where the page starts. Apple asks for this in its guidelines too. The developer adds `text-align: -webkit-match-parent; text-align: match-parent;` to the same box.<sup>12</sup> A paragraph in another language is different: it starts on the side of its own language. Two kinds of text are safer when they wrap. One can mix scripts, such as an Arabic title that starts with "iPhone": its first letter gives the wrong direction. When you know that it is Arabic, use `dir="rtl"`. The other is in a script of South Asia, such as Devanagari, because of the half units. If it has to be cut, the developer does that in code, by whole units, as the page on grapheme clusters says.<sup>13</sup>
4. **Test it with these texts,** in the narrowest column and in each browser that you support. The designer looks at each one:
   * **Long names, where names are cut:** the longest one in your product, and, on an English page and on an Arabic page, Christina Rodriguez and عبد الرحمن الخطيب المصري. Each one has to be cut, so look for the three dots. If a name has none, make the column narrower. The beginning of each name is there. The Arabic one begins on the right, with عبد.
   * **Short names in the same list:** Anna and أحمد. All the names stand on the side where the page starts: on the left in English, and on the right in Arabic.
   * **Two names that differ only at the end,** such as "Sales report 2025" and "Sales report 2026". They are on the list from step 1, so they are not cut, and you can read both ends. Two people can have names like that too, so a list of people is safer when the names wrap.
   * **Two Hindi texts, where code cuts text:** दी twenty times with no spaces, and the same text with अ before it and after it. Each one has to be cut. If one is not, add more दी to both. You see only whole units, दी and अ. If you see द without its mark, or a mark on a circle of dots, the cut is inside a unit. When the browser hides the end, you may not see such a cut, because it happens only in some texts and at some widths.
5. **Then get the rest of each text** with only the keyboard, on a phone, and with a screen reader, such as VoiceOver on a Mac. The designer and the developer do this together. If people cannot reach the full text in one of these three ways, choose another row in step 2.

Only somebody who reads the language can say whether the visible part makes sense.

People who enlarge the text meet more cuts. WCAG 2.2 requires, at Level AA, that nothing is lost when the text is twice as large.<sup>14</sup> W3C explains that a label in a small space may still be cut, when people can open the full text and something besides the dots says so.<sup>15</sup> A "Show more" button does both. So do step 5 again with the browser zoom at 200%.

### Common mistake

**Cutting after a fixed number of characters in code.** JavaScript, the programming language of web pages, counts small pieces of storage ([code units](../text-in-software/code-unit.md)),<sup>16</sup> and not what a reader sees. A cut after five such pieces turns the family in "Hi 👨‍👩‍👧" into a man.<sup>17</sup> When code has to cut, such as for the subject of an email, the developer cuts between grapheme clusters and adds the ellipsis.

### In practice

* **When names differ only at the end, as file names often do, let them wrap.** For a name with no spaces, the developer adds `<wbr>`, a place where the line may break, after each underscore or hyphen. The page on text expansion has the settings for a part that is still too long, and for tables. For names, they stay on in Arabic too, because a broken word is better than a hidden end.<sup>18</sup> Apps for Apple devices can hide the middle of a name instead.<sup>19</sup>

***

## References

**Parent:** [Internationalization (i18n)](internationalization.md)

**Also called:**

* Truncate text: the setting in [Figma](https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties). Beside it, Max lines sets how many lines are shown before the cut
* `text-overflow`: the property in [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow) that adds the ellipsis to one line. To cut after several lines, CSS has `line-clamp`, which Chrome and Firefox so far support only under an older name, `-webkit-line-clamp`<sup>20</sup>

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

<summary>To cut text in a script with marks: what has to stay together? (5)</summary>

* [Devanagari script](../../language-terms/writing-systems-and-scripts/devanagari.md): used to write Hindi, Marathi and other languages. Cut नमस्ते after four code points and the reader sees नमस्, which stops in the middle of a written unit
* [Mark](../../language-terms/writing-systems-and-scripts/mark.md): a kind of symbol that changes another one. It can be stored as a character of its own, so a cut can keep a symbol and lose its mark
* [Reordering](../text-shaping-and-layout/reordering.md): the step that moves a mark to its place beside a consonant. When code cuts a Hindi text in two, the second part can start with a mark, and that mark is shown on a circle of dots
* [Symbol](../../language-terms/writing-systems-and-scripts/symbol.md): one visual part of a script. Test the cut in each script you support, because several symbols can belong to one written unit
* [Virama](../../language-terms/writing-systems-and-scripts/virama.md): a mark that cancels the vowel built into a consonant. A cut right after it can separate two consonants that belong together

</details>

<details>

<summary>To put the ellipsis in the right place: where does the line end? (5)</summary>

* [Bidirectional text](../../language-terms/writing-systems-and-scripts/bidirectional-text.md): left-to-right and right-to-left text in one line. The hidden part is what sits at the end of the line on the screen. An English name in an Arabic line can lose its beginning
* [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md): used to write Mongolian in columns, from top to bottom. The end of the line is at the bottom, so the ellipsis goes there
* [Right-to-left](../../language-terms/writing-systems-and-scripts/right-to-left.md): the direction of scripts such as Arabic and Hebrew. The line ends on the left, so an ellipsis drawn on the right is at the wrong end
* [Text direction](../../language-terms/writing-systems-and-scripts/text-direction.md): the script rule that says which way text runs. Set the direction in the code, because without it an Arabic text can lose its first words, and the ellipsis stands on the right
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

<summary>Backlinks: 18 pages that link to Truncation</summary>

**Internationalization & localization terms (5):** [Internationalization (i18n)](internationalization.md) · [Language tag](language-tag.md) · [Localization (l10n)](localization.md) · [Pseudolocalization](pseudolocalization.md) · [Text expansion](text-expansion.md)

**Writing systems & script terms (4):** [Mongolian script (traditional)](../../language-terms/writing-systems-and-scripts/mongolian-script.md) · [Thai script](../../language-terms/writing-systems-and-scripts/thai-script.md) · [Tibetan script](../../language-terms/writing-systems-and-scripts/tibetan-script.md) · [Vertical text](../../terms/vertical-text.md)

**Language & linguistic terms (2):** [Agglutinative language](../../language-terms/linguistics/agglutinative-language.md) · [Language](../../language-terms/linguistics/language.md)

**Text shaping & layout terms (1):** [Reordering](../text-shaping-and-layout/reordering.md)

**Text encoding & character terms (7):** [Code point](../text-in-software/code-point.md) · [Grapheme](../text-in-software/grapheme.md) · [Grapheme cluster](../text-in-software/grapheme-cluster.md) · [Segmentation](../text-in-software/segmentation.md) · [Spacing combining mark](../text-in-software/spacing-combining-mark.md) · [Surrogate pair](../text-in-software/surrogate-pair.md) · [UTF-8](../text-in-software/utf-8.md)

</details>

### Further learning

* Code: [text-overflow (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow)
* Foundations: [Understanding SC 1.4.4: Resize Text (W3C WAI)](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)

## Cited sources

1. "A common convention if text exceeds its space is to replace truncated text with an ellipsis" - Understanding SC 1.4.12: Text Spacing, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
2. "Expand the string to simulate the longer strings that can result from translation. Expanded strings reveal layout and truncation issues" - Pseudolocalization, Microsoft Learn [https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
3. "The text-overflow property sets how hidden overflow content is signaled to users. It can be clipped, display an ellipsis (…), or display a custom string" - text-overflow, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-overflow)
4. Our test, December 2026: the accessibility tree of Chrome 159, the information that a browser gives to a screen reader, held the whole text for `text-overflow` and for `-webkit-line-clamp`. For a text cut in code, it held only the visible part. We did not try a screen reader itself
5. "The term "character" is used in this property definition for better readability and means "grapheme cluster" \[UAX29] for implementation purposes" - CSS Overflow Module Level 3, section text-overflow, W3C [https://www.w3.org/TR/css-overflow-3/](https://www.w3.org/TR/css-overflow-3/)
6. Our test on a Mac, December 2026: नमस्ते दुनिया in boxes from 44 to 62 pixels wide, with `text-overflow: ellipsis`. In four of the seven boxes, Chrome 159 showed नमस्, which ends inside the third unit. Firefox 162 showed whole units in all seven. With three longer Hindi texts, Chrome cut inside a unit in 16 of 93 boxes, and sometimes with `-webkit-line-clamp` too. It depended on the font: with the same text it did so in Devanagari MT, and not in Kohinoor Devanagari. We also found such cuts in Bengali (Bangla MN), Gujarati (Gujarati Sangam MN), Odia (Oriya Sangam MN) and Malayalam (Malayalam MN), and in Firefox none in these fonts. Tamil can look half cut although the unit is whole, because one shape such as ஸ்ரீ is two units. Gurmukhi, Telugu, Kannada, Sinhala, Tamil, Khmer, Burmese, Thai and Arabic had none in Chrome, with one text each in two to four fonts, which does not show that they are safe
7. "place the ellipsis immediately adjacent to the end edge of the remaining inline content" - CSS Overflow Module Level 3, section text-overflow, W3C [https://www.w3.org/TR/css-overflow-3/](https://www.w3.org/TR/css-overflow-3/). The specification also shows a line in two directions, where the hidden characters are "those visually at the end edge of the line"
8. Our test, December 2026, in Chrome 159 and Firefox 162: the name in a box of 150 pixels, inside an element with `dir="rtl"`. An Arabic text with no direction set lost its first words in the same way
9. "Use of the title attribute is highly problematic for: People using touch-only devices", and for "People navigating with keyboards" - title, MDN [https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global\_attributes/title](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/title)
10. "A mechanism is available to dismiss the additional content without moving pointer hover or keyboard focus", "the pointer can be moved over the additional content without the additional content disappearing" and "The additional content remains visible until the hover or focus trigger is removed, the user dismisses it, or its information is no longer valid" - Success Criterion 1.4.13 Content on Hover or Focus (Level AA), WCAG 2.2, W3C [https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus). The first does not hold for a message about an input error, or when the tooltip covers no other content
11. Our test, December 2026, in Chrome 159 and Firefox 162: with `dir="auto"` on the box, "Christina Rodriguez" on an Arabic page and عبد الرحمن الخطيب on an English page both kept their beginning
12. "reverse the alignment of all items in a list, including items that are displayed in a different script" and "align a paragraph to match its language", where a paragraph is "three or more lines of text" - Right to left, Human Interface Guidelines, Apple [https://developer.apple.com/design/human-interface-guidelines/right-to-left](https://developer.apple.com/design/human-interface-guidelines/right-to-left). "It is essential that text-align: match-parent is set, to avoid having the text alignment change based on the query", about a search field with `dir="auto"` - RTL Guidelines, Firefox Source Docs [https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html). Our test, January 2027: with both declarations, five names in Latin and Arabic letters stood on one side in Chrome 159 and Firefox 162, in a list and in a table, and kept their beginning. Chrome knows only the name with `-webkit-`
13. Our test, December 2026, in Chrome 159 and Firefox 162: three Hindi texts in boxes from 80 to 200 pixels, with `Intl.Segmenter`. The code took away one grapheme cluster after the other until the text and the ellipsis fitted. Our test, January 2027, with दी twenty times, with and without अ at both ends: a cut after a fixed number of code units, from 1 to 29, at the beginning or the end, broke a unit in one of the two texts each time. A cut by whole units broke none, and neither did wrapping with `overflow-wrap: break-word`
14. "text can be resized without assistive technology up to 200 percent without loss of content or functionality" - Success Criterion 1.4.4 Resize Text (Level AA), WCAG 2.2, W3C [https://www.w3.org/TR/WCAG22/#resize-text](https://www.w3.org/TR/WCAG22/#resize-text)
15. "truncation is acceptable if the component's full content is available on focus or after user activation and an indication that this information can be accessed, is provided to the user in some way besides the fact that it is truncated" - Understanding SC 1.4.4: Resize Text, W3C Web Accessibility Initiative [https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html). The page explains the standard, and is not a requirement itself
16. "This property returns the number of code units in the string" - String: length, MDN [https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global\_Objects/String/length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length)
17. Our test, December 2026, with `slice(0, 5)` in JavaScript
18. Our test, December 2026, in Chrome 159 and Firefox 162: four file names, one in Arabic, in a plain box, in tables of 343 and 700 pixels, and in rows of 162 to 343 pixels, with `<wbr>`, `overflow-wrap: break-word` and `min-width: 0`. All of each name could be read. In the tables no word was broken, and the longest name with no underscore made its table scroll. In narrow rows some words were broken
19. "the beginning and end fit in the container and an ellipsis glyph indicates the missing text in the middle" - NSLineBreakMode.byTruncatingMiddle, Apple Developer Documentation [https://developer.apple.com/documentation/uikit/nslinebreakmode/bytruncatingmiddle](https://developer.apple.com/documentation/uikit/nslinebreakmode/bytruncatingmiddle)
20. "For legacy support, the vendor-prefixed -webkit-line-clamp property only works in combination with the display property set to -webkit-box or -webkit-inline-box" - line-clamp, MDN [https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp). In MDN's browser data, read 30 December 2026, the name without the prefix is only in preview versions of Chrome, Firefox and Safari [https://github.com/mdn/browser-compat-data/blob/main/css/properties/line-clamp.json](https://github.com/mdn/browser-compat-data/blob/main/css/properties/line-clamp.json)
