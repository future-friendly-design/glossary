---
term: Right-to-left
slug: right-to-left
aliases:
  - rtl
keywords:
  - rtl
level: foundational
depth: core
summary: >-
  Right-to-left (RTL) is a text direction where a script is written and read
  from the right edge of the line to the left.
related:
  - text-direction
  - left-to-right
  - bidirectional-text
  - arabic-script
  - hebrew-script
child_of: text-direction
status: voice-passed
updated: 2026-06-26T00:00:00.000Z
contributors:
  - sam-gordashko
further_reading:
  - title: dir (MDN HTML global attribute)
    url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir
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
---

# Right-to-left

## Definition

Right-to-left (RTL) refers to the text direction script rule that defines reading and writing the script in horizontal lines running from right to left.

For example, the [Arabic](arabic-script.md) and [Hebrew](hebrew-script.md) scripts run right to left.

When a page runs right to left, most of its layout is mirrored too. Text lines up on the right, navigation buttons run in the opposite order, and arrows that mean next or back are flipped.<sup>1</sup> Some drawings are not flipped, such as logos and checkmarks.<sup>2</sup>

When a layout is built with logical CSS properties, which say start and end instead of left and right, and a developer has set the direction, the browser moves an icon to the other side of its label,<sup>3</sup> but it does not flip the drawing.<sup>4</sup> [Text direction](text-direction.md) shows what mirrors, what is not flipped, and who does the work.

### Why it matters in design systems

Several widely used [scripts](script.md) run right to left, including Arabic, Hebrew, Adlam, N'Ko, Syriac, and Thaana. On the web, right to left is never the default: you have to declare it with the `dir` attribute, because a [language](../linguistics/language.md) or script declaration alone does not set direction.<sup>5</sup>

So for a [design system](../../design-terms/design-system.md), supporting RTL is more than flipping the text. Most of the layout mirrors, so [spacing](../../design-terms/design-tokens/spacing.md), alignment, and the position of icons should be set with logical CSS properties rather than pinned to physical sides, and any [left-to-right](left-to-right.md) runs inside an RTL line, such as a brand name or a number, need the bidirectional algorithm to place them. That wider work is [bidirectional text](bidirectional-text.md), which is why declaring RTL is necessary but not sufficient on its own.

Because the browser does not flip the drawing of an icon, your team decides icon by icon which ones to flip,<sup>6</sup> and writes it down where designers and developers can both find it.

***

## References

**Parent:** [Text direction](text-direction.md)

**Also called:**

* RTL: the short form, used in code as the value `rtl`. [W3C](https://www.w3.org/International/questions/qa-html-dir) gives both the short form and the full name

### Related terms and mentions

<details>

<summary>To see where it fits: what is it part of, and what kinds are there? (2)</summary>

* [Script](script.md): Arabic and Hebrew are not the only scripts that run right to left. Adlam, N'Ko, Syriac and Thaana do as well
* [Text direction](text-direction.md): the script rule that says which way text runs. On the web, right to left has to be set in the code, because it is never the default

</details>

<details>

<summary>To set the direction: which way does the text run, and what if two directions meet? (5)</summary>

* [Arabic script](arabic-script.md): runs right to left, and its letters join. The direction can be correct while the letters still stand apart, so check both
* [Bidirectional text](bidirectional-text.md): text with both directions in one line. Isolate names and web addresses in the code, so that they cannot change the order of the text around them
* [Hebrew script](hebrew-script.md): runs right to left, but its numbers run left to right. Test a line with a price or a date in it, not just words
* [Left-to-right](left-to-right.md): some things keep this direction in a right-to-left layout, such as a brand name in the Latin script and the controls of a media player
* [Spacing](../../design-terms/design-tokens/spacing.md): space added to the left of a word ends up on the wrong side in a right-to-left page. Name the sides start and end, and it moves with the text

</details>

<details>

<summary>To support more languages and scripts: what changes when you add one? (2)</summary>

* [Design system](../../design-terms/design-system.md): supporting right to left is more than turning the text around. Alignment, spacing and the icons that show direction have to be mirrored too
* [Language](../linguistics/language.md): naming the language in the code, such as Arabic, does not make the text run right to left. Developers have to set the direction as well

</details>

<details>

<summary>Backlinks: 44 pages that link to Right-to-left</summary>

**Writing systems & script terms (28):** [Arabic script](arabic-script.md) · [Armenian script](armenian-script.md) · [Bengali-Assamese script](bengali-assamese.md) · [Bidirectional text](bidirectional-text.md) · [Canadian Aboriginal Syllabics script](canadian-aboriginal-syllabics.md) · [Cyrillic script](cyrillic.md) · [Devanagari script](devanagari.md) · [Ethiopic script](ethiopic-script.md) · [Georgian script (Mkhedruli)](georgian-script.md) · [Greek script](greek-script.md) · [Han characters script](han-characters.md) · [Hangul script](hangul.md) · [Hebrew script](hebrew-script.md) · [Hiragana script](hiragana.md) · [Katakana script](katakana.md) · [Latin script](latin-script.md) · [Left-to-right](left-to-right.md) · [Mongolian script (traditional)](mongolian-script.md) · [Ol Chiki script](ol-chiki.md) · [Script rules](script-rules.md) · [Syloti Nagri script](syloti-nagri.md) · [Tamil script](tamil-script.md) · [Text direction](text-direction.md) · [Thai script](thai-script.md) · [Tibetan script](tibetan-script.md) · [Vertical text](../../terms/vertical-text.md) · [Wancho script](wancho-script.md) · [Warang Citi script](warang-citi.md)

**Language & linguistic terms (2):** [Ethnologue](../linguistics/ethnologue.md) · [Language](../linguistics/language.md)

**Typography (1):** [Baseline](../../design-terms/typography/baseline.md)

**Design systems (1):** [Component property](../../design-terms/design-systems/component-property.md)

**Programming Terms (1):** [Script (programming)](../../programming-terms/script-programming.md)

**Font terms (2):** [OpenType](../../programming-terms/fonts/opentype.md) · [Typeface](../../programming-terms/fonts/typeface.md)

**Internationalization & localization terms (4):** [Internationalization (i18n)](../../programming-terms/internationalization-and-localization/internationalization.md) · [Pseudolocalization](../../programming-terms/internationalization-and-localization/pseudolocalization.md) · [Text expansion](../../programming-terms/internationalization-and-localization/text-expansion.md) · [Truncation](../../programming-terms/internationalization-and-localization/truncation.md)

**Text shaping & layout terms (4):** [Complex text layout](../../programming-terms/text-shaping-and-layout/complex-text-layout.md) · [Reordering](../../programming-terms/text-shaping-and-layout/reordering.md) · [Shaping engine](../../programming-terms/text-shaping-and-layout/shaping-engine.md) · [Text shaping](../../programming-terms/text-shaping-and-layout/text-shaping.md)

**Text encoding & character terms (1):** [Surrogate pair](../../programming-terms/text-in-software/surrogate-pair.md)

</details>

### Further learning

* Code & specs: [dir (MDN HTML global attribute)](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir)
* Foundations: [Structural markup and right-to-left text in HTML (W3C)](https://www.w3.org/International/questions/qa-html-dir)
* Resource library: [Bidirectionality and RTL (Material Design 3)](https://m3.material.io/foundations/layout/bidirectionality-rtl)

## Cited sources

1. "An RTL layout is the mirror image of an LTR layout" ... "Text fields icons are displayed on the opposite side of a field" ... "Navigation buttons are displayed in reverse order" ... "Icons that communicate direction, like arrows, are mirrored" ... "Text is usually aligned to the right" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
2. Under "What NOT to mirror": "Checkmark icons" ... "Video/audio player controls" ... "Product logos" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html)
3. "If you write the style sheet correctly, CSS will automatically mirror the layout." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
4. "Absent this declaration, images default to no directionality at all, and thus don't care about the directionality of the surrounding element." - CSS Images Module Level 4 (W3C Working Draft, 30 September 2025), on images used in CSS [https://www.w3.org/TR/2025/WD-css-images-4-20250930/](https://www.w3.org/TR/2025/WD-css-images-4-20250930/)
5. "It is essential to support languages that use right-to-left scripts such as Adlam, Arabic, Hebrew, N'Ko, Syriac, and Thaana." ... "Even if the language declaration has a script subtag it won't affect the directionality of the text in the user agent. You must always declare the directionality using the dir attribute." - Structural markup and right-to-left text in HTML (W3C) [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)
6. Under "What to mirror": "Icons or animations that imply directionality or motion like back/forward buttons or progress bars" ... "The most common way to mirror images is by flipping the X axis" - RTL Guidelines (Firefox Source Docs) [https://source.firefox.dev/docs/code-quality/coding-style/rtl\_guidelines.html](https://source.firefox.dev/docs/code-quality/coding-style/rtl_guidelines.html); "Note that not all images and icons should be mirrored." - Mirroring (Microsoft Learn, Globalization) [https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring](https://learn.microsoft.com/en-us/globalization/fonts-layout/mirroring)
