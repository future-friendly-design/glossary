---
term: Text direction
slug: text-direction
aliases:
  - writing direction
  - base direction
  - directionality
keywords:
  - writing direction
  - base direction
  - directionality
level: foundational
depth: deep
summary: >-
  Text direction is a script rule that defines the intended direction of reading
  and writing the symbols in the script, such as left to right, right to left,
  or top to bottom.
related:
  - bidirectional-text
  - complex-text-layout
  - left-to-right
  - right-to-left
  - tategaki
  - script-rules
child_of: script-rules
status: voice-passed
updated: 2026-06-18T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: dir (MDN HTML global attribute)
    url: >-
      https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir
    type: code
  - title: Structural markup and right-to-left text in HTML (W3C)
    url: https://www.w3.org/International/questions/qa-html-dir
    type: authority
  - title: Bidirectionality and RTL (Material Design 3)
    url: https://m3.material.io/foundations/layout/bidirectionality-rtl
    type: resource
license: CC-BY-4.0
tags:
  - writing-systems-scripts
  - shaping-layout
---

# Text direction

## Definition

Text direction is a script rule that defines the intended direction of reading and writing the symbols in the script, such as left to right, right to left, or top to bottom.

For example, the [Latin script](latin-script.md) runs [left to right](left-to-right.md), the [Arabic](arabic-script.md) and [Hebrew](hebrew-script.md) scripts run [right to left](right-to-left.md), and Japanese can be set top to bottom in vertical columns.

Like all script rules, text direction applies to any [language](../linguistics/language.md) using the [script](script.md) in its [writing system](writing-system.md).

While this glossary doesn't cover every script, here are some of the scripts to explore, organized by text direction. You can select a linked term to navigate to its glossary page.

| Direction                                                     | How it runs                                                                                                                                                                                                                            | Example scripts                                                                                                        |
| ------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| [Left to right](left-to-right.md) (LTR)                       | Horizontal, starting at the left edge; lines stack down the page.                                                                                                                                                                      | [Latin script](latin-script.md), [Greek script](greek-script.md), [Cyrillic](cyrillic.md), [Devanagari](devanagari.md) |
| [Right to left](right-to-left.md) (RTL)                       | Horizontal, starting at the right edge; lines stack down the page.                                                                                                                                                                     | [Arabic script](arabic-script.md), [Hebrew script](hebrew-script.md), Thaana, Syriac, N'Ko, Adlam                      |
| Top to bottom ([Vertical Text](../../terms/vertical-text.md)) | Stacked in vertical columns. CJK usually runs horizontally but can be set vertically, its columns advancing right to left ([tategaki](tategaki.md)); traditional Mongolian is written vertically, its columns advancing left to right. | [CJK](cjk.md), [Mongolian script (traditional)](mongolian-script.md)                                                   |

### Why it matters in design systems

A script's text direction reaches across the [design system](../../design-terms/design-system.md): [typography](../../terms/typography.md) and [font](../../programming-terms/fonts/font.md) styling, text and icon layers, [component](../../design-terms/component.md) and page layouts, and code and functional systems. For multi-language design systems, adding support for a new language with the same text direction is a much smaller scope of work than adding one with a different text direction.

If you suspect your design system will support languages with more than one text direction at any point in the future, there are a few things you can do now to prevent rework later.

#### Typography and font styling

For typography and font styling, it's generally a good idea to choose a [typeface](../../programming-terms/fonts/typeface.md) that explicitly supports the script you are working in, so the symbol shapes and shaping instructions its script rules call for are in the font. For example, a typeface built specifically for the Latin script won't have the [glyphs](../../programming-terms/fonts/glyph.md) required to support Arabic [symbols](symbol.md), and vice versa.

Once you have script-specific typefaces, font styling also has to account for how spacing changes with direction. In a horizontal script the space between lines runs vertically ([line height](../../design-terms/typography/line-height.md)); set the same text top to bottom and that [line spacing](../../design-terms/typography/leading.md) runs horizontally instead, as the gap between columns. So the axis your spacing applies to flips with the direction.

#### Text and icon layers

Looking at text layers, the [spacing](../../design-terms/design-tokens/spacing.md) around the bounding box holding the text changes with each text direction, as does the alignment of the text within it. By default, text in a left-to-right direction aligns left, and text in a right-to-left direction aligns right.

Icons that communicate direction, like arrows and chevrons, need to be considered alongside the text direction and re-oriented to match it: mirrored between left to right and right to left, or rotated for vertical text, so their meaning holds. The position of an icon next to its text label may also need to move.

For example, an arrow communicating the next step in a user onboarding flow appears to the right of the label in a left-to-right direction, pointing right: "Save and continue →". Translate the label to a right-to-left language and the arrow has to flip to ← and move to the other side of the label; leave it as → and it now points backward, reading as "go back" instead of "continue."

So mirror icons whose direction tracks reading order,<sup>1</sup> but leave icons whose direction is a fixed convention, like a media player's fast-forward and rewind buttons ⏩ ⏪, which keep the same orientation in both left-to-right and right-to-left layouts.<sup>2</sup>

#### Components, patterns, and page layouts

Zooming out from individual elements to components, patterns, and whole pages, text direction sets the reading flow, which in turn influences where key interface elements sit across a layout: navigation, forms, buttons, and icons.

When text runs right to left, most of the layout of a component or page is mirrored: what was on the left moves to the right. Some things are not flipped.

| When text runs right to left | For example |
| --- | --- |
| What mirrors | The order of the navigation buttons, the side that text lines up on, the side an icon sits on, and arrows that mean next or back<sup>3</sup> |
| What is not flipped, even when it moves to the other side | Logos, checkmarks and the controls of a media player.<sup>4</sup> Apple's guidelines also list photographs, clocks and, in Arabic and Hebrew, the order of the [digits](digit.md) in a number.<sup>5</sup> Material Design 2 adds charts and graphs<sup>6</sup> |
| What your team does | Sets the direction in the code, and places things by start and end instead of left and right.<sup>7</sup> Decides icon by icon which ones to flip, and flips the drawing.<sup>8</sup> An arrow typed as `›` or `>` is different: once the direction is set, the browser turns it beside words in a right-to-left script, so do not flip it again.<sup>9</sup> The browser does not turn a typed `→` |
| What the browser does | Moves what was placed by start and end to the other side.<sup>10</sup> Reverses the items in a row made with flexbox, a way to lay things out in CSS,<sup>11</sup> and the columns of a table<sup>12</sup> |

When naming design system components, patterns, and [design elements](../../design-terms/design-systems/design-element.md), prefer logical names like `icon-start` or `padding-end` over physical names like `icon-left` and `padding-right`, and build them on logical CSS properties, so a component follows the reading direction instead of being pinned to one side.

Zoom out further to the content itself, and a single line can hold more than one direction at once, known as [bidirectional text](bidirectional-text.md). For example, an Arabic sentence (RTL) that mentions an English brand name or a number (LTR).

Separately, one language may use more than one writing system, or a single script that can be written in more than one direction. For example, traditional Mongolian is written vertically (top to bottom), but can also be set left to right.

Be sure to consider the language-specific requirements, known as the [orthography](orthography.md), on top of script rules like text direction. You may discover that a language has more than one writing system, so rather than assuming the script by location, your site may need to offer a setting that lets a user choose between them. This is where the functional side of the system takes on [complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) requirements.

#### Code and functional systems

In code, declaring the language or script does not set the text direction. A `lang="ar"` attribute, even one carrying a script subtag such as `-Arab`, has no effect on how the text is ordered, and the browser will not infer direction from the content. A script gives its [characters](../../programming-terms/text-in-software/character.md) an inherent direction, but the base direction of an element, the setting that makes bidirectional text resolve correctly, is something a developer declares on purpose. Leave it unset and right-to-left text can lay out left to right and align to the wrong edge.<sup>13</sup>

On the web you set base direction with the HTML `dir` attribute, not the CSS `direction` property.

Base direction is what makes mixed text (like an English brand name in an Arabic sentence) come out right. When one line holds both right-to-left and left-to-right text, the [Unicode](../../programming-terms/text-in-software/unicode.md) Bidirectional Algorithm uses the base direction to work out the visual order and to resolve neutral characters like spaces and punctuation that fall between the two directions.<sup>14</sup>

Direction is not only horizontal. Some scripts run top to bottom in vertical columns: Japanese, Chinese, and Korean can be set this way (the traditional Japanese mode is [tategaki](tategaki.md)), and traditional [Mongolian](mongolian-script.md) is written vertically. On the web this is the CSS `writing-mode` property, where `vertical-rl` sets the columns of [CJK](cjk.md) text to advance right to left and `vertical-lr` advances them left to right for Mongolian.<sup>15</sup>

Direction is just one of a script's [script rules](script-rules.md), and the same cross-level cascade applies to each of them, so check the others a script you support might have, such as [joining](joining.md) and [stacking](stacking-script.md). And on top of the script rules, each language that uses the script has its own orthography, the spelling and punctuation conventions that can add further requirements.

### In practice

* **Set base direction explicitly, do not rely on the language:** use the HTML `dir` attribute (or `dir="auto"` for content whose direction you do not know), not the CSS `direction` property. A `lang` attribute, even with a script subtag, does not set direction. The mixed-direction case is [bidirectional text](bidirectional-text.md).
* **Build layouts with logical CSS properties:** properties like `margin-inline` and `text-align: start` follow the text's direction instead of being pinned to the left or right edge, so one layout flips correctly between left to right and right to left.<sup>16</sup>
* **Test every direction you support with real content:** include a right-to-left paragraph with an embedded left-to-right run such as a brand name or a URL, and if you support vertical text, test the whole component in `writing-mode: vertical-rl`, not just the body copy. Confirm right-to-left and vertical behaviour with readers of those languages.

***

## References

**Parent:** [Script rules](script-rules.md)

**Also called:**

* Directionality: a more technical word for which way text runs. [W3C](https://www.w3.org/International/questions/qa-html-dir) uses it when it explains how to set the direction of a web page
* Writing direction: the name in the [Unicode glossary](https://www.unicode.org/glossary/#writing_direction)

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (7)</summary>

* [Left-to-right](left-to-right.md): the direction the web uses when none is set. It is easy to build a layout that works only this way without noticing
* [Right-to-left](right-to-left.md): mirrors most of the layout, not just the text. On the web a developer has to set it, because naming the language is not enough
* [Script](script.md): the direction comes from the script, not the language. Punjabi is written left to right in one script and right to left in another
* [Script rules](script-rules.md): say how the symbols of a script behave. Text direction is one of these rules, so check the others before you call a script supported
* [Symbol](symbol.md): one visual element of a script. Changing the direction changes the order you read the symbols in, and does not make them join or stack
* [Tategaki](tategaki.md): the traditional Japanese form of vertical text. Digits and short Latin words follow their own rules inside it, so test with some in the text
* [Vertical text](../../terms/vertical-text.md): runs from top to bottom in columns. Check which side the first column is on: Japanese starts at the right, and traditional Mongolian at the left

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (9)</summary>

* [Arabic script](arabic-script.md): runs right to left, but an arrow for "next" has to flip and the fast-forward button of a media player does not. Decide icon by icon
* [Bidirectional text](bidirectional-text.md): text with two directions in one line. Isolate anything a user types (set it apart in the code), so that it cannot change the order of the text around it
* [CJK](cjk.md): a name for Chinese, Japanese and Korean writing together. It usually runs in horizontal lines, but traditional text can need columns, so ask your readers
* [Cyrillic script](cyrillic.md): runs left to right, like Latin. Serbian can be written in either script, and the layout does not have to change between them
* [Devanagari script](devanagari.md): runs left to right, but do not treat it like Latin. Its symbols hang from a line at the top and need shaping to look right
* [Greek script](greek-script.md): runs left to right and needs no special shaping, so a layout built for Latin text does not need a new direction for Greek
* [Hebrew script](hebrew-script.md): runs right to left, but the numbers inside it run left to right. Test a line that has both
* [Latin script](latin-script.md): runs left to right. A Latin-script product still needs a plan for direction if people can type names in other scripts
* [Mongolian script (traditional)](mongolian-script.md): the traditional script runs down the page in columns. Many tools show it in horizontal lines instead, so check that your tool can set columns

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (6)</summary>

* [Digit](digit.md): a symbol for a whole number from zero to nine. Mirroring a layout for Arabic does not turn its numbers around. The page says how to check a phone number there
* [Joining](joining.md): a script rule about letters that connect. A page can run in the correct direction and still show Arabic letters standing apart
* [Language](../linguistics/language.md): adding one that runs in a direction you support already is much less work than adding one that brings a new direction
* [Orthography](orthography.md): the rules one language has for using a script. Two languages can share a direction and still need different punctuation or spelling
* [Stacking script](stacking-script.md): arranges some symbols from top to bottom in a stack. This is not vertical text, because the line itself can still run horizontally
* [Writing system](writing-system.md): a language can have more than one, so do not guess from where a person lives. Offer a setting to choose

</details>

<details>

<summary>To choose a font: does it have everything the script needs? (4)</summary>

* [Font](../../programming-terms/fonts/font.md): the file that holds the shapes of symbols. Vertical text needs vertical forms and spacing in the font, not only the horizontal ones
* [Glyph](../../programming-terms/fonts/glyph.md): the shape a font holds for a character. Changing the direction does not add any, so Arabic text in a font made for Latin can show as empty boxes
* [Typeface](../../programming-terms/fonts/typeface.md): the design that a font carries. One drawn for Latin will not have Arabic, so a second direction often means choosing a second typeface
* [Typography](../../terms/typography.md): the work of deciding how text looks. By default, left-to-right text lines up on the left and right-to-left text on the right, so check the alignment in each text style

</details>

<details>

<summary>To space the text well: will one value work for every language? (3)</summary>

* [Leading](../../design-terms/typography/leading.md): an older word for line spacing. Some people mean the whole step between lines and some mean only the gap, so say which when you set columns
* [Line height](../../design-terms/typography/line-height.md): how much space each line takes up. In vertical text it decides how far apart the columns are, so check a value chosen for horizontal lines again
* [Spacing](../../design-terms/design-tokens/spacing.md): the empty space between and around things. Name its sides start and end, or the space stays on the wrong side when the direction changes

</details>

<details>

<summary>To store and show the text: how is it saved, and what happens before it appears? (3)</summary>

* [Character](../../programming-terms/text-in-software/character.md): the unit of text that software stores. A letter brings its own direction. A space or a comma between two directions follows the direction that is set for the text, so set it
* [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md): a name for text shaping in the scripts that need the most of it. It is a separate job from direction, so finishing one does not finish the other
* [Unicode](../../programming-terms/text-in-software/unicode.md): the standard that gives every character a number. It gives the steps for ordering a line with two directions, and the software follows them

</details>

<details>

<summary>To save your decisions: where do they go, so that others can use them? (3)</summary>

* [Component](../../design-terms/component.md): a name such as `icon-right` stops being true when the direction changes. Use `icon-start` and `icon-end`, which are true in both
* [Design element](../../design-terms/design-systems/design-element.md): a part that designers work with, such as an icon. List which icons flip with the direction and which do not, because it is not all of them
* [Design system](../../design-terms/design-system.md): plan for a second direction early if you may ever need it. It touches typography, icons, components, page layouts and code

</details>

<details>

<summary>Backlinks: 50 pages that link to Text direction</summary>

**Writing systems & script terms (34):** [Abjad](abjad.md) · [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Brahmic scripts](brahmic-scripts.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [CJK](cjk.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Right-to-left](right-to-left.md) · [Script](script.md) · [Script rules](script-rules.md) · [Stacking script](stacking-script.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Tategaki](tategaki.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (3):** [Ethnologue](../linguistics/ethnologue.md) · [Language](../linguistics/language.md) · [Language family](../linguistics/language-family.md)

**Design tokens (1):** [Spacing](../../design-terms/design-tokens/spacing.md)

**Design systems (2):** [Component](../../design-terms/component.md) · [Design system](../../design-terms/design-system.md)

**Programming Terms (1):** [CSS](../../programming-terms/css.md)

**Internationalization & localization terms (5):** [Collation](../../programming-terms/internationalization-and-localization/collation.md) · [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Language tag](../../programming-terms/internationalization-and-localization/language-tag.md) · [Localization (l10n)](../../programming-terms/internationalization-and-localization/localization.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (2):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Browse by topic (2):** [Characters, encoding & text model](../../terms/characters-encoding.md) · [Typography](../../terms/typography.md)

</details>

### Further learning

* Code & specs: [dir (MDN HTML global attribute)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)
* Foundations: [Structural markup and right-to-left text in HTML (W3C)](https://www.w3.org/International/questions/qa-html-dir)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. "Icons that communicate direction, like arrows, are mirrored" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
2. "Note that not all images and icons should be mirrored. For example, common icons such as the fast-forward and rewind icons in media players, use the same orientation in both LTR and RTL layouts" - Mirroring (Microsoft Learn, Globalization) [https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring](https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring)
3. "An RTL layout is the mirror image of an LTR layout" ... "Text fields icons are displayed on the opposite side of a field" ... "Navigation buttons are displayed in reverse order" ... "Icons that communicate direction, like arrows, are mirrored" ... "Text is usually aligned to the right" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
4. Under "What NOT to mirror": "Checkmark icons" ... "Video/audio player controls" ... "Product logos" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
5. "Avoid flipping images like photographs, illustrations, and general artwork." ... "clocks work the same everywhere, so a traditional clock interface icon needs to look the same regardless of language direction." ... "Don't reverse the order of numerals in a specific number." - Right to left, Human Interface Guidelines (Apple) [https://developer.apple.com/design/human-interface-guidelines/right-to-left](https://developer.apple.com/design/human-interface-guidelines/right-to-left)
6. "These items are not mirrored" ... "Charts and graphs" - Bidirectionality (Material Design 2) [https://m2.material.io/design/usability/bidirectionality.html](https://m2.material.io/design/usability/bidirectionality.html)
7. "You must always declare the directionality using the dir attribute." ... "use 'start' and 'end', rather than 'left' or 'right'" - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
8. Under "What to mirror": "Icons or animations that imply directionality or motion like back/forward buttons or progress bars" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html); "Note that not all images and icons should be mirrored." - Mirroring (Microsoft Learn, Globalization) [https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring](https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring)
9. "A character is depicted by a mirrored glyph if and only if (a) the resolved directionality of that character is R, and (b) the Bidi_Mirrored property value of that character is Yes." - Unicode Standard Annex #9: Unicode Bidirectional Algorithm, Revision 52, rule L4 [https://www.unicode.org/reports/tr9/tr9-52.html](https://www.unicode.org/reports/tr9/tr9-52.html); "003E; 003C # GREATER-THAN SIGN" ... "203A; 2039 # SINGLE RIGHT-POINTING ANGLE QUOTATION MARK", with no line for 2192, the arrow → - BidiMirroring.txt, Unicode Character Database 18.0 [https://www.unicode.org/Public/18.0.0/ucd/BidiMirroring.txt](https://www.unicode.org/Public/18.0.0/ucd/BidiMirroring.txt)
10. "When you use these properties in your style sheet and set the direction of your content to RTL, the alignment of that content treats start as right, and end as left." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
11. "The main-start and main-end directions are equivalent to the inline-start and inline-end directions, respectively, of the current writing mode." The table "Axis Mappings for rtl + horizontal-tb Writing Mode" shows a row starting on the right - CSS Flexible Box Layout Module Level 1 (W3C) [https://www.w3.org/TR/css-flexbox-1/](https://www.w3.org/TR/css-flexbox-1/)
12. "Table columns will progress from right-to-left, and their contents will be right-aligned." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
13. "Even if the language declaration has a script subtag it won't affect the directionality of the text in the user agent. You must always declare the directionality using the dir attribute." ... "in the absence of such an attribute, left-to-right (LTR)" - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
14. "the order in which directional runs are displayed across the page depends on the prevailing base direction." ... "In such a case the neutral character (or characters) will be treated as if they have the same directionality as the prevailing base direction." - Unicode Bidirectional Algorithm basics (W3C) [https://www.w3.org/International/articles/inline-bidi-markup/uba-basics](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)
15. "The primary mechanism for vertical layout is the CSS writing-mode property: use vertical-rl for Chinese/Japanese/Korean (lines top-to-bottom; columns progress right-to-left) and vertical-lr for Mongolian (columns progress left-to-right)." - Vertical text (W3C Internationalization) [https://www.w3.org/International/articles/vertical-text/](https://www.w3.org/International/articles/vertical-text/)
16. "The logical properties defined in this module enable defining properties relative to the content's writing direction, rather than a physical direction." - CSS logical properties and values (MDN) [https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical\_properties\_and\_values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)
